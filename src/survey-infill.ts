import type {Batch} from './gl/scene';
import type {Point} from './types';
import {covered,inside} from './visibility';
import {replaced} from './access';

/** Match the actual drawn roofs, including landmarks without a replacement mask. */
export function surveyReplaces(rings:Point[][],batches:readonly Batch[]){
  const [outline,...holes]=rings;
  if(!outline?.length)return false;
  const xs=outline.map(p=>p[0]),ys=outline.map(p=>p[1]);
  const west=Math.min(...xs),south=Math.min(...ys),east=Math.max(...xs),north=Math.max(...ys);
  const candidates=batches.filter(({field,offset})=>{
    if(!field)return false;
    const x=field.x+(offset?.[0]??0),y=field.y+(offset?.[1]??0);
    return x<east&&y<north&&x+field.width*field.step>west&&y+field.height*field.step>south;
  });
  if(!candidates.length)return false;
  let samples=0,matches=0;
  for(let i=0;i<8;i++)for(let j=0;j<8;j++){
    const x=west+(i+.5)*(east-west)/8,y=south+(j+.5)*(north-south)/8;
    if(!inside(x,y,outline)||holes.some(h=>inside(x,y,h)))continue;
    samples++;
    if(candidates.some(b=>covered(b.field!,x,y,1,b.offset)))matches++;
  }
  return samples>0&&matches/samples>=replaced;
}
