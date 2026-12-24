import type {Region} from './catalog';
import {toLocal} from './camera';
import {level,type Relief} from './terrain';
import {PAGE} from './tiles/grid';
import {tileURL} from './tiles/store';
import type {CityManifest,Point} from './types';

/** One lot among others that share a scene. */
export interface Site {
  region:Region;
  /** Metres of its ground above the lowest lot in the scene. */
  level:number;
  /** Nearby buildings of the world map may stand in front of it. */
  among:boolean;
}
export interface Member {region:Region;city:CityManifest;root:string;level:number}

/** Lots drawn together. Farther ones stay as they are on the world map. */
export const crowd=32;

/** One manifest for lots that are close enough to share a view. The first
 * lends its origin and scale. Each keeps its own files and ground level. */
export function gather(members:Member[]):CityManifest {
  const [{city:frame}]=members,plots:NonNullable<Relief['plots']>=[];
  const landmarks:CityManifest['landmarks']=[],grounds:NonNullable<CityManifest['grounds']>=[];
  let [w,s,e,n]=frame.bounds;
  for(const {city,root,level} of members){
    const [x,y]=toLocal(frame,city.origin),move=([a,b]:Point):Point=>[a+x,b+y],[l,b,r,t]=city.bounds;
    const file=(name:string)=>tileURL(city,root,name);
    plots.push({x,y,level});
    w=Math.min(w,Math.floor((l+x)/PAGE)*PAGE);s=Math.min(s,Math.floor((b+y)/PAGE)*PAGE);
    e=Math.max(e,Math.ceil((r+x)/PAGE)*PAGE);n=Math.max(n,Math.ceil((t+y)/PAGE)*PAGE);
    for(let i=l/PAGE;i<r/PAGE;i++)for(let j=b/PAGE;j<t/PAGE;j++)
      grounds.push({file:file('3/'+i+'_'+j+'.bkt'),at:[x,y],level});
    for(const m of city.landmarks){
      const {position:[px,py,pz],anchor:a}=m;
      landmarks.push({...m,position:[...move([px,py]),pz],masks:[],reflect:undefined,area:m.area?.map(move),
        anchor:a&&[...move([a[0],a[1]]),a[2]],file:file(m.file),overview:m.overview&&file(m.overview)});
    }
  }
  return {version:1,id:frame.id,name:frame.name,origin:frame.origin,scale:frame.scale,home:frame.home,bounds:[w,s,e,n],
    landmarks,grounds,relief:level(plots),attribution:members.flatMap(m=>m.city.attribution)};
}

/** The masks of all lots side by side, and a row about each one: its
 * bounds, the corner of its mask, its level and whether it has neighbors. */
export function atlas(sites:Site[],field:(r:Region)=>Uint8Array) {
  const {width,height}=sites[0].region.coverage;
  const columns=Math.ceil(Math.sqrt(sites.length)),rows=Math.ceil(sites.length/columns);
  const data=new Uint8Array(columns*width*rows*height);
  sites.forEach(({region},i)=>{
    const mask=field(region),x=i%columns*width,y=Math.floor(i/columns)*height;
    for(let j=0;j<height;j++)data.set(mask.subarray(j*width,(j+1)*width),(y+j)*columns*width+x);
  });
  return {data,width:columns*width,height:rows*height,tile:[1/columns,1/rows] as Point};
}
export function register(sites:Site[],[u,v]:Point) {
  const rows=new Float32Array(crowd*8),columns=Math.round(1/u);
  sites.forEach(({region,level,among},i)=>
    rows.set([...region.bounds,i%columns*u,Math.floor(i/columns)*v,level,+among],8*i));
  return rows;
}
