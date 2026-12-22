import {LngLat,type Map as Host} from 'maplibre-gl';
import {clamp,spin} from '../camera';
import type {Animation,View} from '../types';
import {metresPerPixel} from './anchor';
import {lens,current} from './host';
import {placeFlight} from './perspective';
import {routeTransition,type RouteCamera,type RouteFrame,type FollowFrame} from './route';

export type FollowMode='follow'|'overview'|'free';
export type FollowOptions=Omit<FollowFrame,keyof RouteFrame>&Pick<RouteFrame,'padding'>&{
  /** Optional insets to clear extra controls in the full-route view. */
  overviewPadding?:RouteFrame['padding'];
};

/** An optional camera driver. The host still owns gestures and the routing
 * provider still owns position, speed, steps and rerouting. Only an explicit
 * resume takes the camera back after someone starts exploring. */
export class RouteFollower extends EventTarget {
  private state:FollowMode='follow';
  private frame=0;
  private metres=0;
  private removed=false;
  private screen:ReturnType<typeof lens>;

  constructor(private map:Host,readonly route:RouteCamera,private options:FollowOptions={}){
    super();
    this.screen=lens(map);
    map.on('movestart',this.interrupt);
    map.on('wheel',this.wheel);
    map.on('resize',this.resize);
    map.on('remove',this.destroy);
  }

  get mode(){return this.state;}
  get transitioning(){return !!this.frame;}

  /** Call with distance along the supplied geometry, even in free mode. */
  update(metres:number,options?:FollowOptions){
    if(!Number.isFinite(metres))throw RangeError('Invalid route progress');
    this.metres=clamp(metres,0,this.route.length);
    if(options)this.options={...this.options,...options};
    if(!this.frame&&(this.state==='follow'||(this.state==='overview'&&(options?.padding||options?.overviewPadding))))this.paint();
    return this;
  }
  follow(animation?:Animation){return this.transition('follow',animation);}
  overview(animation?:Animation){return this.transition('overview',animation);}
  release(){return this.transition('free');}

  private interrupt=(event:{originalEvent?:Event})=>{
    if(event.originalEvent)this.release();
  };
  private wheel=()=>{
    // Release before the first wheel proposal, even on a slow frame.
    if(this.map.scrollZoom.isEnabled())this.release();
  };
  private resize=()=>{
    this.screen=lens(this.map);
    if(!this.frame)this.paint();
  };
  private target(){
    if(this.removed||this.state==='free'||!this.screen.width||!this.screen.height)return;
    const frame={...this.options,...this.screen};
    return this.state==='overview'?
      this.route.overview({...frame,padding:frame.overviewPadding??frame.padding}):this.route.viewAt(this.metres,frame);
  }
  private apply({altitude,...view}:View){
    this.map.jumpTo({...view,elevation:altitude});
  }
  private paint(){
    const to=this.target();
    if(to)this.apply(to);
  }

  private transition(mode:FollowMode,animation:Animation={}){
    if(this.removed)return this;
    cancelAnimationFrame(this.frame);this.frame=0;
    if(mode!==this.state){
      this.state=mode;
      this.dispatchEvent(new Event('modechange'));
    }
    if(mode==='free')return this;
    this.map.stop();
    this.screen=lens(this.map);
    const to=this.target();
    if(!to)return this;
    const start=performance.now(),from=current(this.map);
    const mpp=metresPerPixel(from.center[1],from.zoom);
    const origin=this.map.getCenter();
    const span=Math.max(this.screen.width,this.screen.height)*mpp;
    const travel=origin.distanceTo(LngLat.convert(to.center))/span;
    const run=500+200*Math.log2(1+travel)+65*Math.abs(to.zoom-from.zoom);
    const rotate=110+8.1*Math.abs(spin(to.bearing-from.bearing));
    const duration=animation.duration??clamp(Math.max(run,rotate),520,2000);
    if(!(duration>0&&Number.isFinite(duration))||(!animation.essential&&matchMedia('(prefers-reduced-motion: reduce)').matches)){
      this.apply(to);return this;
    }
    const direct=routeTransition(this.screen,from,to,this.route.pointAt(this.metres),mode==='overview');
    // Re-evaluate the destination as the vehicle moves. A fixed easeTo
    // would land several metres behind it, then snap on the next update.
    const step=(now:number)=>{
      const next=this.target();
      if(!next){this.frame=0;return;}
      next.center[0]=from.center[0]+spin(next.center[0]-from.center[0]);
      const t=clamp((now-start)/duration,0,1);
      const view=direct?direct(t,next,this.route.pointAt(this.metres)):
        placeFlight(this.screen,from,next,origin.distanceTo(LngLat.convert(next.center)),mpp)(t);
      this.frame=t<1?requestAnimationFrame(step):0;
      this.apply(view);
    };
    this.frame=requestAnimationFrame(step);
    return this;
  }

  destroy=()=>{
    if(this.removed)return;
    this.removed=true;
    cancelAnimationFrame(this.frame);
    const map=this.map;
    map.off('movestart',this.interrupt);
    map.off('wheel',this.wheel);
    map.off('resize',this.resize);
    map.off('remove',this.destroy);
  };
}
