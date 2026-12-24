// What a pan asks for before it is on screen.
import test from 'node:test';
import assert from 'node:assert/strict';
import {build} from 'esbuild';

const load=async contents=>{
  const {outputFiles}=await build({stdin:{contents,resolveDir:process.cwd(),loader:'ts'},bundle:true,write:false,format:'esm'});
  return import('data:text/javascript;base64,'+Buffer.from(outputFiles[0].contents).toString('base64'));
};
const {Camera,Predictor,Stream,visibleCells,limits,mobile,toGeo}=await load(`
  export {Camera,toGeo} from './src/camera';
  export {Predictor} from './src/tiles/predictor';
  export {Stream} from './src/stream';
  export {visibleCells,limits,mobile} from './src/tiles/spatial';`);

const city={bounds:[-8192,-8192,8192,8192],landmarks:[],origin:[-74,40.7],scale:[84000,111000]};
const at=(x,y,size=[1440,900],view={})=>
  new Camera(city,{center:toGeo(city,[x,y]),zoom:16.3,pitch:52,bearing:0,altitude:0,...view},...size);
const leaves=cells=>cells.flatMap(c=>c.children.length?leaves(c.children):[c.key]);

/** Pan north in 16 ms steps and return the stream after the last of them. */
function pan({window,size,destination,used=0,from=280,step=22,steps=8}){
  const stream=new Stream({quality:'auto'},city,'/',()=>{},e=>{throw e;},'worker.js');
  stream.pace.window=window;stream.gpuBytes=used;
  let now=1000,camera;
  const clock=performance.now;
  performance.now=()=>now;
  try{
    for(let i=0;i<steps;i++,now+=16)stream.update(camera=at(0,from+i*step,size),true,destination);
  }finally{performance.now=clock;}
  return {stream,camera};
}
/** Node has no worker, page or network. Nothing here ever arrives. */
function offline(run){
  const before={Worker:globalThis.Worker,fetch:globalThis.fetch,window:globalThis.window};
  globalThis.window=globalThis;
  globalThis.Worker=class{postMessage(){}terminate(){}};
  globalThis.fetch=()=>new Promise(()=>{});
  const open=[];
  try{return run(options=>{const made=pan(options);open.push(made.stream);return made;});}
  finally{for(const s of open)s.destroy();Object.assign(globalThis,before);}
}

test('reach extends a pan, but not a zoom or a turn',()=>{
  const lead=reach=>{
    const p=new Predictor();
    let out;
    for(let i=0;i<8;i++)out=p.lead(at(0,i*22,undefined,{zoom:16+i*.03,bearing:i}),true,1000+i*16,reach);
    return out;
  };
  const one=lead(1),two=lead(2),y=7*22;
  assert.ok(Math.abs((two.target[1]-y)/(one.target[1]-y)-2)<.01);
  assert.equal(two.view.zoom,one.view.zoom);
  assert.equal(two.view.bearing,one.view.bearing);
});

test('a quick link asks for the whole edge that a pan will show',()=>offline(pan=>{
  let uncovered=0;
  // Start all over a block, since its border decides what comes into view.
  for(let from=0;from<512;from+=64){
    const {stream,camera}=pan({window:8,from});
    const seen=new Set(leaves(visibleCells(camera,limits)));
    // 1.375 m per ms for twice 172 ms, a little less than the full reach.
    for(const key of leaves(visibleCells(at(0,camera.target[1]+473),limits))){
      if(!seen.has(key))uncovered++;
      assert.ok(stream.wanted.has(key),key+' was not requested from '+from);
    }
  }
  assert.ok(uncovered>0,'the pan uncovers something');
}));

test('a slow link and a flight keep to the blocks around their target',()=>offline(pan=>{
  const quick=pan({window:8}).stream.wanted.size;
  assert.ok(pan({window:3}).stream.wanted.size<quick);
  const far=at(0,5000),{stream}=pan({window:8,destination:far});
  assert.ok(leaves(visibleCells(far,limits)).some(key=>!stream.wanted.has(key)));
}));

test('memory in use holds the edge back',()=>offline(pan=>{
  const quick=pan({window:8}).stream.wanted.size;
  assert.ok(pan({window:8,used:200*1024*1024}).stream.wanted.size<quick);
}));

