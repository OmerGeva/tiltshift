import type {Camera} from '../camera';
import type {Geometry} from '../mesh';
import type {PageMask} from '../tiles/pages';
import {neighbours} from './grove';

/** Where water is. The mirrored view costs as much as the city itself, so it
 * covers only the part of the screen in which water can show it. */
const RECORD=5,RUN=32,BOX=6,PAGE=512;
/** The reflection has faded this far above or below its plane. */
const REACH=4;
export interface Pool {
  water?:Float32Array;
  /** 512 metre squares of the city-wide overview with water, as x, y pairs. */
  pools?:Int32Array;
  groundIndices?:number;
  cover?:PageMask;
}
export type Window=[left:number,bottom:number,right:number,top:number];

/** Water records in runs of neighbours. A box is least x, y, z, then greatest. */
interface Basin {data:Float32Array;boxes:Float32Array}
const known=new WeakMap<Float32Array,Basin>();
function basin(water:Float32Array):Basin {
  let b=known.get(water);
  if(b)return b;
  const data=neighbours(water,RECORD),n=water.length/RECORD,boxes=new Float32Array(Math.ceil(n/RUN)*BOX);
  for(let i=0;i<n;i++){
    const at=i*RECORD,k=Math.floor(i/RUN)*BOX,x=data[at],y=data[at+1],z=data[at+2],r=data[at+3];
    if(i%RUN===0)boxes.set([Infinity,Infinity,Infinity,-Infinity,-Infinity,-Infinity],k);
    boxes[k]=Math.min(boxes[k],x-r);boxes[k+1]=Math.min(boxes[k+1],y-r);boxes[k+2]=Math.min(boxes[k+2],z);
    boxes[k+3]=Math.max(boxes[k+3],x+r);boxes[k+4]=Math.max(boxes[k+4],y+r);boxes[k+5]=Math.max(boxes[k+5],z);
  }
  known.set(water,b={data,boxes});
  return b;
}

/** Calls back for each water record that the camera's frustum may contain.
 * A run can be passed over by its box. */
export function eachPool(c:Camera,water:Float32Array,visit:(data:Float32Array,i:number)=>void,
  skip?:(boxes:Float32Array,k:number)=>boolean) {
  const {data,boxes}=basin(water),{planes}=c;
  runs:for(let k=0,at=0;k<boxes.length;k+=BOX,at+=RECORD*RUN){
    let whole=true;
    for(let j=0;j<6;j++){
      const p=planes[j],a=p[0],b=p[1],d=p[2];
      // A little slack, as the boxes are rounded to single precision.
      if(a*boxes[a>0?k+3:k]+b*boxes[b>0?k+4:k+1]+p[3]+Math.max(d*(boxes[d>0?k+5:k+2]+.32),0)<-1)continue runs;
      if(a*boxes[a>0?k:k+3]+b*boxes[b>0?k+1:k+4]+p[3]+Math.min(d*(boxes[d>0?k+2:k+5]+.32),0)<1)whole=false;
    }
    if(skip?.(boxes,k))continue;
    const end=Math.min(data.length,at+RECORD*RUN);
    for(let i=at;i<end;i+=RECORD){
      let seen=true;
      if(!whole){
        const x=data[i],y=data[i+1],r=data[i+3],top=data[i+2]+.32;
        for(let j=0;j<6;j++){
          const p=planes[j];
          if(p[0]*x+p[1]*y+p[3]+r*(Math.abs(p[0])+Math.abs(p[1]))+Math.max(p[2]*top,0)<0){seen=false;break;}
        }
      }
      if(seen)visit(data,i);
    }
  }
}

