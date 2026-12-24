import type {Camera} from '../camera';
import type {CityManifest, Landmark} from '../types';
import {groundAt} from '../terrain';
import {SIZES} from './grid';

export interface Cell {
  key:string; level:number;
  children:Cell[];
  x:number; y:number; size:number;
  priority:number;
}

// At high altitudes keep a broad skyline visible. Refinements are selected
// by projected pixel size, with a cap on detail behind the camera.
export const limits=[6.7,2.53,.92,0];
export const mobile=[4.92,1.72,.73,0];
// Kilometre tiles full of towers can overrun a phone's memory on their own.
// Hold their parent until the camera is this close. Any later and the change
// to finer tiles becomes a visible jump (tests/continuity.mjs).
const crowdedReach=1.3;
type Extents={top:number,pad:number};
const cache=new WeakMap<CityManifest,(d:number,i:number,j:number)=>Extents>();
export function coverage(city:CityManifest) {
  const cached=cache.get(city);
  if(cached)return cached;
  const bytes=city.ceilings?atob(city.ceilings):'';
  const [w,s,e,n]=city.bounds.map(v=>v/512);
  if(bytes && bytes.length!==2*(e-w)*(n-s))throw Error('Invalid block index');
  const memo=new Map<number,Extents>();
  const fallback={top:780,pad:90};
  function bounds(d:number,i:number,j:number):Extents {
    if (!bytes)return fallback;
    const id=d*1e9+i*1e4+j;
    const r=memo.get(id);
    if (r)return r;
    let top=0,pad=0;
    const l=SIZES[d]/512;
    for(let y=Math.max(s,j*l);y<Math.min(n,(j+1)*l);y++) {
      for(let x=Math.max(w,i*l);x<Math.min(e,(i+1)*l);x++) {
        const idx=2*((y-s)*(e-w)+x-w);
        top=Math.max(top,bytes.charCodeAt(idx)*4);
        pad=Math.max(pad,bytes.charCodeAt(idx+1)*8);
      }
    }
    const out={top,pad};
    memo.set(id,out);
    return out;
  }
  cache.set(city,bounds);
  return bounds;
}

const crowds=new WeakMap<CityManifest,Map<string,boolean>>();
/** Whether the typical block of a 2 km cell stands far above its lowest one.
 * Heights are absolute, so compare within the cell. Low districts and parks
 * keep the paths and ramps that only finer tiles have. */
export function crowded(city:CityManifest,i:number,j:number) {
  if(!city.ceilings)return false;
  let known=crowds.get(city);
  if(!known)crowds.set(city,known=new Map());
  const key=i+'_'+j,last=known.get(key);
  if(last!==undefined)return last;
  const extent=coverage(city),n=SIZES[1]/SIZES[3],tops:number[]=[];
  for(let x=0;x<n;x++)for(let y=0;y<n;y++)tops.push(extent(3,n*i+x,n*j+y).top);
  tops.sort((a,b)=>a-b);
  const result=tops[tops.length>>1]-tops[0]>=130;
  known.set(key,result);
  return result;
}

export function visibleCells(c:Camera,budget=limits):Cell[] {
  const extent=coverage(c.city);
  const bounds=c.city.bounds;
  const cells:Cell[]=[];
  const visit=(list:Cell[],d:number,i:number,j:number)=>{
    const size=SIZES[d],r=size/2,x=(i+.5)*size,y=(j+.5)*size;
    if (x-r>=bounds[2]||x+r<=bounds[0]||y-r>=bounds[3]||y+r<=bounds[1]) return;
    const {top,pad}=extent(d,i,j);
    if (!c.intersects(x,y,r+pad,top)) return;
    const distance=Math.max(c.mpp*(d===0?.87:d===1?.77:.68),(c.depth(x,y)-r*.65)/c.focal);
    const priority=Math.hypot(c.target[0]-x,c.target[1]-y)/size;
    const cell:Cell={level:d,key:d+'/'+i+'_'+j,children:[],x,y,size,priority};
    const reach=d===1&&budget===mobile&&crowded(c.city,i,j)?crowdedReach:budget[d];
    if (d<3 && distance<reach) {
      const width=SIZES[d+1];
      const n=size/width;
      for(let k=0;k<n;k++) for(let l=0;l<n;l++) visit(cell.children,d+1,n*i+k,n*j+l);
      if (!cell.children.length) return;
    }
    list.push(cell);
  };
  const root=SIZES[0];
  for(let i=Math.floor(bounds[0]/root); i<Math.ceil(bounds[2]/root);i++)
    for(let j=Math.floor(bounds[1]/root); j<Math.ceil(bounds[3]/root);j++) visit(cells,0,i,j);
  return cells;
}

