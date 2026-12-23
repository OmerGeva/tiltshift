import type {Geometry} from '../mesh';

/** Split an opaque city tile into spatial runs on the decoder thread.
 * Sort only the index list. Each run gets the full extent of all three
 * corners of every member, including roofs extending out of the cell.
 * Keep long triangles separate so one river cannot enlarge a block. */
export const RECORD=8;
const SIDE=8,BINS=SIDE*SIDE+1;
const spread=(i:number)=>(i&1)|((i&2)<<1)|((i&4)<<2);
const axis=(v:number)=>spread(Math.min(SIDE-1,Math.max(0,Math.floor(v))));

export function cluster(mesh:Geometry,west:number,south:number,size:number) {
  const {indices:idx,vertices,compact}=mesh;
  if(idx.length<6144||mesh.paneIndices||mesh.groundIndices!==undefined)return;
  const f=new Float32Array(vertices),stride=compact?4:8;
  const group=new Uint8Array(idx.length/3);
  const offset=new Uint32Array(BINS);
  const data=new Float32Array(BINS*RECORD);
  const scale=SIDE/size,limit=1.45/scale;
  for(let k=0;k<data.length;k+=RECORD){
    data[k+2]=data[k+3]=data[k+4]=Infinity;
    data[k+5]=data[k+6]=data[k+7]=-Infinity;
  }
  for(let i=0;i<idx.length;i+=3) {
    const a=stride*idx[i],b=stride*idx[i+1],c=stride*idx[i+2];
    const x0=Math.min(f[a],f[b],f[c]),x1=Math.max(f[a],f[b],f[c]);
    const y0=Math.min(f[a+1],f[b+1],f[c+1]),y1=Math.max(f[a+1],f[b+1],f[c+1]);
    const bin=x1-x0>limit||y1-y0>limit?0:
      1+(axis(((x0+x1)*.5-west)*scale)|(axis(((y0+y1)*.5-south)*scale)<<1));
    group[i/3]=bin;
    const k=bin*RECORD;
    data[k+1]+=3;
    data[k+2]=Math.min(data[k+2],x0);
    data[k+3]=Math.min(data[k+3],y0);
    data[k+4]=Math.min(data[k+4],f[a+2],f[b+2],f[c+2]);
    data[k+5]=Math.max(data[k+5],x1);
    data[k+6]=Math.max(data[k+6],y1);
    data[k+7]=Math.max(data[k+7],f[a+2],f[b+2],f[c+2]);
  }
  let cursor=0,n=0;
  for(let b=0;b<BINS;b++) {
    const k=b*RECORD;
    if(!data[k+1])continue;
    data[k]=offset[b]=cursor;
    cursor+=data[k+1];
    if(n!==k)data.copyWithin(n,k,k+RECORD);
    n+=RECORD;
  }
  if(n<=RECORD)return;
  const sorted=new Uint32Array(idx.length);
  for(let i=0;i<idx.length;i+=3){
    const b=group[i/3],k=offset[b];
    sorted[k]=idx[i];sorted[k+1]=idx[i+1];sorted[k+2]=idx[i+2];
    offset[b]+=3;
  }
  mesh.indices=sorted;
  mesh.clusters=data.slice(0,n);
}

/** Remove vertices discarded during terrain clipping. Preserve all
 * position and shading bits, including the original absolute z value.
 * WebGL 2 reserves index 65535 for primitive restart. */
export function narrow(mesh:Geometry){
  const {indices,vertices,compact}=mesh;
  const stride=compact?4:8;
  const count=vertices.byteLength/(stride*4);
  if(count>=4096){
    const used=new Uint32Array(count);
    for(let i=0;i<indices.length;i++)used[indices[i]]=1;
    let n=0;
    for(let i=0;i<count;i++)n+=used[i];
    if(n<count*.97||n<=65535&&count>65535){
      const buffer=new Uint32Array(vertices);
      let dst=0;
      for(let i=0;i<count;i++){
        const keep=used[i];
        used[i]=dst;
        if(!keep)continue;
        if(i!==dst)for(let j=0;j<stride;j++)buffer[dst*stride+j]=buffer[i*stride+j];
        dst++;
      }
      // A discarded endpoint maps to the next live vertex. The end of
      // the last range can be one past the final vertex.
      const spans=mesh.field?.spans;
      if(spans)for(let i=4;i<spans.length;i+=6){
        spans[i]=used[spans[i]]??n;
        spans[i+1]=used[spans[i+1]]??n;
      }
      mesh.vertices=vertices.slice(0,n*stride*4);
      for(let i=0;i<indices.length;i++)indices[i]=used[indices[i]];
    }
  }
  if(mesh.vertices.byteLength<=65535*stride*4)mesh.indices=new Uint16Array(indices);
}
