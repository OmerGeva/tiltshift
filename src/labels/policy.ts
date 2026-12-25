import {clamp,mix,toLocal} from '../camera';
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
  /** Additional names. Areas such as a very large park can have several
   * anchors. A station gets a dot at its center, or a row of dots in the
   * CSS colors of its lines. */
  places?:readonly (LabelPoint&{kind:'district'|'park'|'station';colors?:readonly string[]})[];
  /** A model ID or an app-defined point of interest. */
  destination?:string|LabelPoint;
  /** Give priority to the active street and next maneuver. */
  navigation?:LabelNavigation;
}

export interface Caption extends Label,Partial<Guidance> {
  buildingHeight?:number;
  roofModel?:Landmark; leader?:number;
  z?:number;
  id?:string;
  group?:string;
  moving?:Landmark;
  featured?:boolean;
  importance?:number;
  destination?:boolean;
  /** A subway stop. Unlike a model it has no ID and may share its name. */
  stop?:boolean;
  colors?:readonly string[];
}

export function category(a:Caption):LabelCategory {
  if(a.role===0)return a.rank>=150?'majorRoad':'street';
  if(a.role===1||a.group==='park')return 'park';
  if(a.role===2)return 'district';
  return a.group==='station'||a.group==='transit'?'transit':'landmark';
}

/** City tour order breaks ties within each class. An address alone is
 * a weaker wayfinding cue than a named building, regardless of height. */
export function landmarkImportance(m:Landmark){
  const order=m.order??Infinity;
  const bonus=Math.max(0,20-order*.25);
  if(order<=9||m.group==='monument')return 80+bonus;
  if(m.group==='building'||m.group==='tower'){
    return (/^(?:\d+|One|Two|Three) .* (?:Street|Avenue|Road|Boulevard|Plaza)$/i.test(m.name)?0:25)+bonus;
  }
  return 45+bonus;
}

export const maxLandmarks=5;

// Keep the measured height out of the hierarchy. A station or a large
// park is a better reference at city scale than a tall street address.
export function priority(a:Caption,kind:LabelCategory,zoom:number) {
  // A street name can settle elsewhere on its street, a stop cannot. Stay
  // just below featured landmarks and above an avenue that is on screen.
  if(a.stop)return 218;
  switch(kind){
    case 'district':return 205+Math.min(a.rank,200)*.1-54*ramp(12.7,14,zoom);
    case 'park':return a.id?162:115+clamp((a.rank-90)*1.9,0,94);
    case 'transit':return 178+54*ramp(12.7,14,zoom);
    case 'majorRoad':return 125+(a.rank-150)*.65;
    case 'street':return 94+(a.rank-50)*.4;
    case 'landmark':return (a.importance??0)+(a.featured?90+64*ramp(12.7,14,zoom):70+40*ramp(15,17,zoom));
  }
}

export function parkStart(rank:number) {
  return rank>=120?11.25:rank>=100?12.75:rank>=90?13.95:15.1;
}

export function modelStart(a:Caption,kind:LabelCategory) {
  // Wait until streets are far enough apart to tell which corner it is on.
  if(a.stop)return 15.8;
  if(kind==='transit')return 11.95;
  if(kind==='park')return a.featured?12.15:13;
  // Let an ordinary model stay visible for several zoom levels before
  // its name joins the map. Background buildings use their apparent zoom.
  return a.featured?11.6:15.35;
}

export function landmarkLimit(cap:number,zoom:number){
  return Math.ceil(cap*(.12+.13*ramp(15,18,zoom)));
}

/** Subway stops are dense in a center. Leave most of the space to streets. */
export function stopLimit(width:number,height:number,zoom:number){
  return clamp(Math.round(width*height/mix(105000,62000,ramp(14.5,17,zoom))),3,16);
}

export function points(city:CityManifest,options:LabelOptions){
  const list:Caption[]=[];
  function add(p:LabelPoint&{colors?:readonly string[]},role:number,stop=false){
    const [x,y]=toLocal(city,p.center);
    list.push({x,y,text:p.name,role,rank:125,angle:0,...stop?{group:'station',stop,colors:p.colors}:{destination:role===3}});
  }
  // A modeled station already carries its own caption.
  const halls=city.landmarks.filter(m=>m.group==='station');
  for(const p of options.places??[]){
    if(p.kind!=='station'){add(p,p.kind==='park'?1:2);continue;}
    if(options.navigation)continue;
    const [x,y]=toLocal(city,p.center);
    if(!halls.some(m=>Math.hypot(m.position[0]-x,m.position[1]-y)<150))add(p,3,true);
  }
  if(!options.navigation&&typeof options.destination==='object')add(options.destination,3);
  return list;
}

interface RoadCandidate {
  anchor:Caption;text:string;x:number;y:number;score:number;
}

function corridor(city:string,text:string){
  // East and West are separate captions, but share one slot across the grid.
  return city==='new-york'?text.replace(/^[EW] (?=\d+(?:st|nd|rd|th) St$)/,''):text;
}

// Use the visible span as a proxy for a through street. Counting samples
// would favour detailed tiles and short approaches with many segments.
export function rankRoads(city:string,candidates:RoadCandidate[]){
  const spans=new Map<string,{left:number;right:number;top:number;bottom:number}>();
  for(const p of candidates)if(p.anchor.role===0){
    const name=corridor(city,p.text);
    const b=spans.get(name);
    if(!b)spans.set(name,{left:p.x,right:p.x,top:p.y,bottom:p.y});
    else{
      b.left=Math.min(b.left,p.x);b.right=Math.max(b.right,p.x);
      b.top=Math.min(b.top,p.y);b.bottom=Math.max(b.bottom,p.y);
    }
  }
  for(const p of candidates)if(p.anchor.role===0){
    const name=corridor(city,p.text);
    const b=spans.get(name)!;
    const span=Math.hypot(b.right-b.left,b.bottom-b.top);
    const crossing=city==='new-york'&&/^[EW] (14th|23rd|34th|42nd|57th|72nd|79th|86th|96th|110th|116th|125th) St$/.test(p.text);
    p.score+=(crossing?42:0)+28*ramp(65,340,span)-18*(1-ramp(0,120,span));
  }
}

export function roomForRoad(city:string,roads:RoadCandidate[],p:RoadCandidate,limit:number){
  if(roads.length>=limit)return false;
  const name=corridor(city,p.text);
  let parallel=0;
  for(const q of roads){
    if(name===corridor(city,q.text)||Math.hypot(p.x-q.x,p.y-q.y)<100)return false;
    // Test world headings, so turning the camera doesn't change the grid.
    if(Math.abs(Math.sin(p.anchor.angle-q.anchor.angle))<.5)parallel++;
  }
  return parallel<Math.ceil(limit/2);
}
