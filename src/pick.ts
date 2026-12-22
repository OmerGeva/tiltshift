import {hit,inside} from './visibility';
import type {Batch} from './gl/renderer';
import type {Labels} from './labels';
import {groundAt} from './terrain';
import type {Camera} from './camera';
import {clamp} from './camera';
import {landmarkAnchor} from './camera/anchor';
import type {Point,Vec3} from './types';

/** Measured once at the start of a zoom. Only give a 3D pivot to an actual
 * landmark hit. Streets, labels in empty space and unknown tiles stay on
 * the host's normal ground plane. */
export function zoomAnchor(point:Point,c:Camera,visible:Batch[]) {
  if(c.view.zoom<13||!visible.some(b=>b.landmark&&b.field))return;
  const [x,y]=c.ground(point);
  const [sx,sy]=c.framing?.scale??[1,1];
  const eye:Vec3=[c.target[0]+(c.eye[0]-c.target[0])/sx,
    c.target[1]+(c.eye[1]-c.target[1])/sy,c.eye[2]];
  const end:Vec3=[x,y,groundAt(c.city.relief,x,y)];
  let first=Infinity,model=false;
  for(const b of visible) {
    if(!b.field)continue;
    const t=hit(b.field,eye,end,0,b.offset);
    if(t<first){first=t;model=!!b.landmark;}
  }
  if(!model)return;
  const h=clamp(eye[2]+(end[2]-eye[2])*first-c.target[2],0,(eye[2]-c.target[2])*.96);
  if(h>1)return landmarkAnchor(c,point,h);
}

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
