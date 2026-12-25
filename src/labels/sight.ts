import type {Camera} from '../camera';
import type {Batch} from '../gl/scene';
import {groundAt} from '../terrain';
import type {Vec3} from '../types';
import {covered,hit} from '../visibility';
import type {Caption} from './policy';

const sectors=128;
const sector=(angle:number)=>Math.floor(angle*(sectors/(2*Math.PI)));

/** All the rays in a search start at the same eye. A field can obstruct
 * only directions inside the angle subtended by its enclosing disk. Keep
 * the exact height and page tests for every field in a ray's sector. */
export class SightLines {
  private bins?:Batch[][];
  private models?:Map<string,Batch>;
  constructor(private camera:Camera,private batches:Batch[],index=batches.length>=48){
    if(!index)return;
    const bins=this.bins=Array.from({length:sectors},():Batch[]=>[]);
    const models=this.models=new Map<string,Batch>();
    const [ex,ey]=camera.eye;
    for(const b of batches){
      // Keep the same first match even when a model spans several batches.
      if(b.landmark!==undefined&&!models.has(b.landmark))models.set(b.landmark,b);
      const g=b.field;
      if(!g)continue;
      const w=g.width*g.step/2,h=g.height*g.step/2;
      const x=g.x+w-ex,y=g.y+h-ey;
      // Round outward at tangencies and on axis-aligned rays.
      const radius=Math.sqrt(w*w+h*h)+.001,d=Math.sqrt(x*x+y*y);
      // An offset can change while a search is suspended between frames.
      if(b.motion||b.offset||d<=radius){
        for(const list of bins)list.push(b);
        continue;
      }
      const center=Math.atan2(y,x),half=Math.asin(radius/d);
      const last=sector(center+half);
      for(let i=sector(center-half);i<=last;i++)bins[i&(sectors-1)].push(b);
    }
  }
  model(id:string){
    return this.models?this.models.get(id):this.batches.find(b=>b.landmark===id);
  }
  blocked(a:Caption,x=a.x,y=a.y) {
    const {eye,city}=this.camera;
    const end:Vec3=[x,y,groundAt(city.relief,x,y)+(a.z??1.6)];
    const fields=this.bins?.[sector(Math.atan2(y-eye[1],x-eye[0]))&(sectors-1)]??this.batches;
    for(const b of fields){
      if(!b.field || (a.id&&b.landmark===a.id))continue;
      if(hit(b.field,eye,end,1,b.offset)<.998)return true;
      if(a.stop&&covered(b.field,...end,b.offset))return true;
    }
    return false;
  }
}
