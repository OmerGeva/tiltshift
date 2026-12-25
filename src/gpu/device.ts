import type {Shading} from './shading';

/** The part of a WebGPU host's custom layer arguments that the city uses. */
export interface HostFrame {
  readonly device:GPUDevice;
  readonly format:GPUTextureFormat;
  readonly depthFormat:GPUTextureFormat;
  readonly width:number;
  readonly height:number;
  readonly encoder:GPUCommandEncoder;
  readonly pass:GPURenderPassEncoder;
  keepDepth():void;
  redirect(texture:GPUTexture|null):void;
  release(resource:{destroy():void}):void;
}

export const sceneFormat:GPUTextureFormat='rgba8unorm';
export const depthFormat:GPUTextureFormat='depth24plus';
export const shadowFormat:GPUTextureFormat='depth32float';

type Value=number|boolean|ArrayLike<number>;
const layout:Record<string,[words:number,align:number]>={f32:[1,1],i32:[1,1],u32:[1,1],bool:[1,1],
  vec2f:[2,2],vec3f:[3,4],vec4f:[4,4],mat2x2f:[4,2],mat3x3f:[12,4],mat4x4f:[16,4]};

/** Packs named values into a WGSL uniform struct. */
export class Block {
  readonly wgsl:string;
  readonly bytes:number;
  private slots=new Map<string,{type:string;at:number}>();
  constructor(readonly types:Record<string,string>,extra:Record<string,string>={}) {
    let at=0,members='';
    for(const [name,type] of Object.entries({...types,...extra})){
      const [words,align]=layout[type];
      at=Math.ceil(at/align)*align;
      this.slots.set(name,{type,at});
      members+=`${name}:${type==='bool'?'u32':type},`;
      at+=words;
    }
    this.bytes=Math.max(16,Math.ceil(at/4)*16);
    this.wgsl=`struct Uniforms{${members}}`;
  }
  /** WGSL that copies the struct into the variables of a shader. */
  load(source='uniforms') {
    return Object.entries(this.types).map(([name,type])=>
      `${name}=${source}.${name}${type==='bool'?'!=0u':''};`).join('');
  }
  write(buffer:ArrayBuffer,values:Record<string,Value|undefined>) {
    const f=new Float32Array(buffer),i=new Int32Array(buffer);
    for(const name in values){
      const value=values[name],slot=this.slots.get(name);
      if(!slot||value===undefined)continue;
      const {type,at}=slot;
      if(typeof value==='object'){
        if(type==='mat3x3f')for(let k=0;k<9;k++)f[at+k+Math.floor(k/3)]=value[k];
        else f.set(value,at);
      }else if(type==='f32')f[at]=+value;
      else i[at]=+value;
    }
  }
}

/** One uniform buffer. Values stay until they are replaced. A buffer is
 * written before the whole frame runs, so use one for each pass. */
export class Uniforms {
  readonly buffer:GPUBuffer;
  private data:ArrayBuffer;
  constructor(private device:GPUDevice,private block:Block) {
    this.data=new ArrayBuffer(block.bytes);
    this.buffer=device.createBuffer({size:block.bytes,usage:GPUBufferUsage.UNIFORM|GPUBufferUsage.COPY_DST});
  }
  set(values:Record<string,Value|undefined>) {
    this.block.write(this.data,values);
    this.device.queue.writeBuffer(this.buffer,0,this.data);
  }
  destroy(){this.buffer.destroy();}
}

export function bufferOf(device:GPUDevice,data:ArrayBufferView<ArrayBuffer>|ArrayBuffer,usage:GPUBufferUsageFlags) {
  const size=Math.max(4,Math.ceil(data.byteLength/4)*4);
  const buffer=device.createBuffer({size,usage,mappedAtCreation:true});
  const bytes=ArrayBuffer.isView(data)?new Uint8Array(data.buffer,data.byteOffset,data.byteLength):new Uint8Array(data);
  new Uint8Array(buffer.getMappedRange()).set(bytes);
  buffer.unmap();
  return buffer;
}

export function image(device:GPUDevice,w:number,h:number,format:GPUTextureFormat,samples=1) {
  return device.createTexture({size:[w,h],format,sampleCount:samples,
    usage:GPUTextureUsage.RENDER_ATTACHMENT|GPUTextureUsage.TEXTURE_BINDING});
}

/** What the derived shaders expect around them. They keep the GL sense of
 * up in screen positions. Textures that this renderer draws start at the
 * top, so reads from those flip. */
export const common=`
diagnostic(off,derivative_uniformity);
var<private> clipPosition:vec4f;
var<private> fragCoord:vec4f;
var<private> fragDepth:f32;
var<private> vertexIndex:i32;
fn modulo(a:f32,b:f32)->f32{return a-b*floor(a/b);}
fn flipped(p:vec2f)->vec2f{return vec2f(p.x,1.-p.y);}
`;
export const depthRead=(name:string,texture:string)=>`
fn sample_${name}(p:vec2f)->vec4f{
  let size=vec2i(textureDimensions(${texture}));
  return vec4f(textureLoad(${texture},clamp(vec2i(flipped(p)*vec2f(size)),vec2i(0),size-1),0),0.,0.,1.);
}`;

/** A pass over every pixel, from one of the derived shaders. */
export function screen(shading:Shading,block:Block,resources:string,height='1.') {
  const deep=shading.code.includes('fragDepth');
  return `${common}
${block.wgsl}
@group(0) @binding(0) var<uniform> uniforms:Uniforms;
${resources}
${shading.code}
struct Screen{@builtin(position) position:vec4f,@location(0) st:vec2f}
${deep?'struct Deep{@location(0) color:vec4f,@builtin(frag_depth) depth:f32}':''}
@vertex fn vs(@builtin(vertex_index) i:u32)->Screen{
  let p=vec2f(f32((i<<1u)&2u),f32(i&2u));
  return Screen(vec4f(p*2.-1.,0.,1.),p);
}
@fragment fn fs(in:Screen)->${deep?'Deep':'@location(0) vec4f'}{
  ${block.load()}
  ${shading.code.includes('var<private> st:')?'st=in.st;':''}
  fragCoord=vec4f(in.position.x,${height}-in.position.y,in.position.zw);
  fragment_main();
  return ${deep?'Deep(color,fragDepth)':'color'};
}`;
}

export const premultiplied:GPUBlendState={
  color:{srcFactor:'one',dstFactor:'one-minus-src-alpha'},alpha:{srcFactor:'one',dstFactor:'one-minus-src-alpha'}};

/** Behind whatever the host drew closer. The host's buffer stays as it is. */
export const behind=(format:GPUTextureFormat):GPUDepthStencilState=>
  ({format,depthCompare:'less-equal',depthWriteEnabled:false});
/** Depth and stencil state for a draw that leaves the host's buffer alone. */
export const untouched=(format:GPUTextureFormat):GPUDepthStencilState=>
  ({format,depthCompare:'always',depthWriteEnabled:false});
