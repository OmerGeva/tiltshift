import {narrow} from './tiles/clusters';
import { decodeModel, decodeTile, decodeOverview } from './decode';
import {Kernel} from './wasm';
import type { Mask, Vec3 } from './types';
import type {Relief} from './terrain';
/** The gzipped module in base64. A worker started from a blob can't resolve
 * the address of a second file. */
declare const __WASM__:string;
let terrain:Relief|undefined;
let replaced=new Set<number>();
interface Work { overview?:boolean; grid?:Relief; ways?:number[]; id:number; data:ArrayBuffer; masks?:Mask[]; position?:Vec3 }

const gunzip=(data:BlobPart)=>
  new Response(new Blob([data]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer();
// Compile while the first tile is on the wire. TypeScript takes over for
// good in an old browser or under a CSP without 'wasm-unsafe-eval'.
let kernel:Kernel|undefined;
const ready=(async()=>{
  const code=gunzip(Uint8Array.from(atob(__WASM__),c=>c.charCodeAt(0)));
  kernel=await Kernel.load(code);
  kernel?.city(terrain,replaced);
})().catch(()=>{});

self.onmessage = async ({data:{id,data,masks,position,grid,ways,overview}}:MessageEvent<Work>)=>{
  try {
    if(ways){terrain=grid;replaced=new Set(ways);kernel?.city(terrain,replaced);return;}
    let raw=data;
    if (new Uint8Array(raw)[0]===31)raw=await gunzip(raw);
    await ready;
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
