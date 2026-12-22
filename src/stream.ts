import {Camera, mix, sanitized, spin, toGeo} from './camera';
import { groundAt } from './terrain';
import type { Geometry } from './mesh';
import { SIZES } from './decode';
import type { CityManifest, Landmark, Mask, Vec3 } from './types';
import type { Batch, Renderer } from './gl/renderer';

declare const __WORKER__: string;
interface Cell {
  key:string;
  children:Cell[];
  x:number; y:number; size:number;
  priority:number;
}
export interface Job {
  key:string;
  url:string;
  priority:number;
  masks?:Mask[];
  position?:Vec3;
  landmark?:string;
}
interface Resident { batch:Batch; frame:number }
interface Pending {job:Job; controller:AbortController; id:number; sent:number}
interface Decoded {id:number;mesh?:Geometry;error?:string}
// At high altitudes keep a broad skyline visible. Refinements are selected
// by projected pixel size, with a cap on detail behind the camera.
const limits=[6.7,2.53,.92,0];
const mobile=[4.92,1.72,.73,0];
type Extents={top:number,pad:number};
const cache=new WeakMap<CityManifest,(d:number,i:number,j:number)=>Extents>();
function coverage(city:CityManifest) {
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
    const cell:Cell={key:d+'/'+i+'_'+j,children:[],x,y,size,priority};
    if (d<3 && distance<budget[d]) {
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

export function shownModels(c:Camera):Landmark[] {
  return c.city.landmarks.filter(m=>{
    const [x,y,z]=m.position;
    const top=groundAt(c.city.relief,x,y)+z+m.height;
    return c.intersects(x,y,m.radius,top) &&
      Math.max(m.radius,m.height*.5)/Math.max(.001,c.depth(x,y,top*.55)/c.focal) > .7;
  });
}

/** Anticipate the patch a finger will expose in roughly one connection
 * round trip. The current camera always decides what is drawn. This
 * camera only changes what we ask the network for. A programmatic flight
 * can supply its real destination instead of extrapolating the gesture.
 */
export class Predictor {
  private last?:Camera;
  private stamp=0;
  private velocity=[0,0,0,0,0];
  speed=0;
  public lead(c:Camera,moving:boolean,now:number) {
    const previous=this.last,dt=now-this.stamp;
    this.last=c;this.stamp=now;
    if(!moving||!previous||previous.city!==c.city||dt>170||dt<=0) {
      this.velocity.fill(0);this.speed=0;return;
    }
    const v=c.view,p=previous.view;
    const next=[c.target[0]-previous.target[0],c.target[1]-previous.target[1],
      v.zoom-p.zoom,spin(v.bearing-p.bearing),v.pitch-p.pitch];
    const t=1-Math.exp(-dt/42);
    const [dx,dy,dz,da,dp]=this.velocity.map((value,i)=>this.velocity[i]=mix(value,next[i]/Math.max(5,dt),t));
    this.speed=Math.hypot(dx/c.mpp,dy/c.mpp,dz*410,da*5,dp*4);
    if(this.speed<.17)return;
    const horizon=Math.min(185,Math.max(154,Math.min(c.width,c.height)*.85)/this.speed);
    const target=toGeo(c.city,[c.target[0]+dx*horizon,c.target[1]+dy*horizon]);
    const view=sanitized(c.city,{...v,center:target,zoom:v.zoom+dz*horizon,pitch:v.pitch+dp*horizon,bearing:v.bearing+da*horizon});
    return new Camera(c.city,view,c.width,c.height,undefined,undefined,c.framing);
  }
}

export class Stream {
  private predictor=new Predictor();
  private parallel=6;
  private resident=new Map<string,Resident>();
  private busy=new Map<string,Pending>();
  private messages=new Map<number,Pending>();
  private queue:Job[]=[];
  private uploads:{job:Job;mesh:Geometry}[]=[];
  private wanted=new Set<string>();
  private failed=new Set<string>();
  private worker:Worker;
  private version=0;
  private id=0;
  private started=false;
  groundTiles=0;
  refining=0;
  overview=false;
  private cover?:Uint8Array<ArrayBuffer>;
  private outline='';
  private dead=false;
  private workerFault=false;
  private cells:Cell[]=[];
  private models:[string,string][]=[];
  private lastCells:Cell[]=[];
  private pavement:string;
  private overlays=new Map<string,string>();
  private maskBounds:{mask:Mask;bounds:number[]}[];
  private pinned=new Set<string>();
  bytes=0;
  gpuBytes=0;
  get pending(){return this.queue.length+this.busy.size+this.uploads.length;}
  get errors(){return this.failed.size;}
  constructor(readonly renderer:Renderer, readonly city:CityManifest, private root:string,
    private invalidate:()=>void,private error:(e:Error)=>void,workerURL?:string|URL,overview?:ArrayBuffer) {
    this.pavement=city.pavement?atob(city.pavement):'';
    const [w,s,e,n]=city.bounds;
    if(this.pavement && this.pavement.length!==(e-w)*(n-s)/(512*512))
      throw Error('Invalid pavement index');
    const url=workerURL || URL.createObjectURL(new Blob([__WORKER__],{type:'text/javascript'}));
    this.worker=new Worker(url,{name:'BoroughKit mesh decoder'});
    this.worker.postMessage({grid:city.relief,ways:city.landmarks.flatMap(l=>l.replaceWays??[])});
    if (!workerURL) URL.revokeObjectURL(String(url));
    this.worker.onmessage=({data:{id,mesh,error}}:MessageEvent<Decoded>)=>{
      const req=this.messages.get(id);
      if (!req) return;
      const key=req.job.key;
      this.messages.delete(id);
      this.busy.delete(key);
      if (mesh){
        this.uploads.push({job:req.job,mesh});
        if(key!=='overview' && !req.job.landmark && !key.startsWith('paint/'))this.started=true;
      }
      else this.fail(key,error||'Tile worker failed');
      this.pump();
      this.invalidate();
    };
    this.worker.onerror=(e)=>{
      this.workerFault=true;
      for(const {controller} of this.busy.values()) controller.abort();
      this.busy.clear();this.messages.clear();this.queue=[];
      this.fail('worker',e.message||'Unable to launch mesh decoder. Check workerURL and CSP.');
      this.invalidate();
    };
    this.maskBounds=city.landmarks.flatMap(m=>m.masks).map(mask=>{
      const xs=mask.ring.map(p=>p[0]),ys=mask.ring.map(p=>p[1]);
      return {mask,bounds:[Math.min(...xs),Math.min(...ys),Math.max(...xs),Math.max(...ys)]};
    });
    if(overview) {
      // A single worker upload is retained even if the user jumps across
      // the entire map and the nearest detailed tile is still on the wire.
      const key='overview',id=++this.id;
      const job={key,url:root+city.overview,priority:-101};
      const pending={id,job,sent:performance.now(),controller:new AbortController()};
      this.bytes+=overview.byteLength;
      this.messages.set(id,pending);
      this.busy.set(key,pending);
      this.worker.postMessage({id,data:overview,overview:true},[overview]);
    }
  }
  private fail(key:string,message:string) {
    this.failed.add(key);
    this.error(new Error('BoroughKit '+key+' – '+message));
  }
  private async fetch(req:Pending) {
    const {job,controller,id}=req;
    try {
      const response=await fetch(job.url,{signal:controller.signal});
      if(!response.ok) throw Error('HTTP '+response.status);
      const data=await response.arrayBuffer();
      if (this.dead||controller.signal.aborted) return;
      this.bytes+=data.byteLength;
      this.messages.set(id,req);
      this.worker.postMessage({id,data,masks:job.masks,position:job.position},[data]);
    } catch(e) {
      if (this.dead||controller.signal.aborted) return;
      this.messages.delete(id);
      this.busy.delete(job.key);
      this.fail(job.key,String(e));
      this.pump();this.invalidate();
    }
  }
  private pump(){
    if (this.dead || this.workerFault) return;
    // Avoid competing with the central city block for bandwidth on a
    // cold mobile connection. A map and its featured model go first.
    const parallel=this.started?this.parallel:2;
    while (this.busy.size<parallel && this.queue.length && this.uploads.length<10) {
      const job=this.queue.shift()!;
      const req={job,id:++this.id,sent:performance.now(),controller:new AbortController()};
      this.busy.set(job.key,req);
      void this.fetch(req);
    }
  }
  private add(job:Job) {
    const {key}=job;
    if(this.wanted.has(key)) return;
    this.wanted.add(key);
    if(this.resident.has(key)||this.busy.has(key)||this.failed.has(key)||this.uploads.some(a=>a.job.key===key)) return;
    this.queue.push(job);
  }
  private request(cell:Cell,c:Camera,forecast=false) {
    if(cell.children.length) {
      for(const sub of cell.children) this.request(sub,c,forecast);
      return;
    }
    const {x,y,key,priority}=cell,r=cell.size*.5+120;
    const masks=this.maskBounds.filter(({bounds:b})=>b[0]<=x+r && b[1]<=y+r && b[2]>=x-r && b[3]>=y-r).map(m=>m.mask);
    const center=Math.abs(x-c.target[0])<=cell.size*.5 && Math.abs(y-c.target[1])<=cell.size*.5;
    if(forecast&&!center&&priority>1)return;
    const rank=center?(forecast?-46:-100):forecast?priority-.93:priority;
    this.add({key,url:this.root+key+'.bkt',priority:rank,masks});
    if(forecast)return;
    if(this.pavement && cell.size===512 && c.mpp<.89){
      const [w,s,e]=c.city.bounds;
      const i=Math.floor((x-w)/512), j=Math.floor((y-s)/512);
      const height=3*this.pavement.charCodeAt(j*(e-w)/512+i);
      // Ground-only overlays can be culled beneath a high camera. A
      // rooftop unit lives in its building's tile, including its overhang.
      const pad=height ? coverage(c.city)(3,Math.floor(x/512),Math.floor(y/512)).pad : 0;
      if(height && c.intersects(x,y,256+pad,height)){
        const extra='paint'+key.slice(1);
        this.add({key:extra,url:this.root+extra+'.bkt',priority:6+priority,masks});
        this.overlays.set(key,extra);
      }
    }
  }
  private model(m:Landmark,c:Camera,penalty=0):[string,string] {
    const [x,y,z]=m.position;
    const pp=Math.max(m.radius,m.height*.245)*c.focal/Math.max(c.near,c.depth(x,y,z+m.height*.43));
    const file=m.overview && pp<(m.detail||57) ? m.overview:m.file;
    const key='m/'+file;
    const other=file===m.overview?m.file:m.overview;
    const distance=Math.hypot(x-c.target[0],y-c.target[1])/Math.max(m.radius,150,c.mpp*420);
    const priority=(distance<1.8&&pp>35?-4:pp>33?.9:4.5)+distance*.24-Math.min(2,pp/220);
    this.add({key,url:this.root+file,priority:priority+penalty,position:m.position,landmark:m.id});
    return [key,other?'m/'+other:''];
  }
  update(c:Camera,moving=false,destination?:Camera) {
    if(this.workerFault)return;
    this.version++;
    const now=performance.now();
    const lead=this.predictor.lead(c,moving,now);
    const small=this.renderer.quality==='low'||(this.renderer.quality==='auto'&&c.width*c.height<940000);
    const budget=small?mobile:limits;
    this.cells=visibleCells(c,budget);
    this.wanted.clear();this.queue=[];
    this.models=shownModels(c).map(m=>this.model(m,c));
    this.overlays.clear();
    for(const cell of this.cells)this.request(cell,c);
    const next=destination||lead;
    if(next&&moving){
      // Give an approaching block an early slot, without fetching paint
      // for buildings we may pass between two frames.
      for(const cell of visibleCells(next,budget))this.request(cell,next,true);
      for(const m of shownModels(next))this.model(m,next,2);
    }
    const fast=moving&&this.predictor.speed>.52;
    this.parallel=fast?3:6;
    if(fast&&this.resident.has('overview')){
      // Discard queued refinements, not responses in transit. The next
      // camera update will re-evaluate what still contributes on screen.
      this.queue=this.queue.filter(job=>job.priority<.15);
    }
    this.queue.sort((a,b)=>a.priority-b.priority);
    for (const [key,{controller,id,sent}] of this.busy) {
      if(this.wanted.has(key)||this.messages.has(id))continue;
      // Give small responses a chance to finish. A cancelled transfer
      // consumes bandwidth and cannot serve a reverse pan.
      if(now-sent<1100&&(moving||now-sent>120))continue;
      controller.abort();this.busy.delete(key);
    }
    this.pump();
  }
  retry(){if(!this.workerFault)this.failed.clear();}
  pin() {for(const key of this.wanted)this.pinned.add(key);}
  unpin(){this.pinned.clear();}
  private uploaded(key:string): Batch|undefined {
    const item=this.resident.get(key);
    if(item){item.frame=this.version;return item.batch;}
  }
  private resolve(cell:Cell, active:Cell[]):boolean {
    if (!cell.children.length) {
      if (this.resident.has(cell.key)){
        active.push(cell);
        return true;
      }
      // A zoom-out should not blank the centre of the map in the time it
      // takes to load a parent. Retain only finer cells within this leaf.
      const r=cell.size/2;
      for(const old of this.lastCells) {
        if(old.size<cell.size&&Math.abs(old.x-cell.x)<r&&Math.abs(old.y-cell.y)<r&&this.resident.has(old.key))
          active.push(old);
      }
      return false;
    }
    const start=active.length;
    let complete=true;
    for (const child of cell.children) if (!this.resolve(child,active)) complete=false;
    if (!complete) {
      if (this.resident.has(cell.key)) {
        active.length=start;
        active.push(cell);
        return true;
      }
    }
    return complete;
  }
  private mask(selected:Cell[]) {
    const [w,s,e,n]=this.city.bounds,width=(e-w)/512;
    const outline=selected.map(c=>c.key).join(';');
    if(this.cover&&outline===this.outline)return this.cover;
    this.outline=outline;
    // One byte per 512 m page. Avoid a draw call or a mesh rebuild per
    // hole as groups of differently sized tiles finish out of order.
    const data=this.cover=new Uint8Array(width*((n-s)/512));
    for(const {x,y,size} of selected) {
      const r=size*.5;
      const a=(Math.max(w,x-r)-w)/512,b=(Math.min(e,x+r)-w)/512;
      for(let j=Math.max(s,y-r);j<Math.min(n,y+r);j+=512) {
        const offset=(j-s)/512*width;
        data.fill(255,offset+a,offset+b);
      }
    }
    return data;
  }
  draw():Batch[] {
    const start=performance.now();
    while(this.uploads.length) {
      const {job:{key,landmark},mesh}=this.uploads.shift()!;
      const batch=this.renderer.upload(mesh);
      batch.landmark=landmark;
      if(landmark)batch.motion=this.city.landmarks.find(m=>m.id===landmark)?.motion;
      this.resident.set(key,{batch,frame:this.version});
      this.gpuBytes+=batch.bytes;
      if(performance.now()-start>3) break;
    }
    this.pump();
    if(this.uploads.length)this.invalidate();
    const selected:Cell[]=[];
    this.refining=0;
    for(const cell of this.cells)if(!this.resolve(cell,selected))this.refining++;
    this.lastCells=selected;this.groundTiles=selected.length;
    const active=selected.map(cell=>this.uploaded(cell.key)!);
    const overview=this.refining?this.uploaded('overview'):undefined;
    this.overview=!!overview;
    if(overview){
      overview.cover=this.mask(selected);
      active.unshift(overview);
    }
    for(const cell of selected){
      const overlay=this.overlays.get(cell.key);
      if(!overlay)continue;
      const batch=this.uploaded(overlay);
      if(batch)active.push(batch);
    }
    for(const [key,alt] of this.models){
      const batch=this.uploaded(key)||this.uploaded(alt);
      if (batch) active.push(batch);
    }
    const target=(this.renderer.quality==='high'?310:112)*1024*1024;
    if (this.gpuBytes>target) {
      const entries=[...this.resident.entries()].sort((a,b)=>a[1].frame-b[1].frame);
      for(const [key,{frame,batch}] of entries) {
        if (this.gpuBytes<=target*.85) break;
        if(key==='overview'||frame===this.version||this.wanted.has(key)||this.pinned.has(key))continue;
        this.gpuBytes-=batch.bytes;
        this.resident.delete(key);
        batch.destroy();
      }
    }
    return active;
  }
  destroy(){
    this.dead=true;
    this.worker.terminate();
    for (const request of this.busy.values()) request.controller.abort();
    for (const {batch} of this.resident.values()) batch.destroy();
    this.resident.clear();this.busy.clear();this.messages.clear();this.uploads=[];this.queue=[];
  }
}
