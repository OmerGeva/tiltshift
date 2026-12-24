import {bloom,cables,lamps,present,sky,surface} from './shading';
import {Block,common,depthFormat,depthRead,premultiplied,sceneFormat,screen,shadowFormat} from './device';
import {STRIDE} from '../mesh';

/** Bytes of one tree or lamp: position, size, variation, turn and ground. */
export const INSTANCE=28;
const {offset:_,pageLevel:__,instanced:___,tinted:____,treeDraw:_tree,...shared}=surface.uniforms;

export const blocks={
  surface:new Block(shared,{height:'f32'}),
  sky:new Block(sky.uniforms,{height:'f32'}),
  present:new Block(present.uniforms),
  lamps:new Block((({street:_,...rest})=>rest)(lamps.uniforms),{height:'f32'}),
  bloom:new Block(bloom.uniforms),
  cables:new Block(cables.uniforms)
};

const surfaceCode=`${common}
${blocks.surface.wgsl}
struct Draw{offset:vec3f,page:i32}
@group(0) @binding(0) var<uniform> uniforms:Uniforms;
@group(0) @binding(1) var<storage,read> draws:array<Draw>;
@group(0) @binding(2) var pages:texture_2d<f32>;
@group(0) @binding(3) var shade:texture_depth_2d;
@group(0) @binding(4) var compare:sampler_comparison;
@group(0) @binding(5) var mirrored:texture_2d<f32>;
@group(0) @binding(6) var linear:sampler;
@group(0) @binding(7) var coverImage:texture_2d<f32>;
@group(0) @binding(8) var foliage:texture_2d<f32>;
/** Discarding costs hidden surface removal on a tiled GPU. Leave it out of
 * every pipeline that never needs it. */
override paged=false;
override clipped=false;
override holes=false;
override treeBatch=false;
/** Values that a whole pass shares. As constants they remove branches and
 * free registers, so more fragments run at once. */
override phase=0;
override plain=false;
override softness=-1;
fn specialize(){
  treeDraw=treeBatch;
  if(phase==1){night=0.;}
  if(phase==2){night=1.;shadows=false;}
  if(plain){reflectance=0.;farEnd=0.;}
  if(clipped){reflectance=-1.;}
  if(softness>=0){soft=softness;}
}
fn sample_pages(p:vec2f)->vec4f{
  let size=vec2i(textureDimensions(pages));
  return textureLoad(pages,clamp(vec2i(floor(p*vec2f(size))),vec2i(0),size-1),0);
}
fn sample_shade(p:vec3f)->f32{return textureSampleCompareLevel(shade,compare,flipped(p.xy),p.z);}
fn sample_blockers(p:vec2f)->vec4f{
  let size=vec2i(textureDimensions(shade));
  return vec4f(textureLoad(shade,clamp(vec2i(flipped(p)*vec2f(size)),vec2i(0),size-1),0));
}
fn sample_mirrorImage(p:vec2f)->vec4f{return textureSampleLevel(mirrored,linear,flipped(p),0.);}
fn sample_foliage(p:vec2f)->vec4f{return textureSample(foliage,linear,p);}
fn sample_coverImage(p:vec2f)->vec4f{return textureSampleLevel(coverImage,linear,p,0.);}
${surface.code
  .replace('if(replaced()){','if(paged&&replaced()){')
  .replace('if(reflectance < 0.){','if(clipped&&reflectance < 0.){')
  .replace('if(stripe < .34){','if(holes&&stripe < .34){')
  .replace('if(r > 1.){','if(holes&&r > 1.){')}
struct Varyings{
  @builtin(position) clip:vec4f,
  @location(0) P:vec3f,
  @location(1) N:vec3f,
  @location(2) UV:vec4f,
  @location(3) @interpolate(flat) M:vec4f,
  @location(4) @interpolate(flat) page:i32,
  @location(5) @interpolate(flat) highlight:vec4f
}
fn load(){${blocks.surface.load()}}
fn project()->Varyings{
  vertex_main();
  clipPosition.z=(clipPosition.z+clipPosition.w)*.5;
  return Varyings(clipPosition,P,N,UV,M,pageLevel,highlight);
}
fn place(slot:u32){
  load();
  offset=draws[slot].offset;
  pageLevel=draws[slot].page;
}
@vertex fn compact(@location(0) a:vec3f,@location(2) b:vec4u,@builtin(instance_index) slot:u32)->Varyings{
  place(slot);
  position=a;properties=vec4f(b);
  return project();
}
fn plainModel(a:vec3f,n:vec4f,b:vec4u)->Varyings{
  position=a;normal=n;properties=vec4f(b);uv=vec2f(0);metric=vec2f(0);
  return project();
}
@vertex fn model(@location(0) a:vec3f,@location(1) n:vec4f,@location(2) b:vec4u,
  @builtin(instance_index) slot:u32)->Varyings{
  place(slot);
  return plainModel(a,n,b);
}
@vertex fn paintedModel(@location(0) a:vec3f,@location(1) n:vec4f,@location(2) b:vec4u,
  @location(7) ink:vec4f,@builtin(instance_index) slot:u32)->Varyings{
  place(slot);tinted=true;accent=ink;
  return plainModel(a,n,b);
}
@vertex fn full(@location(0) a:vec3f,@location(1) n:vec4f,@location(2) b:vec4u,@location(3) c:vec2f,@location(4) d:vec2u,
  @builtin(instance_index) slot:u32)->Varyings{
  place(slot);
  position=a;normal=n;properties=vec4f(b);uv=c;metric=vec2f(d);
  return project();
}
@vertex fn painted(@location(0) a:vec3f,@location(1) n:vec4f,@location(2) b:vec4u,@location(3) c:vec2f,@location(4) d:vec2u,
  @location(7) ink:vec4f,@builtin(instance_index) slot:u32)->Varyings{
  place(slot);tinted=true;accent=ink;
  position=a;normal=n;properties=vec4f(b);uv=c;metric=vec2f(d);
  return project();
}
@vertex fn object(@location(0) a:vec3f,@location(1) n:vec4f,@location(2) b:vec4u,@location(3) c:vec2f,@location(4) d:vec2u,
  @location(5) e:vec4f,@location(6) f:vec3f)->Varyings{
  load();
  // The depth pipeline shares one object entry point with street
  // furniture. Identify its trees by the four reserved materials.
  pageLevel=-1;instanced=true;
  treeDraw=b.x==50u||b.x==51u||b.x==52u||b.x==55u;
  position=a;normal=n;properties=vec4f(b);uv=c;metric=vec2f(d);instance=e;orientation=f;
  return project();
}
@fragment fn lit(in:Varyings)->@location(0) vec4f{
  load();
  specialize();
  P=in.P;N=in.N;UV=in.UV;M=in.M;pageLevel=in.page;highlight=in.highlight;
  fragCoord=vec4f(in.clip.x,uniforms.height-in.clip.y,in.clip.zw);
  fragment_main();
  return color;
}
@fragment fn resident(in:Varyings){
  load();
  P=in.P;M=in.M;pageLevel=in.page;highlight=in.highlight;
  if(replaced()){discard;}
}`;

