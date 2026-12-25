import type {Point,Vec3} from './types';
import type {PageMask} from './tiles/pages';

/** A small top-down height field for label visibility and picking. Built
 * once in the decoder. Does not read pixels back from the GPU during pan. */
export interface HeightField {
  tip?:Vec3; shelves?:Vec3[][];
  x:number; y:number; width:number; height:number; step:number; top:number;
  values:Uint16Array<ArrayBuffer>;
  /** Detailed survey only. A nonzero cell owns a 1-based record in spans.
   * Each record holds anchor x/y, seed, highest z and [first,end) vertices. */
  owners?:Uint16Array<ArrayBuffer>;
  spans?:Float32Array<ArrayBuffer>;
  cover?:PageMask;
}

const BLOCK=8;
const summits=new WeakMap<HeightField,Uint16Array>();
/** The highest value of each block of cells, so a sight line can cross the
 * air above low roofs in one step. */
function peaks(g:HeightField) {
  let p=summits.get(g);
  if(p)return p;
  const w=Math.ceil(g.width/BLOCK);
  p=new Uint16Array(w*Math.ceil(g.height/BLOCK));
  for(let v=0,i=0;v<g.height;v++)for(let u=0;u<g.width;u++,i++){
    const at=(v>>3)*w+(u>>3);
    if(g.values[i]>p[at])p[at]=g.values[i];
  }
  summits.set(g,p);
  return p;
}

export function heights(vertices:ArrayBuffer,indices:Uint32Array,landmark:boolean,spans?:Float32Array<ArrayBuffer>):HeightField|undefined {
  const f=new Float32Array(vertices);
  const props=new Uint32Array(vertices);
  let x=Infinity,y=Infinity,r=-Infinity,t=-Infinity,top=-Infinity;
  for(let i=0;i<f.length;i+=8) {
    if((props[i+4]&255)<32 || (props[i+4]&255)===111)continue;
    x=Math.min(x,f[i]);r=Math.max(r,f[i]);
    y=Math.min(y,f[i+1]);t=Math.max(t,f[i+1]);
    top=Math.max(top,f[i+2]);
  }
  if(!Number.isFinite(top))return;
  const step=Math.max(landmark?.55:3.5,Math.max(r-x,t-y)/196);
  const width=1+Math.floor((r-x)/step),height=1+Math.floor((t-y)/step);
  const values=new Uint16Array(width*height);
  const owners=spans?new Uint16Array(width*height):undefined;
  // Before spatial sorting, each building occupies a run of vertices.
  // Wall triangles have zero projected area. Each sampled roof cell
  // identifies its entire building, including setbacks and courtyards.
  let record=0;
  for(let k=0;k<indices.length;k+=3) {
    const a=indices[k]*8,b=indices[k+1]*8,c=indices[k+2]*8;
    if((props[a+4]&255)<32)continue;
    const ax=(f[a]-x)/step-.5,ay=(f[a+1]-y)/step-.5;
    const bx=(f[b]-x)/step-.5,by=(f[b+1]-y)/step-.5;
    const cx=(f[c]-x)/step-.5,cy=(f[c+1]-y)/step-.5;
    const u=bx-ax,v=by-ay,p=cx-ax,q=cy-ay,area=u*q-v*p;
    if(Math.abs(area)<1e-5)continue;
    let owner=0;
    if(spans){
      while(record<spans.length&&indices[k]>=spans[record+5])record+=6;
      if(record<spans.length&&indices[k]>=spans[record+4])owner=1+record/6;
    }
    const x0=Math.ceil(Math.min(ax,bx,cx)),x1=Math.floor(Math.max(ax,bx,cx));
    const y0=Math.ceil(Math.min(ay,by,cy)),y1=Math.floor(Math.max(ay,by,cy));
    for(let j=y0;j<=y1;j++)for(let i=x0;i<=x1;i++){
      const s=((i-ax)*q-(j-ay)*p)/area;
      const t=(u*(j-ay)-v*(i-ax))/area;
      if(s<0||t<0||s+t>1)continue;
      const z=f[a+2]+s*(f[b+2]-f[a+2])+t*(f[c+2]-f[a+2]);
      const at=j*width+i;
      const level=Math.round(z*10);
      if(level>values[at]){
        values[at]=level;
        if(owners)owners[at]=owner;
      }
    }
  }
  return {x,y,width,height,step,top,values,owners,spans};
}

