import { Camera, clamp } from './camera';
import type { Batch } from './gl/renderer';
import type { Label } from './mesh';
import {groundAt} from './terrain';
import {hit} from './visibility';
import { shownModels } from './stream';

interface Caption extends Label { z?:number; id?:string }
interface Rect { x:number; y:number; w:number; h:number; id?:string }

export class Labels {
  private ctx:CanvasRenderingContext2D;
  private hits:Rect[]=[];
  constructor(private canvas:HTMLCanvasElement) {
    this.ctx=canvas.getContext('2d')!;
  }
  pick(x:number,y:number) {
    return this.hits.find(r=>x>r.x&&y>r.y&&x<r.x+r.w&&y<r.y+r.h)?.id;
  }
  clear(){
    this.ctx.resetTransform();
    this.ctx.clearRect(0,0,this.canvas.width,this.canvas.height);
    this.hits=[];
  }
  draw(c:Camera,batches:Batch[],night:number) {
    this.clear();
    const ctx=this.ctx;
    ctx.scale(this.canvas.width/c.width,this.canvas.height/c.height);
    const used:Rect[]=[], seen=new Map<string,number[]>();
    const zoom=c.view.zoom;
    const labels:Caption[]=[];
    for(const m of shownModels(c)) {
      if (m.group==='detail' || (zoom<13 && m.height<130)) continue;
      const [x,y,z]=m.anchor??[m.position[0],m.position[1],m.height];
      const p=m.motion?batches.find(b=>b.landmark===m.id)?.offset:undefined;
      const alt=p?z+p[2]+groundAt(c.city.relief,x,y)-groundAt(c.city.relief,x+p[0],y+p[1]):z;
      labels.push({id:m.id,x:x+(p?.[0]??0),y:y+(p?.[1]??0),z:alt,angle:0,role:3,
                   rank:300+Math.min(260,m.height),text:m.name});
    }
    for (const b of batches) for(const a of b.labels){
      if (a.role===0 && (zoom<15.8 || (a.rank<100 && zoom<17.1)))continue;
      if (a.role===1 && (zoom<14.5 || (zoom<16.4 && a.rank<102)))continue;
      if (a.role===2 && (zoom>16.4 || (a.rank<100 && zoom<12.8)))continue;
      labels.push(a);
    }
    labels.sort((a,b)=>b.rank-a.rank);
    const dark=night>.54;
    const scale=clamp(Math.min(c.width,c.height)/600,.9,1.08);
    for (const a of labels) {
      let [x,y]=c.project(a.x,a.y,a.z||.2);
      if(!Number.isFinite(x) || x<12 || y<12 || x>c.width-12 || y>c.height-24)continue;
      const road=a.role===0, district=a.role===2, model=a.role===3;
      if(road&&c.depth(a.x,a.y)>c.distance*1.27)continue;
      if ((road || a.role===1 || model) && zoom>14.8){
        const z=groundAt(c.city.relief,a.x,a.y)+(a.z??(road?1.6:5));
        if(batches.some(b=>b.field&&(!model||b.landmark!==a.id)&&
              hit(b.field,c.eye,[a.x,a.y,z],1,b.offset)<.998))continue;
      }
      if (model) y-=24;
      const text=district?a.text.toUpperCase():road?a.text.replace(/\b(Street|Avenue|Road|Boulevard|Square|West|East|South|North)\b/g,
          s=>({Street:'St',Avenue:'Ave',Road:'Rd',Boulevard:'Blvd',Square:'Sq',West:'W',East:'E',North:'N',South:'S'}[s]??s)):a.text;
      if(text.length>34)continue;
      const previous=seen.get(text);
      if (previous && Math.hypot(x-previous[0],y-previous[1])<(road?385:900))continue;
      let angle=0;
      if (road){
        const next=c.project(a.x+Math.cos(a.angle)*5,a.y+Math.sin(a.angle)*5,.2);
        angle=Math.atan2(next[1]-y,next[0]-x);
        if(angle>Math.PI/2)angle-=Math.PI;
        if(angle< -Math.PI/2)angle+=Math.PI;
        if(Math.abs(angle)>1.25) continue;
      }
      const size=(road?10.5:district?13:model?12.5:11.5)*scale;
      ctx.font=(road?'500 ':'650 ')+size+'px -apple-system, BlinkMacSystemFont, "Helvetica Neue", Arial, sans-serif';
      ctx.letterSpacing=district?'1.8px':(road?'.35px':'0px');
      const width=ctx.measureText(text).width;
      const w=width*Math.cos(angle)+Math.abs(Math.sin(angle))*size+(road?42:20);
      const h=Math.abs(width*Math.sin(angle))+size+(road?24:15);
      const r={x:x-w*.5,y:y-h*.5,w,h,id:a.id};
      if(r.x<4 || r.x+w>c.width-4 || r.y<8 || used.some(o=>o.x<r.x+w && o.x+o.w>r.x && o.y<r.y+h && o.y+o.h>r.y)) continue;
      used.push(r); seen.set(text,[x,y]);
      if(model)this.hits.push(r);
      ctx.save();
      ctx.translate(x,y);ctx.rotate(angle);
      if(model) {
        ctx.fillStyle=dark?'#fff0cb':'#35444b';
        ctx.strokeStyle=dark?'#223049':'#fff';
        ctx.lineWidth=1.6;
        ctx.beginPath();ctx.arc(0,14,3,0,Math.PI*2);ctx.fill();ctx.stroke();
      }
      ctx.textAlign='center';ctx.textBaseline='middle';ctx.lineJoin='round';
      ctx.globalAlpha=road?.85:district?.77:.98;
      ctx.strokeStyle=dark?'#142037e6':road?'#eff2f1d5':'#fffffff5';
      ctx.lineWidth=road?2.4:3.3;
      ctx.fillStyle=a.role===1?(dark?'#a8ecbe':'#34744e'):dark?'#f3f5f6':model?'#273a46':'#43515d';
      ctx.strokeText(text,0,0);ctx.fillText(text,0,0);
      ctx.restore();
      if(used.length>=65)break;
    }
  }
}
