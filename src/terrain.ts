export const outside=Symbol('unloaded elevation');
export interface Relief {
  /** Only the temporary decoder can see a partial grid. */
  window?:[number,number,number,number];
  width:number; height:number; x:number; y:number; step:number;
  values:Int16Array;
  detail?:{scale:number; offsets:Map<number,Int16Array>};
  /** Lots that each stand on level ground. The nearest one counts. */
  plots?:{x:number;y:number;level:number}[];
}

/** Level ground around one or more lots, in a single cell. */
export const level=(plots:NonNullable<Relief['plots']>):Relief=>
  ({width:2,height:2,x:-5e8,y:-5e8,step:1e9,values:new Int16Array(4),plots});

function plot(plots:NonNullable<Relief['plots']>,x:number,y:number) {
  let best=Infinity,height=0;
  for(const p of plots){
    const d=(p.x-x)**2+(p.y-y)**2;
    if(d<best){best=d;height=p.level;}
  }
  return height;
}

export async function readRelief(bytes:ArrayBuffer) {
  const raw=new Uint8Array(bytes)[0]===31?
    await new Response(new Response(bytes).body!.pipeThrough(new DecompressionStream('gzip'))).arrayBuffer():bytes;
  return parseRelief(raw);
}

export function parseRelief(raw:ArrayBuffer):Relief {
  const v=new DataView(raw);
  if (v.getUint32(0)!==0x42483031) throw Error('Unknown elevation grid');
  const step=v.getUint16(4,true),width=v.getUint16(6,true),height=v.getUint16(8,true);
  if (step<8||width<2||height<2||width*height>4000000) throw Error('Invalid elevation dimensions');
  const values=new Int16Array(width*height);
  let j=18,last=0;
  for (let i=0;i<values.length;i++) {
    if (i%width===0)last=0;
    let diff=v.getInt8(j++);
    if(diff===-128){diff=v.getInt16(j,true);j+=2;}
    values[i]=last+=diff;
  }
  const grid:Relief={step,width,height,x:v.getInt32(10,true),y:v.getInt32(14,true),values};
  if(j===v.byteLength)return grid;
  const scale=v.getUint16(j+4,true),count=v.getUint16(j+6,true);
  const size=(scale+1)**2;
  if(v.getUint32(j)!==0x42523031 || scale<2 || scale>32 || step%scale!==0 ||
     count*size>4_000_000 || j+8+count*(size*2+4)!==v.byteLength)throw Error('Invalid terrain patches');
  j+=8;
  const offsets=new Map<number,Int16Array>();
  for(let k=0;k<count;k++){
    const x=v.getUint16(j,true),y=v.getUint16(j+2,true);
    const key=y*width+x;
    if(x>=width-1 || y>=height-1 || offsets.has(key))throw Error('Invalid terrain cell');
    const data=new Int16Array(size);
    j+=4;
    for(let a=0;a<size;a++){
      if(a%(scale+1)===0)last=0;
      data[a]=last+=v.getInt16(j,true);
      j+=2;
    }
    offsets.set(key,data);
  }
  grid.detail={scale,offsets};
  return grid;
}

function plane(a:Int16Array,k:number,w:number,dx:number,dy:number) {
  return dx+dy<=1?(1-dx-dy)*a[k]+dx*a[k+1]+dy*a[k+w]:
    (dx+dy-1)*a[k+w+1]+(1-dx)*a[k+w]+(1-dy)*a[k+1];
}

function requireCell(window:NonNullable<Relief['window']>,x:number,y:number){
  const [w,s,e,n]=window;
  if(x<w||x>=e||y<s||y>=n)throw outside;
}

/** Split only this coarse cell at a finer interval. */
export function cellStep(g:Relief,x:number,y:number) {
  if(g.window)requireCell(g.window,x,y);
  if(!g.detail)return g.step;
  const i=Math.floor((x-g.x)/g.step),j=Math.floor((y-g.y)/g.step);
  return g.detail.offsets.has(j*g.width+i)?g.step/g.detail.scale:g.step;
}

/** The diagonal runs NW-SE. Use these same two planes when splitting surfaces. */
export function groundAt(g:Relief|undefined,x:number,y:number) {
  if(!g)return 0;
  if(g.plots)return plot(g.plots,x,y);
  if(g.window)requireCell(g.window,x,y);
  const u=Math.max(0,Math.min(g.width-1,(x-g.x)/g.step));
  const v=Math.max(0,Math.min(g.height-1,(y-g.y)/g.step));
  const i=Math.min(g.width-2,u|0),j=Math.min(g.height-2,v|0);
  const dx=u-i,dy=v-j,k=j*g.width+i,a=g.values;
  const height=.25*plane(a,k,g.width,dx,dy);
  const offset=g.detail?.offsets.get(k);
  if(!offset)return height;
  const n=g.detail!.scale,fx=dx*n,fy=dy*n;
  const ix=Math.min(n-1,fx|0),iy=Math.min(n-1,fy|0);
  return height+(.25/n)*plane(offset,iy*(n+1)+ix,n+1,fx-ix,fy-iy);
}

const coarse=new WeakMap<Relief,Relief>();
/** The whole-city layer spans several kilometres. Sampling at 256 m here
 * bounds the number of cuts in large water and forest polygons. */
export function overview(grid?:Relief) {
  if(!grid || grid.step>=256)return grid;
  const existing=coarse.get(grid);
  if(existing)return existing;
  const m=256/grid.step,w=(grid.width-1)/m+1,h=(grid.height-1)/m+1;
  if(!Number.isInteger(m)||!Number.isInteger(w)||!Number.isInteger(h))return grid;
  const values=new Int16Array(w*h);
  for(let y=0;y<h;y++)for(let x=0;x<w;x++)values[y*w+x]=grid.values[m*(y*grid.width+x)];
  const out={...grid,width:w,height:h,step:256,values,detail:undefined};
  coarse.set(grid,out);
  return out;
}
