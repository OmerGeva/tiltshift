import {Camera, mix, sanitized, spin, toGeo} from '../camera';

/** Anticipate the patch a finger will expose in roughly one connection
 * round trip. The current camera always decides what is drawn. This
 * camera only changes what we ask the network for. A programmatic flight
 * can supply its real destination instead of extrapolating the gesture.
 * `reach` extends the pan alone. A zoom or a turn guessed that far ahead
 * would ask for a level of detail that the gesture may never get to.
 */
export class Predictor {
  private last?:Camera;
  private stamp=0;
  private velocity=[0,0,0,0,0];
  speed=0;
  public lead(c:Camera,moving:boolean,now:number,reach=1) {
    const previous=this.last,dt=now-this.stamp;
    this.last=c;this.stamp=now;
    if(!moving||!previous||previous.city!==c.city||dt>170||dt<=0) {
      this.velocity.fill(0);this.speed=0;return;
    }
    const v=c.view,p=previous.view;
    const next=[c.target[0]-previous.target[0],c.target[1]-previous.target[1],
      v.zoom-p.zoom,spin(v.bearing-p.bearing),v.pitch-p.pitch];
    const t=1-Math.exp(-dt/42);
    const [dx,dy,dz,da,dp]=this.velocity.map((value,i)=>this.velocity[i]=mix(value,next[i]/Math.max(5,dt),t));
    this.speed=Math.hypot(dx/c.mpp,dy/c.mpp,dz*410,da*5,dp*4);
    if(this.speed<.17)return;
    const horizon=Math.min(185,Math.max(154,Math.min(c.width,c.height)*.85)/this.speed);
    const target=toGeo(c.city,[c.target[0]+dx*horizon*reach,c.target[1]+dy*horizon*reach]);
    const view=sanitized(c.city,{...v,center:target,zoom:v.zoom+dz*horizon,pitch:v.pitch+dp*horizon,bearing:v.bearing+da*horizon});
    return new Camera(c.city,view,c.width,c.height,undefined,undefined,c.framing);
  }
}