/** Parametric distance of the first non-empty cell on the line of sight.
 * Infinity means no obstruction. Heights are absolute metres. */
export function hit(g:HeightField,eye:Vec3,end:Vec3,tolerance=.5,offset?:Vec3,cell?:{index:number}):number {
  if(offset){
    const [x,y,z]=offset;
    return hit(g,[eye[0]-x,eye[1]-y,eye[2]-z],[end[0]-x,end[1]-y,end[2]-z],tolerance,undefined,cell);
  }
  const dx=end[0]-eye[0],dy=end[1]-eye[1],dz=end[2]-eye[2];
  const x=eye[0]-g.x,y=eye[1]-g.y;
  if(Math.min(eye[2],end[2])>g.top+tolerance)return Infinity;
  const tx=-x/(dx||1e-9),ty=-y/(dy||1e-9);
  const ux=(g.width*g.step-x)/(dx||1e-9),uy=(g.height*g.step-y)/(dy||1e-9);
  let t=Math.max(0,Math.min(tx,ux),Math.min(ty,uy));
  const last=Math.min(1,Math.max(tx,ux),Math.max(ty,uy));
  if(dz<0)t=Math.max(t,(g.top-eye[2])/dz);
  if(t>last)return Infinity;
  const dt=g.step*.62/Math.max(1,Math.abs(dx),Math.abs(dy));
  const top=peaks(g),wide=Math.ceil(g.width/BLOCK),side=g.step*BLOCK;
  let block=-1;
  for(;t<=last;t+=dt){
    const u=Math.floor((x+t*dx)/g.step),v=Math.floor((y+t*dy)/g.step);
    if(u<0||u>=g.width||v<0||v>=g.height)continue;
    const at=(v>>3)*wide+(u>>3);
    if(at!==block){
      block=at;
      // Where the line leaves this block, and its lowest point until then.
      const ex=dx>0?((u>>3)+1)*side:(u>>3)*side,ey=dy>0?((v>>3)+1)*side:(v>>3)*side;
      const out=Math.min(last,dx?(ex-x)/dx:Infinity,dy?(ey-y)/dy:Infinity);
      const low=eye[2]+dz*(dz<0?Math.max(t,out):t);
      if(top[at]*.1<=low+tolerance){
        // Stay on the same samples. The last one inside is stepped over next.
        t+=Math.max(0,Math.floor((out-t)/dt))*dt;
        continue;
      }
    }
    const h=g.values[u+v*g.width];
    if(h && h*.1>eye[2]+dz*t+tolerance && !g.cover?.replaced(eye[0]+dx*t,eye[1]+dy*t)){
      if(cell)cell.index=u+v*g.width;
      return t;
    }
  }
  return Infinity;
}

/** Whether a roof covers this point. A ray that comes almost straight down
 * can step past the few samples it crosses, so test the one above it. */
export function covered(g:HeightField,x:number,y:number,z:number,offset?:Vec3):boolean {
  if(offset){x-=offset[0];y-=offset[1];z-=offset[2];}
  const u=Math.floor((x-g.x)/g.step),v=Math.floor((y-g.y)/g.step);
  return u>=0&&u<g.width&&v>=0&&v<g.height&&g.values[u+v*g.width]*.1>z+1&&!g.cover?.replaced(x,y);
}

export function inside(x:number,y:number, ring: Point[]) {
  let result=false;
  for (let i=0,j=ring.length-1; i<ring.length; j=i++) {
    const [xi,yi]=ring[i], [xj,yj]=ring[j];
    if ((yi>y)!==(yj>y) && x < (xj-xi)*(y-yi)/(yj-yi)+xi) result=!result;
  }
  return result;
}
