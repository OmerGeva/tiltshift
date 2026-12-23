import {BoroughMap} from './index';
import {Camera,mercator,spin} from './camera';
import {coverageAt,loadCatalog,local,openRegion,rootURL,solid,type Catalog,type Loaded,type Region} from './catalog';
import {opening} from './opening';
import {mobile,visibleCells,type Cell} from './tiles/spatial';
import type {Head} from './stream';
import type {CityManifest,LngLat,Point,View} from './types';
import type {Map,Options} from './map';

export {loadCatalog};
export interface InstantOptions extends Options {
  /** Called once, when there is a city that can be dragged. Without a preview
   * that is right before the promise resolves. */
  onFirstView?:()=>void;
}

// The preview understands these. A map with any other option starts as usual,
// so that it never shows a camera or a style the real one would not.
const known=new Set<string>(['container','tiles','workerURL','quality','detailFade','sun','terrain','streetDetail','labels','theme',
  'catalog','id','onError','world','city','place','beforeId','adaptivePitch','center','zoom','pitch','bearing','elevation',
  'attributionControl','onFirstView'] satisfies (keyof InstantOptions)[]);
const patience=5000; // milliseconds before MapLibre loads next to a slow preview
const wait=(ms:number)=>new Promise<void>(done=>setTimeout(done,ms));
const frame=()=>new Promise<number>(requestAnimationFrame);

/** Like createMap, with a draggable city on screen before MapLibre has been
 * downloaded. The promise resolves once MapLibre has taken over. */
export async function createMap({onFirstView,...options}:InstantOptions):Promise<Map> {
  const catalog=options.catalog??await loadCatalog(options.tiles);
  let preview:Preview|undefined,late=false;
  // Ask for the library by name as well. Its importer is still on the way.
  const library=async()=>(await Promise.all([import('./map'),import('maplibre-gl')]))[0];
  let told=false,fault:{error:unknown}|undefined;
  const tell=()=>{
    if(told)return;
    told=true;
    try{onFirstView?.();}catch(error){fault={error};}
  };
  const check=()=>{if(fault)throw fault.error;};
  try {
    preview=open(options,catalog);
    if(preview){
      // Tiles that do not arrive must not keep the rest away. MapLibre then
      // starts next to them and shares the downloads.
      const {shown,ready}=preview;
      shown.then(tell,()=>{});
      late=await Promise.race([shown.then(()=>false),wait(patience).then(library).then(()=>
        Promise.race([ready.then(()=>true),wait(patience).then(()=>{throw Error('The city is late.');})]))]);
    }
  }
  catch(error) {
    // The regular map reports what is wrong, or does without.
    console.warn('BoroughKit starts without a preview.',error);
    preview?.close();preview=undefined;
  }
  let map:Map|undefined;
  try {
    check();
    // Finish the visible city first. It is what the bandwidth is for.
    if(!late)await preview?.complete;
    const {createMap}=await library();
    await preview?.quiet();
    map=await createMap({...options,catalog,...preview&&pose(preview.view)},preview);
    // Whatever goes wrong from here on, there is a map.
    await preview?.settle(map).catch(error=>console.warn('BoroughKit cuts the handover short.',error));
    tell();check();
    return map;
  } catch(error) {map?.remove();throw error;}
  finally {preview?.close();}
}

const pose=({center,zoom,pitch,bearing,altitude}:View)=>({center,zoom,pitch,bearing,elevation:altitude});
const near=(a:number,b:number,e=1e-6)=>Math.abs(a-b)<e;
const same=(a:View,b:View)=>near(a.zoom,b.zoom)&&near(a.pitch,b.pitch)&&near(spin(a.bearing-b.bearing),0)&&
  near(a.altitude,b.altitude,.01)&&near(a.center[0],b.center[0],1e-8)&&near(a.center[1],b.center[1],1e-8);

// Not from the layer. It is off the map while a lost context comes back.
const current=(host:Map):View=>({center:host.getCenter().wrap().toArray(),zoom:host.getZoom(),pitch:host.getPitch(),
  bearing:host.getBearing(),altitude:host.getCenterElevation()});
const lens=(city:CityManifest,view:View,width:number,height:number)=>new Camera(city,view,width,height,undefined,undefined,
  {focal:Math.max(1.58*height,.82*width),offset:[0,0],scale:mercator(city,view.center[1])});

