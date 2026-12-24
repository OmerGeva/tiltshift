import {crownPixels,tinyPixels} from './trees';
import type {Camera} from '../camera';
import type {Batch} from './renderer';
import type {Quality} from '../types';
import {Picker,WIDTH,type Sun} from './grove';

type GL=WebGL2RenderingContext;

// Both cullers emit these indices. Each entry is a kind and detail level.
export const shapes=[[0,0],[1,0],[2,0],[3,0],[4,0],[5,0],[6,0],[7,0],[0,1],[1,1],[2,1],[0,2],[0,3],[0,4]] as const;
// Keep the camera-facing trees together, then the two-sided conifers,
// then solid objects. Compute once to avoid state changes between levels.
const pass=(i:number)=>shapes[i][0]===1?1:shapes[i][0]<3?0:2;
export const drawOrder=shapes.map((_,i)=>i).sort((a,b)=>pass(a)-pass(b));

// The GPU sees one tightly packed array for each shape, across all tiles.
// A tree in the next street does not need as many triangles as a tree under
// the camera. Clipped instances never enter the GPU buffer.
export class InstanceList {
  private data=new Float32Array(WIDTH*64);
  private buffer:WebGLBuffer;
  private configured=false;
  count=0;
  constructor(private gl:GL,readonly kind:number,readonly lod:number,private vao:WebGLVertexArrayObject) {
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
    gl.bindVertexArray(this.vao);
    if(upload||!this.configured)gl.bindBuffer(gl.ARRAY_BUFFER,this.buffer);
    if(upload)gl.bufferData(gl.ARRAY_BUFFER,this.data,gl.STREAM_DRAW,0,this.count*WIDTH);
    // bufferData replaces the storage, not the buffer or the VAO's
    // pointers. The camera and the shadow pass use the same layout.
    if(this.configured)return;
    this.configured=true;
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
  private groups:InstanceList[];
  private ordered:InstanceList[];
  private emit=(group:number,data:Float32Array<ArrayBuffer>,from:number,to:number)=>this.groups[group].append(data,from,to);
  private picker:Picker;
  constructor(gl:GL,quality:Quality,objects:Batch[][],glow:WebGLVertexArrayObject){
    const high=quality==='high';
    this.picker=new Picker({threshold:crownPixels(quality),tiny:tinyPixels(quality),shadow:high?42:16});
    // Street lights draw their halos with the same buffer as the pole.
    // Only free-standing lights (kind 7) need a separate vertex array.
    this.groups=shapes.map(([kind,lod])=>new InstanceList(gl,kind,lod,kind===7?glow:objects[lod][kind].vao));
    this.ordered=drawOrder.map(i=>this.groups[i]);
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
    return this.ordered;
  }
  get lights(){return [this.groups[4],this.groups[7]];}
  destroy(){for(const g of this.groups)g.destroy();}
}
