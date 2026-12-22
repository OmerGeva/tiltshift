import assert from 'node:assert/strict';
import {existsSync,readFileSync,readdirSync,statSync} from 'node:fs';
import test from 'node:test';
import vm from 'node:vm';
import {gzipSync} from 'node:zlib';
import {bytes,source} from '../modules.mjs';
import {Kernel,binary,city,decodeModel,decodeOverview,difference,narrow,same,sameModel,sameOverview,typescript} from './compare.mjs';
import {randomModel,randomOverview,randomTerrain,randomTile,rng} from './random.mjs';
import {compile,compiler,sources} from '../../scripts/wasm.mjs';

const {unpackTile}=await source('src/wire.ts');
const cities=readdirSync('tiles').filter(c=>c!=='earth'&&existsSync(`tiles/${c}/city.json`));
/** The largest tile of a level, then more spread over the sizes. */
function sample(id,level,n) {
  const dir=`tiles/${id}/${level}/`;
  const files=readdirSync(dir).filter(f=>f.endsWith('.bkt')).map(f=>[f,statSync(dir+f).size]).sort((a,b)=>b[1]-a[1]);
  return [...new Set(Array.from({length:n},(_,i)=>files[Math.floor(i/n*files.length)][0]))].map(f=>[f,bytes(dir+f)]);
}

test('real files of every city are identical in both decoders',async()=>{
  const kernel=await Kernel.load(binary);
  for(const id of cities) {
    const {terrain,ways,masks,models}=city(id);
    kernel.city(terrain,ways);
    sameOverview(kernel,bytes(`tiles/${id}/overview.bka`));
    for(const {file,position} of models)sameModel(kernel,bytes(`tiles/${id}/${file}`),position,terrain);
    for(const level of ['0','1','2','3','paint'])for(const [file,data] of sample(id,level,6)) {
      try {same(kernel,data,masks(level,file),terrain,ways);}
      catch(e) {e.message=`${id}/${level}/${file} ${e.message}`;throw e;}
    }
  }
  assert.equal(kernel.traps,0);
});

test('random tiles agree with every command, mask, terrain and replaced road',async()=>{
  const kernel=await Kernel.load(binary);
  let decoded=0,declined=0,terrain;
  for(let seed=0;seed<+(process.env.FUZZ||300);seed++) {
    if(seed%16===0)terrain=randomTerrain(seed>>4);
    const {data,masks,ways}=randomTile(seed);
    kernel.city(terrain,ways);
    try {if(same(kernel,data,masks,terrain,ways,()=>declined++))decoded++;}
    catch(e) {e.message=`seed ${seed} ${e.message}`;throw e;}
  }
  assert.ok(decoded>200&&declined<decoded/20,declined+' declined');
  assert.equal(kernel.traps,0);
});

test('random models and overviews agree with every material and list',async()=>{
  const kernel=await Kernel.load(binary);
  let decoded=0,declined=0,terrain;
  for(let seed=0;seed<+(process.env.FUZZ||300);seed++) {
    if(seed%16===0){terrain=randomTerrain(seed>>4);kernel.city(terrain,[]);}
    const {data,position}=randomModel(seed),decline=()=>declined++;
    try {
      if(sameModel(kernel,data,position,terrain,decline))decoded++;
      if(sameOverview(kernel,randomOverview(seed),decline))decoded++;
    } catch(e) {e.message=`seed ${seed} ${e.message}`;throw e;}
  }
  assert.ok(decoded>400&&declined<decoded/10,`${decoded} decoded, ${declined} declined`);
  assert.equal(kernel.traps,0);
});

/** Cut short, or with a few wrong bytes, mostly near the start. */
function damage(base,k,r) {
  const copy=new Uint8Array(base.slice(0));
  if(k%4===0)return copy.slice(0,Math.floor(r()*copy.length)).buffer;
  for(let n=0;n<1+k%3;n++)copy[Math.floor(r()*(r()<.3?60:copy.length))]=Math.floor(r()*256);
  return copy.buffer;
}
test('damaged files are rejected exactly when TypeScript rejects them',async()=>{
  const kernel=await Kernel.load(binary),r=rng(7),rounds=+(process.env.FUZZ||1200)/100;
  const {terrain,ways,models}=city(cities[0]);
  kernel.city(terrain,ways);
  const tiles=['0','2','3','paint'].flatMap(level=>sample(cities[0],level,12).map(([,data])=>data)).filter(d=>d.byteLength<60000);
  let rejected=0,declined=0,total=0;
  const decline=()=>declined++,tally=mesh=>{total++;if(!mesh)rejected++;};
  for(const data of tiles)for(const base of [data,unpackTile(data)])for(let k=0;k<rounds;k++)
    tally(same(kernel,damage(base,k,r),[],terrain,ways,decline));
  const small=models.map(m=>({...m,data:bytes(`tiles/${cities[0]}/${m.file}`)})).sort((a,b)=>a.data.byteLength-b.data.byteLength)[0];
  for(let k=0;k<10*rounds;k++) {
    tally(sameModel(kernel,damage(small.data,k,r),small.position,terrain,decline));
    const {data,position}=randomModel(k);
    tally(sameModel(kernel,damage(data,k,r),position,terrain,decline));
    tally(sameOverview(kernel,damage(randomOverview(k),k,r),decline));
  }
  assert.ok(rejected>total/4&&rejected<total&&declined<total/50,`${rejected} rejected, ${declined} declined of ${total}`);
});

