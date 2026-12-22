import {narrow} from './tiles/clusters';
import { decodeModel, decodeTile, decodeOverview } from './decode';
import {Kernel} from './wasm';
import type { Mask, Vec3 } from './types';
import type {Relief} from './terrain';
let terrain:Relief|undefined;
let replaced=new Set<number>();
interface Work { code?:string; overview?:boolean; grid?:Relief; ways?:number[]; id:number; data:ArrayBuffer; masks?:Mask[]; position?:Vec3 }

const gunzip=(data:BlobPart)=>
  new Response(new Blob([data]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer();
// TypeScript builds every mesh until the module has loaded. It carries on in
// an old browser, under a CSP without 'wasm-unsafe-eval' or if the file can't
// be fetched. The stream says when a download won't hold up the map.
let kernel:Kernel|undefined;
async function load(url:string) {
  const next=await Kernel.load(async()=>{
    const response=await fetch(url,{priority:'low'});
    if(!response.ok)throw Error('HTTP '+response.status);
    const file=await response.arrayBuffer();
    return new Uint8Array(file)[0]===31?gunzip(file):file;
  });
  next?.city(terrain,replaced);
  kernel=next;
}

self.onmessage = async ({data:{id,data,masks,position,grid,ways,overview,code}}:MessageEvent<Work>)=>{
  if(code){void load(code);return;}
  try {
    if(ways){terrain=grid;replaced=new Set(ways);kernel?.city(terrain,replaced);return;}
    let raw=data;
    if (new Uint8Array(raw)[0]===31)raw=await gunzip(raw);
    let mesh=overview?kernel?.overview(raw):position?kernel?.model(raw,position):kernel?.tile(raw,masks);
    if(!mesh){
      mesh=overview?decodeOverview(raw):position?decodeModel(raw,position,terrain):decodeTile(raw,masks,terrain,replaced);
      narrow(mesh);
    }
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
