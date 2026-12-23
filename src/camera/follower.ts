import {LngLat,type Map as Host} from 'maplibre-gl';
import {clamp,spin} from '../camera';
import type {Animation,View} from '../types';
import {RouteMotion,type RouteFix} from './motion';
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
  private flight?:(now:number)=>View|undefined;
  private motion?:RouteMotion;
  private sampling=false;
  private pace?:number;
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
  get transitioning(){return !!this.flight;}
  /** Displayed progress in metres. Read during a progress event to sync UI. */
  get position(){return this.metres;}

  /** Immediate seek, or a per-frame update from an app's own animation.
   * This explicitly resets the ordered fix stream, including its clock. */
  update(metres:number,options?:FollowOptions){
    if(!Number.isFinite(metres))throw RangeError('Invalid route progress');
    if(this.removed)return this;
    this.motion=undefined;this.sampling=false;this.pace=undefined;
    this.cancelIdleFrame();
    if(options)this.options={...this.options,...options};
    this.progress(clamp(metres,0,this.route.length));
    if(!this.flight&&(this.state==='follow'||(this.state==='overview'&&(options?.padding||options?.overviewPadding))))this.paint();
    return this;
  }

  /** Smooth intermittent forward progress supplied by a routing provider.
   * Out-of-order fixes are ignored. Stop exactly at the last known fix. */
  track(metres:number,fix:RouteFix={}){
    if(!Number.isFinite(metres))throw RangeError('Invalid route progress');
    if(this.removed)return this;
    const now=performance.now();
    const motion=this.motion??=new RouteMotion();
    const direct=matchMedia('(prefers-reduced-motion: reduce)').matches;
    if(motion.push(clamp(metres,0,this.route.length),fix,now,this.options.speed??11,direct)){
      this.advance(now);
      if(!this.sampling&&!this.flight&&this.state==='follow')this.paint();
      this.schedule();
    }
    return this;
  }

  private progress(metres:number){
    if(this.metres===metres)return;
    this.metres=metres;
    this.dispatchEvent(new Event('progress'));
  }
  private advance(now:number){
    const {metres,speed,done}=this.motion!.sample(now);
    this.pace=speed;this.sampling=!done;
    this.progress(metres);
  }
  private cancelIdleFrame(){
    if(!this.sampling&&!this.flight&&this.frame){
      cancelAnimationFrame(this.frame);this.frame=0;
    }
  }
  private schedule(){
    if(!this.removed&&!this.frame&&(this.sampling||this.flight))
      this.frame=requestAnimationFrame(this.tick);
  }
  // One clock for position, marker and camera. Recentring while the user is
  // moving must never emit an intermediate jump to a second camera pose.
  private tick=(now:number)=>{
    this.frame=0;
    if(this.sampling)this.advance(now);
    if(this.removed)return;
    if(this.flight){
      const view=this.flight(now);
      if(view)this.apply(view);
    }else if(this.state==='follow')this.paint();
    this.schedule();
  };
  /** Update control insets without interrupting a fix or flight. */
  setPadding(padding:RouteFrame['padding'],overviewPadding?:RouteFrame['padding']){
    if(this.removed)return this;
    this.options={...this.options,padding,overviewPadding};
    this.resize();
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
    if(!this.flight)this.paint();
  };
  private target(){
    if(this.removed||this.state==='free'||!this.screen.width||!this.screen.height)return;
    const frame={...this.options,...this.screen,speed:this.pace??this.options.speed};
    // Rotation can notify the map before an app has measured its new
    // controls. Wait for usable insets instead of painting a broken frame.
    const insets=this.state==='overview'?frame.overviewPadding??frame.padding:frame.padding;
    if(insets&&((insets.left??0)+(insets.right??0)>=frame.width||
                (insets.top??0)+(insets.bottom??0)>=frame.height))return;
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
    this.flight=undefined;
    this.cancelIdleFrame();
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
    this.flight=(now:number)=>{
      const next=this.target();
      if(!next){this.flight=undefined;return;}
      next.center[0]=from.center[0]+spin(next.center[0]-from.center[0]);
      const t=clamp((now-start)/duration,0,1);
      if(t>=1)this.flight=undefined;
      return direct?direct(t,next,this.route.pointAt(this.metres)):
        placeFlight(this.screen,from,next,origin.distanceTo(LngLat.convert(next.center)),mpp)(t);
    };
    this.schedule();
    return this;
  }

  destroy=()=>{
    if(this.removed)return;
    this.removed=true;
    this.flight=undefined;this.motion=undefined;this.sampling=false;
    this.cancelIdleFrame();
    this.dispatchEvent(new Event('destroy'));
    const map=this.map;
    map.off('movestart',this.interrupt);
    map.off('wheel',this.wheel);
    map.off('resize',this.resize);
    map.off('remove',this.destroy);
  };
}
