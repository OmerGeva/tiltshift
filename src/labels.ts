import {Camera,clamp,mix} from './camera';
import type {Batch} from './gl/scene';
import type {Label} from './mesh';
import type {Landmark} from './types';
import {groundAt} from './terrain';
import {hit} from './visibility';
import {shownModels} from './tiles/spatial';
import {face,ramp,roadStart,roadType,street,upright} from './labels/type';
import {LabelAtlas} from './labels/atlas';
import {overlaps,type Box} from './labels/collision';

interface Caption extends Label {z?:number; id?:string}
interface Placement extends Box {
  key:string; anchor:Caption; text:string; inkWidth:number; size:number; angle:number;
  opacity:number; alpha:number; repeat:number; score:number;
}
interface Metric {width:number; inkWidth:number; text:string}

const labelLimit=(c:Camera)=>clamp(Math.ceil(c.width*c.height/15300),10,86);

const maxPerspective=1.6;
const spacing=(role:number)=>role===2?'2.5px':role===0?'.13px':'-.12px';
const keyFor=(a:Caption)=>a.id??(a.role+' '+a.text+' '+Math.round(a.x/6)+' '+Math.round(a.y/6));

function blocked(c:Camera,batches:Batch[],a:Caption,x=a.x,y=a.y) {
  const end:[number,number,number]=[x,y,groundAt(c.city.relief,x,y)+(a.z??1.6)];
  for(const b of batches){
    if(!b.field || (a.id&&b.landmark===a.id))continue;
    if(hit(b.field,c.eye,end,1,b.offset)<.998)return true;
  }
  return false;
}

function caption(c:Camera,m:Landmark,batches:Batch[]):Caption {
  const [x,y,z]=m.anchor??[m.position[0],m.position[1],m.height];
  const p=m.motion?batches.find(b=>b.landmark===m.id)?.offset:undefined;
  const alt=p?z+p[2]+groundAt(c.city.relief,x,y)-groundAt(c.city.relief,x+p[0],y+p[1]):z;
  return {id:m.id,x:x+(p?.[0]??0),y:y+(p?.[1]??0),z:alt,angle:0,role:3,rank:300+Math.min(260,m.height),text:m.name};
}