test('a phone looks along the edge only on a quick link',()=>offline(pan=>{
  const ahead=window=>{
    let count=0;
    for(let from=0;from<512;from+=64){
      const {stream,camera}=pan({window,from,size:[390,844]}),seen=new Set(leaves(visibleCells(camera,mobile)));
      for(const key of stream.wanted)if(/^[0-3]\//.test(key)&&!seen.has(key))count++;
    }
    return count;
  };
  assert.ok(ahead(3)<ahead(8));
}));

test('the far edge queues behind blocks that are as near on screen',()=>offline(pan=>{
  const {stream,camera}=pan({window:8});
  const seen=new Set(leaves(visibleCells(camera,limits)));
  const far=stream.queue.filter(j=>j.cell&&!seen.has(j.key)&&j.cell.priority>1);
  assert.ok(far.length);
  for(const job of far)assert.equal(job.priority,job.cell.priority+1);
}));

test('a stationary camera adapts to measured bandwidth while models are loading',()=>offline(run=>{
  const {stream,camera}=run({window:3,steps:1});
  stream.update(camera);
  stream.busy.clear();
  stream.queue=Array.from({length:64},(_,i)=>({key:'m/'+i,url:'/m/'+i,priority:1}));
  stream.pump();
  assert.equal(stream.busy.size,2,'protect the first ground frame');
  stream.started=true;
  stream.pump();
  assert.equal(stream.busy.size,6);
  for(let i=0;i<8;i++)stream.pace.arrived(50,24000);
  stream.pump();
  assert.ok(stream.busy.size>6);
  assert.equal(stream.busy.size,stream.pace.window);
  stream.pace.stalled();stream.pace.stalled();
  stream.busy.clear();
  stream.pump();
  assert.equal(stream.busy.size,6,'the previous high limit is no longer in force');
}));

/** Start transfers from a queue where every landmark outranks the ground. */
function started({sweeping,ground=20,focus=0,window=12}){
  return offline(run=>{
    const {stream}=run({window,steps:1});
    stream.busy.clear();stream.uploads=[];
    stream.started=true;stream.parallel=window;stream.sweeping=sweeping;
    const jobs=(n,name,priority,cell)=>Array.from({length:n},(_,i)=>({key:name+i,url:name+i,priority,cell}));
    stream.queue=[...jobs(focus,'m/focus',-98),...jobs(20,'m/',-4),...jobs(ground,'3/',1,{level:3}),...jobs(9,'paint/',7,{level:3})];
    stream.pump();
    const keys=[...stream.busy.keys()],count=name=>keys.filter(k=>k.startsWith(name)).length;
    return {models:count('m/'),ground:count('3/'),paint:count('paint/')};
  });
}
test('landmarks leave most of the link to the ground during a pan',()=>{
  assert.deepEqual(started({sweeping:true}),{models:4,ground:8,paint:0});
  assert.deepEqual(started({sweeping:false}),{models:12,ground:0,paint:0});
});
test('landmarks use the whole link once no ground waits',()=>{
  assert.deepEqual(started({sweeping:true,ground:3}),{models:9,ground:3,paint:0});
  assert.deepEqual(started({sweeping:true,ground:0}),{models:12,ground:0,paint:0});
});
test('the landmark that the view opened with keeps its place',()=>{
  assert.deepEqual(started({sweeping:true,focus:6}),{models:6,ground:6,paint:0});
});
test('only a pan on a quick link holds landmarks back',()=>{
  offline(run=>{
    assert.equal(run({window:8}).stream.sweeping,true);
    assert.equal(run({window:3}).stream.sweeping,false);
    assert.equal(run({window:8,destination:at(0,3000)}).stream.sweeping,false);
  });
});

test('a departing scene releases downloads and resumes at the current camera',()=>offline(pan=>{
  const {stream}=pan({window:6,steps:1});
  const busy=[...stream.busy.values()];
  assert.ok(busy.length>0);
  const first=new AbortController(),second=new AbortController();
  stream.pauseDownloads(first.signal);
  assert.ok(busy.every(r=>r.controller.signal.aborted));
  assert.equal(stream.busy.size,0);
  stream.update(at(4096,-3072),false);
  assert.equal(stream.busy.size,0);
  assert.ok(stream.queue.length>0);
  assert.equal(stream.rest,undefined);
  stream.pauseDownloads(second.signal);
  first.abort();
  assert.equal(stream.busy.size,0,'the newer pause is still active');
  second.abort();
  assert.ok(stream.busy.size>0);
  assert.ok([...stream.busy.keys()].every(k=>stream.wanted.has(k)));
  assert.equal(stream.failed.size,0);
}))

test('pausing leaves decoding jobs and interactive previews alone',()=>offline(pan=>{
  const {stream}=pan({window:6,steps:1});
  const [decoding]=stream.busy.values();
  stream.messages.set(decoding.id,decoding);
  const pause=new AbortController();
  stream.preview=new Map();
  stream.pauseDownloads(pause.signal);
  assert.equal(stream.paused,undefined);
  stream.preview=undefined;
  stream.pauseDownloads(pause.signal);
  assert.equal(stream.busy.get(decoding.job.key),decoding);
  assert.ok(!decoding.controller.signal.aborted);
  stream.destroy();
  pause.abort();
  assert.equal(stream.busy.size,0);
}))
