import {LngLat as Position,type Map as Host,type MapOptions} from 'maplibre-gl';
import type {TiltshiftLayer} from '../layer';
import {clamp,rad,spin} from '../camera';
import type {Point,View} from '../types';
import {northing,offset,shifted,type Lens} from './anchor';
import {Perspective,flightPitch} from './perspective';

export function lens(map:Host):Lens {
  const {clientWidth:width,clientHeight:height}=map.getCanvas();
  const {left=0,right=0,top=0,bottom=0}=map.getPadding();
  return {width,height,origin:[(width+left-right)/2,(height+top-bottom)/2],
    focal:height*.5/Math.tan(map.getVerticalFieldOfView()*rad*.5)};
}

export function current(map:Host):View {
  return {center:map.getCenter().toArray(),bearing:map.getBearing(),zoom:map.getZoom(),
    pitch:map.getPitch(),altitude:map.getCenterElevation()};
}

type Proposed=Parameters<NonNullable<MapOptions['transformCameraUpdate']>>[0];

interface Pivot {
  point:Point; view:View; opticalZoom:number;
  anchor:ReturnType<TiltshiftLayer['zoomAnchor']>;
}

function reuse(a:Pivot|undefined,b:View,p:Point){
  if(!a)return;
  const v=a.view;
  if(Math.abs(v.zoom-b.zoom)<1e-6&&Math.abs(v.pitch-b.pitch)<1e-6&&Math.abs(v.bearing-b.bearing)<1e-6&&v.altitude===b.altitude&&
    Math.abs(v.center[0]-b.center[0])+Math.abs(v.center[1]-b.center[1])<1e-7&&
    Math.hypot(a.point[0]-p[0],a.point[1]-p[1])<.5)return a;
}

/** MapLibre continues each gesture from its *proposed* camera. Its rendered
 * camera can have a different pitch. Transfer only the difference between
 * their two ground rays, leaving its own pan/rotation/inertia intact. */
function adjuster(map:Host,layer:TiltshiftLayer,profile:Perspective,first:View,point:Point,screen:Lens,saved?:Pivot) {
  const retained=reuse(saved,first,point);
  const anchor=retained?.anchor??layer.zoomAnchor(point);
  const optical=(retained?.opticalZoom??anchor?.opticalZoom??first.zoom)-first.zoom;
  const guide=profile.start(screen,{...first,zoom:first.zoom+optical});
  const minPitch=map.getMinPitch(),maxPitch=map.getMaxPitch();
  let previous=point,raw=first,drawn=first;
  let dx=0,dy=0;
  const ray=(v:View,p:Point)=>offset(screen,p,v,screen.focal*2**(first.zoom-v.zoom));
  const pivot:Pivot={view:first,point,anchor,opticalZoom:first.zoom+optical};
  const update=(next:Proposed,p:Point,pinch:boolean)=>{
    const proposed:View={...next,center:next.center.toArray(),altitude:next.elevation};
    const z=Math.min(next.zoom+optical,21.5);
    const pitch=clamp(guide(z)+next.pitch-first.pitch,minPitch,maxPitch);
    if(anchor){
      // Keep following the original building through a wheel burst even
      // if the cursor moves. A pinch, in contrast, also pans the subject.
      if(pinch)pivot.point=p;
      const pose=anchor.at(pivot.point,{pitch,bearing:next.bearing},z,next.elevation);
      const zoom=clamp(pose.zoom,map.getMinZoom(),map.getMaxZoom());
      pivot.view={...proposed,pitch,zoom,center:pose.center};pivot.opticalZoom=z;
      return {pitch,zoom,center:new Position(...pose.center)};
    }
    const view={...proposed,pitch};
    const before=pinch?previous:p;
    const a=ray(raw,before),b=ray(drawn,before);
    const c=ray(proposed,p),d=ray(view,p);
    if(pinch&&Math.min(next.zoom,raw.zoom)>7){
      // Follow the actual midpoint, even inside the native pan dead zone.
      const k=512*2**first.zoom/(2*Math.PI);
      dx+=b[0]-d[0]+spin(raw.center[0]-proposed.center[0])*rad*k;
      dy+=b[1]-d[1]+(northing(raw.center[1])-northing(proposed.center[1]))*k;
    }else{
      dx+=b[0]-a[0]+c[0]-d[0];
      dy+=b[1]-a[1]+c[1]-d[1];
    }
    previous=p;raw=proposed;drawn=view;
    const center=shifted(proposed.center,first.zoom,dx,dy);
    return {pitch,center:new Position(...center)};
  };
  return {update,pivot,raised:!!anchor};
}