const linearRead=(name:string,texture:string)=>
  `fn sample_${name}(p:vec2f)->vec4f{return textureSampleLevel(${texture},linear,flipped(p),0.);}`;

const presentCode=(samples:number)=>screen(present,blocks.present,`
@group(0) @binding(1) var linear:sampler;
@group(0) @binding(2) var image:texture_2d<f32>;
@group(0) @binding(3) var zbuf:${samples>1?'texture_depth_multisampled_2d':'texture_depth_2d'};
@group(0) @binding(4) var halo:texture_2d<f32>;
@group(0) @binding(5) var aura:texture_2d<f32>;
@group(0) @binding(6) var priorImage:texture_2d<f32>;
${depthRead('zbuf','zbuf')}
${['image','halo','aura','priorImage'].map(n=>linearRead(n,n)).join('\n')}`);

const bloomCode=screen(bloom,blocks.bloom,`
@group(0) @binding(1) var linear:sampler;
@group(0) @binding(2) var image:texture_2d<f32>;
${linearRead('image','image')}`);

const lampCode=(samples:number)=>`${common}
${blocks.lamps.wgsl}
@group(0) @binding(0) var<uniform> uniforms:Uniforms;
@group(0) @binding(1) var zbuf:${samples>1?'texture_depth_multisampled_2d':'texture_depth_2d'};
override lantern=false;
${depthRead('zbuf','zbuf')}
${lamps.code}
struct Varyings{@builtin(position) clip:vec4f,@location(0) @interpolate(flat) centre:vec3f,@location(1) @interpolate(flat) lamp:vec4f}
@vertex fn vs(@builtin(vertex_index) i:u32,@location(5) a:vec4f,@location(6) b:vec3f)->Varyings{
  ${blocks.lamps.load()}
  street=lantern;vertexIndex=i32(i);origin=a;data=b;
  vertex_main();
  return Varyings(clipPosition,centre,lamp);
}
@fragment fn fs(in:Varyings)->@location(0) vec4f{
  ${blocks.lamps.load()}
  centre=in.centre;lamp=in.lamp;
  fragCoord=vec4f(in.clip.x,uniforms.height-in.clip.y,in.clip.zw);
  fragment_main();
  return color;
}`;

