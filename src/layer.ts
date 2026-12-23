import {sceneScale} from './quality';
import {Anchors,type AnchorOptions} from './anchors';
import {Surface,webgpu} from './gl/surface';
import {Pointer,type PositionMarkerOptions} from './gl/pointer';
import {LngLat as Position,type CustomLayerInterface,type Map as Host,type Marker} from 'maplibre-gl';
import {Camera,clamp,displacement,ease,mercator,mix,rad,toGeo,toLocal} from './camera';
import {loadCatalog,loadRegion,local,pose,rootURL,sample,streetView,survey,type Catalog,type Region,type Handover} from './catalog';
import {begin,end,Composite} from './gl/composite';
import {Renderer} from './gl/renderer';
import type {Batch,Compositor,Engine,PositionModel} from './gl/scene';
import type {HostFrame,Kit,Composite as WebGPUComposite,Pointer as WebGPUPointer,Renderer as WebGPURenderer} from './gpu';
import {Labels} from './labels';
import {pick,zoomAnchor} from './pick';
import {Stream,traffic} from './stream';
import {groundAt} from './terrain';
import {metresPerPixel} from './camera/anchor';
import {StreetClearance} from './camera/clearance';
import type {RouteFollower} from './camera/follower';
import type {Animation,Landmark,LngLat,LabelOptions,MapOptions,Point,Stats,Theme,View} from './types';

export interface LayerOptions extends Pick<MapOptions,
  'tiles'|'workerURL'|'quality'|'detailFade'|'sun'|'terrain'|'streetDetail'|'labels'|'labelOptions'|'theme'> {
  id?:string;
  catalog?:Catalog;
  onError?:(error:Error)=>void;
}
export interface MarkerOptions extends PositionMarkerOptions {
  /** Bind a navigation marker to the follower's progress and route heading. */
  follow?:RouteFollower;
}
export interface PositionBinding {
  /** Update a lane limit or heading availability without rebuilding the mesh. */
  update(options:Pick<PositionMarkerOptions,'maxWidth'|'showHeading'>):void;
  /** Release the 3D artwork, leaving the original host marker in place. */
  remove():void;
}
type GL=WebGL2RenderingContext;
type Loaded=Awaited<ReturnType<typeof loadRegion>>;

function camera(map:Host,city:Loaded['city'],view:View) {
  const canvas=map.getCanvas();
  const width=Math.max(1,canvas.clientWidth),height=Math.max(1,canvas.clientHeight);
  const {left=0,right=0,top=0,bottom=0}=map.getPadding();
  return new Camera(city,view,width,height,undefined,undefined,{
    focal:height*.5/Math.tan(map.getVerticalFieldOfView()*rad*.5),
    offset:[(left-right)/2,(top-bottom)/2],scale:mercator(city,view.center[1])
  });
}

/** MapLibre owns the canvas, controls, picking of normal layers, and camera.
 * The detailed city is a single composited layer with its own depth buffer.
 * Hosts can draw lines, points, icons and controls over it as usual. */
export class TiltshiftLayer extends EventTarget implements CustomLayerInterface {
  readonly id:string;
  readonly type='custom';
  readonly renderingMode='2d';
  readonly ready:Promise<Catalog>;
  private directory?:Catalog;
  private root:string;
  private map?:Host;
  private overlay=document.createElement('canvas');
  private labels=new Labels(this.overlay);
  private showLabels:boolean;
  private renderer?:Engine;
  private pass?:Compositor;
  /** Loaded on first use, so a WebGL page never downloads it. */
  private gpu?:typeof import('./gpu');
  private kit?:Kit;
  private broken=false;
  private surface?:Surface;
  private draped?:{ids:string[];before?:string};
  private anchors?:Anchors;
  private streets=new StreetClearance();
  private pointer?:{marker:Marker;style:Required<PositionMarkerOptions>;model?:PositionModel;binding:AnchorOptions;
    follow?:RouteFollower;limit:number;widening?:boolean;remove:()=>void};
  private stream?:Stream;
  private region?:Region;
  private request?:AbortController;
  private data?:Loaded;
  private visible:Batch[]=[];
  private camera?:Camera;
  private destination?:View;
  private dirty=true;
  private changed=true;
  private moving=false;
  private full=false;
  private frames=0;
  private errors=0;
  private scale=1;
  private triangles=0;
  private calls=0;
  private theme:Theme;
  private night:number;
  private time=0;
  private lighting?:{from:number;to:number;start:number;duration:number};
  private alpha=0;
  private asleep=false;
  private waiters=new Set<{resolve:(s:Stats)=>void;reject:(e:Error)=>void}>();

