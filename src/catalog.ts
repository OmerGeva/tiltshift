import {clamp,ease,mix,rad,spin} from './camera';
import {readRelief} from './terrain';
import type {Map as Host} from 'maplibre-gl';
import type {Stream} from './stream';
import type {cityCover} from './cover';
import type {CityManifest,Landmark,LngLat,Point,View} from './types';

export type Place=Pick<Landmark,'id'|'name'|'group'|'order'|'frame'|keyof View>;
export interface Region extends Pick<CityManifest,'id'|'name'|'home'|'scale'|'origin'|'bounds'|'attribution'|'terrain'|'overview'> {
  /** Independent tile root for a region published outside the main release. */
  tiles?:string;
  places:Place[];
  coverage:{width:number;height:number;values:string};
}
export interface Catalog {version:1; cities:Region[]}
export const rootURL=(base='/tiles/')=>base.replace(/\/?$/,'/');

// Only the exact region object from this catalog may consume its pending
// files. Loading a different map or revisiting a city starts fresh.
type InitialFiles=Map<string,(signal?:AbortSignal)=>Promise<Response|undefined>>;
const arrivals=new WeakMap<Region,InitialFiles>();

async function get(path:string,signal?:AbortSignal,files?:InitialFiles) {
  const early=files?.get(path);
  files?.delete(path);
  const response=(early&&await early(signal))??await fetch(path,{signal});
  if(!response.ok)throw Error(path+' returned HTTP '+response.status);
  return response;
}

/** Optionally pass one-use response readers keyed by request path, including
 * the tile root. Return undefined to retry an unsuccessful early request. */
export async function loadCatalog(root?:string,signal?:AbortSignal,initial?:InitialFiles):Promise<Catalog> {
  const base=rootURL(root);
  const doc:Catalog=await (await get(base+'catalog.json',signal,initial)).json();
  if(doc.version!==1||!Array.isArray(doc.cities))throw Error('Unsupported city catalog');
  for(const c of doc.cities){
    const {width,height,values}=c.coverage;
    if(!/^[a-z0-9-]+$/.test(c.id)||atob(values).length!==width*height)
      throw Error('Invalid region '+c.id);
    if(initial?.has(base+c.id+'/city.json'))arrivals.set(c,initial);
  }
  return doc;
}

export interface Loaded {root:string; city:CityManifest; overview?:ArrayBuffer; bytes:number;
  /** The preview of this city, and the overview that it may still wait for. */
  from?:Stream; late?:Promise<ArrayBuffer|undefined>; request?:AbortController; cover?:ReturnType<typeof cityCover>}
export interface Handover {region:Region; data:Promise<Loaded>}

export async function loadRegion(base:string,region:Region,signal:AbortSignal,terrain:boolean,streetDetail:boolean,
  ready?:Promise<Loaded>):Promise<Loaded> {
  const data=await ready?.catch(()=>undefined);
  if(data)return data;
  const {overview,...parts}=openRegion(base,region,signal,terrain,streetDetail);
  const [{city,bytes},atlas]=await Promise.all([parts.city,overview()]);
  return {root:parts.root,city,overview:atlas,bytes};
}

/** The overview is a fallback for missing tiles. Read it when it suits. */
export function openRegion(base:string,region:Region,signal:AbortSignal,terrain:boolean,streetDetail:boolean) {
  const root=(region.tiles?rootURL(region.tiles):base)+region.id+'/';
  const files=arrivals.get(region);
  if(files)arrivals.delete(region);
  const binary=async(file?:string)=>file?(await get(root+file,signal,files)).arrayBuffer():undefined;
  const manifest=get(root+'city.json',signal,files).then(r=>r.json()) as Promise<CityManifest>;
  return {root,manifest,city:read(),overview:()=>binary(region.overview),
    asset:(path:string,abort=signal)=>get(path,abort,files)};
  async function read(){
    const [city,heights]:[CityManifest,ArrayBuffer|undefined]=await Promise.all([
      manifest,binary(terrain?region.terrain:undefined)
    ]);
    if(city.version!==1||city.id!==region.id)throw Error('Unsupported city manifest');
    if(heights)city.relief=await readRelief(heights);
    if(!streetDetail)city.pavement=undefined;
    return {city,bytes:heights?.byteLength??0};
  }
}