const cableCode=`${common}
${blocks.cables.wgsl}
@group(0) @binding(0) var<uniform> uniforms:Uniforms;
${cables.code}
struct Varyings{@builtin(position) clip:vec4f,@location(0) arc:vec2f,@location(1) @interpolate(flat) tint:vec4f}
@vertex fn vs(@location(0) a:vec2f,@location(1) b:vec3f,@location(2) c:vec3f,@location(3) d:f32,@location(4) e:vec4f)->Varyings{
  ${blocks.cables.load()}
  corner=a;start=b;finish=c;radius=d;paint=e;
  vertex_main();
  clipPosition.z=(clipPosition.z+clipPosition.w)*.5;
  return Varyings(clipPosition,arc,tint);
}
@fragment fn fs(in:Varyings)->@location(0) vec4f{
  ${blocks.cables.load()}
  arc=in.arc;tint=in.tint;fragCoord=in.clip;
  fragment_main();
  return color;
}`;

const compactLayout:GPUVertexBufferLayout={arrayStride:16,attributes:[
  {shaderLocation:0,offset:0,format:'float32x3'},{shaderLocation:2,offset:12,format:'uint8x4'}]};
const modelAttributes:GPUVertexAttribute[]=[
  {shaderLocation:0,offset:0,format:'float32x3'},{shaderLocation:1,offset:12,format:'snorm8x4'},
  {shaderLocation:2,offset:16,format:'uint8x4'}];
const modelLayout:GPUVertexBufferLayout={arrayStride:20,attributes:modelAttributes};
const fullLayout:GPUVertexBufferLayout={arrayStride:STRIDE,attributes:[...modelAttributes,
  {shaderLocation:3,offset:20,format:'float32x2'},{shaderLocation:4,offset:28,format:'uint16x2'}]};
const instanceLayout:GPUVertexBufferLayout={arrayStride:INSTANCE,stepMode:'instance',attributes:[
  {shaderLocation:5,offset:0,format:'float32x4'},{shaderLocation:6,offset:16,format:'float32x3'}]};
const colorLayout:GPUVertexBufferLayout={arrayStride:4,attributes:[
  {shaderLocation:7,offset:0,format:'unorm8x4'}]};
const layouts={compact:[compactLayout],full:[fullLayout],painted:[fullLayout,colorLayout],
  model:[modelLayout],paintedModel:[modelLayout,colorLayout],object:[fullLayout,instanceLayout]};

/** The vertex format of a mesh, and the reasons it may discard a fragment. */
export interface Kind {
  shape:keyof typeof layouts;
  paged?:boolean;
  holes?:boolean;
  clipped?:boolean;
}
export interface Paint extends Kind {
  samples:number;
  /** A closed shape never shows its far side. */
  cull?:'back';
  /** Ground without depth, or glass panes over everything opaque. */
  mode?:'flat'|'pane';
  /** Day or night without a transition between them. */
  phase?:1|2;
  /** Without a mirror image or a street-level sky. */
  plain?:boolean;
  softness?:number;
}
const additive:GPUBlendState={color:{srcFactor:'one',dstFactor:'one'},alpha:{srcFactor:'one',dstFactor:'one'}};

/** Compiles the pipelines of one device. Those that a normal view needs
 * compile off the main thread before the first frame. */
