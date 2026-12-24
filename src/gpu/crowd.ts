import {drawOrder,shapes as groups} from '../gl/instances';
import {crownPixels,tinyPixels} from '../gl/trees';
import type {Camera} from '../camera';
import type {Geometry} from '../mesh';
import {objectMesh} from '../objects';
import type {Quality,Vec3} from '../types';
import type {MeshBatch} from './batch';
import {Block,bufferOf} from './device';
import {INSTANCE} from './programs';

/** Street lamps and other lights are also drawn as glows, from the same instances. */
const LAMPS=4,GLOWS=7,ARGS=5,LIGHT_ARGS=4;
const LIGHTS=groups.length*ARGS;
export const TYPES=8;
/** Words before the instances of a batch: where each type ends, and its page level. */
export const HEADER=TYPES+1;
export const UNPAGED=255;

const view=new Block({right:'vec3f',up:'vec3f',forward:'vec3f',eye:'vec3f',pivot:'vec3f',bounds:'vec4f',extent:'vec2f',
  near:'f32',far:'f32',focal:'f32',threshold:'f32',tiny:'f32',mpp:'f32',radius:'f32',shadow:'bool',high:'bool'});

const code=`
${view.wgsl}
struct Placed{v:array<f32,7>}
@group(0) @binding(0) var<uniform> view:Uniforms;
@group(0) @binding(1) var<storage,read_write> args:array<atomic<u32>>;
@group(0) @binding(2) var<storage,read_write> visible:array<Placed>;
@group(0) @binding(3) var<uniform> bases:array<vec4u,4>;
@group(0) @binding(4) var pages:texture_2d<f32>;
@group(1) @binding(0) var<storage,read> source:array<u32>;
fn replaced(p:vec2f,level:u32)->bool{
  let b=view.bounds;
  if(level==${UNPAGED}u||p.x<b.x||p.y<b.y||p.x>=b.z||p.y>=b.w){return false;}
  return textureLoad(pages,vec2u((p-b.xy)/512.),0).r*255.>f32(level)+.5;
}
@compute @workgroup_size(64) fn cull(@builtin(global_invocation_id) id:vec3u){
  let i=id.x;
  if(i>=source[${TYPES-1}]){return;}
  var kind=0u;
  while(i>=source[kind]){kind++;}
  let at=${HEADER}u+i*7u;
  var item:Placed;
  for(var k=0u;k<7u;k++){item.v[k]=bitcast<f32>(source[at+k]);}
  let glow=kind==${GLOWS}u;
  let prop=kind>=3u&&!glow;
  if(view.shadow!=0u&&(glow||(prop&&view.mpp>.55))){return;}
  if(prop&&view.mpp>1.1){return;}
  let p=vec2f(item.v[0],item.v[1]);
  let z=select(item.v[6],item.v[2],glow);
  let h=abs(select(item.v[2],item.v[3],glow));
  if(replaced(p,source[${TYPES}])){return;}
  var group=kind;
  if(view.shadow!=0u){
    if(any(abs(p-view.pivot.xy)>vec2f(view.radius+h))){return;}
    // Shadow detail follows the light's footprint. It remains fixed
    // within a cached shadow cell through any pan or zoom.
    if(kind<3u&&h*select(16.,42.,view.high!=0u)<=view.radius){group=select(kind+8u,12u,kind<2u);}
  }else{
    let cz=z+select(h*.53,0.,glow);
    let d=vec3f(p,cz)-view.eye;
    let depth=dot(d,view.forward);
    let pad=h*select(select(.92,2.1,kind==${LAMPS}u),1.25,glow);
    if(depth+pad<view.near||depth-pad>view.far||abs(dot(d,view.right))>view.extent.x*depth+pad||
      abs(dot(d,view.up))>view.extent.y*depth+pad){return;}
    let px=h*view.focal/max(depth,view.near);
    if(px<1.4||(kind==3u&&px<4.)){return;}
    if(kind<3u&&px<view.threshold){
      group=select(kind+8u,11u,px<11.);
      if(px<view.tiny||(kind==1u&&px<11.)){group=13u;}
      if(kind==2u){group=10u;}
    }
  }
  let slot=atomicAdd(&args[group*${ARGS}u+1u],1u);
  visible[bases[group/4u][group%4u]+slot]=item;
  if(group==${LAMPS}u||group==${GLOWS}u){atomicAdd(&args[${LIGHTS}u+select(0u,${LIGHT_ARGS}u,group==${GLOWS}u)+1u],1u);}
}`;

export interface Shadow {pivot:Vec3;radius:number}

