import type {Camera} from '../camera';
import {atlas,crowd,register,type Site} from '../neighbors';
import {coverageBand,groundMix,field,type Region} from '../catalog';
import type {Compositor,HostDepth} from '../gl/scene';
import {combine,orbit,ripple} from './shading';
import {Block,Uniforms,behind,common,depthRead,premultiplied,sceneFormat,screen,untouched,type HostFrame} from './device';
import {ImageTarget} from './engine';

const block=new Block(combine.uniforms);
const code=(samples:number)=>screen(combine,block,`
@group(0) @binding(1) var linear:sampler;
@group(0) @binding(2) var image:texture_2d<f32>;
@group(0) @binding(3) var coverage:texture_2d<f32>;
@group(0) @binding(4) var ink:texture_2d<f32>;
@group(0) @binding(6) var sites:texture_2d<f32>;
fn sample_sites(p:vec2f)->vec4f{return textureLoad(sites,vec2i(p*vec2f(2.,${crowd}.)),0);}
@group(0) @binding(5) var zbuf:${samples>1?'texture_depth_multisampled_2d':'texture_depth_2d'};
fn sample_image(p:vec2f)->vec4f{return textureSampleLevel(image,linear,flipped(p),0.);}
fn sample_ink(p:vec2f)->vec4f{return textureSampleLevel(ink,linear,flipped(p),0.);}
fn sample_coverage(p:vec2f)->vec4f{return textureSampleLevel(coverage,linear,p,0.);}
fn size_coverage()->vec2u{return textureDimensions(coverage);}
${depthRead('zbuf','zbuf')}`);

/** A pipeline for a draw on the host's canvas. */
export function over({device,format,depthFormat}:HostFrame,label:string,source:string,topology:GPUPrimitiveTopology='triangle-list',depth=untouched) {
  const module=device.createShaderModule({label,code:source});
  return device.createRenderPipeline({label,layout:'auto',vertex:{module},primitive:{topology},depthStencil:depth(depthFormat),
    fragment:{module,targets:[{format,blend:premultiplied}]}});
}

export class Composite implements Compositor {
  host!:HostFrame;
  private coverage:GPUTexture;
  private sites:Site[]=[];
  private table?:GPUTexture;
  private tile:[number,number]=[1,1];
  private linear:GPUSampler;
  private uniforms:Uniforms;
  private empty:GPUTexture;
  private pipelines=new Map<number,GPURenderPipeline>();
  private waves?:{pipeline:GPURenderPipeline;uniforms:Uniforms;source?:ImageTarget;group?:GPUBindGroup};
  private frame?:ImageTarget;
  private previous?:ImageTarget;
  constructor(private device:GPUDevice,private region:Region) {
    const {width,height}=region.coverage;
    this.coverage=this.mask(field(region) as Uint8Array<ArrayBuffer>,width,height);
    this.empty=device.createTexture({size:[1,1],format:sceneFormat,usage:GPUTextureUsage.TEXTURE_BINDING});
    this.linear=device.createSampler({magFilter:'linear',minFilter:'linear'});
    this.uniforms=new Uniforms(device,block);
  }
  private mask(data:Uint8Array<ArrayBuffer>,width:number,height:number) {
    const texture=this.device.createTexture({size:[width,height],format:'r8unorm',usage:GPUTextureUsage.TEXTURE_BINDING|GPUTextureUsage.COPY_DST});
    this.device.queue.writeTexture({texture},data,{bytesPerRow:width},[width,height]);
    return texture;
  }
  place(sites:Site[]) {
    const {device}=this,previous=this.sites;
    this.sites=sites;
    if(!sites.length)return;
    if(sites.length!==previous.length||sites.some((s,i)=>s.region!==previous[i].region)){
      const {data,width,height,tile}=atlas(sites,field);
      this.host.release(this.coverage);
      this.coverage=this.mask(data,width,height);
      this.tile=tile;
    }
    this.table??=device.createTexture({size:[2,crowd],format:'rgba32float',usage:GPUTextureUsage.TEXTURE_BINDING|GPUTextureUsage.COPY_DST});
    device.queue.writeTexture({texture:this.table},register(sites,this.tile),{bytesPerRow:32},[2,crowd]);
  }
  target(w:number,h:number) {
    const back=this.previous;
    this.previous=this.frame;
    if(!back||back.w!==w||back.h!==h){
      back?.destroy();
      this.frame=new ImageTarget(this.device,w,h);
    }else this.frame=back;
    return this.frame;
  }
  draw(c:Camera,opacity:number,ink?:GPUTexture,depth?:GPUTexture,world?:HostDepth) {
    if(!this.frame||!depth)return;
    const {device,host}=this,{offset,scale}=c.framing!,samples=depth.sampleCount;
    const key=world?-samples:samples;
    let pipeline=this.pipelines.get(key);
    if(!pipeline)this.pipelines.set(key,pipeline=over(host,'composite',code(samples),undefined,world&&behind));
    const axis=(v:number[])=>[v[0]/scale[0],v[1]/scale[1],v[2]];
    this.uniforms.set({drape:!!ink,hasDepth:true,lots:this.sites.length,tile:this.tile,host:world??[0,0],clip:[c.near,c.far],vertical:[c.matrix[8],c.matrix[9],c.matrix[11]],
      limits:this.region.bounds,band:coverageBand(c.view.zoom,this.region),span:[c.width/c.focal,c.height/c.focal],shift:[offset[0]/c.focal,-offset[1]/c.focal],
      origin:[c.target[0]+(c.eye[0]-c.target[0])/scale[0],c.target[1]+(c.eye[1]-c.target[1])/scale[1],
        (this.sites.length?0:c.target[2]-c.view.altitude)-c.eye[2]],
      right:axis(c.right),up:axis(c.up),forward:axis(c.forward),ground:groundMix(c.view.zoom,this.region),opacity});
    const {pass}=host;
    pass.setPipeline(pipeline);
    pass.setBindGroup(0,device.createBindGroup({layout:pipeline.getBindGroupLayout(0),entries:[
      {binding:0,resource:{buffer:this.uniforms.buffer}},{binding:1,resource:this.linear},
      ...[this.frame.texture,this.coverage,ink??this.empty,depth,this.table??this.empty].map((t,i)=>({binding:i+2,resource:t.createView()}))]}));
    pass.draw(3);
  }
  ripple(canvas:HTMLCanvasElement,seconds:number,dx:number,dy:number,night:number) {
    const {frame,device}=this,context=canvas.getContext('webgpu') as GPUCanvasContext|null;
    if(!frame||!context)return;
    const output=context.getCurrentTexture();
    if(!this.waves){
      const block=new Block(ripple.uniforms);
      const module=device.createShaderModule({label:'water',code:screen(ripple,block,`
        @group(0) @binding(1) var linear:sampler;
        @group(0) @binding(2) var image:texture_2d<f32>;
        fn sample_image(p:vec2f)->vec4f{return textureSampleLevel(image,linear,flipped(p),0.);}`)});
      const pipeline=device.createRenderPipeline({label:'water',layout:'auto',vertex:{module},
        fragment:{module,targets:[{format:output.format}]}});
      this.waves={pipeline,uniforms:new Uniforms(device,block)};
    }
    const w=this.waves;
    if(w.source!==frame||!w.group){
      w.source=frame;
      w.group=device.createBindGroup({layout:w.pipeline.getBindGroupLayout(0),entries:[
        {binding:0,resource:{buffer:w.uniforms.buffer}},{binding:1,resource:this.linear},
        {binding:2,resource:frame.texture.createView()}]});
    }
    w.uniforms.set({motion:[seconds,dx,dy,night]});
    const encoder=device.createCommandEncoder();
    const pass=encoder.beginRenderPass({colorAttachments:[{view:output.createView(),loadOp:'clear',storeOp:'store'}]});
    pass.setPipeline(w.pipeline);pass.setBindGroup(0,w.group);pass.draw(3);pass.end();
    device.queue.submit([encoder.finish()]);
  }
  destroy() {
    this.waves?.uniforms.destroy();
    this.frame?.destroy();this.previous?.destroy();this.coverage.destroy();this.empty.destroy();this.table?.destroy();this.uniforms.destroy();
  }
}

