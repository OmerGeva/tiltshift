/// <reference types="geojson" preserve="true" />
// The host's declarations use the GeoJSON namespace even when an app
// opts out of automatic ambient types. The standalone scene stays separate.
import {Map as LibreMap,LngLat as Position,type MapOptions} from 'maplibre-gl';
import {BoroughLayer,type LayerOptions} from './layer';
import {compactView} from './quality';
import {bindCamera} from './camera/host';
import {profile} from './camera/perspective';
import {loadCatalog,pose,streetView} from './catalog';
import {orbitLayer} from './gl/orbit';
import {bindWorld,OPENFREEMAP,worldStyle,type WorldSource} from './world';

export {BoroughLayer,type LayerOptions,worldStyle,OPENFREEMAP,loadCatalog};
export type {PositionBinding,MarkerOptions as PositionMarkerOptions} from './layer';
export type {WorldSource};
export {RouteCamera,type RouteFrame,type FollowFrame} from './camera/route';
export {RouteFollower,type FollowOptions,type FollowMode} from './camera/follower';
export type {AnchorOptions} from './anchors';
export type {RouteFix} from './camera/motion';
export type {Catalog,Region,Place} from './catalog';
export type {Landmark,View,Theme,Stats,LngLat,Point,Quality,Sun} from './types';

export interface Options extends MapOptions, LayerOptions {
  /** A preferred start city. Pan, zoom or fly anywhere after initialization. */
  city?:string;
  place?:string;
  /** A TileJSON URL or OpenMapTiles-compatible vector source. Supply style
   * instead for a different schema, a raster basemap or an existing product. */
  world?:WorldSource;
  /** Optional ID of the first host layer above the city. */
  beforeId?:string;
  /** Frame touch, wheel and control zooms by ground span. Enabled unless
   * the caller supplies transformCameraUpdate or requests a fixed angle. */
  adaptivePitch?:boolean;
}
export type Map=LibreMap&{readonly borough:BoroughLayer};

/** Resolve when callers can safely add regular MapLibre sources and layers. */
export async function createMap(options:Options):Promise<Map>{
  const {tiles,workerURL,quality,detailFade,sun,terrain,streetDetail,labels,theme='day',catalog,id,onError,
    world=OPENFREEMAP,city,place,beforeId,style,adaptivePitch=true,...host}=options;
  const directory=catalog??await loadCatalog(tiles);
  const region=city?directory.cities.find(r=>r.id===city):place?
    directory.cities.find(r=>r.places.some(p=>p.id===place)):undefined;
  if(city&&!region)throw Error('Unknown city '+city);
  const model=place?region?.places.find(m=>m.id===place):undefined;
  if(place&&!model)throw Error('Unknown place '+place);
  const el=typeof options.container==='string'?document.getElementById(options.container):options.container;
  if(!el)throw Error('Map container not found');
  const chosen=model??(!host.center&&region?.places[0]);
  const preset=chosen?pose(chosen,el.clientWidth,el.clientHeight):region?.home;
  const view=region&&preset&&!host.center?
    streetView(preset,region,Math.max(1,el.clientHeight*1.58,el.clientWidth*.82)):undefined;
  const {altitude=0,...start}=view??{center:[0,20] as [number,number],zoom:1.2,altitude:0};
  if(adaptivePitch&&!host.transformCameraUpdate&&!style&&!view&&host.pitch===undefined&&
      host.zoom!==undefined&&!matchMedia('(prefers-reduced-motion: reduce)').matches){
    const latitude=Position.convert(host.center??start.center).lat;
    host.pitch=profile({width:el.clientWidth,height:el.clientHeight},latitude)(host.zoom);
  }
  const map=new LibreMap({
    maxPitch:70,maxZoom:21.5,centerClampedToGround:false,
    pixelRatio:Math.min(devicePixelRatio||1,compactView(quality??'auto',el.clientWidth,el.clientHeight)?1.5:2),
    canvasContextAttributes:{powerPreference:'high-performance'},
    ...start,elevation:altitude,...host,style:style??worldStyle(tiles,theme)
  }) as Map;
  const layer=new BoroughLayer({tiles,workerURL,quality,detailFade,sun,terrain,streetDetail,labels,theme,
    id,catalog:directory,onError});
  Object.defineProperty(map,'borough',{value:layer});
  const lens=()=>{
    const h=Math.max(1,el.clientHeight),w=el.clientWidth;
    const fov=2*Math.atan(h/(2*Math.max(1.58*h,.82*w)))*180/Math.PI;
    if(Math.abs(map.getVerticalFieldOfView()-fov)>.001)map.setVerticalFieldOfView(fov);
  };
  lens();map.on('resize',lens);
  // A context restoration recreates the host style. Reinsert the custom
  // layer at the same level, without losing user layers above it.
  const install=()=>{
    if(!style&&!map.getLayer('bk-atmosphere'))map.addLayer(orbitLayer(map),'bk-countries');
    if(!map.getLayer(layer.id))map.addLayer(layer,beforeId);
  };
  await new Promise<void>((resolve,reject)=>{
    const error=(e:{error:unknown})=>{cleanup();map.remove();reject(e.error);};
    const cleanup=()=>{map.off('error',error);map.off('style.load',loaded);};
    const loaded=()=>{cleanup();resolve();};
    if(map.isStyleLoaded()){resolve();return;}
    map.on('error',error);map.on('style.load',loaded);
  });
  install();
  if(adaptivePitch&&!host.transformCameraUpdate)bindCamera(map,layer,host);
  // Restoration starts an asynchronous style rebuild. The native route
  // layers and insertion points become available on its next style.load.
  map.on('webglcontextrestored',()=>{map.once('style.load',install);});
  if(!style){
    const sync=bindWorld(map,layer,world,labels,tiles);
    map.once('render',sync);
  }
  return map;
}
