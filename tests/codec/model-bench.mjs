// CHANNEL=chrome node tests/codec/model-bench.mjs /path/to/before/dist
// Replay the visible model downloads in both built workers. This covers the
// first view and strict-CSP path, including gzip, roofs and mesh transfer.
// Network, the renderer and the optional WebAssembly module are outside it.
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import {join} from 'node:path';
import {session,watch} from '../engine.mjs';

const before=process.argv[2];
if(!before)throw Error('Pass the previous dist folder as the first argument');
const scripts=[before,'dist'].map(dir=>readFileSync(join(dir,'worker.js'),'utf8'));
const rounds=Number(process.env.ROUNDS??9);
const views={
  station:[-73.975,40.753,16.2,56,-28],
  midtown:[-73.981,40.7546,15.1,61,-10],
  flatiron:[-73.990086,40.740681,17.802,54,-138],
  austin:[-97.7429,30.2678,16.2,56,-28],
  union:[-122.4073,37.7877,16.2,56,-28]
};

await session(async(browser,origin,family)=>{
  for(const [name,view] of Object.entries(views)){
    const page=await browser.newPage({viewport:{width:1440,height:900},deviceScaleFactor:2});
    const errors=watch(page);
    await page.goto(origin+'/world.html?local&view='+view.join(','));
    await page.waitForFunction(()=>window.map?.tiltshift?.getStats().groundTiles);
    const result=await page.evaluate(async({scripts,rounds})=>{
      const layer=map.tiltshift;
      await layer.whenIdle();
      const {city,models,cache}=layer.stream;
      const files=new Map(city.landmarks.flatMap(m=>[[m.file,m],[m.overview,m]]));
      const jobs=models.map(([key],id)=>{
        const m=files.get(key.slice(2)),data=cache.copy(key);
        if(!data)throw Error('Expected compressed '+key);
        const roofHeight=!m.motion&&m.height>=45&&['tower','building'].includes(m.group)?m.height:undefined;
        return {id,data,position:m.position,roofHeight};
      });
      const workers=scripts.map(script=>{
        const url=URL.createObjectURL(new Blob([script],{type:'text/javascript'}));
        const w=new Worker(url);
        URL.revokeObjectURL(url);
        w.postMessage({grid:city.relief,ways:city.landmarks.flatMap(l=>l.replaceWays??[])});
        return w;
      });
      const run=w=>new Promise((resolve,reject)=>{
        let sent=0,received=0,bytes=0;
        const start=performance.now();
        const next=()=>{
          const job=jobs[sent++],data=job.data.slice(0);
          w.postMessage({...job,data},[data]);
        };
        w.onerror=e=>reject(Error(e.message));
        w.onmessage=({data:{mesh,error}})=>{
          if(!mesh){reject(Error(error||'Missing mesh'));return;}
          bytes+=mesh.vertices.byteLength+mesh.indices.byteLength;
          if(++received===jobs.length)resolve({ms:performance.now()-start,bytes});
          else if(sent<jobs.length)next();
        };
        for(let i=0;i<Math.min(jobs.length,8);i++)next();
      });
      if(!jobs.length)throw Error('No visible models');
      const times=[[],[]];
      let expected;
      for(let round=-2;round<rounds;round++)for(const i of round%2?[1,0]:[0,1]){
        const {bytes,ms}=await run(workers[i]);
        expected??=bytes;
        if(!bytes||bytes!==expected)throw Error('Unexpected geometry size');
        if(round>=0)times[i].push(ms);
      }
      for(const worker of workers)worker.terminate();
      const [baseMs,branchMs]=times.map(a=>a.toSorted((a,b)=>a-b)[a.length>>1]);
      return {models:jobs.length,baseMs,branchMs,times};
    },{scripts,rounds});
    assert.deepEqual(errors,[]);
    console.log(JSON.stringify({family,name,...result}));
    await page.close();
  }
});
