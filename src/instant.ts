import {BoroughMap} from './index';
import {Camera,mercator} from './camera';
import {coverageAt,handOver,loadCatalog,local,openRegion,rootURL,solid,type Catalog,type Region} from './catalog';
import {opening} from './opening';
import {mobile,visibleCells,type Cell} from './tiles/spatial';
import type {Head} from './stream';
import type {CityManifest,LngLat,Point,View} from './types';
import type {Map,Options} from './map';

export {loadCatalog};
export interface InstantOptions extends Options {
  /** The first image of the city is on screen and can be dragged. */
  onFirstView?:()=>void;
}

// The preview understands these. A map with any other option starts as usual,
// so that it never shows a camera or a style the real one would not.
const known=new Set<string>(['container','tiles','workerURL','quality','detailFade','sun','terrain','streetDetail','labels','theme',
  'catalog','id','onError','world','city','place','beforeId','adaptivePitch','center','zoom','pitch','bearing','elevation',
  'attributionControl','onFirstView'] satisfies (keyof InstantOptions)[]);
const wait=(ms:number)=>new Promise<void>(done=>setTimeout(done,ms));

/** Like createMap, with a draggable city on screen before MapLibre has been
 * downloaded. The promise resolves once MapLibre has taken over. */
export async function createMap({onFirstView,...options}:InstantOptions):Promise<Map> {
  const catalog=options.catalog??await loadCatalog(options.tiles);
  let preview:Preview|undefined;
  try {preview=open(options,catalog);await preview?.shown;}
  catch(error) {
    // The regular map reports what is wrong, or does without.
    console.warn('BoroughKit starts without a preview.',error);
    preview?.close();preview=undefined;
  }
  if(preview)onFirstView?.();
  try {
    // Finish the visible city first. It is what the bandwidth is for.
    await preview?.complete;
    // Ask for the library by name as well. Its importer is still on the way.
    const [{createMap}]=await Promise.all([import('./map'),import('maplibre-gl')]);
    if(!preview){
      const map=await createMap({...options,catalog});
      return map;
    }
    await preview.quiet();
    const map=await createMap({...options,catalog,...pose(preview.view)},preview.around);
    await preview.settle(map);
    return map;
  } finally {preview?.close();}
}

const pose=({center,zoom,pitch,bearing,altitude}:View)=>({center,zoom,pitch,bearing,elevation:altitude});
const same=(a:View,b:View)=>a.zoom===b.zoom&&a.pitch===b.pitch&&a.bearing===b.bearing&&a.altitude===b.altitude&&
  a.center[0]===b.center[0]&&a.center[1]===b.center[1];

const lens=(city:CityManifest,view:View,width:number,height:number)=>new Camera(city,view,width,height,undefined,undefined,
  {focal:Math.max(1.58*height,.82*width),offset:[0,0],scale:mercator(city,view.center[1])});

/** A view that needs nothing but the city. Near its edge the world shows. */
function covered(region:Region,view:View,width:number,height:number) {
  if(view.zoom<12||view.pitch>70)return false;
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
    start.view&&{...start.view,...zoom===undefined?{}:{zoom},...pitch===undefined?{}:{pitch},...options.bearing===undefined?{}:{bearing}};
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
  let map:BoroughMap;
  try {
    map=new BoroughMap({container:veil,city:region.id,...view,tiles,workerURL,quality,detailFade,sun,terrain,streetDetail,labels,
      theme,adaptivePitch},{city:source.city.then(({city,bytes})=>({city,extra:bytes})),head});
  } catch(error) {veil.remove();box.style.position=position;request.abort();throw error;}

  // Fingers and inertia. Nothing heavy may start during either.
  const fingers=new Set<number>();
  let moving=false,closed=false,last=0;
  const touched=()=>{last=performance.now();};
  veil.addEventListener('pointerdown',e=>{fingers.add(e.pointerId);touched();},on);
  for(const type of ['pointerup','pointercancel'] as const)
    window.addEventListener(type,e=>{if(fingers.delete(e.pointerId))touched();},on);
  veil.addEventListener('wheel',touched,{...on,passive:true});
  map.on('move',()=>{moving=true;touched();});
  map.on('moveend',()=>{moving=false;touched();});
  let failed=(_:Error)=>{};
  const broken=new Promise<never>((_,reject)=>{failed=reject;});
  broken.catch(()=>{});
  map.on('error',e=>failed(e));
  const busy=()=>fingers.size>0||moving||performance.now()-last<150;
  const quiet=async()=>{while(busy()&&!closed)await wait(50);};

  const first=async()=>{
    await map.ready;
    while(!closed&&!map.getStats().groundTiles)await new Promise(requestAnimationFrame);
  };
  // Every visible tile has arrived. Give up waiting in a very long drag.
  const still=async()=>{
    const end=performance.now()+6000;
    while(!closed&&map.getStats().pending&&performance.now()<end)await wait(16);
  };
  const shown=Promise.race([first(),broken]);
  // With the view complete, read the fallback for the next long drag. The
  // map that follows starts from the same data.
  const atlas=(async()=>{
    await shown;
    await still();
    const data=await source.overview().catch(()=>undefined);
    if(data&&!closed)map.source?.backdrop(data.slice(0));
    return data;
  })();
  atlas.catch(()=>{});
  let handed=false;
  handOver(region,(async()=>{
    const data=await source.city;
    await shown;
    handed=true;
    return {...data,root:source.root,from:map.source,late:atlas,request};
  })());
  const complete=shown.then(still);
  complete.catch(()=>{});
  return {
    shown,complete,quiet,
    get view(){return map.getView();},
    /** MapLibre wants an empty container. Within one task nobody sees this. */
    around:<T>(make:()=>T)=>{veil.remove();try{return make();}finally{box.append(veil);}},
    /** Take over once the map shows the same view, between two gestures. */
    async settle(host:Map) {
      const end=performance.now()+8000;
      do{
        await quiet();
        const view=map.getView();
        host.jumpTo(pose(view));
        await Promise.race([host.borough.whenIdle(),wait(2500)]);
        if(!busy()&&same(view,map.getView())&&host.borough.getStats().groundTiles)break;
      }while(performance.now()<end);
      const focus=veil.contains(document.activeElement);
      veil.style.pointerEvents='none';
      if(focus)host.getCanvas().focus({preventScroll:true});
      await veil.animate([{opacity:1},{opacity:0}],{duration:120,fill:'forwards'}).finished.catch(()=>{});
    },
    close() {
      if(closed)return;
      closed=true;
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
