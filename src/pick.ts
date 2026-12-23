import {hit,inside} from './visibility';
import type {Batch} from './gl/scene';
import type {Labels} from './labels';
import {groundAt} from './terrain';
import type {Camera} from './camera';
import {landmarkBuilding,type Building} from './overlays/buildings';
import {clamp,toGeo} from './camera';
import {landmarkAnchor} from './camera/anchor';
import type {Point,Vec3} from './types';

// Framing, local scale and terrain must match camera.project(). Keep
// the winning cell from the ray march, including its page replacement test.
function trace(point:Point,c:Camera,visible:Batch[]){
  const [x,y]=c.ground(point);
  const [sx,sy]=c.framing?.scale??[1,1];
  const eye:Vec3=[c.target[0]+(c.eye[0]-c.target[0])/sx,
    c.target[1]+(c.eye[1]-c.target[1])/sy,c.eye[2]];
  const end:Vec3=[x,y,groundAt(c.city.relief,x,y)];
  const cell={index:-1};
  let first=Infinity,batch:Batch|undefined,index=-1;
  for(const b of visible){
    if(!b.field)continue;
    const t=hit(b.field,eye,end,0,b.offset,cell);
    if(t<first){first=t;batch=b;index=cell.index;}
  }
  return {eye,end,first,batch,index};
}

/** Named models and individual survey buildings use the same depth test. */
export function building(point:Point,c:Camera,labels:Labels,visible:Batch[]):Building|undefined {
  const [px,py]=point;
  if(!(px>=0&&px<c.width&&py>=0&&py<c.height))return;
  const label=labels.pick(px,py);
  const {batch,index}=label?{batch:undefined,index:-1}:trace(point,c,visible);
  const id=label??batch?.landmark;
  if(id){
    const m=c.city.landmarks.find(a=>a.id===id);
    if(m)return landmarkBuilding(c.city,m);
  }
  const field=batch?.field,owner=field?.owners?.[index],spans=field?.spans;
  if(!owner||!spans)return;
  const i=6*(owner-1),x=spans[i],y=spans[i+1];
  return {city:c.city.id,center:toGeo(c.city,[x,y]),height:spans[i+3]-groundAt(c.city.relief,x,y),seed:spans[i+2]};
}

/** Measured once at the start of a zoom. Only give a 3D pivot to an actual
 * landmark hit. Streets, labels in empty space and unknown tiles stay on
 * the host's normal ground plane. */
export function zoomAnchor(point:Point,c:Camera,visible:Batch[]) {
  if(c.view.zoom<13||!visible.some(b=>b.landmark&&b.field))return;
  const {eye,end,first,batch}=trace(point,c,visible);
  if(!batch?.landmark)return;
  const h=clamp(eye[2]+(end[2]-eye[2])*first-c.target[2],0,(eye[2]-c.target[2])*.96);
  if(h>1)return landmarkAnchor(c,point,h);
}

/** Test with a small CPU height field shared with label occlusion. */
export function pick(point:Point,c:Camera,labels:Labels,visible:Batch[]) {
  let id=labels.pick(...point);
  if(!id){
    const {batch,end:[x,y]}=trace(point,c,visible);
    id=batch?.landmark;
    if(!batch){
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
