// Run the built worker in a real browser, with and without a strict CSP, and
// compare its meshes with those of the TypeScript decoder in Node.
//   npm run build && BROWSER=webkit node tests/codec/browser.mjs
import assert from 'node:assert/strict';
import {createHash} from 'node:crypto';
import {readFileSync,readdirSync,statSync} from 'node:fs';
import http from 'node:http';
import {chromium,firefox,webkit} from 'playwright';
import {bytes} from '../modules.mjs';
import {city,decodeModel,decodeOverview,narrow,typescript} from './compare.mjs';

const {terrain,ways,masks,models}=city('new-york'),root='tiles/new-york/',rounds=+(process.env.ROUNDS||5);
const jobs=['0','1','2','3','paint'].flatMap(level=>{
  const files=readdirSync(root+level).filter(f=>f.endsWith('.bkt')).map(f=>[f,statSync(root+level+'/'+f).size]).sort((a,b)=>b[1]-a[1]);
  return [0,.05,.3].map(q=>files[Math.floor(q*files.length)][0]).map(file=>({path:level+'/'+file,masks:masks(level,file)}));
});
jobs.push(...models.map(({file,position})=>({path:file,position})),{path:'overview.bka',overview:true});
for(const [i,job] of jobs.entries()) {
  const data=bytes(root+job.path);
  const mesh=job.overview?decodeOverview(data):job.position?decodeModel(data,job.position,terrain):typescript(data,job.masks,terrain,ways);
  if(!job.masks)narrow(mesh);
  job.id=i+1;
  job.want=[mesh.vertices,mesh.indices,mesh.clusters,mesh.water,mesh.field?.values,mesh.wires,...mesh.instances].map(digest);
}
function digest(a) {
  return a&&createHash('sha256').update(a instanceof ArrayBuffer?new Uint8Array(a):new Uint8Array(a.buffer,a.byteOffset,a.byteLength)).digest('hex');
}

const policies={open:undefined,wasm:"script-src 'self' 'wasm-unsafe-eval'; worker-src blob:",strict:"script-src 'self'; worker-src blob:"};
const server=http.createServer((req,res)=>{
  const url=new URL(req.url,'http://localhost'),policy=policies[url.pathname.slice(1)];
  if(policy)res.setHeader('Content-Security-Policy',policy);
  if(url.pathname==='/worker.js')res.end(readFileSync('dist/worker.js'));
  else if(url.pathname.startsWith('/tiles/')&&jobs.some(j=>url.pathname==='/'+root+j.path))res.end(readFileSync('.'+url.pathname));
  else {res.setHeader('Content-Type','text/html');res.end('<!doctype html><title>Decoder</title>');}
});
await new Promise(done=>server.listen(0,'127.0.0.1',done));
const family=process.env.BROWSER||'chromium';
const browser=await ({chromium,firefox,webkit})[family].launch({channel:family==='chromium'?process.env.CHANNEL:undefined});
/** In the page: decode everything a few times, one after another. */
async function run({jobs,terrain,ways,root,rounds}) {
  const watch=`{const f=WebAssembly.compile;WebAssembly.compile=b=>f.call(WebAssembly,b).then(
    m=>{self.postMessage({compiled:true});return m;},e=>{self.postMessage({compiled:false});throw e;});}`;
  const code=await (await fetch('/worker.js')).text();
  const worker=new Worker(URL.createObjectURL(new Blob([watch,code],{type:'text/javascript'})));
  let compiled,wake,fail;
  worker.onmessage=({data})=>{if('compiled' in data)compiled=data.compiled;else wake(data);};
  worker.onerror=e=>fail(Error(e.message));
  if(terrain.detail)terrain.detail.offsets=new Map(terrain.detail.offsets.map(([k,v])=>[k,Int16Array.from(v)]));
  worker.postMessage({grid:{...terrain,values:Int16Array.from(terrain.values)},ways});
  const hex=async a=>a&&[...new Uint8Array(await crypto.subtle.digest('SHA-256',a))].map(v=>v.toString(16).padStart(2,'0')).join('');
  const results=[];
  for(const {path,...job} of jobs) {
    const data=await (await fetch('/'+root+path)).arrayBuffer(),times=[];
    let mesh;
    for(let k=0;k<rounds;k++) {
      const copy=data.slice(0),start=performance.now();
      const reply=await new Promise((done,no)=>{wake=done;fail=no;worker.postMessage({...job,data:copy},[copy]);});
      times.push(performance.now()-start);
      if(reply.error)throw Error(path+' '+reply.error);
      mesh=reply.mesh;
    }
    const got=[mesh.vertices,mesh.indices,mesh.clusters,mesh.water,mesh.field?.values,mesh.wires,...mesh.instances];
    results.push({got:await Promise.all(got.map(hex)),ms:times.sort((a,b)=>a-b)[times.length>>1]});
  }
  return {compiled,results};
}
try {
  const plain={...terrain,values:[...terrain.values],detail:terrain.detail&&{...terrain.detail,offsets:[...terrain.detail.offsets].map(([k,v])=>[k,[...v]])}};
  for(const policy of Object.keys(policies)) {
    const page=await browser.newPage();
    await page.goto(`http://127.0.0.1:${server.address().port}/${policy}`);
    const {compiled,results}=await page.evaluate(run,{jobs:jobs.map(({want,...job})=>job),terrain:plain,ways:[...ways],root,rounds});
    const off=jobs.filter((job,i)=>job.want.some((w,k)=>(w??null)!==(results[i].got[k]??null))).map(j=>j.path);
    const total=results.reduce((sum,r)=>sum+r.ms,0);
    console.log(`${family} ${policy}: WebAssembly ${compiled}, ${jobs.length-off.length} of ${jobs.length} files identical to Node, ${total.toFixed(1)} ms`);
    // The fallback uses the engine's own Math.hypot, which may round differently.
    if(compiled||family==='chromium')assert.deepEqual(off,[]);
    // Not every browser applies the policy of a page to WebAssembly in a worker.
    if(policy!=='strict')assert.equal(compiled,true);
    await page.close();
  }
} finally {
  await browser.close();
  server.close();
}
