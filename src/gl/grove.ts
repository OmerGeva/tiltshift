import type {Camera} from '../camera';
import type {PageMask} from '../tiles/pages';
import type {Vec3} from '../types';

/** Trees and street furniture of a tile, in runs of near neighbours. A run
 * that lies inside the view at one level of detail is copied whole, and one
 * outside is skipped, so a frame seldom looks at a single tree. */
export const WIDTH=7;
const RUN=64,BOX=8,GLOW=7,LAMP=4,PAGE=512;
export interface Grove {
  readonly data:Float32Array<ArrayBuffer>;
  /** Per run: the least x, y, z and size, then the greatest. */
  readonly boxes:Float32Array;
}
const spread=(n:number)=>{
  n=(n|n<<4)&0x0f0f;n=(n|n<<2)&0x3333;
  return (n|n<<1)&0x5555;
};
/** Records that begin with x and y, reordered so that neighbours are close
 * in memory (Morton order over their extent). */
export function neighbours(src:Float32Array,width:number):Float32Array<ArrayBuffer> {
  const count=src.length/width,order=new Float64Array(count),data=new Float32Array(src.length);
  let x0=Infinity,y0=Infinity,x1=-Infinity,y1=-Infinity;
  for(let i=0;i<src.length;i+=width){
    x0=Math.min(x0,src[i]);x1=Math.max(x1,src[i]);
    y0=Math.min(y0,src[i+1]);y1=Math.max(y1,src[i+1]);
  }
  const scale=255/Math.max(1e-6,x1-x0,y1-y0);
  for(let i=0;i<count;i++){
    const x=(src[i*width]-x0)*scale|0,y=(src[i*width+1]-y0)*scale|0;
    order[i]=(spread(x)|spread(y)<<1)*2**32+i;
  }
  order.sort();
  for(let i=0;i<count;i++){
    const from=order[i]%2**32*width;
    for(let j=0;j<width;j++)data[i*width+j]=src[from+j];
  }
  return data;
}

export function grove(src:Float32Array<ArrayBuffer>,kind:number):Grove {
  const count=src.length/WIDTH,glow=kind===GLOW,zi=glow?2:6,hi=glow?3:2;
  let data=src;
  // Lights add up in the order they come, to within rounding. Keep theirs.
  if(count>RUN&&!glow&&kind!==LAMP){
    data=neighbours(src,WIDTH);
  }
  const boxes=new Float32Array(Math.ceil(count/RUN)*BOX);
  for(let i=0,k=0;i<count;i+=RUN,k+=BOX){
    boxes.fill(Infinity,k,k+4);boxes.fill(-Infinity,k+4,k+8);
    for(let at=i*WIDTH;at<Math.min(count,i+RUN)*WIDTH;at+=WIDTH){
      const v=[data[at],data[at+1],data[at+zi],Math.abs(data[at+hi])];
      for(let j=0;j<4;j++){
        boxes[k+j]=Math.min(boxes[k+j],v[j]);
        boxes[k+4+j]=Math.max(boxes[k+4+j],v[j]);
      }
    }
  }
  return {data,boxes};
}

export interface Sun {pivot:Vec3;radius:number}
export interface Limits {
  /** Sizes in pixels under which trees lose detail. */
  threshold:number;tiny:number;
  /** How large a tree's shadow is next to the map before it needs detail. */
  shadow:number;
}
type Emit=(group:number,data:Float32Array<ArrayBuffer>,from:number,to:number)=>void;

/** Group of a shape at a size on screen, or -1 when it is too small. */
function level(kind:number,px:number,{threshold,tiny}:Limits) {
  if(px<1.4||kind===3&&px<4)return -1;
  if(kind>=3||px>=threshold)return kind;
  if(kind===2)return 10;
  // A single pair of triangles serves both tiny broadleaves and conifers.
  if(px<tiny||kind===1&&px<11)return 13;
  return px<11?11:kind+8;
}

/** Emits runs of the instances that a camera or the sun can see. */
export class Picker {
  // Six half spaces: a*x+b*y+c*z+d+pad>=0 for all that is in view.
  private sides=new Float64Array(24);
  constructor(private limits:Limits) {}
  aim(c:Camera) {
    const {right:r,up:u,forward:f,eye:e}=c,{sides}=this;
    const wx=c.width/(2*c.focal),wy=c.height/(2*c.focal);
    const set=(i:number,x:number,y:number,z:number,d:number)=>{
      sides[i]=x;sides[i+1]=y;sides[i+2]=z;sides[i+3]=d-(x*e[0]+y*e[1]+z*e[2]);
    };
    set(0,f[0],f[1],f[2],-c.near);
    set(4,-f[0],-f[1],-f[2],c.far);
    set(8,wx*f[0]-r[0],wx*f[1]-r[1],wx*f[2],0);
    set(12,wx*f[0]+r[0],wx*f[1]+r[1],wx*f[2],0);
    set(16,wy*f[0]-u[0],wy*f[1]-u[1],wy*f[2]-u[2],0);
    set(20,wy*f[0]+u[0],wy*f[1]+u[1],wy*f[2]+u[2],0);
  }