/** The small shapes that stand on the map, each once, in one vertex buffer. */
class Shapes {
  readonly vertices:GPUBuffer;
  readonly indices:GPUBuffer;
  readonly draws:{count:number;first:number;base:number}[];
  constructor(device:GPUDevice) {
    const meshes=groups.map(([kind,lod])=>kind===GLOWS?undefined:objectMesh(kind,lod));
    let vertex=0,index=0;
    this.draws=meshes.map(m=>{
      const draw={count:m?.indices.length??0,first:index,base:vertex};
      vertex+=(m?.vertices.byteLength??0)/32;index+=draw.count;
      return draw;
    });
    const vertices=new Uint8Array(vertex*32),indices=new Uint32Array(index);
    meshes.forEach((m,i)=>{
      if(!m)return;
      vertices.set(new Uint8Array(m.vertices),this.draws[i].base*32);
      indices.set(m.indices,this.draws[i].first);
    });
    this.vertices=bufferOf(device,vertices,GPUBufferUsage.VERTEX);
    this.indices=bufferOf(device,indices,GPUBufferUsage.INDEX);
  }
  destroy(){this.vertices.destroy();this.indices.destroy();}
}

/** Selects trees, street furniture and lights on the GPU. A frame costs the
 * same few calls for a park and for an empty square. */
export class Crowds {
  readonly shapes:Shapes;
  readonly batchLayout:GPUBindGroupLayout;
  readonly viewLayout:GPUBindGroupLayout;
  readonly pipeline:Promise<void>;
  compute?:GPUComputePipeline;
  constructor(readonly device:GPUDevice) {
    this.shapes=new Shapes(device);
    const visibility=GPUShaderStage.COMPUTE;
    this.batchLayout=device.createBindGroupLayout({entries:[{binding:0,visibility,buffer:{type:'read-only-storage'}}]});
    this.viewLayout=device.createBindGroupLayout({entries:[
      {binding:0,visibility,buffer:{}},{binding:1,visibility,buffer:{type:'storage'}},
      {binding:2,visibility,buffer:{type:'storage'}},{binding:3,visibility,buffer:{}},
      {binding:4,visibility,texture:{}}]});
    this.pipeline=device.createComputePipelineAsync({label:'cull',
      layout:device.createPipelineLayout({bindGroupLayouts:[this.viewLayout,this.batchLayout]}),
      compute:{module:device.createShaderModule({label:'cull',code})}}).then(p=>{this.compute=p;});
  }
  /** The storage buffer of a batch, in the layout that the shader reads. */
  upload(mesh:Geometry) {
    let count=0;
    const header=new Uint32Array(HEADER);
    for(let i=0;i<TYPES;i++){count+=(mesh.instances[i]?.length??0)/7;header[i]=count;}
    if(!count)return;
    header[TYPES]=UNPAGED;
    const data=new Float32Array(HEADER+count*7);
    new Uint32Array(data.buffer).set(header);
    let at=HEADER;
    for(const list of mesh.instances){data.set(list,at);at+=list.length;}
    const buffer=bufferOf(this.device,data,GPUBufferUsage.STORAGE|GPUBufferUsage.COPY_DST);
    return {buffer,count,group:this.device.createBindGroup({layout:this.batchLayout,entries:[{binding:0,resource:{buffer}}]})};
  }
  destroy(){this.shapes.destroy();}
}

