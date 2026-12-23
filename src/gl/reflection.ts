import {Camera,clamp} from '../camera';
import type {Vec3} from '../types';
import {groundAt} from '../terrain';
import {eachPool,poolWindow,windowPlanes,type Pool,type Window} from './pools';

export interface Reflection {
  plane:Vec3; strength:number; camera:Camera; id?:string; water?:boolean;
  /** Only this part of the image is ever looked at. */
  window?:Window;
}
type Surface = Pool&{landmark?:string};

/** Planes in front of everything that the mirror needs to draw. */
export function mirrorPlanes({camera,water,plane:[x,y,d],window}:Reflection):number[][] {
  // The shader drops what lies under water or behind the glass.
  return [...window?windowPlanes(camera,window):camera.planes,water?[0,0,1,-d-.15]:[x,y,0,d-.024]];
}

function river(c:Camera,visible:Surface[],high:boolean):Reflection|undefined {
  const limit=high?3.15:1.78;
  if(c.mpp>=limit || c.view.pitch<12)return;
  let area=0,best=0,level=0;
  const screen=c.width*c.height;
  // A hand-modeled basin may cover another water polygon near ground
  // level. Vote by projected surface area rather than the biggest triangle.
  // Neighbours mostly share a level, so the last one is kept at hand.
  const levels=new Map<number,number>();
  let last=NaN,score=0,model=false;
  const settle=()=>{
    levels.set(last,score);
    if(score>best) {best=score;level=last;}
  };
  const visit=(w:Float32Array,i:number)=>{
    const z=w[i+2],depth=c.depth(w[i],w[i+1],z);
    if(depth<=c.near)return;
    const scale=c.focal/depth,size=w[i+4]*scale*scale*Math.min(1,Math.abs(c.eye[2]-z)/depth);
    area+=size;
    const h=model?Math.round(z*10)*.1:Math.round(z*2)*.5;
    if(h!==last){settle();last=h;score=levels.get(h)??0;}
    score+=size*(model?3:1);
  };
  for(const {water,landmark} of visible)if(water){model=!!landmark;eachPool(c,water,visit);}
  settle();
  const strength=clamp((area/screen-.003)*45,0,1)*clamp((limit-c.mpp)*1.4,0,1)*clamp((c.view.pitch-12)/18,0,1);
  if(strength<.025)return;
  return {water:true,plane:[0,0,level],strength,window:poolWindow(c,visible,level),
    camera:new Camera(c.city,c.view,c.width,c.height,level,c.shot,c.framing)};
}

/** At most one close facade renders a planar reflection. Buildings without a
 * nominated wall use the analytic glass shader, with no additional pass. */
export function reflection(c:Camera,visible:Surface[],high=false):Reflection|undefined {
  if(c.mpp>1.7)return river(c,visible,high);
  let selected:Reflection|undefined;
  for(const model of c.city.landmarks){
    if(!model.reflect?.length||!visible.some(b=>b.landmark===model.id))continue;
    for(const [a,b] of model.reflect){
      const w=Math.hypot(b[0]-a[0],b[1]-a[1]);
      const x=(b[1]-a[1])/w,y=(a[0]-b[0])/w;
      const plane:Vec3=[x,y,-a[0]*x-a[1]*y];
      const distance=c.eye[0]*x+c.eye[1]*y+plane[2];
      if(distance<1)continue;
      const midX=(a[0]+b[0])*.5,midY=(a[1]+b[1])*.5;
      const obliquity=distance/Math.max(1,Math.hypot(c.eye[0]-midX,c.eye[1]-midY));
      let centre=model.height*.42;
      if(model.reflectRange){
        const [lo,hi]=model.reflectRange;
        const ground=groundAt(c.city.relief,midX,midY);
        if(c.planes.some(([nx,ny,nz,d])=>
          Math.max(nx*a[0]+ny*a[1],nx*b[0]+ny*b[1])+nz*(ground+(nz>0?hi:lo))+d<0))continue;
        centre=ground+(lo+hi)*.5;
      }
      const size=w*obliquity*c.focal/Math.max(1,c.depth(midX,midY,centre));
      const strength=clamp((size-35)/110,0,1)*clamp((obliquity-.1)*5,0,1)*clamp((1.7-c.mpp)*2,0,1);
      if(strength<.02||strength<=(selected?.strength??0))continue;
      selected={id:model.id,plane,strength,camera:new Camera(c.city,c.view,c.width,c.height,plane,c.shot,c.framing)};
    }
  }
  return selected??river(c,visible,high);
}
