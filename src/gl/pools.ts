import type {Camera} from '../camera';
import {neighbours} from './grove';

// Triangles of water as x, y, z, radius and area.
const RECORD=5,RUN=32,BOX=6;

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
export function eachPool(c:Camera,water:Float32Array,visit:(data:Float32Array,i:number)=>void) {
  const {data,boxes}=basin(water),{planes}=c;
  runs:for(let k=0,at=0;k<boxes.length;k+=BOX,at+=RECORD*RUN){
    let whole=true;
    for(let j=0;j<6;j++){
      const p=planes[j],a=p[0],b=p[1],d=p[2];
      // A little slack, as the boxes are rounded to single precision.
      if(a*boxes[a>0?k+3:k]+b*boxes[b>0?k+4:k+1]+p[3]+Math.max(d*(boxes[d>0?k+5:k+2]+.32),0)<-1)continue runs;
      if(a*boxes[a>0?k:k+3]+b*boxes[b>0?k+1:k+4]+p[3]+Math.min(d*(boxes[d>0?k+2:k+5]+.32),0)<1)whole=false;
    }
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
