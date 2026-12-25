import {dot,type Camera} from '../camera';
import type {Batch} from './scene';
import type {Vec3} from '../types';

type Caster=Pick<Batch,'id'|'motion'|'offset'|'cover'>;

// With unchanged geometry and light, depth is a minimum. Inserting more
// casters cannot expose an old surface. Require the old sequence to be a
// subsequence of the new one so even a single replacement forces a clear.
function inserted(previous:number[],batches:Caster[]){
  if(!previous.length||batches.length<=previous.length)return;
  const indices:number[]=[];
  let j=0;
  for(let i=0;i<batches.length;i++){
    if(batches[i].id===previous[j])j++;
    else indices.push(i);
  }
  return j===previous.length?indices:undefined;
}

/** Late tiles arrive one at a time. Collect them for a few frames of a
 * gesture instead of drawing the whole shadow map again for each one. The
 * light's own footprint never waits. */
export class ShadowClock {
  private place='';
  private content:number[]=[];
  private fixed?:Camera;
  added?:number[];
  private stamp=-Infinity;
  private camera?:Camera;
  late=false;
  due(place:string,batches:Caster[],camera:Camera) {
    const now=performance.now(),same=place===this.place,moving=camera!==this.camera;
    this.added=undefined;
    this.late=false;this.camera=camera;
    if(same&&batches.length===this.content.length&&batches.every((b,i)=>b.id===this.content[i]))return false;
    if(same&&moving&&now-this.stamp<100){this.late=true;return false;}
    const fixed=!batches.some(b=>b.cover||b.offset||b.motion);
    if(fixed&&same&&camera===this.fixed)this.added=inserted(this.content,batches);
    this.fixed=fixed?camera:undefined;
    this.place=place;this.content=batches.map(b=>b.id);this.stamp=now;
    return true;
  }
}

export function lightMatrix(point:Vec3,sun:Vec3,width:number,resolution:number) {
  const l=Math.hypot(sun[0],sun[1]);
  const right:Vec3=[-sun[1]/l,sun[0]/l,0];
  const up:Vec3=[-sun[0]*sun[2]/l,-sun[1]*sun[2]/l,l];
  const matrix=new Float32Array(16);
  const depth=Math.max(width,1200);
  for(let i=0;i<4;i++) {
    matrix[4*i]=(i===3?-dot(right,point):right[i])*2/width;
    matrix[4*i+1]=(i===3?-dot(up,point):up[i])*2/width;
    matrix[4*i+2]=(i===3?-dot(sun,point):sun[i])*(-1.55/depth);
  }
  // Quantize in light space. Reusing a cache cell or moving to the next
  // now samples the very same texels on a stationary cornice.
  for(const i of [12,13])matrix[i]=Math.round(matrix[i]*resolution*.5)*2/resolution;
  matrix[15]=1;
  return matrix;
}