/** A view that needs nothing but the city. Near its edge the world shows. */
function covered(region:Region,view:View,width:number,height:number) {
  // The preview clamps what lies outside of these.
  if(!(view.zoom>=12&&view.zoom<=21.5&&view.pitch<=70&&view.altitude>=0&&view.altitude<=650))return false;
  const flat={...region,relief:undefined,landmarks:[]} as unknown as CityManifest;
  const c=lens(flat,view,width,height);
  for(const x of [0,.5,1])for(const y of [0,.5,1]){
    const p=c.ground([x*width,y*height] as Point);
    if(!p.every(Number.isFinite)||coverageAt(region,p[0],p[1])<solid+.033)return false;
  }
  return true;
}

type Preview=NonNullable<ReturnType<typeof open>>;
function open(options:Options,catalog:Catalog) {
  if(options.style||Object.entries(options).some(([key,value])=>value!==undefined&&!known.has(key)))return;
  const box=typeof options.container==='string'?document.getElementById(options.container):options.container;
  if(!box?.clientWidth||!box.clientHeight)return;
  const {center,zoom,pitch,bearing=0,elevation=0}=options;
  if(center&&(!Array.isArray(center)||zoom===undefined||pitch===undefined))return;
  const start=opening(catalog,options.city,options.place,!!center,box);
  const view:View|undefined=center?{center:[...center] as LngLat,zoom:zoom!,pitch:pitch!,bearing,altitude:elevation}:
    start.view&&{...start.view,...zoom===undefined?{}:{zoom},...pitch===undefined?{}:{pitch},...options.bearing===undefined?{}:{bearing},
      ...options.elevation===undefined?{}:{altitude:elevation}};
  if(!view)return;
  const region=catalog.cities.find(r=>{
    const [x,y]=local(r,view.center),[w,s,e,n]=r.bounds;
    return x>w&&x<e&&y>s&&y<n;
  });
  if(!region||!covered(region,view,box.clientWidth,box.clientHeight))return;

  const veil=document.createElement('div'),events=new AbortController(),on={signal:events.signal,capture:true};
  veil.style.cssText='position:absolute;inset:0;z-index:3;overflow:hidden';
  const position=box.style.position;
  if(getComputedStyle(box).position==='static')box.style.position='relative';
  box.append(veil);
  const request=new AbortController();
  const source=openRegion(rootURL(options.tiles),region,request.signal,options.terrain!==false,options.streetDetail!==false);
  const {tiles,workerURL,quality,detailFade,sun,terrain,streetDetail,labels,theme,adaptivePitch}=options;
  // The block in the middle can travel together with the elevations.
  const head:Head=new Map();
  source.manifest.then(city=>{
    if(request.signal.aborted)return;
    const leaves=(cells:Cell[]):Cell[]=>cells.flatMap(c=>c.children.length?leaves(c.children):[c]);
    const c=lens({...city,relief:undefined},view,box.clientWidth,box.clientHeight);
    for(const {key} of leaves(visibleCells(c,mobile)).sort((a,b)=>a.priority-b.priority).slice(0,2)){
      const controller=new AbortController();
      request.signal.addEventListener('abort',()=>controller.abort(),{once:true});
      const data=fetch(source.root+key+'.bkt',{signal:controller.signal}).then(r=>r.ok?r.arrayBuffer():undefined);
      data.catch(()=>{});
      head.set(key,{data,controller});
    }
  }).catch(()=>{});
  const seed=source.city.then(({city,bytes})=>({city,extra:bytes}));
  seed.catch(()=>{});
  let map:BoroughMap;
  try {
    map=new BoroughMap({container:veil,city:region.id,...view,tiles,workerURL,quality,detailFade,sun,terrain,streetDetail,labels,
      theme,adaptivePitch},{city:seed,head});
  } catch(error) {veil.remove();box.style.position=position;request.abort();throw error;}

  // Fingers and inertia. Nothing heavy may start during either.
  const fingers=new Set<number>();
  let moving=false,closed=false,last=0;
  const touched=()=>{last=performance.now();};
  // A touch stops a glide without a moveend. Any movement reports itself.
  veil.addEventListener('pointerdown',e=>{fingers.add(e.pointerId);moving=false;touched();},on);
  for(const type of ['pointerup','pointercancel'] as const)
    window.addEventListener(type,e=>{if(fingers.delete(e.pointerId))touched();},on);
  veil.addEventListener('wheel',touched,{...on,passive:true});
  let left=()=>{};
  const swiped=new Promise<void>(done=>{left=done;});
  map.on('move',()=>{moving=true;touched();left();});
  map.on('moveend',()=>{moving=false;touched();});
  let failed=(_:Error)=>{};
  const broken=new Promise<never>((_,reject)=>{failed=reject;});
  broken.catch(()=>{});
  map.on('error',e=>failed(e));
  const busy=()=>fingers.size>0||moving||performance.now()-last<150;
  // Building a map takes a moment. Wait for a pause, but not for ever.
  const quiet=async()=>{
    const end=performance.now()+1200;
    while(!closed&&(fingers.size||busy()&&performance.now()<end))await wait(30);
  };

  const ready=Promise.race([map.ready,broken]);
  ready.catch(()=>{});
  const blank=()=>!map.getStats().groundTiles;
  const first=async()=>{
    await map.ready;
    while(!closed&&blank())await new Promise(requestAnimationFrame);
  };
  // Every visible tile has arrived. Give up waiting in a very long drag.
  const still=async()=>{
    const end=performance.now()+4000;
    while(!closed&&map.getStats().pending&&performance.now()<end)await wait(16);
  };
  const shown=Promise.race([first(),broken]);
  // Read the fallback for the next long drag once the view is complete, or
  // when somebody already heads elsewhere. The next map starts from it, too.
  const atlas=(async()=>{
    await shown;
    await Promise.race([still(),swiped]);
    const data=await source.overview().catch(()=>undefined);
    if(data&&!closed)map.source?.backdrop(data.slice(0));
    return data;
  })();
  atlas.catch(()=>{});
  let handed=false;
  const data=(async():Promise<Loaded>=>{
    const loaded=await source.city;
    await ready;
    return {...loaded,root:source.root,from:map.source,late:atlas,request};
  })();
  data.catch(()=>{});
  const complete=shown.then(still);
  complete.catch(()=>{});
  return {
    shown,ready,complete,quiet,region,data,
    get view(){return map.getView();},
    /** MapLibre wants an empty container. Within one task nobody sees this. */
    around:<T>(make:()=>T)=>{
      const focus=veil.contains(document.activeElement);
      handed=true;
      veil.remove();
      try{return make();}
      finally{
        box.append(veil);
        if(focus)map.canvas.focus({preventScroll:true});
      }
    },
    /** Take over once the map has the tiles of the visible view. Somebody who
     * keeps swiping never leaves a long pause, so the next touch of a gliding
     * city can also go straight to the map. */
    async settle(host:Map) {
      const start=performance.now(),layer=host.borough;
      const follow=()=>host.jumpTo(pose(map.getView()));
      const loaded=()=>{const s=layer.getStats();return s.groundTiles>0&&!s.pending;};
      let caught=false,synced=0;
      const land=()=>{
        if(caught||veil.style.pointerEvents!=='none')return;
        caught=true;
        map.stop();follow();
      };
      for(const type of ['pointerdown','wheel'] as const)box.addEventListener(type,land,{...on,passive:true});
      while(!caught&&!closed){
        const free=!fingers.size,view=map.getView();
        // The map underneath draws, too. While the city glides, a few updates
        // a second are enough to keep its tiles close.
        if(free&&(moving?performance.now()-synced>150:!same(view,current(host)))){
          synced=performance.now();follow();await frame();
        }
        // Nothing to look at here. The map can wait for the tiles as well.
        if(blank()&&free&&!moving&&layer.getStats().city&&same(map.getView(),current(host)))break;
        const able=free&&(loaded()||performance.now()-start>8000);
        veil.style.pointerEvents=able&&moving?'none':'';
        if(able&&!moving&&same(view,current(host))){
          // Let names and late detail settle if nobody is in a hurry.
          const at=last;
          await Promise.race([(async()=>layer.whenIdle())().catch(()=>wait(2500)),wait(2500),(async()=>{while(last===at&&!closed)await frame();})()]);
          if(last===at)break;
        }
        await frame();
      }
      const focus=veil.contains(document.activeElement);
      veil.style.pointerEvents='none';
      if(focus)host.getCanvas().focus({preventScroll:true});
      // Under a finger the image must follow at once.
      if(caught){await Promise.race([host.once('render'),wait(100)]);return;}
      await veil.animate([{opacity:1},{opacity:0}],{duration:120,fill:'forwards'}).finished.catch(()=>{});
    },
    close() {
      if(closed)return;
      closed=true;
      failed(Error('The preview is closed.'));
      // From now on the overview belongs to the map, if there is one.
      if(!handed)request.abort();
      events.abort();
      // A phone has few contexts and little memory to spare for a second.
      const gl=map.canvas.getContext('webgl2');
      map.destroy();
      gl?.getExtension('WEBGL_lose_context')?.loseContext();
      veil.remove();
      if(box.style.position==='relative')box.style.position=position;
    }
  };
}