test('a trap or a large tile leaves a fresh instance behind',async()=>{
  const kernel=await Kernel.load(binary),{terrain,ways}=city(cities[0]);
  kernel.city(terrain,ways);
  const [[,data]]=sample(cities[0],'3',1),want=typescript(data,[],terrain,ways);
  const first=kernel.exports;
  kernel.exports={...first,decode(){throw new WebAssembly.RuntimeError('unreachable');}};
  assert.equal(kernel.tile(data),undefined);
  assert.equal(difference(want,kernel.tile(data)),undefined);
  assert.notEqual(kernel.exports,first);
  kernel.exports.memory.grow(1024);
  assert.equal(difference(want,kernel.tile(data)),undefined);
  assert.equal(kernel.exports,undefined);
  assert.equal(difference(want,kernel.tile(data)),undefined);
  assert.ok(kernel.exports.memory.buffer.byteLength<64*2**20);
});

/** Run the built worker in a context of its own. */
async function worker(globals,messages) {
  const replies=[];
  let wake;
  const self={postMessage(data){replies.push(data);wake?.();}};
  const context=vm.createContext({self,Blob,Response,DecompressionStream,TextDecoder,atob,...globals});
  vm.runInContext(readFileSync('dist/worker.js','utf8'),context);
  for(const data of messages)self.onmessage({data});
  while(replies.length<messages.length-1)await new Promise(done=>wake=done);
  return replies;
}
test('the worker draws the same map without WebAssembly or under a strict CSP',async()=>{
  const {terrain,ways,masks,models}=city(cities[0]);
  const jobs=['0','2','3','paint'].map((level,i)=>{
    const [[file,data]]=sample(cities[0],level,1);
    return {id:i+1,data,masks:masks(level,file),want:typescript(data,masks(level,file),terrain,ways)};
  });
  const {file,position}=models[0],model=bytes(`tiles/${cities[0]}/${file}`),overview=bytes(`tiles/${cities[0]}/overview.bka`);
  jobs.push({id:5,data:model,position,want:decodeModel(model,position,terrain)});
  jobs.push({id:6,data:overview,overview:true,want:decodeOverview(overview)});
  for(const job of jobs.slice(-2))narrow(job.want);
  const messages=[{grid:terrain,ways:[...ways]},...jobs.map(({want,...job})=>job),{id:9,data:new Uint8Array([31,1,2]).buffer},{id:10,data:new ArrayBuffer(12)}];
  let compiled=0;
  const {compile:real,Instance}=WebAssembly;
  const wasm=await worker({WebAssembly:{Instance,async compile(code){compiled++;return real(code);}}},messages);
  const missing=await worker({WebAssembly:undefined},messages);
  const blocked=await worker({WebAssembly:{Instance,async compile(){throw new WebAssembly.CompileError('blocked by CSP');}}},messages);
  assert.equal(compiled,1);
  const sorted=a=>[...a].sort((x,y)=>x.id-y.id);
  for(const {id,want} of jobs) {
    for(const replies of [wasm,missing,blocked]) {
      const {mesh}=replies.find(m=>m.id===id);
      // Arrays from another context have constructors of their own.
      assert.equal(difference(structuredClone(want),structuredClone(mesh)),undefined);
    }
  }
  assert.deepEqual(sorted(wasm).slice(-2).map(m=>m.error),sorted(missing).slice(-2).map(m=>m.error));
  assert.match(sorted(wasm).at(-1).error,/Unsupported tile version/);
});

test('the checked-in binary belongs to its source',{timeout:300000},t=>{
  assert.equal(readFileSync('wasm/mesh.sha256','utf8').trim(),sources(),'wasm/ has changed. Run npm run wasm');
  assert.ok(gzipSync(binary).length<45000);
  if(!compiler())return t.skip('compared by digest only, without this version of Rust');
  assert.ok(compile().equals(readFileSync('wasm/mesh.wasm')),'wasm/mesh.wasm is stale. Run npm run wasm');
});