// The catalog stores the first six 256 m steps of the distance to the
// survey edge. Extend it inland for a gradual fade at neighborhood scale.
// Keep the original samples for marker/anchor tests.
const cell=256,range=12*cell,fadeInset=2*cell,margin=50;
const fields=new WeakMap<Region,{raw:string;depth:Uint8Array<ArrayBuffer>}>();
function distances(r:Region){
  const cached=fields.get(r);
  if(cached)return cached;
  const {width,height,values}=r.coverage,[w,s,e,n]=r.bounds;
  const raw=atob(values);
  // The compiler leaves two cells of padding at the last roof. Continue
  // that ramp inland from a cut, then restore the unsurveyed cells to zero.
  const edge=Math.ceil(255*(fadeInset+margin)/range);
  const depth=Uint8Array.from(raw,v=>{
    const d=v.charCodeAt(0);
    return d===0?edge:d===255?255:Math.round(d/2);
  });
  // Two chamfer sweeps continue the ramp through saturated cells.
  const step=Math.round(255*(e-w)/width/range),diagonal=Math.round(step*Math.SQRT2);
  for(const dir of [1,-1]){
    for(let k=dir>0?0:depth.length-1;k>=0&&k<depth.length;k+=dir){
      const prev=k-width*dir;
      if(prev<0||prev>=depth.length||k%width===0||k%width===width-1)continue;
      depth[k]=Math.min(depth[k],Math.min(depth[k-dir],depth[prev])+step,
        Math.min(depth[prev-1],depth[prev+1])+diagonal);
    }
  }
  for(let k=0;k<depth.length;k++)if(!raw.charCodeAt(k))depth[k]=0;
  // Give landmarks close to the edge (including bridge approaches)
  // room to be fully opaque at street scale. Never extend the survey.
  const floor=Math.ceil(255*(fadeInset+cell+margin)/range);
  for(const place of r.places){
    const [x,y]=local(r,place.center);
    const u=(x-w)*width/(e-w)-.5,v=(y-s)*height/(n-s)-.5;
    for(let j=Math.max(0,Math.ceil(v-3));j<=Math.min(height-1,v+3);j++)
      for(let i=Math.max(0,Math.ceil(u-3));i<=Math.min(width-1,u+3);i++){
        const k=i+j*width;
        if(depth[k])depth[k]=Math.max(depth[k],Math.round(floor*clamp(3-Math.hypot(i-u,j-v),0,1)));
      }
  }
  const out={raw,depth};
  fields.set(r,out);
  return out;
}
export const field=(r:Region)=>distances(r).depth;
export function sample(r:Region,x:number,y:number) {
  const [w,s,e,n]=r.bounds;
  if(x<w||y<s||x>=e||y>=n)return 0;
  const {width,height}=r.coverage;
  return distances(r).raw.charCodeAt(Math.floor((y-s)/(n-s)*height)*width+Math.floor((x-w)/(e-w)*width));
}

export function local(r:Region,p:LngLat):Point {
  return [spin(p[0]-r.origin[0])*r.scale[0],(p[1]-r.origin[1])*r.scale[1]];
}

// The host and the composite shader must agree on the opaque edge. The
// extra margin starts the world source before the first exposed pixel.
export function coverageBand(zoom:number):Point {
  const near=ease(clamp((zoom-12)/2.25,0,1));
  // Mix over several blocks in an overview. Pull the narrow close-up
  // blend inside the data fringe so the last empty strip stays invisible.
  const width=mix(9*cell,cell,near);
  return [fadeInset/range,(fadeInset+width)/range];
}
export const solidAt=(zoom:number)=>coverageBand(zoom)[1]+margin/range;
export function coverageAt(r:Region,x:number,y:number) {
  const [w,s,e,n]=r.bounds,{width,height}=r.coverage;
  const u=(x-w)/(e-w)*width-.5,v=(y-s)/(n-s)*height-.5;
  if(u<.5||u>width-1.5||v<.5||v>height-1.5)return 0;
  const i=Math.floor(u),j=Math.floor(v),a=u-i,b=v-j;
  const bytes=field(r),k=i+j*width;
  return ((bytes[k]*(1-a)+bytes[k+1]*a)*(1-b)+(bytes[k+width]*(1-a)+bytes[k+width+1]*a)*b)/255;
}

