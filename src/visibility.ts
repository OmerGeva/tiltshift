import type {Point,Vec3} from './types';
import type {PageMask} from './tiles/pages';

/** A small top-down height field for label visibility and picking. Built
 * once in the decoder. Does not read pixels back from the GPU during pan. */
export interface HeightField {
  x:number; y:number; width:number; height:number; step:number; top:number;
  values:Uint16Array<ArrayBuffer>;
  cover?:PageMask;
}

export function heights(vertices:ArrayBuffer,indices:Uint32Array,landmark:boolean):HeightField|undefined {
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
  for(let k=0;k<indices.length;k+=3) {
    const a=indices[k]*8,b=indices[k+1]*8,c=indices[k+2]*8;
    if((props[a+4]&255)<32)continue;
    const ax=(f[a]-x)/step-.5,ay=(f[a+1]-y)/step-.5;
    const bx=(f[b]-x)/step-.5,by=(f[b+1]-y)/step-.5;
    const cx=(f[c]-x)/step-.5,cy=(f[c+1]-y)/step-.5;
    const u=bx-ax,v=by-ay,p=cx-ax,q=cy-ay,area=u*q-v*p;
    if(Math.abs(area)<1e-5)continue;
    const x0=Math.ceil(Math.min(ax,bx,cx)),x1=Math.floor(Math.max(ax,bx,cx));
    const y0=Math.ceil(Math.min(ay,by,cy)),y1=Math.floor(Math.max(ay,by,cy));
    for(let j=y0;j<=y1;j++)for(let i=x0;i<=x1;i++){
      const s=((i-ax)*q-(j-ay)*p)/area;
      const t=(u*(j-ay)-v*(i-ax))/area;
      if(s<0||t<0||s+t>1)continue;
      const z=f[a+2]+s*(f[b+2]-f[a+2])+t*(f[c+2]-f[a+2]);
      const at=j*width+i;
      values[at]=Math.max(values[at],Math.round(z*10));
    }
  }
  return {x,y,width,height,step,top,values};
}

/** Parametric distance of the first non-empty cell on the line of sight.
 * Infinity means no obstruction. Heights are absolute metres. */
export function hit(g:HeightField,eye:Vec3,end:Vec3,tolerance=.5,offset?:Vec3):number {
  if(offset){
    const [x,y,z]=offset;
    return hit(g,[eye[0]-x,eye[1]-y,eye[2]-z],[end[0]-x,end[1]-y,end[2]-z],tolerance);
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
  for(;t<=last;t+=dt){
    const u=Math.floor((x+t*dx)/g.step),v=Math.floor((y+t*dy)/g.step);
    if(u<0||u>=g.width||v<0||v>=g.height)continue;
    const h=g.values[u+v*g.width];
    if(h && h*.1>eye[2]+dz*t+tolerance && !g.cover?.replaced(eye[0]+dx*t,eye[1]+dy*t))return t;
  }
  return Infinity;
}

export function inside(x:number,y:number, ring: Point[]) {
  let result=false;
  for (let i=0,j=ring.length-1; i<ring.length; j=i++) {
    const [xi,yi]=ring[i], [xj,yj]=ring[j];
    if ((yi>y)!==(yj>y) && x < (xj-xi)*(y-yi)/(yj-yi)+xi) result=!result;
  }
  return result;
}
