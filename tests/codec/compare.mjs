// Shared by the tests of the WebAssembly decoder. Everything the TypeScript
// returns has to come back with the same types and bits.
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import {json,bytes,source} from '../modules.mjs';

export const {decodeTile,decodeOverview,decodeModel,SIZES}=await source('src/decode.ts');
export const {narrow}=await source('src/tiles/clusters.ts');
export const {parseRelief}=await source('src/terrain.ts');
export const {Kernel}=await source('src/wasm.ts');
export const binary=readFileSync(process.env.WASM||'wasm/mesh.wasm');

export function typescript(data,masks,terrain,ways) {
  const mesh=decodeTile(data,masks,terrain,ways);
  narrow(mesh);
  return mesh;
}
/** Path of the first difference, or undefined. */
export function difference(a,b,path='mesh') {
  if(Object.is(a,b))return;
  if(typeof a!=='object'||typeof b!=='object'||!a||!b)return `${path}: ${a} and ${b}`;
  if(a.constructor.name!==b.constructor.name)return `${path}: ${a.constructor.name} and ${b.constructor.name}`;
  if(a instanceof ArrayBuffer||ArrayBuffer.isView(a)) {
    const view=v=>v instanceof ArrayBuffer?Buffer.from(v):Buffer.from(v.buffer,v.byteOffset,v.byteLength);
    const p=view(a),q=view(b);
    if(p.equals(q))return;
    if(p.length!==q.length)return `${path}: ${p.length} and ${q.length} bytes`;
    const at=p.findIndex((v,i)=>v!==q[i])&~3;
    return `${path}: byte ${at} of ${p.length}, ${p.subarray(at,at+4).toString('hex')} and ${q.subarray(at,at+4).toString('hex')}`;
  }
  for(const key of new Set([...Object.keys(a),...Object.keys(b)])) {
    const d=difference(a[key],b[key],path+'.'+key);
    if(d)return d;
  }
}
/** Both decoders agree on a file, or both reject it. A few made-up files are
 * left to TypeScript, and `declined` hears of those. */
export function agree(oracle,got,declined) {
  let want,error;
  try {want=oracle();} catch(e) {error=e;}
  if(error)assert.equal(got,undefined,'WebAssembly accepts what TypeScript rejects: '+error);
  else if(!got&&declined)declined();
  else if(!got)assert.fail('WebAssembly rejects a good file');
  else assert.equal(difference(want,got),undefined);
  return want;
}
export const same=(kernel,data,masks,terrain,ways,declined)=>
  agree(()=>typescript(data,masks,terrain,ways),kernel.tile(data,masks),declined);
export const sameOverview=(kernel,data,declined)=>
  agree(()=>{const mesh=decodeOverview(data);narrow(mesh);return mesh;},kernel.overview(data),declined);
export const sameModel=(kernel,data,position,terrain,declined)=>
  agree(()=>{const mesh=decodeModel(data,position,terrain);narrow(mesh);return mesh;},kernel.model(data,position),declined);
export function city(id) {
  const doc=json(`tiles/${id}/city.json`);
  const terrain=doc.terrain?parseRelief(bytes(`tiles/${id}/${doc.terrain}`)):undefined;
  const ways=new Set(doc.landmarks.flatMap(l=>l.replaceWays??[]));
  const all=doc.landmarks.flatMap(l=>l.masks);
  const masks=(level,file)=>{
    const [,i,j]=/(-?\d+)_(-?\d+)/.exec(file).map(Number),size=level==='paint'?512:SIZES[level],pad=120;
    return all.filter(({ring})=>{
      const x=ring.map(p=>p[0]),y=ring.map(p=>p[1]);
      return Math.min(...x)<=(i+1)*size+pad&&Math.max(...x)>=i*size-pad&&Math.min(...y)<=(j+1)*size+pad&&Math.max(...y)>=j*size-pad;
    });
  };
  const models=doc.landmarks.flatMap(l=>[l.file,l.overview].filter(Boolean).map(file=>({file,position:l.position})));
  // A small survey can consist entirely of the four ground levels.
  const levels=['0','1','2','3'];
  if(doc.pavement)levels.push('paint');
  return {terrain,ways,masks,models,levels};
}