// A narrow inlet in the survey can slip between the nine quick probes.
// Check the perimeter at half-cell intervals and all the texture samples
// inside the projected viewport before putting the world map to sleep.
export function solidFootprint(r:Region,corners:Point[],limit:number) {
  const [w,s,e,n]=r.bounds,{width,height}=r.coverage;
  const dx=(e-w)/width,dy=(n-s)/height,bytes=field(r);
  let bottom=n,top=s;
  for(let i=0;i<4;i++){
    const [x,y]=corners[i],[u,v]=corners[(i+1)%4];
    bottom=Math.min(bottom,y);top=Math.max(top,y);
    const steps=Math.ceil(2*Math.max(Math.abs(u-x)/dx,Math.abs(v-y)/dy));
    for(let j=1;j<steps;j++)
      if(coverageAt(r,x+(u-x)*j/steps,y+(v-y)*j/steps)<limit)return false;
  }
  for(let row=Math.ceil((bottom-s)/dy-.5);row<height;row++){
    const y=s+(row+.5)*dy;
    if(y>top)break;
    let left=e,right=w;
    for(let i=0;i<4;i++){
      const [x0,y0]=corners[i],[x1,y1]=corners[(i+1)%4];
      if((y0>y)===(y1>y))continue;
      const x=x0+(x1-x0)*(y-y0)/(y1-y0);
      left=Math.min(left,x);right=Math.max(right,x);
    }
    for(let col=Math.ceil((left-w)/dx-.5);col<=(right-w)/dx-.5;col++)
      if(bytes[row*width+col]<limit*255)return false;
  }
  return true;
}

/** A very small directory lets us reject a city before requesting any of it.
 * Check the whole frustum, so the opposite bank can enter first during a pan. */
export function survey(map:Host,cities:Region[],inset=0) {
  const zoom=map.getZoom();
  if(zoom<=9.85||Math.abs(map.getRoll())>.001)return;
  const ll=map.getCenter().toArray();
  const canvas=map.getCanvas();
  const w=canvas.clientWidth,h=canvas.clientHeight;
  const reach=Math.min(100000,Math.hypot(w,h)*40075016.69*Math.cos(ll[1]*rad)/512/2**zoom*6);
  let probes:LngLat[]|undefined;
  for(const r of cities) {
    const [x,y]=local(r,ll),[l,b,u,t]=r.bounds;
    if(x<l-reach||y<b-reach||x>u+reach||y>t+reach)continue;
    if(!probes){
      probes=[];
      const stops=[inset,.5,1-inset];
      for(const j of stops)for(const i of stops)probes.push(map.unproject([i*w,j*h]).toArray());
    }
    let min=1,max=0;
    for(const p of probes){
      const v=coverageAt(r,...local(r,p));
      min=Math.min(v,min);max=Math.max(v,max);
    }
    const limit=solidAt(zoom);
    if(max>0)return {region:r,full:min>=limit&&zoom>=11.7&&
      solidFootprint(r,[0,2,8,6].map(i=>local(r,probes![i])),limit)};
  }
}

/** Aim through the landmark down to the street plane. This preserves the
 * shot's eye position and field of view, while MapLibre markers, zoom
 * anchors and route lines all keep using their native zero-height plane. */
export function streetView(view:View,region:Region,focal:number):View {
  if(!view.altitude)return view;
  const {center,pitch,bearing,altitude}=view;
  const angle=bearing*rad;
  const mpp=40075016.68558*Math.cos(region.origin[1]*rad)/512/2**view.zoom;
  const horizontal=altitude*Math.tan(pitch*rad);
  const lon=center[0]+horizontal*Math.sin(angle)/region.scale[0];
  const lat=center[1]+horizontal*Math.cos(angle)/region.scale[1];
  const zoom=view.zoom-Math.log2(1+altitude/(Math.cos(pitch*rad)*mpp*focal));
  return {center:[lon,lat],pitch,bearing,altitude:0,zoom};
}

export function pose(model:Place,width:number,height:number):View {
  const {center,pitch,bearing,altitude}=model;
  return {center:[...center],pitch,bearing,altitude,zoom:model.zoom+Math.log2(
    Math.max(.01,Math.min(height/700,width/(model.frame??720))))};
}
