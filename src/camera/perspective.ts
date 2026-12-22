import {clamp,ease,interpolate,mix,rad} from '../camera';
import type {View} from '../types';

export interface Frame {width:number; height:number}
type Angles=Pick<View,'zoom'|'pitch'>;
export const ramp=(a:number,b:number,v:number)=>ease(clamp((v-a)/(b-a),0,1));

/** Compare views by ground span. Use CSS pixels so changing GPU resolution,
 * tile readiness or pixel density can never move the camera. */
export function profile({width,height}:Frame,latitude:number) {
  const shape=Math.sqrt(Math.max(1,width)*Math.max(1,height));
  const span=shape*Math.cos(latitude*rad)/(700*Math.cos(40*rad));
  const shift=clamp(Math.log2(span),-1,1)*.65;
  const portrait=ramp(.78,1.9,height/Math.max(width,1));
  return (zoom:number)=>{
    const z=zoom-shift;
    // Region, street grid, skyline, then ease back up to see the near
    // pavement. On tall screens leave more of the cross streets visible.
    return 10*ramp(6.6,11.7,z)+(47-5*portrait)*ramp(9.5,17.45,z)
      -(28-2*portrait)*ramp(17.65,21.8,z);
  };
}

/** A zoom is reversible, including across separate wheel bursts. A manual
 * tilt or a newly selected landmark establishes a fresh local preference.
 * Neither idle time nor the direction of travel enters this calculation. */
export class Perspective {
  private path?:(zoom:number)=>number;
  private width=0;
  private height=0;

  reset(){this.path=undefined;}

  start(frame:Frame,view:Pick<View,'center'|'zoom'|'pitch'>) {
    const {zoom:z,pitch:p}=view;
    if(this.path&&frame.width===this.width&&frame.height===this.height&&Math.abs(this.path(z)-p)<.001)
      return this.path;
    this.width=frame.width;this.height=frame.height;
    const pitch=profile(frame,view.center[1]);
    const bias=p-pitch(z);
    return this.path=(zoom:number)=>{
      const dz=zoom-z;
      // Preserve a deliberately flatter view while pulling back. Once
      // far enough away the camera has no memory of a particular facade.
      const hold=bias<0&&dz<0 ? 1 : Math.exp(-.24*dz*dz);
      const far=dz<0&&z>6.5?ramp(6.5,Math.min(z,10.5),zoom):1;
      return clamp(pitch(zoom)+bias*hold*far,0,70);
    };
  }
}

/** Keep each endpoint's authored pitch, but reveal the street grid in the
 * middle of a long flight. Near moves need no extra camera choreography. */
export function flightPitch(frame:Frame,from:View,to:View) {
  const pitch=profile(frame,(from.center[1]+to.center[1])/2);
  return (v:Angles)=>{
    const pull=Math.min(from.zoom,to.zoom)-v.zoom;
    const amount=ramp(0,1.85,pull);
    return mix(v.pitch,Math.min(v.pitch,pitch(v.zoom)),amount);
  };
}

/** In the plane of distance travelled and visible span, travel along a
 * circular arc. Pan is fastest at the widest view and quiet at both ends.
 * The vertical limit is pure zoom. */
export function placeFlight(frame:Frame,a:View,b:View,distance:number,mpp:number) {
  const start=Math.max(frame.width,frame.height)*mpp;
  const end=start*2**(a.zoom-b.zoom);
  const run=distance*1.45;
  const pitch=flightPitch(frame,a,b);
  if(run<Math.min(start,end)*.001)return (time:number)=>interpolate(a,b,ease(time));
  const mid=(end*end-start*start+run*run)/(2*run);
  const lo=Math.asinh(-mid/start),hi=Math.asinh((run-mid)/end);
  const radius=Math.hypot(start,mid);
  return (time:number):View=>{
    if(time<=0)return a;
    if(time>=1)return b;
    const t=ease(time),u=mix(lo,hi,t);
    const pan=clamp((mid+radius*Math.tanh(u))/run,0,1);
    const v=interpolate(a,b,pan);
    v.zoom=a.zoom-Math.log2(radius/(Math.cosh(u)*start));
    v.pitch=pitch({zoom:v.zoom,pitch:mix(a.pitch,b.pitch,t)});
    v.altitude*=1-ramp(.15,2.8,Math.min(a.zoom,b.zoom)-v.zoom);
    return v;
  };
}
