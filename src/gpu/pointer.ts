import type {PositionModel} from '../gl/scene';
import {pointerMesh} from '../gl/pointer/mesh';
import {drawRange,place,tileSide,type MarkerStyle,type Pose,type Scene} from '../gl/pointer/pose';
import {over} from './composite';
import {Block,Uniforms,bufferOf,common,depthFormat,depthRead,image,sceneFormat,shadowFormat,type HostFrame} from './device';
import {Target} from './engine';
import {pointer} from './shading';

const SAMPLES=4;
const block=new Block(pointer.uniforms);
const code=(multisampled:boolean)=>`${common}
${block.wgsl}
@group(0) @binding(0) var<uniform> uniforms:Uniforms;
@group(0) @binding(1) var depth:${multisampled?'texture_depth_multisampled_2d':'texture_depth_2d'};
@group(0) @binding(2) var shade:texture_depth_2d;
@group(0) @binding(3) var compare:sampler_comparison;
${depthRead('depth','depth')}
fn sample_shade(p:vec3f)->f32{return textureSampleCompareLevel(shade,compare,flipped(p.xy),p.z);}
fn size_shade()->vec2u{return textureDimensions(shade);}
${pointer.code}
struct Varyings{@builtin(position) clip:vec4f,@location(0) world:vec3f,@location(1) n:vec3f,@location(2) finish:f32,
  @location(3) forward:f32,@location(4) plane:vec2f}
@vertex fn vs(@location(0) a:vec3f,@location(1) b:vec3f,@location(2) c:f32,@location(3) d:vec3f)->Varyings{
  ${block.load()}
  position=a;normal=b;material=c;disk=d;
  vertex_main();
  clipPosition.z=(clipPosition.z+clipPosition.w)*.5;
  return Varyings(clipPosition,world,n,finish,forward,plane);
}
@fragment fn fs(in:Varyings)->@location(0) vec4f{
  ${block.load()}
  world=in.world;n=in.n;finish=in.finish;forward=in.forward;plane=in.plane;
  fragCoord=vec4f(in.clip.x,side-in.clip.y,in.clip.zw);
  fragment_main();
  return color;
}`;

const blit=new Block({crop:'vec4f'});
const blitCode=`${common}
${blit.wgsl}
@group(0) @binding(0) var<uniform> uniforms:Uniforms;
@group(0) @binding(1) var linear:sampler;
@group(0) @binding(2) var image:texture_2d<f32>;
struct Varyings{@builtin(position) clip:vec4f,@location(0) st:vec2f}
@vertex fn vs(@builtin(vertex_index) i:u32)->Varyings{
  let st=vec2f(f32(i&1u),f32(i>>1u));
  return Varyings(vec4f(uniforms.crop.xy+(2.*st-1.)*uniforms.crop.zw,0.,1.),st);
}
@fragment fn fs(in:Varyings)->@location(0) vec4f{return textureSampleLevel(image,linear,flipped(in.st),0.);}`;

/** The position model of src/gl/pointer, drawn with WebGPU. */
export class Pointer implements PositionModel {
  onRoad=false;
  private visible=false;
  private tile:Target;
  private vertices:GPUBuffer;
  private indices:GPUBuffer;
  private count:number;
  private uniforms:Uniforms;
  private crop:Uniforms;
  private linear:GPUSampler;
  private compare:GPUSampler;
  private noDepth:GPUTexture;
  private noShade:GPUTexture;
  private models=new Map<boolean,GPURenderPipeline>();
  private blit:GPURenderPipeline;
  private group:GPUBindGroup;
  constructor(public host:HostFrame,private options:MarkerStyle) {
    const {device}=host,side=tileSide(options.size),{vertices,indices}=options.art??pointerMesh();
    this.tile=new Target(device,side,side,SAMPLES);
    this.count=indices.length;
    this.vertices=bufferOf(device,vertices,GPUBufferUsage.VERTEX);
    this.indices=bufferOf(device,indices,GPUBufferUsage.INDEX);
    this.uniforms=new Uniforms(device,block);
    this.crop=new Uniforms(device,blit);
    this.linear=device.createSampler({magFilter:'linear',minFilter:'linear'});
    this.compare=device.createSampler({compare:'less-equal'});
    this.noDepth=image(device,1,1,depthFormat);
    this.noShade=image(device,1,1,shadowFormat);
    this.blit=over(host,'pointer image',blitCode,'triangle-strip');
    this.group=device.createBindGroup({layout:this.blit.getBindGroupLayout(0),entries:[
      {binding:0,resource:{buffer:this.crop.buffer}},{binding:1,resource:this.linear},
      {binding:2,resource:this.tile.color.createView()}]});
  }
  private model(multisampled:boolean) {
    let pipeline=this.models.get(multisampled);
    if(!pipeline){
      const {device}=this.host,module=device.createShaderModule({label:'pointer',code:code(multisampled)});
      this.models.set(multisampled,pipeline=device.createRenderPipeline({label:'pointer',layout:'auto',
        vertex:{module,buffers:[{arrayStride:40,attributes:[
          {shaderLocation:0,offset:0,format:'float32x3'},{shaderLocation:1,offset:12,format:'float32x3'},
          {shaderLocation:2,offset:24,format:'float32'},{shaderLocation:3,offset:28,format:'float32x3'}]}]},
        fragment:{module,targets:[{format:sceneFormat}]},multisample:{count:SAMPLES},
        depthStencil:{format:depthFormat,depthWriteEnabled:true,depthCompare:'less-equal'}}));
    }
    return pipeline;
  }
  prepare(width:number,height:number,pose:Pose,scene?:Scene) {
    const {host,tile}=this;
    const {onRoad,uniforms,crop,...city}=place(this.options,width,height,pose,scene);
    this.onRoad=onRoad;
    this.visible=!!uniforms;
    if(!uniforms)return;
    const depth=city.depth as GPUTexture|undefined??this.noDepth,shade=city.shade as GPUTexture|undefined??this.noShade;
    this.uniforms.set({...uniforms,side:tile.w});
    this.crop.set({crop});
    const pipeline=this.model(depth.sampleCount>1);
    const pass=tile.begin(host.encoder,'pointer',[0,0,0,0]);
    pass.setPipeline(pipeline);
    pass.setBindGroup(0,host.device.createBindGroup({layout:pipeline.getBindGroupLayout(0),entries:[
      {binding:0,resource:{buffer:this.uniforms.buffer}},{binding:1,resource:depth.createView()},
      {binding:2,resource:shade.createView()},{binding:3,resource:this.compare}]}));
    pass.setVertexBuffer(0,this.vertices);
    pass.setIndexBuffer(this.indices,'uint16');
    const {first,count}=drawRange(this.options,this.count,onRoad);
    pass.drawIndexed(count,1,first);
    pass.end();
  }
  draw() {
    if(!this.visible)return;
    const {pass}=this.host;
    pass.setPipeline(this.blit);
    pass.setBindGroup(0,this.group);
    pass.draw(4);
  }
  destroy() {
    for(const resource of [this.tile,this.vertices,this.indices,this.uniforms,this.crop,this.noDepth,this.noShade])
      this.host.release(resource);
  }
}
