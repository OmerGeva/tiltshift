import {clamp,mix,rad,spin} from '../camera';
import type {LngLat,Point,View} from '../types';
import {latitude,metresPerPixel,northing,offset,shifted,type Lens} from './anchor';
import {ramp,type Frame} from './perspective';

export interface RouteFrame extends Frame {
  /** Space reserved for instructions and controls, in CSS pixels. */
  padding?:Partial<Record<'top'|'right'|'bottom'|'left',number>>;
  /** Optical centre and focal length when using a custom host lens. */
  origin?:Point;
  focal?:number;
}
export interface FollowFrame extends RouteFrame {
  /** Speed in metres per second. Default 11. */
  speed?:number;
  /** Preferred straight-road pitch in degrees from overhead. */
  pitch?:number;
  /** Additional zoom relative to the automatic framing. */
  zoomBias?:number;
  /** Degrees clockwise from the road. */
  bearingOffset?:number;
}

function viewport({width,height,padding={},origin=[width/2,height/2],
    focal=Math.max(1.58*height,.82*width)}:RouteFrame) {
  const {top=0,left=0,bottom=0,right=0}=padding;
  const w=width-left-right,h=height-top-bottom;
  if(![width,height,left,top,right,bottom].every(Number.isFinite)||Math.min(left,top,right,bottom)<0||w<=0||h<=0)
    throw RangeError('Route padding must leave a visible map');
  if(![...origin,focal].every(Number.isFinite)||focal<=0)throw RangeError('Invalid route lens');
  const lens:Lens={width,height,origin,focal};
  return {lens,w,h,top,left};
}

function aim(lens:Lens,ll:LngLat,point:Point,zoom:number,pitch:number,bearing:number):View {
  const [x,y]=offset(lens,point,{pitch,bearing},lens.focal);
  return {center:shifted(ll,zoom,-x,-y),zoom,pitch,bearing,altitude:0};
}

// The whole polyline shares a camera. Set up the lens once per view.
function groundProjection({origin:[cx,cy],focal}:Lens,v:View){
  const k=512*2**v.zoom/(2*Math.PI);
  const lon=v.center[0],north=northing(v.center[1]);
  const s=Math.sin(v.bearing*rad),c=Math.cos(v.bearing*rad);
  const rise=Math.sin(v.pitch*rad),run=Math.cos(v.pitch*rad);
  return (point:readonly number[]):Point=>{
    const x=spin(point[0]-lon)*rad*k,y=(northing(point[1])-north)*k;
    const forward=s*x+c*y;
    // Clip against the near plane to avoid mirroring streets behind us.
    const scale=focal/Math.max(.05*focal,focal+forward*rise);
    return [cx+scale*(x*c-y*s),cy-scale*forward*run];
  };
}

/** Map longitude/latitude pairs to CSS pixels on a flat route preview.
 * Pass the same frame to RouteCamera.viewAt or overview. Recreate after
 * resizing or changing the view. Elevation and building depth are omitted. */
export function routeProjector(frame:RouteFrame,view:View){
  const project=groundProjection(viewport(frame).lens,view);
  return (point:readonly number[]):Point=>{
    if(!Number.isFinite(point[0])||!Number.isFinite(point[1])||Math.abs(point[1])>85.051129)
      throw RangeError('Expected longitude, latitude pairs within the Mercator map');
    return project(point);
  };
}

/** Keep a visible fix on a direct screen path. Level the camera before
 * turning across tall street walls. On the way back, align with the street
 * before descending. Only use this local construction for visible fixes. */
export function routeTransition(lens:Lens,from:View,to:View,point:LngLat,outward:boolean) {
  if(from.zoom<8||to.zoom<8||from.altitude)return;
  const [x,y]=groundProjection(lens,from)(point);
  if(!(x>=0&&y>=0&&x<=lens.width&&y<=lens.height))return;
  let turn=spin(to.bearing-from.bearing);
  return (t:number,next:View,fix:LngLat):View=>{
    if(t<=0)return from;
    if(t>=1)return next;
    // Hold the direction of rotation if the moving target crosses south.
    turn+=spin(next.bearing-from.bearing-turn);
    const phase=(a:number,b:number)=>outward?ramp(a,b,t):1-ramp(a,b,1-t);
    const end=groundProjection(lens,next)(fix),pan=ramp(0,1,t);
    return aim(lens,fix,[mix(x,end[0],pan),mix(y,end[1],pan)],
      mix(from.zoom,next.zoom,phase(0,.9)),mix(from.pitch,next.pitch,phase(0,.48)),
      from.bearing+turn*phase(.125,1));
  };
}

/** A distance-indexed camera for a supplied route polyline. No clock,
 * requests or map mutations. Seeking and live playback use identical math. */
export class RouteCamera {
  readonly length:number;
  private points:LngLat[]=[];
  private distance:number[]=[];
  private headings:number[]=[];
  private indices:number[]=[];
  private bounds:[number,number,number,number];