/** Adapt only user zooms and Tiltshift's named flights. No second camera,
 * event interception, private handler access or animation after moveend. */
export function bindCamera(map:Host,layer:TiltshiftLayer,options:MapOptions){
  const profile=new Perspective();
  const reduced=matchMedia('(prefers-reduced-motion: reduce)');
  const aroundWheel=typeof options.scrollZoom==='object'&&options.scrollZoom.around==='center';
  const aroundPinch=typeof options.touchZoomRotate==='object'&&options.touchZoomRotate.around==='center';
  let last=current(map),point:Point|undefined,prior:Point|undefined;
  let userZoom=false,pinch=false,flight:ReturnType<typeof flightPitch>|undefined;
  let apply:ReturnType<typeof adjuster>|undefined,saved:Pivot|undefined;
  let fingers=false;
  if(options.touchZoomRotate===undefined)map.touchZoomRotate.setZoomThreshold(.035);
  if(options.scrollZoom===undefined){
    // The same trackpad burst can be classified as a wheel on a busy
    // frame. Equal gain keeps a reversal from changing the final view.
    const rate=.008;
    map.scrollZoom.setZoomRate(rate);
    map.scrollZoom.setWheelZoomRate(rate);
  }
  map.on('wheel',event=>{
    if(event.defaultPrevented)return;
    pinch=false;
    const c=map.getCanvas(),r=c.getBoundingClientRect(),e=event.originalEvent;
    point=aroundWheel?undefined:[(e.clientX-r.left)*c.clientWidth/r.width,(e.clientY-r.top)*c.clientHeight/r.height];
  });
  map.on('dblclick',e=>{point=[e.point.x,e.point.y];});
  map.on('touchstart',e=>{
    fingers=true;pinch=e.points.length===2;
    const [a,b]=e.points;
    point=b?(aroundPinch?undefined:[(a.x+b.x)/2,(a.y+b.y)/2]):a?[a.x,a.y]:undefined;
    prior=point;
  });
  map.on('touchmove',e=>{
    const [a,b]=e.points;
    if(a&&b&&!aroundPinch){pinch=true;point=[(a.x+b.x)/2,(a.y+b.y)/2];}
    else if(!pinch)point=undefined;
  });
  map.on('touchend',()=>{fingers=false;});
  map.on('touchcancel',()=>{fingers=false;});
  map.on('movestart',event=>{
    if('tiltshiftDestination' in event){
      profile.reset();
      flight=flightPitch(lens(map),last,event.tiltshiftDestination as View);
    }
  });
  map.on('zoomstart',e=>{
    userZoom=!!e.originalEvent;
    const kind=e.originalEvent?.type;
    if(kind==='keydown'||kind==='click')point=undefined;
    // The native coast starts from its proposal but ends at a zoom
    // computed on the rendered ground. Those differ at a tall facade.
    if(kind==='touchend'&&apply?.raised){
      const active=apply;
      queueMicrotask(()=>{if(apply===active&&!fingers)map.stop();});
    }
  });
  map.on('move',()=>{last=current(map);prior=point;});
  map.on('moveend',()=>{
    saved=apply?.raised?apply.pivot:undefined;
    last=current(map);apply=undefined;userZoom=false;flight=undefined;
    pinch=false;point=prior=undefined;
  });
  map.on('resize',()=>{last=current(map);apply=undefined;saved=undefined;});
  map.setTransformCameraUpdate(next=>{
    if(reduced.matches||next.roll||map.getTerrain())return {};
    if(flight)return {pitch:flight(next)};
    // Wheel and touch input can produce a proposal before zoomstart.
    const gesture=map.scrollZoom.isZooming()||map.touchZoomRotate.isActive();
    if(!apply&&!gesture&&!userZoom)return {};
    if(!apply&&Math.abs(next.zoom-last.zoom)<1e-8)return {};
    if(!apply){
      const screen=lens(map);
      if(!screen.height||!screen.width)return {};
      point??=screen.origin;
      apply=adjuster(map,layer,profile,last,pinch&&prior?prior:point,screen,saved);
    }
    return apply.update(next,point??lens(map).origin,pinch&&fingers&&!aroundPinch&&options.dragPan!==false);
  });
}