/** Rank blocks by how much of the opening screen lands on them. A street
 * corner can fill more of the screen than a nearer block behind the camera.
 * Limit this to the first frame. The moving camera has its own predictor. */
export function openingCells(c:Camera,budget=mobile) {
  const leaves=(cells:Cell[]):Cell[]=>cells.flatMap(cell=>cell.children.length?leaves(cell.children):[cell]);
  const cells=leaves(visibleCells(c,budget));
  const weight=new Map<Cell,number>();
  for(let i=0;i<5;i++)for(let j=0;j<7;j++){
    const [x,y]=c.ground([(i+.5)*c.width/5,(j+.5)*c.height/7]);
    const cell=cells.find(a=>Math.abs(a.x-x)<=a.size*.5&&Math.abs(a.y-y)<=a.size*.5);
    if(cell)weight.set(cell,(weight.get(cell)??0)+1);
  }
  const ordered=[...weight.keys()].sort((a,b)=>weight.get(b)!-weight.get(a)!);
  const group:Cell[]=[];
  let total=0;
  for(const cell of ordered){
    group.push(cell);
    total+=weight.get(cell)!;
    if(total>=32||group.length===4)break;
  }
  return group;
}

/** Keep the warm request and the renderer on the same level of detail. */
export function modelAsset(m:Landmark,c:Camera,compact=false){
  const [x,y,z]=m.position;
  const pp=Math.max(m.radius,m.height*.245)*c.focal/Math.max(c.near,c.depth(x,y,z+m.height*.43));
  // A small screen keeps the light model for longer, except for a landmark
  // under the middle of the map. The opening preview asks for that one in full.
  const later=compact&&Math.hypot(c.target[0]-x,c.target[1]-y)>=Math.max(m.radius,140);
  const file=m.overview&&pp<(m.detail||57)*(later?2:1)?m.overview:m.file;
  return {file,pp};
}
// The compiler measures a model's horizontal radius, not the half side of
// a square. The corners of the square around a long park or bridge can
// reach several blocks beyond the site. Check the disc against each side
// of the view, with room for shadows, terrain and lights. Keep the broader
// selection for reflected views, moving objects and custom camera shots.
function beyond(c:Camera,m:Landmark,top:number){
  const pad=32+2*Math.max(m.height,top,0);
  // The largest possible gap between the circle and its enclosing square.
  if(m.radius*(Math.SQRT2-1)<=pad||m.motion||c.shot)return false;
  const [x,y]=m.position;
  for(const [a,b,z,d] of c.planes){
    const side=a*x+b*y+d+Math.max(z*top,0);
    if(side+(m.radius+pad)*Math.hypot(a,b)<0)return true;
  }
  return false;
}

// The same landmarks are tested for the camera, a possible next view and
// the labels. Only a change of elevation grid can move their tops.
type Heights={relief:CityManifest['relief']; tops:Float64Array};
const heights=new WeakMap<CityManifest,Heights>();
export function shownModels(c:Camera,compact=false):Landmark[] {
  const {city}=c,{relief,landmarks}=city;
  let known=heights.get(city);
  if(!known||known.relief!==relief){
    const tops=Float64Array.from(landmarks,m=>{
      const [x,y,z]=m.position;
      return groundAt(relief,x,y)+z+m.height;
    });
    heights.set(city,known={relief,tops});
  }
  const {tops}=known;
  return landmarks.filter((m,i)=>{
    // A route can span kilometres even when each car is only two pixels wide.
    if(m.consist&&c.view.zoom<15.5)return false;
    const x=m.position[0],y=m.position[1],top=tops[i];
    return c.intersects(x,y,m.radius,top) &&
      Math.max(m.radius,m.height*.5)/Math.max(.001,c.depth(x,y,top*.55)/c.focal) > .7 &&
      !(compact&&beyond(c,m,top));
  });
}