  constructor(coordinates:readonly (readonly number[])[]){
    let metres=0,west=Infinity,south=Infinity,east=-Infinity,north=-Infinity;
    for(const [lng,lat] of coordinates){
      if(!Number.isFinite(lng)||!Number.isFinite(lat)||Math.abs(lat)>85.051129)
        throw RangeError('Expected longitude, latitude pairs within the Mercator map');
      const a=this.points.at(-1);
      const x=a?a[0]+spin(lng-a[0]):lng;
      if(a){
        const dx=(x-a[0])*rad*Math.cos((a[1]+lat)*rad*.5),dy=(lat-a[1])*rad;
        const d=Math.hypot(dx,dy)*6371008.8;
        if(d<.001){this.indices.push(metres);continue;}
        const dir=Math.atan2(dx,dy)/rad,previous=this.headings.at(-1)??dir;
        // Unwrap once. Crossing north must not turn the camera a full circle.
        this.headings.push(previous+spin(dir-previous));
        metres+=d;
      }
      west=Math.min(west,x);east=Math.max(east,x);
      north=Math.max(north,lat);south=Math.min(south,lat);
      this.points.push([x,lat]);this.distance.push(metres);this.indices.push(metres);
    }
    if(!metres)throw RangeError('A route needs at least two distinct points');
    this.length=metres;
    this.bounds=[west,south,east,north];
  }

  /** Metres at an original vertex, including repeated vertices. */
  distanceAt(index:number) {
    const d=this.indices[index];
    if(d===undefined)throw RangeError('Unknown route vertex');
    return d;
  }

  private segment(m:number) {
    let lo=0,hi=this.distance.length-1;
    while(hi-lo>1){
      const i=(lo+hi)>>>1;
      if(this.distance[i]>m)hi=i;
      else lo=i;
    }
    return lo;
  }

  pointAt(metres:number):LngLat {
    if(!Number.isFinite(metres))throw RangeError('Expected a distance in metres');
    const m=clamp(metres,0,this.length),i=this.segment(m);
    const t=(m-this.distance[i])/(this.distance[i+1]-this.distance[i]);
    const a=this.points[i],b=this.points[i+1];
    return [mix(a[0],b[0],t),mix(a[1],b[1],t)];
  }

  /** Average the tangent over distance, with less weight near the ends.
   * Extra samples on one side of an intersection don't change its bearing. */
  bearingAt(metres:number,radius=8) {
    if(!Number.isFinite(metres)||!Number.isFinite(radius)||radius<=0)throw RangeError('Invalid bearing window');
    const a=metres-radius,b=metres+radius;
    const i=this.segment(a);
    let angle=this.headings[i];
    for(let j=i+1;j<this.headings.length&&this.distance[j]<b;j++){
      angle+=(this.headings[j]-this.headings[j-1])*(1-ramp(a,b,this.distance[j]));
    }
    return angle;
  }

  /** The current position sits low on straight stretches. Look through
   * bends and make space on the side where the next street will enter. */
  viewAt(metres:number,frame:FollowFrame):View {
    const {speed=11,pitch:cruise=59,zoomBias=0,bearingOffset=0}=frame;
    if(![metres,speed,cruise,zoomBias,bearingOffset].every(Number.isFinite)||speed<0)
      throw RangeError('Invalid follow camera');
    const {lens,w,h,top,left}=viewport(frame);
    const m=clamp(metres,0,this.length),point=this.pointAt(m);
    const velocity=Math.min(65,speed);
    const reach=clamp(11+velocity*3.9,15,145);
    const heading=this.bearingAt(m+.07*reach,reach);
    const entry=this.bearingAt(m-1.31*reach,.84*reach);
    const exit=this.bearingAt(m+1.61*reach,.78*reach);
    const angle=Math.max(Math.abs(exit-entry),Math.abs(exit-heading),Math.abs(heading-entry));
    const turn=clamp((angle-3)/87,0,1);
    const arrival=1-ramp(0,reach*2.2,this.length-m);
    const pitch=clamp(mix(cruise,Math.min(20,cruise),turn)-18*arrival*(1-turn),0,65);
    const span=47+5.45*velocity;
    // Keep a road-scale pointer when browser bars leave only ~230 px
    // of height. Bound the correction to preserve the approaching turn.
    const wide=clamp(315/h,1.08,1.48);
    const spanPx=Math.min(w,h*mix(1/1.19,wide,ramp(1.1,1.8,w/h)));
    const scale=spanPx*metresPerPixel(point[1],0)/span;
    // Pitch already reveals both streets. Keep the change in scale small
    // so block widths stay familiar as the camera rounds the corner.
    const zoom=clamp(Math.log2(scale)+zoomBias-.2*turn+.15*arrival,2,20.5);
    const lateral=clamp((exit-heading)/90,-1,1)*.105*turn;
    const target:Point=[left+w*.5-Math.min(w,h)*lateral,top+h*(.714-.09*turn-.19*arrival)];
    return aim(lens,point,target,zoom,pitch,heading+bearingOffset);
  }

  /** Fit the complete route, with north up and a little depth for short
   * trips. This does not set persistent padding on the host camera. */
  overview(frame:RouteFrame):View {
    const {lens,left,top,w,h}=viewport(frame);
    const [west,south,east,north]=this.bounds;
    const a=northing(south),b=northing(north);
    const ll:LngLat=[(west+east)/2,latitude((a+b)/2)];
    const scale=512/(2*Math.PI);
    const fit=Math.log2(Math.min(w/((east-west)*rad*scale),h/((b-a)*scale)));
    const pitch=14*ramp(10,16,fit);
    const margin=1-Math.max(0,top+h-lens.origin[1])*Math.tan(pitch*rad)/lens.focal;
    const zoom=clamp(fit+Math.log2(.9*margin),0,18);
    return aim(lens,ll,[left+w/2,top+h/2],zoom,pitch,0);
  }
}
