import {RECORD} from '../tiles/clusters';

type GL=WebGL2RenderingContext;
export function clipPlanes(matrix:Float32Array){
  const planes:number[][]=[];
  for(let i=0;i<3;i++)for(const sign of [-1,1]){
    planes.push([0,4,8,12].map(j=>matrix[j+3]+sign*matrix[j+i]));
  }
  return planes;
}

function visible(a:Float32Array,k:number,planes:number[][]){
  for(let i=0;i<planes.length;i++){
    const p=planes[i];
    // The most positive corner must lie outside a single clipping
    // plane before we may reject the whole cluster.
    if(p[0]*a[k+(p[0]<0?2:5)]+p[1]*a[k+(p[1]<0?3:6)]+p[2]*a[k+(p[2]<0?4:7)]+p[3]<-.01)return false;
  }
  return true;
}

/** Concatenate adjacent runs. On GPUs without multi-draw, allow small
 * gaps through to trade a few invisible faces for fewer WebGL calls. */
export class Ranges {
  counts=new Int32Array(0);
  offsets=new Int32Array(0);
  length=0;
  indices=0;
  select(data:Float32Array,planes:number[][],width:number,join=0){
    if(this.counts.length<data.length/RECORD){
      this.counts=new Int32Array(data.length/RECORD);
      this.offsets=new Int32Array(this.counts.length);
    }
    let n=0,total=0,end=0;
    for(let k=0;k<data.length;k+=RECORD){
      if(!visible(data,k,planes))continue;
      const start=data[k],size=data[k+1],gap=start-end;
      if(n&&gap<=join){
        this.counts[n-1]+=gap+size;total+=gap;
      }else{
        this.offsets[n]=start*width;this.counts[n++]=size;
      }
      end=start+size;
      total+=size;
    }
    this.length=n;this.indices=total;
  }
  draw(gl:GL,multi:WEBGL_multi_draw|null,type:number){
    if(multi&&this.length>1){
      multi.multiDrawElementsWEBGL(gl.TRIANGLES,this.counts,0,type,this.offsets,0,this.length);
      return 1;
    }
    for(let i=0;i<this.length;i++)gl.drawElements(gl.TRIANGLES,this.counts[i],type,this.offsets[i]);
    return this.length;
  }
}