/** The instances that one camera or the sun can see. */
export class Crowd {
  private uniforms:GPUBuffer;
  private bases:GPUBuffer;
  private args:GPUBuffer;
  private visible?:GPUBuffer;
  private group?:GPUBindGroup;
  private pages?:GPUTexture;
  private capacity=0;
  private totals='';
  private offsets:number[]=[];
  private present:boolean[]=[];
  private template=new Uint32Array(LIGHTS+2*LIGHT_ARGS);
  constructor(private crowds:Crowds,private quality:Quality,private release:(b:GPUBuffer)=>void) {
    const {device}=crowds;
    const uniform=(size:number)=>device.createBuffer({size,usage:GPUBufferUsage.UNIFORM|GPUBufferUsage.COPY_DST});
    this.uniforms=uniform(view.bytes);this.bases=uniform(64);
    this.args=device.createBuffer({size:this.template.byteLength,
      usage:GPUBufferUsage.STORAGE|GPUBufferUsage.INDIRECT|GPUBufferUsage.COPY_DST});
    crowds.shapes.draws.forEach(({count,first,base},i)=>this.template.set([count,0,first,base,0],i*ARGS));
    this.template.set([4,0,0,0],LIGHTS);this.template.set([4,0,0,0],LIGHTS+LIGHT_ARGS);
  }
  private reserve(batches:MeshBatch[],pages:GPUTexture,shadow:boolean) {
    const {device,viewLayout}=this.crowds;
    const counts=new Array<number>(TYPES).fill(0);
    for(const b of batches)b.instances.forEach((list,i)=>{counts[i]+=list.length/7;});
    const totals=counts.join();
    if(totals!==this.totals){
      this.totals=totals;
      let base=0;
      const bases=new Uint32Array(16);
      groups.forEach(([kind,lod],i)=>{
        // The sun sees full trees and one light plane level. A lens sees the rest.
        const used=shadow?(lod===0&&kind!==GLOWS||i===10||i===12):lod!==3;
        // Both tiny and shadow crowns may contain every conifer as well.
        const count=counts[kind]+(i===12||i===13?counts[1]:0);
        bases[i]=base;this.present[i]=used&&count>0;
        if(this.present[i])base+=count;
      });
      this.offsets=[...bases];
      device.queue.writeBuffer(this.bases,0,bases);
      if(base>this.capacity){
        if(this.visible)this.release(this.visible);
        this.capacity=Math.ceil(base*1.4);
        this.visible=device.createBuffer({size:this.capacity*INSTANCE,usage:GPUBufferUsage.STORAGE|GPUBufferUsage.VERTEX});
        this.group=undefined;
      }
    }
    if(!this.visible)return;
    if(!this.group||this.pages!==pages){
      this.pages=pages;
      this.group=device.createBindGroup({layout:viewLayout,entries:[
        {binding:0,resource:{buffer:this.uniforms}},{binding:1,resource:{buffer:this.args}},
        {binding:2,resource:{buffer:this.visible}},{binding:3,resource:{buffer:this.bases}},
        {binding:4,resource:pages.createView()}]});
    }
    return this.group;
  }
  /** Record the selection. Draws in the same frame read its result. */
  select(encoder:GPUCommandEncoder,c:Camera,batches:MeshBatch[],pages:GPUTexture,shadow?:Shadow) {
    const {device,compute}=this.crowds,crowded=batches.filter(b=>b.crowd);
    this.present.fill(false);this.totals='';
    const group=crowded.length?this.reserve(crowded,pages,!!shadow):undefined;
    if(!group||!compute)return;
    const {quality}=this,data=new ArrayBuffer(view.bytes);
    view.write(data,{right:c.right,up:c.up,forward:c.forward,eye:c.eye,bounds:c.city.bounds,
      extent:[c.width/(2*c.focal),c.height/(2*c.focal)],near:c.near,far:c.far,focal:c.focal,mpp:c.mpp,
      threshold:crownPixels(quality),tiny:tinyPixels(quality),
      pivot:shadow?.pivot??[0,0,0],radius:shadow?.radius??0,shadow:!!shadow,high:quality==='high'});
    device.queue.writeBuffer(this.uniforms,0,data);
    device.queue.writeBuffer(this.args,0,this.template);
    const pass=encoder.beginComputePass({label:'cull'});
    pass.setPipeline(compute);pass.setBindGroup(0,group);
    for(const batch of crowded){
      pass.setBindGroup(1,batch.crowd!.group);
      pass.dispatchWorkgroups(Math.ceil(batch.crowd!.count/64));
    }
    pass.end();
  }
  // Only trees need cutouts. Conifer boughs need both sides.
  draw(pass:GPURenderPassEncoder,solid:GPURenderPipeline,trees:GPURenderPipeline,twoSided=trees) {
    const {shapes}=this.crowds;
    let calls=0;
    let active:GPURenderPipeline|undefined;
    for(const i of drawOrder){
      const kind=groups[i][0];
      if(!this.present[i]||kind===GLOWS)continue;
      if(!calls++){
        pass.setVertexBuffer(0,shapes.vertices);
        pass.setIndexBuffer(shapes.indices,'uint32');
      }
      const pipeline=kind===1?twoSided:kind<3?trees:solid;
      if(active!==pipeline){pass.setPipeline(pipeline);active=pipeline;}
      pass.setVertexBuffer(1,this.visible!,this.offsets[i]*INSTANCE);
      pass.drawIndexedIndirect(this.args,i*ARGS*4);
    }
    return calls;
  }
  drawLights(pass:GPURenderPassEncoder,street:GPURenderPipeline,glow:GPURenderPipeline) {
    let calls=0;
    for(const [k,group] of [LAMPS,GLOWS].entries()){
      if(!this.present[group])continue;
      pass.setPipeline(k?glow:street);
      pass.setVertexBuffer(0,this.visible!,this.offsets[group]*INSTANCE);
      pass.drawIndirect(this.args,(LIGHTS+k*LIGHT_ARGS)*4);
      calls++;
    }
    return calls;
  }
  destroy(){this.uniforms.destroy();this.bases.destroy();this.args.destroy();this.visible?.destroy();}
}
