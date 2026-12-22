import {narrow} from './tiles/clusters';
import { decodeModel, decodeTile, decodeOverview } from './decode';
import type { Mask, Vec3 } from './types';
import type {Relief} from './terrain';
let terrain:Relief|undefined;
let replaced=new Set<number>();
interface Work { overview?:boolean; grid?:Relief; ways?:number[]; id:number; data:ArrayBuffer; masks?:Mask[]; position?:Vec3 }

self.onmessage = async ({data:{id,data,masks,position,grid,ways,overview}}:MessageEvent<Work>)=>{
  try {
    if(ways){terrain=grid;replaced=new Set(ways);return;}
    let raw=data;
    if (new Uint8Array(raw)[0]===31) {
      const stream = new Blob([raw]).stream().pipeThrough(new DecompressionStream('gzip'));
      raw=await new Response(stream).arrayBuffer();
    }
    const mesh=overview?decodeOverview(raw):position?decodeModel(raw,position,terrain):decodeTile(raw,masks,terrain,replaced);
    narrow(mesh);
    const transfer=[mesh.vertices,mesh.indices.buffer,...mesh.instances.map(a=>a.buffer)];
    if(mesh.clusters)transfer.push(mesh.clusters.buffer);
    if(mesh.field)transfer.push(mesh.field.values.buffer);
    if(mesh.water)transfer.push(mesh.water.buffer);
    if(mesh.wires)transfer.push(mesh.wires.buffer);
    self.postMessage({id,mesh},{transfer});
  } catch (error) {
    self.postMessage({id,error:String(error)});
  }
};
