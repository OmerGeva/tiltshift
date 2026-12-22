import {clamp,ease,mix} from '../camera';

export interface RouteFix {
  /** Monotonically increasing sample time in milliseconds, e.g. GeolocationPosition.timestamp. */
  timestamp?:number;
  /** Speed in metres per second. Leave out to infer it from successive fixes. */
  speed?:number;
}

/** A short, monotone segment in route distance. Never extrapolate past a
 * confirmed fix or cut a corner with a straight interpolation in longitude.
 * Sample timestamps determine order and cadence, the local clock drives draw. */
export class RouteMotion {
  private stamp?:number;
  private start=0;
  private span=0;
  private from=0;
  private to=0;
  private enter=0;
  private leave=0;
  private pace=0;
  private cruise=0;

  sample(now:number){
    const t=this.span?clamp((now-this.start)/this.span,0,1):1;
    const u=1-t,travel=this.to-this.from;
    // Hermite in distance. Tangents are in metres per segment.
    const metres=t===1?this.to:this.from+travel*ease(t)+t*u*(u*this.enter-t*this.leave);
    // Preserve the tangent for small delivery jitter. After a missed
    // sample the marker is stopped, so the next segment restarts at rest.
    const velocity=this.span&&now<=this.start+this.span+80?
      (6*t*u*travel+u*(1-3*t)*this.enter+t*(3*t-2)*this.leave)/this.span:0;
    const speed=mix(this.pace,this.cruise,ease(t));
    return {metres,speed,velocity,done:t===1};
  }

  push(distance:number,fix:RouteFix,now:number,initialSpeed:number,immediate=false){
    const {timestamp=now,speed}=fix;
    if(!Number.isFinite(distance)||!Number.isFinite(timestamp)||
       (speed!==undefined&&(!Number.isFinite(speed)||speed<0)))throw RangeError('Invalid route fix');
    if(this.stamp!==undefined&&timestamp<=this.stamp)return false;
    const first=this.stamp===undefined;
    const dt=first?0:timestamp-this.stamp!;
    const end=first?distance:Math.max(this.to,distance);
    const observed=speed??(first?initialSpeed:1000*(end-this.to)/dt);
    this.stamp=timestamp;
    const previous=this.sample(now);
    const target=clamp(observed,0,65);
    // Small clock variations and noisy speed estimates should not pulse
    // the zoom. Slow down the lens independently of the cursor's velocity.
    const cruise=first||immediate?target:Math.abs(target-this.cruise)<.45?this.cruise:
      mix(this.cruise,target,1-Math.exp(-dt/1800));
    const direct=first||immediate;
    this.pace=direct?cruise:previous.speed;
    this.cruise=cruise;
    this.start=now;
    this.from=direct?end:previous.metres;
    this.to=end;
    const travel=this.to-this.from;
    this.span=direct||(!travel&&this.pace===cruise)?0:clamp(dt,60,1100);
    // Bounding the slopes makes the distance monotone, even when a fix
    // arrives halfway through a segment or immediately after a long pause.
    this.enter=clamp(previous.velocity*this.span,0,2*travel);
    this.leave=clamp(target*this.span/1000,0,Math.min(1.5*travel,3*travel-this.enter));
    return true;
  }
}
