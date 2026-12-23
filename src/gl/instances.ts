import type {Camera} from '../camera';
import type {Batch} from './renderer';
import type {Quality} from '../types';
import {Picker,WIDTH,type Sun} from './grove';

type GL=WebGL2RenderingContext;

// The GPU sees one tightly packed array for each shape, across all tiles.
// A tree in the next street does not need as many triangles as a tree under
// the camera. Clipped instances never enter the GPU buffer.
export class InstanceList {
  private data=new Float32Array(WIDTH*64);
  private buffer:WebGLBuffer;
  count=0;
  constructor(private gl:GL,readonly kind:number,readonly lod:number) {
    this.buffer=gl.createBuffer()!;
  }
  append(src:Float32Array<ArrayBuffer>,from:number,to:number){
    const k=this.count*WIDTH,size=k+to-from;
    if(size>this.data.length){
      const next=new Float32Array(Math.max(size,2*this.data.length));
      next.set(this.data.subarray(0,k));this.data=next;
    }
    // A short run costs less to copy than a view of it does to create.
    if(to-from>8*WIDTH)this.data.set(src.subarray(from,to),k);
    else for(let i=from,j=k;i<to;)this.data[j++]=src[i++];
    this.count=size/WIDTH;
  }
  bind(upload:boolean){
    const gl=this.gl;
    gl.bindBuffer(gl.ARRAY_BUFFER,this.buffer);
    if(upload)gl.bufferData(gl.ARRAY_BUFFER,this.data,gl.STREAM_DRAW,0,this.count*WIDTH);
    gl.enableVertexAttribArray(5);
    gl.vertexAttribPointer(5,4,gl.FLOAT,false,28,0);
    gl.vertexAttribDivisor(5,1);
    gl.enableVertexAttribArray(6);
    gl.vertexAttribPointer(6,3,gl.FLOAT,false,28,16);
    gl.vertexAttribDivisor(6,1);
  }
  destroy(){this.gl.deleteBuffer(this.buffer);}
}

export class Instances {
  private groups:InstanceList[]=[];
  private emit=(group:number,data:Float32Array<ArrayBuffer>,from:number,to:number)=>this.groups[group].append(data,from,to);
  private picker:Picker;
  constructor(gl:GL,quality:Quality){
    const high=quality==='high';
    this.picker=new Picker({threshold:high?15:quality==='low'?42:25,tiny:high?6.2:13.3,shadow:high?42:16});
    // Only the tree species need extra levels of detail.
    for(let i=0;i<11;i++)this.groups.push(new InstanceList(gl,i<8?i:i-8,i<8?0:1));
    this.groups.push(new InstanceList(gl,0,2));
    this.groups.push(new InstanceList(gl,0,3));
    this.groups.push(new InstanceList(gl,0,4));
  }
  /** Extra planes bound the part of the view that anyone will look at. */
  collect(c:Camera,items:Batch[],shadow?:Sun,extra?:number[][]) {
    const {groups,picker,emit}=this;
    for(const g of groups)g.count=0;
    if(!shadow)picker.aim(c);
    for(const batch of items)for(let type=0;type<batch.groves.length;type++){
      const grove=batch.groves[type];
      if(!grove)continue;
      const glow=type===7;
      if(shadow){
        if(glow||type>=3&&c.mpp>.55)continue;
        picker.shade(grove,type,batch.cover,shadow,emit);
      }else{
        if(!glow&&type>=3&&c.mpp>1.1)continue;
        // Light reaches past the lamp, into parts that the planes leave out.
        picker.view(c,grove,type,batch.cover,glow||type===4?undefined:extra,emit);
      }
    }
    return groups;
  }
  get lights(){return [this.groups[4],this.groups[7]];}
  destroy(){for(const g of this.groups)g.destroy();}
}