  /** Call aim() first. Extra planes may drop what is certainly outside. */
  view(c:Camera,{data,boxes}:Grove,kind:number,cover:PageMask|undefined,extra:number[][]|undefined,emit:Emit) {
    const {sides:s,limits}=this,glow=kind===GLOW,lift=glow?0:.53,k=glow?1.25:kind===LAMP?2.1:.92;
    const zi=glow?2:6,hi=glow?3:2;
    const f0=c.forward[0],f1=c.forward[1],f2=c.forward[2];
    const reach=f0*c.eye[0]+f1*c.eye[1]+f2*c.eye[2];
    let group=-1,start=0,end=0;
    const run=(g:number,from:number,to:number)=>{
      if(g===group&&from===end){end=to;return;}
      if(group>=0)emit(group,data,start,end);
      group=g;start=from;end=to;
    };
    for(let b=0,at=0;b<boxes.length;b+=BOX,at+=RUN*WIDTH){
      const to=Math.min(data.length,at+RUN*WIDTH);
      const x0=boxes[b],y0=boxes[b+1],h0=boxes[b+3],x1=boxes[b+4],y1=boxes[b+5],h1=boxes[b+7];
      const z0=boxes[b+2]+lift*h0,z1=boxes[b+6]+lift*h1;
      let inside=true,out=false,near=0,far=0;
      for(let i=0;i<24;i+=4){
        const x=s[i],y=s[i+1],z=s[i+2],d=s[i+3];
        const lo=(x>0?x*x0:x*x1)+(y>0?y*y0:y*y1)+(z>0?z*z0:z*z1)+d;
        const hi=(x>0?x*x1:x*x0)+(y>0?y*y1:y*y0)+(z>0?z*z1:z*z0)+d;
        if(!i){near=lo+c.near;far=hi+c.near;}
        // Close calls go to the exact test below.
        if(hi+k*h1<-.05){out=true;break;}
        if(lo+k*h0<.05)inside=false;
      }
      if(out||extra&&outside(extra,x0,y0,boxes[b+2],x1,y1,boxes[b+6],1.4*h1))continue;
      if(cover){
        const old=cover.replaced(x0,y0);
        if(x1-x0<PAGE&&y1-y0<PAGE&&old===cover.replaced(x1,y0)&&old===cover.replaced(x0,y1)&&old===cover.replaced(x1,y1)){
          if(old)continue;
        }else inside=false;
      }
      const small=level(kind,.9999*h0*c.focal/Math.max(far,c.near),limits);
      const large=level(kind,1.0001*h1*c.focal/Math.max(near,c.near),limits);
      if(small===large){
        if(small<0)continue;
        if(inside){run(small,at,to);continue;}
      }
      for(let i=at;i<to;i+=WIDTH){
        const x=data[i],y=data[i+1],h=Math.abs(data[i+hi]),z=data[i+zi]+lift*h,pad=k*h;
        let seen=true;
        for(let j=0;j<24;j+=4)if(s[j]*x+s[j+1]*y+s[j+2]*z+s[j+3]+pad<0){seen=false;break;}
        if(!seen||cover?.replaced(x,y))continue;
        const g=level(kind,h*c.focal/Math.max(f0*x+f1*y+f2*z-reach,c.near),limits);
        if(g>=0)run(g,i,i+WIDTH);
      }
    }
    if(group>=0)emit(group,data,start,end);
  }

  /** Shadow detail follows the light's footprint. It remains fixed within a
   * cached shadow cell through any pan or zoom. */
  shade({data,boxes}:Grove,kind:number,cover:PageMask|undefined,{pivot:[px,py],radius}:Sun,emit:Emit) {
    const coarse=kind<2?12:kind+8,scale=this.limits.shadow;
    let group=-1,start=0,end=0;
    const run=(g:number,from:number,to:number)=>{
      if(g===group&&from===end){end=to;return;}
      if(group>=0)emit(group,data,start,end);
      group=g;start=from;end=to;
    };
    for(let b=0,at=0;b<boxes.length;b+=BOX,at+=RUN*WIDTH){
      const to=Math.min(data.length,at+RUN*WIDTH),reach=radius+boxes[b+7]+.05;
      if(boxes[b]-px>reach||px-boxes[b+4]>reach||boxes[b+1]-py>reach||py-boxes[b+5]>reach)continue;
      for(let i=at;i<to;i+=WIDTH){
        const x=data[i],y=data[i+1],h=Math.abs(data[i+2]);
        if(Math.abs(x-px)>radius+h||Math.abs(y-py)>radius+h||cover?.replaced(x,y))continue;
        run(kind>=3||h*scale>radius?kind:coarse,i,i+WIDTH);
      }
    }
    if(group>=0)emit(group,data,start,end);
  }
}

function outside(planes:number[][],x0:number,y0:number,z0:number,x1:number,y1:number,z1:number,pad:number) {
  for(const [a,b,c,d] of planes)
    if(a*(a>0?x1:x0)+b*(b>0?y1:y0)+c*(c>0?z1:z0)+d+pad*(Math.abs(a)+Math.abs(b)+Math.abs(c))<0)return true;
  return false;
}