export class Programs {
  readonly surfaceLayout:GPUBindGroupLayout;
  private pipelines=new Map<string,GPURenderPipeline>();
  private modules=new Map<string,GPUShaderModule>();
  private layout:GPUPipelineLayout;
  constructor(readonly device:GPUDevice) {
    const vertex=GPUShaderStage.VERTEX,fragment=GPUShaderStage.FRAGMENT;
    this.surfaceLayout=device.createBindGroupLayout({label:'city',entries:[
      {binding:0,visibility:vertex|fragment,buffer:{}},
      {binding:1,visibility:vertex,buffer:{type:'read-only-storage'}},
      {binding:2,visibility:fragment,texture:{}},
      {binding:3,visibility:fragment,texture:{sampleType:'depth'}},
      {binding:4,visibility:fragment,sampler:{type:'comparison'}},
      {binding:5,visibility:fragment,texture:{}},
      {binding:6,visibility:fragment,sampler:{}},
      {binding:7,visibility:fragment,texture:{}},
      {binding:8,visibility:fragment,texture:{}}]});
    this.layout=device.createPipelineLayout({bindGroupLayouts:[this.surfaceLayout]});
  }
  module(label:string,code:string) {
    let module=this.modules.get(label);
    if(!module)this.modules.set(label,module=this.device.createShaderModule({label,code}));
    return module;
  }
  private surface(p:Paint):GPURenderPipelineDescriptor {
    const module=this.module('surface',surfaceCode),{mode}=p;
    return {label:'surface',layout:this.layout,
      vertex:{module,entryPoint:p.shape,buffers:layouts[p.shape]},
      fragment:{module,entryPoint:'lit',constants:{paged:+!!p.paged,clipped:+!!p.clipped,holes:+!!p.holes,
        // Among instanced objects, only trees use cutouts.
        treeBatch:+(p.shape==='object'&&!!p.holes),phase:p.phase??0,plain:+!!p.plain,softness:p.softness??-1},
        targets:[{format:sceneFormat,...mode==='pane'&&{blend:{
          color:{srcFactor:'src-alpha',dstFactor:'one-minus-src-alpha'},
          // Keep the receiver flag of the opaque surface behind each pane.
          alpha:{srcFactor:'zero',dstFactor:'one'}}}}]},
      primitive:{cullMode:p.cull??'none'},
      multisample:{count:p.samples},
      depthStencil:{format:depthFormat,depthWriteEnabled:!mode,depthCompare:mode==='flat'?'always':'less-equal'}};
  }
  private caster(p:Kind):GPURenderPipelineDescriptor {
    const module=this.module('surface',surfaceCode);
    return {label:'shadow',layout:this.layout,
      vertex:{module,entryPoint:p.shape,buffers:layouts[p.shape]},
      ...p.paged&&{fragment:{module,entryPoint:'resident',targets:[]}},
      depthStencil:{format:shadowFormat,depthWriteEnabled:true,depthCompare:'less-equal',depthBias:2,depthBiasSlopeScale:1.65}};
  }
  private get(key:string,describe:()=>GPURenderPipelineDescriptor) {
    let pipeline=this.pipelines.get(key);
    if(!pipeline)this.pipelines.set(key,pipeline=this.device.createRenderPipeline(describe()));
    return pipeline;
  }
  /** Use the general pipeline while a specialized one compiles. */
  paint(p:Paint){
    const key=paintKey(p),pipeline=this.pipelines.get(key);
    if(pipeline)return pipeline;
    const general=this.pipelines.get(paintKey(generalize(p)));
    if(!general)return this.get(key,()=>this.surface(p));
    void this.compile(key,this.surface(p)).catch(()=>{});
    return general;
  }
  private pending=new Map<string,Promise<void>>();
  private compile(key:string,descriptor:GPURenderPipelineDescriptor) {
    let job=this.pending.get(key);
    if(!job&&!this.pipelines.has(key))this.pending.set(key,job=this.device.createRenderPipelineAsync(descriptor).then(pipeline=>{
      // A frame can have needed it sooner.
      if(!this.pipelines.has(key))this.pipelines.set(key,pipeline);
      this.pending.delete(key);
    }));
    return job??Promise.resolve();
  }
  cast(p:Kind){return this.get('cast '+p.shape+!!p.paged,()=>this.caster(p));}
  private full(label:string,code:string,blend?:GPUBlendState,samples=1,constants?:Record<string,number>):GPURenderPipelineDescriptor {
    const module=this.module(label,code);
    return {label,layout:'auto',vertex:{module,entryPoint:'vs'},
      fragment:{module,entryPoint:'fs',constants,targets:[{format:sceneFormat,blend}]},multisample:{count:samples}};
  }
  present(samples:number){return this.get('present'+samples,()=>this.full('present'+samples,presentCode(samples)));}
  bloom(){return this.get('bloom',()=>this.full('bloom',bloomCode));}
  sky(samples:number){
    return this.get('sky'+samples,()=>({...this.full('sky',screen(sky,blocks.sky,'','uniforms.height'),undefined,samples),
      depthStencil:{format:depthFormat,depthWriteEnabled:false,depthCompare:'always'}}));
  }
  cable(samples:number){
    return this.get('cable'+samples,()=>{
      const d=this.full('cable',cableCode,{color:{srcFactor:'src-alpha',dstFactor:'one-minus-src-alpha'},
        alpha:premultiplied.alpha},samples);
      return {...d,primitive:{topology:'triangle-strip'},
        depthStencil:{format:depthFormat,depthWriteEnabled:false,depthCompare:'less-equal'},
        vertex:{...d.vertex,buffers:[
          {arrayStride:8,attributes:[{shaderLocation:0,offset:0,format:'float32x2'}]},
          {arrayStride:44,stepMode:'instance',attributes:[
            {shaderLocation:1,offset:0,format:'float32x3'},{shaderLocation:2,offset:12,format:'float32x3'},
            {shaderLocation:3,offset:24,format:'float32'},{shaderLocation:4,offset:28,format:'float32x4'}]}]}};
    });
  }
  lamp(samples:number,street:boolean){
    return this.get('lamp'+samples+street,()=>{
      const d=this.full('lamp'+samples,lampCode(samples),additive,1);
      return {...d,layout:this.lampLayout(samples),primitive:{topology:'triangle-strip'},
        vertex:{...d.vertex,constants:{lantern:+street},buffers:[instanceLayout]}};
    });
  }
  private lampLayouts=new Map<number,GPUPipelineLayout>();
  /** Shared by both kinds of light, so they can share a bind group. */
  private lampLayout(samples:number) {
    let layout=this.lampLayouts.get(samples);
    if(!layout){
      layout=this.device.createPipelineLayout({bindGroupLayouts:[this.device.createBindGroupLayout({entries:[
        {binding:0,visibility:GPUShaderStage.VERTEX|GPUShaderStage.FRAGMENT,buffer:{}},
        {binding:1,visibility:GPUShaderStage.FRAGMENT,texture:{sampleType:'depth',multisampled:samples>1}}]})]});
      this.lampLayouts.set(samples,layout);
    }
    return layout;
  }
  /** Compile what the first frames need without blocking the page. */
  async warm(samples:number,look:Pick<Paint,'phase'|'plain'|'softness'>) {
    const list:[string,GPURenderPipelineDescriptor][]=[],later:Paint[]=[];
    const add=(p:Paint)=>{
      const q={...p,...look};
      list.push([paintKey(q),this.surface(q)]);later.push(p);
    };
    for(const shape of ['compact','full','object','model'] as const)for(const paged of shape==='object'||shape==='model'?[false]:[false,true]){
      for(const holes of shape==='compact'||shape==='model'?[false]:[false,true]){
        add({shape,paged,holes,samples});
      }
      list.push(['cast '+shape+paged,this.caster({shape,paged})]);
    }
    for(const p of [{shape:'object',holes:true,cull:'back',samples},{shape:'full',mode:'flat',samples},{shape:'compact',mode:'flat',paged:true,samples},
      {shape:'full',mode:'pane',samples},{shape:'model',mode:'pane',samples}] as const)add(p);
    list.push(['present'+samples,this.full('present'+samples,presentCode(samples))]);
    await Promise.all(list.map(([key,descriptor])=>this.compile(key,descriptor)));
    // A change of theme or a reflection needs these. Nothing waits for them.
    for(const p of later)void this.compile(paintKey(p),this.surface(p)).catch(()=>{});
  }
}
const generalize=({phase:_,plain:_p,softness:_s,...p}:Paint):Paint=>p;
const paintKey=(p:Paint)=>`${p.phase??0}${+!!p.plain}${p.softness??''} paint ${p.shape} ${p.samples} ${p.mode??''}${p.paged?' paged':''}${p.holes?' holes':''}${p.clipped?' clipped':''}${p.cull??''}`;
