import type {Map as Host} from 'maplibre-gl';
import {spin} from '../camera';
import {compact,lotsNear,survey,type Region} from '../catalog';
import type {TiltshiftLayer} from '../layer';
import type {LngLat} from '../types';
import {metresPerPixel} from './anchor';

interface Selection {region:Region;center:LngLat}

// Each layer owns its choice, even when maps share a catalog.
export const selections=new WeakMap<TiltshiftLayer,Selection>();

/** The center is where the selected camera meets the street. For a tall
 * tower that can be a block away from its footprint. */
function atSelection(map:Host,{center,region}:Selection) {
  const zoom=map.getZoom();
  if(zoom<12||Math.abs(map.getRoll())>.001)return false;
  const {clientWidth:w,clientHeight:h}=map.getCanvas();
  const p=map.getCenter();
  const dx=spin(p.lng-center[0])*region.scale[0];
  const dy=(p.lat-center[1])*region.scale[1];
  return Math.hypot(dx,dy)<Math.min(w,h)*metresPerPixel(center[1],zoom)/3;
}

/** A survey at the edge of the screen must not displace a building the
 * visitor chose. Preserve the world map beneath a partial survey. */
export function sceneFor(map:Host,cities:Region[],choice?:Selection) {
  const preferred=choice&&atSelection(map,choice)?choice.region:undefined;
  const found=preferred?survey(map,[preferred]):survey(map,cities);
  const region=preferred??found?.region;
  const lots=region&&compact(region);
  const near=lots?lotsNear(map,cities):[];
  // Keep the selection within the scene limit, even on a crowded block.
  const wanted=near.map(n=>n.region);
  if(lots&&preferred&&wanted[0]!==preferred){
    const i=wanted.indexOf(preferred);
    if(i>=0)wanted.splice(i,1);
    wanted.unshift(preferred);
  }
  return {region,near,wanted,full:!!found?.full,preferred};
}