/** The pages of an overview mesh that hold water. */
export function pagesWithWater(mesh:Geometry):Int32Array|undefined {
  if(mesh.groundIndices===undefined)return;
  const f=new Float32Array(mesh.vertices),u=new Uint32Array(mesh.vertices),{indices:ix,compact}=mesh;
  const stride=compact?4:8,at=compact?3:4,seen=new Set<number>(),out:number[]=[];
  for(let i=0;i<ix.length;i+=3){
    const a=ix[i]*stride,b=ix[i+1]*stride,c=ix[i+2]*stride,kind=u[a+at]&127;
    if(kind!==1&&kind!==2&&kind!==13&&kind!==31)continue;
    const x1=Math.floor(Math.max(f[a],f[b],f[c])/PAGE),y1=Math.floor(Math.max(f[a+1],f[b+1],f[c+1])/PAGE);
    for(let y=Math.floor(Math.min(f[a+1],f[b+1],f[c+1])/PAGE);y<=y1;y++)
      for(let x=Math.floor(Math.min(f[a],f[b],f[c])/PAGE);x<=x1;x++){
        const key=(x+32768)*65536+y+32768;
        if(!seen.has(key)){seen.add(key);out.push(x*PAGE,y*PAGE);}
      }
  }
  return Int32Array.from(out);
}

/** The part of the screen, from -1 to 1, that holds water near a level. */
export function poolWindow(c:Camera,visible:Pool[],level:number):Window|undefined {
  const m=c.matrix,w:Window=[1,1,-1,-1];
  let full=false;
  // Grows the window, or only asks whether it already holds the rectangle.
  const holds=(x0:number,y0:number,x1:number,y1:number,z:number,grow:boolean)=>{
    for(let i=0;i<4;i++){
      const x=i&1?x1:x0,y=i&2?y1:y0,depth=m[3]*x+m[7]*y+m[11]*z+m[15];
      if(depth<c.near){
        // It passes under the eye. Its outline has no meaning on the screen.
        if(grow)full=true;
        return false;
      }
      const u=(m[0]*x+m[4]*y+m[8]*z+m[12])/depth,v=(m[1]*x+m[5]*y+m[9]*z+m[13])/depth;
      if(!grow){if(u<w[0]||v<w[1]||u>w[2]||v>w[3])return false;continue;}
      w[0]=Math.min(w[0],u);w[1]=Math.min(w[1],v);w[2]=Math.max(w[2],u);w[3]=Math.max(w[3],v);
    }
    return true;
  };
  const near=(z:number)=>Math.abs(z-level)<REACH+1;
  const add=(d:Float32Array,i:number)=>{
    const x=d[i],y=d[i+1],z=d[i+2],r=d[i+3];
    if(!full&&near(z))holds(x-r,y-r,x+r,y+r,z,true);
  };
  // Both ends of a box within the window mean that all between them are.
  const skip=(b:Float32Array,k:number)=>full||b[k+2]>level+REACH+1||b[k+5]<level-REACH-1||
    holds(b[k],b[k+1],b[k+3],b[k+4],b[k+2],false)&&holds(b[k],b[k+1],b[k+3],b[k+4],b[k+5],false);
  for(const {water} of visible)if(water&&!full)eachPool(c,water,add,skip);
  // The overview lies at the zero level, wherever no tile replaces it.
  if(Math.abs(level)<REACH+1){
    const cover=visible.find(b=>b.cover)?.cover;
    for(const {pools} of visible)if(pools)for(let i=0;i<pools.length&&!full;i+=2){
      const x=pools[i],y=pools[i+1];
      if(c.intersects(x+PAGE/2,y+PAGE/2,PAGE/2,.32)&&!cover?.occupied(x+PAGE/2,y+PAGE/2))holds(x,y,x+PAGE,y+PAGE,0,true);
    }
  }
  if(full||w[0]>w[2])return;
  // Ripples bend the image by up to .0037 and .0102 of its size. Leave room
  // for them and for a few texels of filtering.
  const mx=.0074+12/c.width,my=.0204+12/c.height;
  return [Math.max(-1,w[0]-mx),Math.max(-1,w[1]-my),Math.min(1,w[2]+mx),Math.min(1,w[3]+my)];
}

/** Clip planes of a window within the view, before those for near and far. */
export function windowPlanes(c:Camera,[x0,y0,x1,y1]:Window):number[][] {
  const m=c.matrix,side=(axis:number,at:number,sign:number)=>
    [0,4,8,12].map(j=>sign*(m[j+axis]-at*m[j+3]));
  return [side(0,x0,1),side(0,x1,-1),side(1,y0,1),side(1,y1,-1),...c.planes.slice(4)];
}
