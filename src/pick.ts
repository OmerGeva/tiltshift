import {hit,inside} from './visibility';
import type {Batch} from './gl/renderer';
import type {Labels} from './labels';
import {groundAt} from './terrain';
import type {Camera} from './camera';
import type {Point} from './types';

/** Test with a small CPU height field shared with label occlusion. */
export function pick(point:Point,c:Camera,labels:Labels,visible:Batch[]) {
  let id=labels.pick(...point);
  if(!id){
    const [x,y]=c.ground(point);
    let first=Infinity;
    for(const b of visible) {
      if(!b.field)continue;
      const t=hit(b.field,c.eye,[x,y,groundAt(c.city.relief,x,y)],0,b.offset);
      if(t<first){first=t;id=b.landmark;}
    }
    if(first===Infinity){
      // Ground-only gaps between monuments belong to their park. A visible
      // building always takes precedence, even if it has no landmark name.
      let smallest=Infinity;
      for(const place of c.city.landmarks){
        const ring=place.area;
        if(!ring||!inside(x,y,ring)) continue;
        let area=0;
        for(let i=0,j=ring.length-1;i<ring.length;j=i++){
          area+=ring[i][0]*ring[j][1]-ring[j][0]*ring[i][1];
        }
        if(Math.abs(area)<smallest){smallest=Math.abs(area);id=place.id;}
      }
    }
  }
  return c.city.landmarks.find(a=>a.id===id);
}
