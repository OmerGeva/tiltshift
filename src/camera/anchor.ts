import {Camera,clamp,rad,toGeo,toLocal} from '../camera';
import {groundAt} from '../terrain';
import type {LngLat,Point,View} from '../types';
import type {Frame} from './perspective';

export interface Lens extends Frame {
  focal:number;
  origin:Point;
}
type Pose=Pick<View,'bearing'|'pitch'>;

/** East and north displacement from the target to a screen ray at a
 * specified height. Use the same units for distance and height. */
export function offset(lens:Lens,p:Point,pose:Pose,distance:number,height=0):Point {
  const x=(p[0]-lens.origin[0])/lens.focal,y=(lens.origin[1]-p[1])/lens.focal;
  const theta=pose.pitch*rad,yaw=pose.bearing*rad;
  const c=Math.cos(theta),s=Math.sin(theta);
  const k=Math.max(.008,c-y*s);
  const across=x*(distance*c-height)/k;
  const along=(distance*y-height*(s+y*c))/k;
  return [Math.cos(yaw)*across+Math.sin(yaw)*along,Math.cos(yaw)*along-Math.sin(yaw)*across];
}

export const circumference=40075016.68558;
export const metresPerPixel=(latitude:number,zoom:number)=>circumference*Math.cos(latitude*rad)/(512*2**zoom);
export const northing=(lat:number)=>Math.asinh(Math.tan(clamp(lat,-85.051129,85.051129)*rad));
export const latitude=(y:number)=>Math.atan(Math.sinh(y))/rad;

/** Shift the camera in Mercator pixels, including near the date line. */
export function shifted(ll:LngLat,zoom:number,east:number,north:number):LngLat {
  const k=2*Math.PI/(512*2**zoom);
  return [ll[0]+east*k/rad,latitude(northing(ll[1])+north*k)];
}

/** Hold a point on the local target plane for an entire gesture. Re-solve
 * the target's terrain height, including on a hillside. Never accumulate
 * a pixel of rounding at every touch event. */
export function scenePivot(c:Camera,p:Point) {
  const {width,height,focal,city}=c;
  const lens:Lens={width,height,focal,origin:[width/2,height/2]};
  const [x,y]=c.ground(p,c.view.altitude);
  const z=c.view.altitude+groundAt(city.relief,x,y);
  return (v:View,q:Point):View=>{
    const d=c.distance*2**(c.view.zoom-v.zoom);
    let [cx,cy]=toLocal(city,v.center);
    for(let i=0;i<7;i++){
      const dz=z-v.altitude-groundAt(city.relief,cx,cy);
      const [dx,dy]=offset(lens,q,v,d,dz);
      const error=Math.abs(cx-x+dx)+Math.abs(cy-y+dy);
      cx=x-dx;cy=y-dy;
      if(error<.0001)break;
    }
    return {...v,center:toGeo(city,[cx,cy])};
  };
}

/** A landmark anchor lives in the survey's metric frame. MapLibre has to
 * aim at the pavement *behind* the subject. That pavement changes height
 * as the ray moves. Solve it here instead of letting the facade drift. */
export function landmarkAnchor(c:Camera,point:Point,height:number) {
  const {city,width,focal,framing}=c;
  const lens:Lens={width,height:c.height,focal,origin:[
    width/2+(framing?.offset[0]??0),c.height/2+(framing?.offset[1]??0)]};
  const [east,north]=offset(lens,point,c.view,c.distance,height);
  const [sx,sy]=framing?.scale??[1,1];
  const x=c.target[0]+east/sx,y=c.target[1]+north/sy;
  // The host supplies the target elevation in its own vertical frame.
  const z=c.target[2]+height+(framing?.datum??0);
  const opticalZoom=c.view.zoom-Math.log2(1-height/(c.eye[2]-c.target[2]));
  const latitudeScale=sy*Math.cos(c.view.center[1]*rad);
  const base=focal*metresPerPixel(city.origin[1],0);
  const at=(screen:Point,pose:Pose,zoom:number,elevation:number)=>{
    const subject=base/2**zoom;
    let cx=x,cy=y,distance=subject;
    for(let i=0;i<10;i++){
      const h=z-elevation-groundAt(city.relief,cx,cy);
      distance=subject+h/Math.cos(pose.pitch*rad);
      const [dx,dy]=offset(lens,screen,pose,distance,h);
      const lat=city.origin[1]+cy/city.scale[1];
      const nextX=x-dx/sx,nextY=y-dy*Math.cos(lat*rad)/latitudeScale;
      const error=Math.abs(cx-nextX)+Math.abs(cy-nextY);
      cx=nextX;cy=nextY;
      if(error<.00005)break;
    }
    return {center:toGeo(city,[cx,cy]),zoom:Math.log2(base/Math.max(.01,distance))};
  };
  return {height,opticalZoom,at};
}