export class Labels {
  private ctx:CanvasRenderingContext2D;
  private active=new Map<string,Placement>();
  private metrics=new Map<string,Metric>();
  private atlas=new LabelAtlas();
  private city='';
  private last=0;
  private animation=0;
  // While the map moves, a search for names spreads over several frames. The
  // names it chose last follow the camera in every one of them.
  private held:Placement[]=[];
  private work?:Generator<void,Placement[]>;
  private begun=0;
  private laid=0;
  private slice=0;
  private catchUp?:ReturnType<typeof setTimeout>;
  get fading(){return !!this.animation||this.catchUp!==undefined;}
  private reduce=globalThis.matchMedia?.('(prefers-reduced-motion: reduce)');
  constructor(private canvas:HTMLCanvasElement) {
    this.ctx=canvas.getContext('2d')!;
  }
  pick(x:number,y:number) {
    for(const p of this.active.values()){
      if(p.alpha>.5&&p.anchor.id&&Math.abs(p.x-x)<p.w&&Math.abs(p.y-y)<p.h)return p.anchor.id;
    }
  }
  private erase() {
    this.ctx.resetTransform();
    this.ctx.clearRect(0,0,this.canvas.width,this.canvas.height);
  }
  private forget(){this.work=undefined;this.held=[];this.laid=0;}
  private halt(){
    cancelAnimationFrame(this.animation);this.animation=0;
    clearTimeout(this.catchUp);this.catchUp=undefined;
  }
  clear(){
    this.halt();this.forget();
    if(this.active.size)this.erase();
    this.active.clear();
    this.atlas.clear();
  }
  private measure(a:Caption) {
    const key=a.role+' '+a.text;
    let cached=this.metrics.get(key);
    if(!cached){
      const text=a.role===0?street(a.text,this.city):a.role===2?a.text.toUpperCase():a.text;
      this.ctx.font=face(a.role);
      this.ctx.letterSpacing=spacing(a.role);
      this.ctx.textAlign='center';this.ctx.textBaseline='middle';
      const m=this.ctx.measureText(text);
      // Some scripts extend outside the advance or far above the baseline.
      // Give them space or use the original full-canvas text painter.
      const inkWidth=Math.max(m.actualBoundingBoxAscent,m.actualBoundingBoxDescent)>13?Infinity:
        Math.max(m.width,2*m.actualBoundingBoxLeft,2*m.actualBoundingBoxRight);
      cached={text,width:m.width,inkWidth};
      if(this.metrics.size>1600)this.metrics.clear();
      this.metrics.set(key,cached);
    }
    return cached;
  }
  private candidate(c:Camera,a:Caption,list:Placement[],alternate=false) {
    const road=a.role===0,park=a.role===1,district=a.role===2;
    if(road&&c.view.zoom<12.7)return;
    const [x,screenY]=c.project(a.x,a.y,a.z??.24);
    if(!Number.isFinite(x)||x<0||screenY<0||x>c.width||screenY>c.height+25)return;
    const y=screenY-(a.id?24:0);
    const depth=c.depth(a.x,a.y,groundAt(c.city.relief,a.x,a.y)+(a.z??.24));
    const zoom=c.view.zoom+Math.log2(clamp(c.distance/Math.max(c.near,depth),.28,maxPerspective));
    const key=keyFor(a),last=this.active.get(key);
    let opacity=1,size=14,angle=0,repeat=720;
    if(road){
      const type=roadType(a.rank,zoom);
      if(!type.opacity)return;
      const next=c.project(a.x+Math.cos(a.angle)*6,a.y+Math.sin(a.angle)*6,.24);
      if(!Number.isFinite(next[0]))return;
      angle=upright(Math.atan2(next[1]-y,next[0]-x),last?.angle);
      size=type.size;repeat=type.repeat;
      opacity=type.opacity*(1-ramp(1.16,1.88,depth/c.distance));
    }else if(park){
      size=mix(12,16,ramp(14,19,zoom));
      opacity=ramp(a.rank<100?15.1:13.45,a.rank<100?16.15:14.7,zoom);
    }else if(district){
      size=mix(12,16,ramp(10,15,zoom));
      opacity=(1-ramp(14.55,16.3,zoom))*ramp(a.rank<100?12:10,a.rank<100?13:11.3,zoom);
    }else{
      size=mix(12,16.2,ramp(12,19.5,zoom));
      opacity=ramp(a.rank<430?12.42:10.8,a.rank<430?13.8:12,zoom)*(1-ramp(1.2,2.34,depth/c.distance));
    }
    if(opacity<.006)return;
    const {text,width,inkWidth}=this.measure(a);
    const w=width*size/32,h=size*.57;
    const sin=Math.sin(angle),cos=Math.cos(angle);
    const padX=Math.abs(w*cos)+Math.abs(h*sin),padY=Math.abs(w*sin)+Math.abs(h*cos);
    const edge=Math.min(x-padX,c.width-x-padX,y-padY,c.height-y-padY-12);
    opacity*=ramp(-5,18,edge);
    if(opacity<.006)return;
    const distance=Math.hypot((x/c.width-.5),y/c.height-.5);
    const score=a.rank-distance*62+opacity*28+(last&&last.alpha>.02?48:0)-(alternate?12:0);
    list.push({text,inkWidth,key,anchor:a,x,y,w:w+(road?13:9),h:h+(road?11:8),c:cos,s:sin,size,opacity,
      angle,repeat,alpha:last?.alpha??0,score});
  }
  private *plan(c:Camera,batches:Batch[]):Generator<void,Placement[]>{
    const candidates:Placement[]=[];
    for(const m of shownModels(c))
      if(m.group!=='detail')this.candidate(c,caption(c,m,batches),candidates);
    // Even the closest point on the ground has a limited zoom boost.
    // Reject whole classes of minor roads before sampling the terrain.
    const maxZoom=c.view.zoom+Math.log2(maxPerspective);
    let n=0;
    for(const b of batches)for(const a of b.labels) {
      if(!(++n&15)&&performance.now()>this.slice)yield;
      if(a.role===0&&maxZoom<=roadStart(a.rank))continue;
      if(b.cover?.replaced(a.x,a.y))continue;
      this.candidate(c,a,candidates);
      if(!a.run||c.view.zoom<16.45)continue;
      for(const bound of a.run) {
        if(Math.abs(bound)<23)continue;
        const x=a.x+bound*.58*Math.cos(a.angle),y=a.y+bound*.58*Math.sin(a.angle);
        this.candidate(c,{...a,x,y},candidates,true);
      }
    }
    candidates.sort((a,b)=>b.score-a.score);
    const used:Placement[]=[];
    const cap=labelLimit(c);
    for(const p of candidates){
      if(used.length>=cap)break;
      if(performance.now()>this.slice)yield;
      if(used.some(q=>overlaps(p,q)||(p.text===q.text&&Math.hypot(p.x-q.x,p.y-q.y)<p.repeat)))continue;
      const a=p.anchor;
      if(a.role!==2 && c.view.pitch>7&&blocked(c,batches,a))continue;
      if(a.role===0&&c.view.pitch>18) {
        // Sample along the baseline, so a caption can settle on a clear
        // stretch of street instead of running up the corner of a tower.
        const ux=Math.cos(a.angle),uy=Math.sin(a.angle);
        const q=c.project(a.x+ux*6,a.y+uy*6,.24);
        const span=Math.hypot(q[0]-p.x,q[1]-p.y);
        if(span<.4)continue;
        const half=6*(p.w-13)*.9/span;
        if(blocked(c,batches,a,a.x-ux*half,a.y-uy*half)||
           blocked(c,batches,a,a.x+ux*half,a.y+uy*half))continue;
      }
      used.push(p);
    }
    return used;
  }
  private layout(c:Camera,batches:Batch[]){
    this.work=undefined;this.slice=Infinity;
    this.held=this.plan(c,batches).next().value as Placement[];
    this.laid=performance.now();
    return this.held;
  }
  /** The current names in their current place, and a share of the search. */
  private track(c:Camera,batches:Batch[]){
    const now=performance.now();
    if(!this.work&&now-this.laid>80){this.work=this.plan(c,batches);this.begun=now;}
    if(this.work){
      this.slice=now-this.begun>200?Infinity:now+.25;
      const step=this.work.next();
      if(step.done){this.work=undefined;this.held=step.value;this.laid=now;}
    }
    const used:Placement[]=[];
    for(const {anchor} of this.held){
      const m=anchor.id?c.city.landmarks.find(l=>l.id===anchor.id):undefined;
      this.candidate(c,m?.motion?caption(c,m,batches):anchor,used);
    }
    return used;
  }
  /** Settle text on its own canvas, without touching WebGL, the map host
   * or tile selection. Each map render supersedes the pending layout. */
  draw(c:Camera,batches:Batch[],night:number,opacity:number,settle:()=>void,moving=false){
    this.halt();
    if(this.city!==c.city.id){
      this.active.clear();this.metrics.clear();this.atlas.clear();this.city=c.city.id;this.forget();
    }
    const track=moving&&this.laid>0;
    let used=track?this.track(c,batches):this.layout(c,batches);
    const advance=()=>{
      this.animation=0;
      if(this.fade(c,used,night,opacity))this.animation=requestAnimationFrame(advance);
      else settle();
    };
    // Give a new map render a chance to replace this fade before it
    // paints the old pose. Once still, continue at display cadence.
    if(this.fade(c,used,night,opacity))this.animation=requestAnimationFrame(()=>{
      this.animation=requestAnimationFrame(advance);
    });
    // A finger can rest on the map without lifting. Finish the search then.
    if(track)this.catchUp=setTimeout(()=>{
      this.catchUp=undefined;
      cancelAnimationFrame(this.animation);
      // Draw in a frame, so that a background tab waits until it is seen.
      this.animation=requestAnimationFrame(()=>{used=this.layout(c,batches);advance();});
    },100);
  }
  private fade(c:Camera,used:Placement[],night:number,opacity:number){
    const now=performance.now();
    const step=this.reduce?.matches?1:clamp(this.last?now-this.last:16,4,34)/157;
    this.last=now;
    this.erase();
    const ctx=this.ctx;
    ctx.scale(this.canvas.width/c.width,this.canvas.height/c.height);
    const next=new Map<string,Placement>();
    let changing=false;
    const hidden=new Set<Placement>();
    for(const p of used){
      if(!p.alpha)hidden.add(p);
      p.alpha+=clamp(p.opacity-p.alpha,-step,step);
      if(Math.abs(p.alpha-p.opacity)>.001)changing=true;
      next.set(p.key,p);
    }
    for(const [key,p] of this.active) {
      if(next.has(key)||p.alpha<=step)continue;
      p.alpha-=step;
      const a=p.anchor;
      const [x,y]=c.project(a.x,a.y,a.z??.24);
      if(!Number.isFinite(x)||x<0||x>c.width||y<0||y>c.height)continue;
      p.x=x;p.y=y-(a.id?24:0);
      if(a.role===0){
        const q=c.project(a.x+Math.cos(a.angle)*6,a.y+Math.sin(a.angle)*6,.24);
        if(Number.isFinite(q[0]))p.angle=upright(Math.atan2(q[1]-y,q[0]-x),p.angle);
      }
      next.set(key,p);changing=true;
    }
    this.active=next;
    ctx.textAlign='center';ctx.textBaseline='middle';ctx.lineJoin='round';
    // A wide screen shows more names than the smallest atlas can hold and
    // would evict its own text every frame. 2 MiB on a phone, up to 6 MiB.
    this.atlas.limit=Math.max(this.atlas.limit,clamp(Math.ceil(labelLimit(c)*.28),8,24));
    // Drawing the ink of a new name is slow. Bring in a few per frame.
    const tone=night>.53?'d':'l',until=performance.now()+1.2;
    let fresh=0;
    for(const p of next.values()){
      if(hidden.has(p)&&Number.isFinite(p.inkWidth)&&!this.atlas.has(tone+p.anchor.role+p.text)&&
         fresh++&&performance.now()>until){p.alpha=0;changing=true;continue;}
      this.paint(p,night,opacity);
    }
    return changing;
  }
  private paint(p:Placement,night:number,opacity:number){
    const ctx=this.ctx,role=p.anchor.role,road=role===0,dark=night>.53;
    ctx.save();
    ctx.globalAlpha=p.alpha*opacity*(road?.96:role===2?.85:1);
    ctx.translate(p.x,p.y);ctx.rotate(p.angle);
    if(p.anchor.id) {
      ctx.fillStyle=dark?'#ffd488':'#394762';
      ctx.strokeStyle=dark?'#192741':'#fff';
      ctx.lineWidth=1.8;
      ctx.beginPath();ctx.arc(0,15,3.35,0,Math.PI*2);ctx.fill();ctx.stroke();
    }
    ctx.scale(p.size/16,p.size/16);
    // Only the ink is reused. Position, perspective, opacity, collision
    // and occlusion are evaluated against the current frame.
    if(!this.atlas.draw(ctx,(dark?'d':'l')+role+p.text,p.inkWidth,t=>this.text(t,p,dark)))
      this.text(ctx,p,dark);
    ctx.restore();
  }
  private text(ctx:CanvasRenderingContext2D,p:Placement,dark:boolean){
    const role=p.anchor.role,road=role===0,park=role===1;
    ctx.font=face(role);ctx.letterSpacing=spacing(role);
    ctx.strokeStyle=road?(dark?'#101c37ea':'#445268cb'):dark?'#101b37eb':'#fffffff3';
    ctx.lineWidth=road?2.4:3.4;
    ctx.fillStyle=road?(dark?'#eef3ff':'#fff'):park?(dark?'#acf5cf':'#1b693e'):
      dark?'#fff5e6':role===2?'#445371':'#23344b';
    ctx.strokeText(p.text,0,0);
    ctx.fillText(p.text,0,0);
  }
}