  constructor(private options:LayerOptions={}) {
    super();
    this.id=options.id??'tiltshift';
    this.root=rootURL(options.tiles);
    this.theme=options.theme??'day';
    this.night=+(this.theme==='night');
    this.showLabels=options.labels!==false;
    this.labels.configure(options.labelOptions);
    this.ready=Promise.resolve(options.catalog??loadCatalog(this.root));
    this.ready.then(catalog=>{this.directory=catalog;this.move();},this.report);
    this.overlay.setAttribute('aria-hidden','true');
    this.overlay.className='tiltshift-labels';
    // A GPU crash clears this canvas too, possibly after the map is back.
    this.overlay.addEventListener('contextrestored',this.invalidate);
    this.overlay.style.cssText='position:absolute;inset:0;width:100%;height:100%;pointer-events:none';
  }
  get catalog(){return this.directory;}
  get city(){return this.stream?.city.id;}
  /** The graphics API of the host map, once the layer is on it. */
  get backend():'webgl2'|'webgpu'|undefined{return this.map&&(this.device?'webgpu':'webgl2');}
  get landmarks():readonly Landmark[]{return this.stream?.city.landmarks??[];}
  get covered(){return this.full;}
  getTheme(){return this.theme;}
  getView():View{
    const map=this.host();
    return {center:map.getCenter().wrap().toArray(),zoom:map.getZoom(),bearing:map.getBearing(),
      pitch:map.getPitch(),altitude:map.getCenterElevation()};
  }
  getStats():Stats{
    const s=this.stream;
    return {city:s?.city.id??'',frames:this.frames,activeTiles:this.visible.length,groundTiles:s?.groundTiles??0,
      overview:s?.overview??false,refining:s?.refining??0,triangles:this.triangles,drawCalls:this.calls,
      ...traffic(s),pending:s?.pending??+(!!this.request||!!this.data||!this.directory),
      errors:this.errors,renderScale:this.scale};
  }
  private host(){if(!this.map)throw Error('Add the layer to a map first');return this.map;}
  private report=(error:Error)=>{
    this.errors++;
    this.options.onError?.(error);
    this.dispatchEvent(new CustomEvent('error',{detail:error}));
  };
  private invalidate=()=>{
    this.asleep=false;this.dirty=true;
    this.map?.triggerRepaint();
  };
  private move=()=>{
    if(!this.map)return;
    this.changed=true;this.invalidate();
  };
  private finish=()=>{this.destination=undefined;this.move();};
  private retry=()=>{
    if(this.stream)this.stream.retry();
    else this.region=undefined;
    this.move();
  };
  /** @internal What a preview of the first city has read. Used once. */
  preview?:Handover;
  private cover(full:boolean){
    if(this.full===full)return;
    this.full=full;
    this.dispatchEvent(new Event('coverage'));
  }
  private release() {
    this.request?.abort();this.request=undefined;
    this.stream?.destroy();this.stream=undefined;
    this.streets=new StreetClearance();
    this.pass?.destroy();this.pass=undefined;
    this.visible=[];this.data=undefined;this.camera=undefined;this.region=undefined;
    this.labels.clear();this.alpha=this.triangles=this.calls=0;
  }
  private enter(region?:Region) {
    this.release();
    if(!region){
      this.renderer?.destroy();this.renderer=undefined;
      this.dispatchEvent(new Event('region'));return;
    }
    this.region=region;
    const req=this.request=new AbortController();
    loadRegion(this.root,region,req.signal,this.options.terrain!==false,this.options.streetDetail!==false,
      this.preview?.region===region?this.preview.data:undefined)
      .then(result=>{
        if(!req.signal.aborted){this.data=result;this.changed=true;}
      }).catch(error=>{
        if(!req.signal.aborted){this.report(error);this.cover(false);}
      }).finally(()=>{
        if(!req.signal.aborted){this.request=undefined;this.invalidate();}
      });
    this.preview=undefined;
  }
  /** Compile shaders while the city's own files are on the way. */
  private async prepareGPU(device:GPUDevice) {
    try {
      const gpu=await import('./gpu');
      if(this.device!==device)return;
      this.gpu=gpu;
      this.map?.triggerRepaint();
      const kit=new gpu.Kit(device,this.options.quality??'auto',this.night);
      await kit.ready;
      // The layer can leave the map and come back during the wait.
      if(this.device!==device||this.kit){kit.destroy();return;}
      this.kit=kit;
      this.invalidate();
    } catch(error) {
      if(this.device!==device)return;
      // The owner of the device can answer by giving it up for WebGL.
      if(!this.dispatchEvent(new CustomEvent('gpuerror',{detail:error,cancelable:true})))return;
      this.broken=true;
      this.report(error as Error);
      this.move();
    }
  }
  private device?:GPUDevice;
  onAdd(map:Host,_gl?:GL|null,...rest:unknown[]) {
    // A worker restart may replace the host style without a GL loss.
    if(this.map===map)this.detach(map,true);
    if(this.map)throw Error('A TiltshiftLayer belongs to one map');
    map.off('remove',this.dispose);
    map.on('remove',this.dispose);
    this.map=map;
    this.device=(rest[0] as HostFrame|undefined)?.device;
    if(this.device)void this.prepareGPU(this.device);
    const canvas=map.getCanvas();
    canvas.after(this.overlay);
    map.on('move',this.move);map.on('resize',this.move);map.on('moveend',this.finish);
    window.addEventListener('online',this.retry);
    if(this.draped)this.drape(this.draped.ids,this.draped.before);
    this.move();
  }
  onRemove(map:Host,gl:GL|null) {
    // A WebGPU host passes no context. Its stand-in knows of a lost device.
    this.detach(map,(gl??map.painter.context.gl).isContextLost());
  }
  private detach(map:Host,recovering:boolean){
    map.off('move',this.move);map.off('resize',this.move);map.off('moveend',this.finish);
    window.removeEventListener('online',this.retry);
    this.map=undefined;
    this.pointer?.model?.destroy();
    if(this.pointer)this.pointer.model=undefined;
    this.surface?.destroy();this.surface=undefined;
    this.release();
    this.renderer?.destroy();this.renderer=undefined;
    this.kit?.destroy();this.kit=this.gpu=this.device=undefined;this.broken=false;
    this.overlay.remove();
    // On context loss retain the CPU bindings, DOM anchors and outstanding
    // idle requests, but no GL handles. Recreate them with the next style.
    if(!recovering){
      map.off('remove',this.dispose);
      this.dispose();
    }
  }
  private dispose=()=>{
    if(this.map){this.detach(this.map,false);return;}
    this.draped=undefined;
    this.pointer?.remove();
    this.anchors?.destroy();this.anchors=undefined;
    for(const w of this.waiters)w.reject(Error('City layer removed'));
    this.waiters.clear();
  };
  setTheme(theme:Theme,animation:Animation={}) {
    this.theme=theme;
    const duration=!animation.essential&&matchMedia('(prefers-reduced-motion: reduce)').matches?
      0:animation.duration??720;
    const to=+(theme==='night');
    this.lighting=undefined;
    if(duration>0&&this.camera)this.lighting={from:this.night,to,start:performance.now(),duration};
    else this.night=to;
    this.dispatchEvent(new Event('theme'));
    this.invalidate();return this;
  }
  /** Replace the 3D caption policy. Does not change host style layers. */
  setLabelOptions(options?:LabelOptions) {
    this.labels.configure(options);this.invalidate();return this;
  }
  setLabels(on:boolean) {
    this.showLabels=on;
    this.dispatchEvent(new CustomEvent('labels',{detail:on}));this.invalidate();return this;
  }
  setTime(seconds:number) {
    if(!Number.isFinite(seconds))throw RangeError('Invalid scene time');
    this.time=seconds;this.invalidate();return this;
  }
  viewFor(id:string,city?:string):View{
    const list=this.directory?.cities;
    const r=city?list?.find(c=>c.id===city):list?.find(c=>c.places.some(p=>p.id===id));
    const model=r?.places.find(p=>p.id===id);
    if(!model)throw Error('Unknown place '+id);
    const canvas=this.host().getCanvas();
    const view=pose(model,canvas.clientWidth,canvas.clientHeight);
    const live=this.stream?.city;
    const motion=live?.landmarks.find(m=>m.id===id)?.motion;
    if(live&&motion) {
      const [x,y]=toLocal(live,view.center),[a,b,h]=displacement(motion,this.time);
      view.center=toGeo(live,[x+a,y+b]);
      view.altitude+=h+groundAt(live.relief,x,y)-groundAt(live.relief,x+a,y+b);
    }
    const f=canvas.clientHeight*.5/Math.tan(this.host().getVerticalFieldOfView()*rad*.5);
    return streetView(view,r!,f);
  }
  show(id:string,options:Animation&{city?:string}={}) {
    const map=this.host();
    const view=this.viewFor(id,options.city);
    const {altitude,...camera}=view;
    const from=this.getView(),canvas=map.getCanvas();
    const span=Math.max(1,canvas.clientWidth,canvas.clientHeight)*metresPerPixel(from.center[1],from.zoom);
    const distance=map.getCenter().distanceTo(new Position(...camera.center));
    const spans=distance/span;
    const far=distance>15000;
    const duration=options.duration??clamp(560+290*Math.log2(1+spans)+95*Math.abs(view.zoom-from.zoom),600,2450);
    const settings={...camera,elevation:altitude,duration,essential:options.essential};
    if(!duration)map.jumpTo(settings);
    else {
      if(spans>.6||far)map.flyTo({...settings,curve:1.2,easing:ease},{tiltshiftDestination:view});
      else map.easeTo(settings);
      if(map.isMoving()&&!far)this.destination=view;
    }
    return this;
  }
  /** Drape native line, symbol and circle layers in this order. Pass [] to clear. */
  drape(ids:string|string[],before?:string) {
    const map=this.host();
    this.surface??=new Surface(map,this.id);
    const layers=typeof ids==='string'?[ids]:[...ids];
    this.surface.set(layers,before??(map.getLayer('bk-houses')?'bk-houses':this.id));
    this.draped=layers.length?{ids:layers,before}:undefined;
    this.invalidate();return this;
  }
  /** Keep a normal MapLibre Marker synchronized with terrain and visibility.
   * The returned function removes the adjustment and leaves the pin in place. */
  anchor(marker:Marker,options?:AnchorOptions) {
    this.anchors??=new Anchors(this.host());
    return this.anchors.add(marker,options);
  }
  /** Replace one attached MapLibre marker's artwork with a rounded solid.
   * Supply a follower or drive the marker via setLngLat and setRotation.
   * Use the returned binding to change width or restore the original marker. */
  positionMarker(marker:Marker,options:MarkerOptions={}):PositionBinding {
    const {follow,kind=follow?'navigation':'location',size=kind==='navigation'?31:19,maxWidth=4.4,showHeading=kind==='navigation'}=options;
    if(follow&&kind!=='navigation')throw RangeError('A route follower needs a navigation marker');
    if(!Number.isFinite(maxWidth)||maxWidth<=0)throw RangeError('Maximum road width must be positive');
    if(!Number.isFinite(size)||size<16||size>96)throw RangeError('Marker size must be 16..96 CSS pixels');
    const map=this.host(),el=marker.getElement();
    if(!map.getContainer().contains(el))throw Error('Add the marker to this map first');
    this.pointer?.remove();
    const binding={occlude:kind==='navigation'};
    // The host rewrites opacity as it tracks the globe's far side. Leave
    // that signal intact and suppress only the marker's original artwork.
    const unanchor=this.anchor(marker,binding),filter=el.style.filter;
    el.style.filter='opacity(0)';
    const move=()=>{
      if(follow)marker.setLngLat(follow.route.pointAt(follow.position)).setRotation(follow.route.bearingAt(follow.position));
    };
    const remove=()=>{
      if(this.pointer?.remove!==remove)return;
      follow?.removeEventListener('progress',move);
      follow?.removeEventListener('destroy',remove);
      this.pointer.model?.destroy();
      this.pointer=undefined;
      unanchor();el.style.filter=filter;
      this.map?.triggerRepaint();
    };
    const style={kind,size,maxWidth,showHeading};
    const pointer=this.pointer={marker,binding,style,remove,follow,limit:maxWidth};
    follow?.addEventListener('progress',move);
    follow?.addEventListener('destroy',remove);
    move();
    map.triggerRepaint();
    return {remove,update:({maxWidth=pointer.limit,showHeading=style.showHeading})=>{
      if(this.pointer!==pointer||maxWidth===pointer.limit&&showHeading===style.showHeading)return;
      if(!Number.isFinite(maxWidth)||maxWidth<=0)throw RangeError('Maximum road width must be positive');
      pointer.limit=maxWidth;
      style.showHeading=showHeading;
      this.map?.triggerRepaint();
    }};
  }
  /** Resolve an elevated zoom anchor once, from the currently visible model. */
  zoomAnchor(point:Point) {
    if(this.camera&&this.alpha>.9)return zoomAnchor(point,this.camera,this.visible);
  }
  landmarkAt(point:Point) {
    if(this.camera&&this.alpha>.45)return pick(point,this.camera,this.labels,this.visible);
  }
  /** Projection adjusted for local terrain and building height. */
  project(ll:LngLat,altitude=0):Point {
    const c=this.camera;
    if(c)return c.project(...toLocal(c.city,ll),altitude);
    const {x,y}=this.host().project(ll);return [x,y];
  }
  /** Resolves after the last local detail upload and final-quality render.
   * The host map's idle event is still authoritative for its other layers. */
  whenIdle():Promise<Stats> {
    this.host();
    if(this.asleep)return Promise.resolve(this.getStats());
    return new Promise((resolve,reject)=>this.waiters.add({resolve,reject}));
  }
  private settle=()=>{
    if(this.asleep||this.labels.fading||this.pointer?.widening||this.dirty||this.request||this.data||this.stream?.pending||
      (this.device&&!this.kit&&!this.broken)||
      this.map?.isMoving()||(!this.directory&&!this.errors))return;
    this.asleep=true;
    const stats=this.getStats();
    for(const w of this.waiters)w.resolve(stats);
    this.waiters.clear();
    this.dispatchEvent(new CustomEvent('idle',{detail:stats}));
  }
  prerender(gl:GL,args?:unknown) {
    const host=webgpu(args);
    const frames=this.frames;
    this.prepare(gl,host);
    this.steer(gl,host);
    const {camera:c,pointer}=this;
    if(c&&this.showLabels&&this.alpha>.75){
      const ll=pointer?.marker.getLngLat().wrap().toArray();
      const moved=this.labels.reserve(ll&&c.project(...toLocal(c.city,ll)),pointer?.style.size);
      // In overview the marker moves across an otherwise static map.
      if(moved||this.frames!==frames)
        this.labels.draw(c,this.visible,this.night,this.alpha,this.settle,this.moving||moved&&this.frames===frames);
    }
    this.surface?.prepare(!!(this.camera&&this.alpha&&this.renderer?.sceneDepth),this.full,host,this.gpu?.Capture);
  }
  /** Draw the position model for this frame, on either graphics API. */
  private steer(gl:GL,host?:HostFrame) {
    const {pointer,map}=this;
    if(!pointer||!map)return;
    const {marker}=pointer;
    if(!marker.getElement().isConnected){pointer.remove();return;}
    if(host&&!this.gpu)return;
    const point=marker.getLngLat(),ll=point.wrap().toArray();
    const {x,y}=map.project(point),canvas=map.getCanvas();
    const scene=this.camera&&this.renderer&&this.inside(ll)?
      {camera:this.camera,renderer:this.renderer}:undefined;
    const {style,limit,follow}=pointer;
    pointer.widening=false;
    style.maxWidth=!this.directory||this.request?Math.min(4.4,limit):limit;
    if(scene?.camera.city.pavement&&style.kind==='navigation'){
      const city=scene.camera.city,[east,north]=toLocal(city,ll);
      style.maxWidth=this.streets.width(this.visible,east,north,marker.getRotation(),limit);
      if(follow)style.maxWidth=Math.min(style.maxWidth,
        this.streets.alongRoute(this.visible,city,follow.route,follow.position,limit));
      const room=this.streets.arrival(this.visible,east,north,style.maxWidth,performance.now());
      if(room<style.maxWidth&&!matchMedia('(prefers-reduced-motion: reduce)').matches){
        style.maxWidth=room;
        pointer.widening=true;
        this.asleep=false;
        // Repaint the marker alone. The city and its depth stay valid.
        map.triggerRepaint();
      }
    }
    if(!host)begin(gl);
    try {
      pointer.model??=host?new this.gpu!.Pointer(host,pointer.style):new Pointer(gl,pointer.style);
      if(host)(pointer.model as WebGPUPointer).host=host;
      pointer.model.prepare(canvas.clientWidth,canvas.clientHeight,{
        ll,pixel:[x,y],heading:marker.getRotation(),pitch:map.getPitch(),
        bearing:map.getBearing(),mpp:metresPerPixel(ll[1],map.getZoom()),night:scene?this.night:+(this.theme==='night')
      },scene);
      pointer.binding.occlude=pointer.model.onRoad;
    }finally{if(!host)end(gl);}
  }
  private prepare(gl:GL,host?:HostFrame){
    if(!this.dirty||!this.map||!this.directory)return;
    if(this.broken){this.dirty=false;this.release();this.cover(false);return;}
    const map=this.map,moving=map.isMoving();
    this.dirty=false;
    if(this.changed) {
      const s=survey(map,this.directory.cities);
      if(s?.region!==this.region)this.enter(s?.region);
      this.cover(!!s?.full&&!!(this.request||this.stream||this.data));
    }
    if(!this.data&&!this.stream){this.warm(gl,map,host);return;}
    // The files of the city can arrive before its shaders are compiled.
    if(host&&!this.kit)return;
    if(!host)begin(gl);
    try {
      this.paint(gl,map,moving,host);
    } catch(error) {
      // A renderer whose shaders failed must not serve the next attempt.
      this.release();this.renderer?.destroy();this.renderer=undefined;
      this.cover(false);this.report(error as Error);
    } finally {
      if(!host)end(gl);
    }
  }
  private warmed?:AbortController;
  /** Compile WebGL shaders while the city's own files are on the way. */
  private warm(gl:GL,map:Host,host?:HostFrame) {
    if(host||this.pass||!this.request||!this.region||this.warmed===this.request)return;
    this.warmed=this.request;
    begin(gl);
    // A failure surfaces with the first frame that needs the renderer.
    try{this.setup(gl,map,this.region);}catch{}finally{end(gl);}
  }
  /** The renderer and compositor for the graphics API of the host. */
  private setup(gl:GL,map:Host,region:Region) {
    const quality=this.options.quality??'auto',{gpu,kit}=this;
    if(gpu&&kit){
      this.renderer??=new gpu.Renderer(kit,quality,this.options.detailFade);
      this.pass=new gpu.Composite(kit.device,region);
    }else{
      this.renderer??=new Renderer(map.getCanvas(),quality,gl,this.options.detailFade);
      this.pass=new Composite(gl,region);
    }
    return this.renderer;
  }
  private paint(gl:GL,map:Host,moving:boolean,host?:HostFrame) {
    if(this.data) {
      const {city,root,overview,bytes,from,late,request}=this.data;
      this.data=undefined;
      const renderer=this.pass&&this.renderer||this.setup(gl,map,this.region!);
      if(renderer instanceof Renderer)renderer.check();
      if(this.pass instanceof Composite)this.pass.check();
      this.stream=new Stream(renderer,city,root,this.invalidate,this.report,this.options.workerURL,overview);
      this.stream.terrainBytes=bytes;
      if(from)this.stream.inherit(from,late,request);
      this.dispatchEvent(new Event('region'));
    }
    if(host)(this.renderer as WebGPURenderer).host=(this.pass as WebGPUComposite).host=host;
    const s=this.stream!;
    if(this.changed||!this.camera||this.moving!==moving){
      this.changed=false;
      this.camera=camera(map,s.city,this.getView());
      s.update(this.camera,moving,this.destination?camera(map,s.city,this.destination):undefined);
    }
    const c=this.camera;
    const batches=this.visible=s.draw(this.streets.capture);
    if(!s.groundTiles&&!s.overview){this.alpha=0;this.labels.clear();return;}
    const light=this.lighting;
    if(light) {
      const t=clamp((performance.now()-light.start)/light.duration,0,1);
      this.night=mix(light.from,light.to,ease(t));
      if(t<1)this.invalidate();else this.lighting=undefined;
    }
    this.moving=moving;
    const {width:w,height:h}=map.getCanvas();
    const scale=sceneScale(this.options.quality??'auto',c.width,c.height,w/c.width)*c.width/w;
    const output=this.pass!.target(Math.max(1,Math.round(w*scale)),Math.max(1,Math.round(h*scale)));
    this.scale=output.w/c.width;
    const result=this.renderer!.render({camera:c,batches,output,night:this.night,
      time:this.time,aperture:0,focus:1,sun:this.options.sun});
    if(this.renderer!.refining)this.invalidate();
    this.triangles=result.triangles+1;this.calls=result.drawCalls+1;
    this.frames++;
    this.alpha=ease(clamp((c.view.zoom-9.85)/1.75,0,1));
    if(this.showLabels&&this.alpha>.75) {
      const ratio=Math.min(2,Math.max(w/c.width,window.devicePixelRatio||1));
      const labelWidth=Math.round(c.width*ratio),labelHeight=Math.round(c.height*ratio);
      if(this.overlay.width!==labelWidth)this.overlay.width=labelWidth;
      if(this.overlay.height!==labelHeight)this.overlay.height=labelHeight;
    } else this.labels.clear();
  }
  private inside=(p:LngLat)=>!!this.region&&this.alpha>.55&&sample(this.region,...local(this.region,p))>95;
  render(_gl:GL) {
    if(this.alpha&&this.pass&&this.camera)this.pass.draw(this.camera,this.alpha,
      this.surface?.result,this.renderer?.sceneDepth);
    this.anchors?.draw(this.camera,this.visible,this.inside);
    const pointer=this.pointer;
    const el=pointer?.marker.getElement();
    if(el&&el.style.visibility!=='hidden'&&!el.classList.contains('maplibregl-marker-covered'))pointer?.model?.draw();
    this.settle();
  }
}
