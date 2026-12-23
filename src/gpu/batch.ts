import {pagesWithWater} from '../gl/pools';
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
  readonly shape:'compact'|'full';
  /** A crosswalk leaves out the road between its stripes. */
  readonly holes:boolean;
  readonly format:GPUIndexFormat;
  readonly clusters:Geometry['clusters'];
  readonly groundIndices:Geometry['groundIndices'];
  readonly instances:Geometry['instances'];
  readonly labels:Geometry['labels'];
  readonly water:Geometry['water'];
  readonly pools?:Int32Array;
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
    this.shape=compact?'compact':'full';
    this.format=indices.BYTES_PER_ELEMENT===2?'uint16':'uint32';
    this.panes=mesh.paneIndices??0;
    this.count=indices.length-this.panes;
    this.clusters=clusters;this.groundIndices=mesh.groundIndices;
    this.pools=pagesWithWater(mesh);
    this.instances=instances;this.labels=mesh.labels;this.water=water;this.field=field;
    this.holes=!compact&&hasKind(vertices,CROSSWALK);
    this.vertices=bufferOf(device,vertices,GPUBufferUsage.VERTEX);
    this.indices=bufferOf(device,indices,GPUBufferUsage.INDEX);
    this.crowd=crowds.upload(mesh);
    this.bytes=indices.byteLength+vertices.byteLength+(clusters?.byteLength??0)+(water?.byteLength??0)+
      (field?.values.byteLength??0)+(wires?.byteLength??0)+instances.reduce((n,a)=>n+a.byteLength,0);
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
  destroy() {
    this.vertices.destroy();this.indices.destroy();this.crowd?.buffer.destroy();
    this.wires?.corners.destroy();this.wires?.spans.destroy();
  }
}

function hasKind(vertices:ArrayBuffer,kind:number) {
  const words=new Uint32Array(vertices);
  for(let i=4;i<words.length;i+=8)if((words[i]&255)===kind)return true;
  return false;
}
