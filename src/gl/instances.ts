import type {Camera} from '../camera';
import type {Batch} from './renderer';
import type {Quality,Vec3} from '../types';

type GL=WebGL2RenderingContext;

// The GPU sees one tightly packed array for each shape, across all tiles.
// A tree in the next street does not need as many triangles as a tree under
// the camera. Clipped instances never enter the GPU buffer.
export class InstanceList {
  private data=new Float32Array(7*64);
  private buffer:WebGLBuffer;
  count=0;
  constructor(private gl:GL,readonly kind:number,readonly lod:number) {
    this.buffer=gl.createBuffer()!;
  }
  push(src:Float32Array,i:number){
    const k=this.count++*7;
    if(k===this.data.length){
      const next=new Float32Array(2*k);
      next.set(this.data);this.data=next;
    }
    for(let j=0;j<7;j++)this.data[k+j]=src[i+j];
  }
  bind(upload:boolean){
    const gl=this.gl;
    gl.bindBuffer(gl.ARRAY_BUFFER,this.buffer);
    if(upload)gl.bufferData(gl.ARRAY_BUFFER,this.data,gl.STREAM_DRAW,0,this.count*7);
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
  constructor(gl:GL,private quality:Quality){
    // Only the tree species need extra levels of detail.
    for(let i=0;i<11;i++)this.groups.push(new InstanceList(gl,i<8?i:i-8,i<8?0:1));
    this.groups.push(new InstanceList(gl,0,2));
    this.groups.push(new InstanceList(gl,0,3));
    this.groups.push(new InstanceList(gl,0,4));
  }
  collect(c:Camera,items:Batch[],shadow?:{pivot:Vec3; radius:number}) {
    for(const g of this.groups)g.count=0;
    const groups=this.groups;
    const threshold=this.quality==='high'?15:this.quality==='low'?42:25;
    const {right:r,up:u,eye:e,focal}=c;
    const wx=c.width/(2*focal),wy=c.height/(2*focal);
    for(const batch of items)for(let type=0;type<batch.instances.length;type++){
      const src=batch.instances[type];
      if (!src.length)continue;
      const glow=type===7;
      if(shadow && (glow||type>=3 && c.mpp>.55))continue;
      if(!glow && type>=3 && c.mpp>1.1)continue;
      for(let i=0;i<src.length;i+=7) {
        const x=src[i],y=src[i+1],z=src[i+(glow?2:6)],h=Math.abs(src[i+(glow?3:2)]);
        if(batch.cover?.replaced(x,y))continue;
        let px=0;
        if(shadow){
          if(Math.abs(x-shadow.pivot[0])>shadow.radius+h ||
             Math.abs(y-shadow.pivot[1])>shadow.radius+h)continue;
          px=h/c.mpp;
        } else {
          const cz=z+(glow?0:h*.53);
          const depth=c.depth(x,y,cz);
          const pad=glow?h*1.25:type===4?h*2.1:h*.92;
          if (depth+pad<c.near || depth-pad>c.far ||
              Math.abs((x-e[0])*r[0]+(y-e[1])*r[1])>wx*depth+pad ||
              Math.abs((x-e[0])*u[0]+(y-e[1])*u[1]+(cz-e[2])*u[2])>wy*depth+pad) continue;
          px=h*focal/Math.max(depth,c.near);
          if(px<1.4 || (type===3&&px<4))continue;
        }
        // Shadow detail follows the light's footprint. It remains fixed
        // within a cached shadow cell through any pan or zoom.
        if(shadow&&type<3){
          const radius=shadow.radius;
          const full=h*(this.quality==='high'?42:16)>radius;
          groups[full?type:type===0?12:type+8].push(src,i);
          continue;
        }
        const group=type>=3 || px>=threshold ? type : type ? type+8 :
          px<(this.quality==='high'?6.2:13.3)?13:px<11?11:8;
        groups[group].push(src,i);
      }
    }
    return groups;
  }
  get lights(){return [this.groups[4],this.groups[7]];}
  destroy(){for(const g of this.groups)g.destroy();}
}
