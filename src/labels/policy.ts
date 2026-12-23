import {clamp,toLocal} from '../camera';
import type {CityManifest,Landmark,LngLat} from '../types';
import type {Label} from '../mesh';
import {ramp} from './type';
import type {Guidance,LabelNavigation} from './route';
export type {LabelNavigation};

export type LabelCategory='district'|'park'|'transit'|'landmark'|'majorRoad'|'street';
/** Relative to the top left of the map, in CSS pixels. */
export interface LabelArea {x:number;y:number;width:number;height:number}
export interface LabelPoint {name:string;center:LngLat}
export interface LabelOptions {
  /** Rectangles occupied by controls, attribution, bottom sheets, etc. */
  safeAreas?:readonly LabelArea[];
  /** 0 hides a category, 1 is the default, 2 gives it extra priority. */
  priorities?:Partial<Record<LabelCategory,number>>;
  /** Model IDs to keep ahead of ordinary labels where space permits. */
  preferredLandmarks?:readonly string[];
  /** Additional anchors for area names, e.g. across a very large park. */
  places?:readonly (LabelPoint&{kind:'district'|'park'})[];
  /** A model ID or an app-defined point of interest. */
  destination?:string|LabelPoint;
  /** Give priority to the active street and next maneuver. */
  navigation?:LabelNavigation;
}

export interface Caption extends Label,Partial<Guidance> {
  z?:number;
  id?:string;
  group?:string;
  moving?:Landmark;
  featured?:boolean;
  facade?:boolean;
  destination?:boolean;
}

export function category(a:Caption):LabelCategory {
  if(a.role===0)return a.rank>=150?'majorRoad':'street';
  if(a.role===1||a.group==='park')return 'park';
  if(a.role===2)return 'district';
  return a.group==='station'||a.group==='transit'?'transit':'landmark';
}

// Keep the measured height out of the hierarchy. A station or a large
// park is a better reference at city scale than a tall street address.
export function priority(a:Caption,kind:LabelCategory,zoom:number) {
  switch(kind){
    case 'district':return 205+Math.min(a.rank,200)*.1-54*ramp(12.7,14,zoom);
    case 'park':return a.id?162:115+clamp((a.rank-90)*1.9,0,94);
    case 'transit':return 178+54*ramp(12.7,14,zoom);
    case 'majorRoad':return 125+(a.rank-150)*.65;
    case 'street':return 94+(a.rank-50)*.4;
    case 'landmark':return a.featured?155+64*ramp(12.7,14,zoom):95+40*ramp(15,17,zoom);
  }
}

export function parkStart(rank:number) {
  return rank>=120?11.25:rank>=100?12.75:rank>=90?13.95:15.1;
}

export function modelStart(a:Caption,kind:LabelCategory) {
  if(kind==='transit')return 11.95;
  if(kind==='park')return a.featured?12.15:13;
  // Let an ordinary model stay visible for several zoom levels before
  // its name joins the map. Background buildings use their apparent zoom.
  return a.featured?11.6:15.35;
}

export function landmarkLimit(cap:number,zoom:number){
  return Math.ceil(cap*(.12+.13*ramp(15,18,zoom)));
}

export function points(city:CityManifest,options:LabelOptions){
  const list:Caption[]=[];
  function add(p:LabelPoint,role:number){
    const [x,y]=toLocal(city,p.center);
    list.push({x,y,text:p.name,role,rank:125,angle:0,destination:role===3});
  }
  for(const p of options.places??[])add(p,p.kind==='park'?1:2);
  if(!options.navigation&&typeof options.destination==='object')add(options.destination,3);
  return list;
}
