import type {Batch} from '../gl/scene';
import type {Geometry} from '../mesh';
import type {MotionKey,Vec3} from '../types';
import type {PageMask} from '../tiles/pages';
import {TYPES,UNPAGED,type Crowds} from './crowd';
import {bufferOf} from './device';

let serial=0;
const CROSSWALK=24;

export class MeshBatch implements Batch {
  readonly id=++serial;
  readonly bytes:number;
  readonly count:number;
  readonly panes:number;
  readonly vertexCount:number;
  private compact:boolean;
  private plainModel:boolean;
  colors?:GPUBuffer;
  get shape():'compact'|'full'|'painted'|'model'|'paintedModel'{
    if(this.plainModel)return this.colors?'paintedModel':'model';
    return this.colors?'painted':this.compact?'compact':'full';
  }
  /** A crosswalk leaves out the road between its stripes. */
  readonly holes:boolean;
  readonly format:GPUIndexFormat;
  readonly clusters:Geometry['clusters'];
  readonly groundIndices:Geometry['groundIndices'];
  readonly instances:Geometry['instances'];
  readonly labels:Geometry['labels'];
  readonly water:Geometry['water'];
  readonly field:Geometry['field'];
  readonly vertices:GPUBuffer;
  readonly indices:GPUBuffer;
  readonly crowd?:NonNullable<ReturnType<Crowds['upload']>>;
  readonly wires?:{corners:GPUBuffer;spans:GPUBuffer;count:number};
  landmark?:string;
  motion?:MotionKey[];
  offset?:Vec3;
  private page=UNPAGED;
  private mask?:PageMask;
  constructor(private device:GPUDevice,crowds:Crowds,mesh:Geometry) {
    const {vertices,indices,clusters,water,field,wires,instances,compact}=mesh;
    this.compact=!!compact;
    this.vertexCount=vertices.byteLength/(compact?16:32);
    this.format=indices.BYTES_PER_ELEMENT===2?'uint16':'uint32';
    this.panes=mesh.paneIndices??0;
    this.count=indices.length-this.panes;
    this.clusters=clusters;this.groundIndices=mesh.groundIndices;
    this.instances=instances;this.labels=mesh.labels;this.water=water;this.field=field;
    this.holes=!compact&&hasKind(vertices,CROSSWALK);
    const model=!compact&&field&&!field.spans&&!mesh.groundIndices?plainBuffer(device,vertices):undefined;
    this.plainModel=!!model;
    this.vertices=model??bufferOf(device,vertices,GPUBufferUsage.VERTEX);
    this.indices=bufferOf(device,indices,GPUBufferUsage.INDEX);
    this.crowd=crowds.upload(mesh);
    this.bytes=indices.byteLength+this.vertices.size+(clusters?.byteLength??0)+(water?.byteLength??0)+
      (field?.values.byteLength??0)+(field?.owners?.byteLength??0)+(field?.spans?.byteLength??0)+
      (wires?.byteLength??0)+instances.reduce((n,a)=>n+a.byteLength,0);
    if(wires)this.wires={count:(wires.length-8)/11,
      corners:bufferOf(device,wires.subarray(0,8),GPUBufferUsage.VERTEX),
      spans:bufferOf(device,wires.subarray(8),GPUBufferUsage.VERTEX)};
  }
  get cover(){return this.mask;}
  set cover(mask:PageMask|undefined){
    this.mask=mask;
    const page=mask?.level??UNPAGED;
    if(page===this.page)return;
    this.page=page;
    if(this.crowd)this.device.queue.writeBuffer(this.crowd.buffer,TYPES*4,new Uint32Array([page]));
  }
  tint(data?:Uint8Array<ArrayBuffer>){
    if(!data){this.colors?.destroy();this.colors=undefined;}
    else if(this.colors)this.device.queue.writeBuffer(this.colors,0,data);
    else this.colors=bufferOf(this.device,data,GPUBufferUsage.VERTEX|GPUBufferUsage.COPY_DST);
  }
  destroy() {
    this.colors?.destroy();
    this.vertices.destroy();this.indices.destroy();this.crowd?.buffer.destroy();
    this.wires?.corners.destroy();this.wires?.spans.destroy();
  }
}

/** Most models have no UVs or dimensions. Where every bit of those lanes
 * is zero, copy just position, normal and material into the mapped buffer. */
function plainBuffer(device:GPUDevice,vertices:ArrayBuffer) {
  const words=new Uint32Array(vertices);
  if(!words.length)return;
  for(let i=0;i<words.length;i+=8)if(words[i+5]|words[i+6]|words[i+7])return;
  const buffer=device.createBuffer({size:words.length/8*20,usage:GPUBufferUsage.VERTEX,mappedAtCreation:true});
  const dst=new Uint32Array(buffer.getMappedRange());
  for(let i=0,j=0;i<words.length;i+=8,j+=5){
    dst[j]=words[i];dst[j+1]=words[i+1];dst[j+2]=words[i+2];
    dst[j+3]=words[i+3];dst[j+4]=words[i+4];
  }
  buffer.unmap();
  return buffer;
}

function hasKind(vertices:ArrayBuffer,kind:number) {
  const words=new Uint32Array(vertices);
  for(let i=4;i<words.length;i+=8)if((words[i]&255)===kind)return true;
  return false;
}