/** Collects the host layers that belong on the streets. The canvas below
 * them stays as it is, so there is nothing to save and restore. */
export class Capture {
  private ink?:GPUTexture;
  private pipeline?:GPURenderPipeline;
  begin(host:HostFrame) {
    const {device,width,height,format}=host;
    if(this.ink?.width!==width||this.ink.height!==height){
      if(this.ink)host.release(this.ink);
      this.ink=device.createTexture({size:[width,height],format,usage:GPUTextureUsage.RENDER_ATTACHMENT|GPUTextureUsage.TEXTURE_BINDING});
    }
    host.redirect(this.ink!);
  }
  /** Returns the ink. Where the city fades out, it goes on the flat map too. */
  end(host:HostFrame,full:boolean) {
    host.redirect(null);
    if(!full){
      this.pipeline??=over(host,'ink',`${common}
        @group(0) @binding(0) var ink:texture_2d<f32>;
        @vertex fn vs(@builtin(vertex_index) i:u32)->@builtin(position) vec4f{
          return vec4f(vec2f(f32((i<<1u)&2u),f32(i&2u))*2.-1.,0.,1.);
        }
        @fragment fn fs(@builtin(position) p:vec4f)->@location(0) vec4f{return textureLoad(ink,vec2u(p.xy),0);}`);
      const {pass}=host;
      pass.setPipeline(this.pipeline);
      pass.setBindGroup(0,host.device.createBindGroup({layout:this.pipeline.getBindGroupLayout(0),
        entries:[{binding:0,resource:this.ink!.createView()}]}));
      pass.draw(3);
    }
    return this.ink;
  }
  destroy(){this.ink?.destroy();this.ink=undefined;this.pipeline=undefined;}
}

const orbitBlock=new Block(orbit.uniforms);
/** Soft light on the planet, from the values that src/gl/orbit.ts works out. */
export class Orbit {
  private pipeline?:GPURenderPipeline;
  private uniforms?:Uniforms;
  draw(host:HostFrame,values:Record<string,number|number[]>) {
    const {device,pass}=host;
    this.pipeline??=over(host,'atmosphere',screen(orbit,orbitBlock,''));
    this.uniforms??=new Uniforms(device,orbitBlock);
    this.uniforms.set(values);
    pass.setPipeline(this.pipeline);
    pass.setBindGroup(0,device.createBindGroup({layout:this.pipeline.getBindGroupLayout(0),
      entries:[{binding:0,resource:{buffer:this.uniforms.buffer}}]}));
    pass.draw(3);
  }
  destroy(){this.uniforms?.destroy();this.uniforms=this.pipeline=undefined;}
}
