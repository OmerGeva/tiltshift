import test from 'node:test';
import assert from 'node:assert/strict';
import {build} from 'esbuild';

const load=async file=>{
  const {outputFiles}=await build({entryPoints:[file],bundle:true,write:false,format:'esm'});
  return import('data:text/javascript;base64,'+Buffer.from(outputFiles[0].contents).toString('base64'));
};
const {Pace}=await load('src/tiles/pace.ts');
const {hit}=await load('src/visibility.ts');
const {Stream}=await load('src/stream.ts');
const {Program}=await load('src/gl/renderer.ts');
const {ShadowClock}=await load('src/gl/light.ts');

test('a quick link opens after a few tiles and a slow one closes it',()=>{
  const pace=new Pace();
  assert.equal(pace.roomy,false);
  for(let i=0;i<8;i++)pace.arrived(75,3000);
  assert.equal(pace.roomy,false,'tiny files only measure latency');
  for(let i=0;i<3;i++)pace.arrived(150,27000);
  assert.equal(pace.roomy,true);
  for(let i=0;i<20;i++)pace.arrived(150,27000);
  assert.equal(pace.window,8);
  pace.arrived(900,27000);
  assert.equal(pace.roomy,false);
  for(let i=0;i<9;i++)pace.arrived(3000,27000);
  assert.equal(pace.window,2);
});
test('only a link that stays quick goes past eight transfers',()=>{
  const pace=new Pace();
  for(let i=0;i<5;i++)pace.arrived(90,27000);
  assert.equal(pace.window,8);
  for(let i=0;i<20;i++)pace.arrived(90,27000);
  assert.equal(pace.window,24);
  // The transfers now hold each other up, but none is late yet.
  pace.arrived(200,27000);
  assert.equal(pace.window,22);
  for(let i=0;i<20;i++)pace.arrived(200,27000);
  assert.equal(pace.window,8);
  assert.equal(pace.roomy,true);
  // 5 Mbps with 120 ms of latency, shared by eight.
  for(const bytes of [27000,69000,14000,30000])pace.arrived(120+bytes/78,bytes);
  assert.ok(pace.window<=8);
});
test('1.5 Mbps with 150 ms of latency never counts as quick',()=>{
  const pace=new Pace();
  for(const bytes of [27000,69000,14000,130000,30000,18000,90000])for(let i=0;i<4;i++)pace.arrived(150+bytes/187.5,bytes);
  assert.equal(pace.roomy,false);
});

test('sight lines agree with a walk over every sample',()=>{
  let seed=7;const random=()=>(seed=seed*16807%2147483647)/2147483647;
  const slow=(g,eye,end,tolerance)=>{
    const dx=end[0]-eye[0],dy=end[1]-eye[1],dz=end[2]-eye[2],x=eye[0]-g.x,y=eye[1]-g.y;
    if(Math.min(eye[2],end[2])>g.top+tolerance)return Infinity;
    const tx=-x/(dx||1e-9),ty=-y/(dy||1e-9),ux=(g.width*g.step-x)/(dx||1e-9),uy=(g.height*g.step-y)/(dy||1e-9);
    let t=Math.max(0,Math.min(tx,ux),Math.min(ty,uy));
    const last=Math.min(1,Math.max(tx,ux),Math.max(ty,uy));
    if(dz<0)t=Math.max(t,(g.top-eye[2])/dz);
    const dt=g.step*.62/Math.max(1,Math.abs(dx),Math.abs(dy));
    for(;t<=last;t+=dt){
      const u=Math.floor((x+t*dx)/g.step),v=Math.floor((y+t*dy)/g.step);
      if(u<0||u>=g.width||v<0||v>=g.height)continue;
      const h=g.values[u+v*g.width];
      if(h&&h*.1>eye[2]+dz*t+tolerance)return t;
    }
    return Infinity;
  };
  let blocked=0,differ=0;
  for(let n=0;n<6000;n++){
    const width=5+Math.floor(random()*150),height=5+Math.floor(random()*150),step=3.5;
    const values=new Uint16Array(width*height);
    for(let k=0;k<14;k++){
      const a=Math.floor(random()*width),b=Math.floor(random()*height),h=Math.floor(random()*1500);
      for(let j=b;j<Math.min(height,b+9);j++)for(let i=a;i<Math.min(width,a+9);i++)values[j*width+i]=h;
    }
    const g={x:-200,y:-150,width,height,step,top:150,values};
    const eye=[random()*1400-700,random()*1400-700,random()*500+2],end=[random()*600-250,random()*600-200,random()*30];
    if(n%50===0)end[0]=eye[0];
    if(n%70===0)end[2]=eye[2]+40;
    const a=slow(g,eye,end,1),b=hit(g,eye,end,1);
    if(a<Infinity)blocked++;
    if((a<Infinity)!==(b<Infinity)||a<Infinity&&Math.abs(a-b)>1e-6)differ++;
  }
  assert.ok(blocked>800);
  assert.ok(differ<=2,differ+' differ');
});

test('late tiles share a shadow redraw, and the last one is never lost',()=>{
  const clock=new ShadowClock(),a=[{id:1}],b=[{id:1},{id:2}],one={},two={},three={};
  assert.equal(clock.due('x',a,one),true);
  assert.equal(clock.due('x',a,two),false);
  assert.equal(clock.late,false);
  assert.equal(clock.due('x',b,three),false);
  assert.equal(clock.late,true);
  assert.equal(clock.due('x',b,three),true,'the camera came to rest');
  assert.equal(clock.late,false);
  assert.equal(clock.due('y',b,one),true,'the footprint moved');
});

test('bytes from the browser cache and abandoned transfers are judged correctly',()=>{
  const real=performance.getEntriesByName;
  const pace=new Pace();
  try{
    performance.getEntriesByName=()=>[{startTime:performance.now(),encodedBodySize:27000,transferSize:300}];
    for(let i=0;i<9;i++)pace.arrived(4,27000,'http://x/tile');
    assert.equal(pace.roomy,false,'a revalidated file is not a download');
    performance.getEntriesByName=()=>[];
    for(let i=0;i<9;i++)pace.arrived(4,27000,'http://x/tile');
    assert.equal(pace.roomy,false,'the log is full');
    performance.getEntriesByName=()=>[{startTime:performance.now(),encodedBodySize:27000,transferSize:27300}];
    for(let i=0;i<9;i++)pace.arrived(4,27000,'http://x/tile');
    assert.ok(pace.window>=8);
  }finally{performance.getEntriesByName=real;}
  pace.stalled();pace.stalled();
  assert.equal(pace.roomy,false);
});

test('a tile on screen gives up on a stalled early download and fetches again',async()=>{
  const {Worker:before,fetch:real}=globalThis,asked=[];
  globalThis.Worker=class{postMessage(){}terminate(){}};
  globalThis.fetch=(url)=>{asked.push(url);return Promise.resolve(new Response(new ArrayBuffer(8)));};
  let stream;
  try{
    stream=new Stream({},{bounds:[0,0,512,512],landmarks:[]},'/',()=>{},e=>{throw e;},'worker.js');
    const controller=new AbortController();
    stream.ahead.set('3/0_0',{done:new Promise(()=>{}),controller});
    stream.queue=[{key:'3/0_0',url:'/3/0_0.bkt',priority:0}];
    stream.pump();
    assert.equal(asked.length,0);
    await new Promise(done=>setTimeout(done,1100));
    assert.equal(controller.signal.aborted,true);
    assert.equal(stream.ahead.size,0);
    assert.deepEqual(asked,['/3/0_0.bkt']);
  }finally{stream?.destroy();globalThis.Worker=before;globalThis.fetch=real;}
});

test('a deferred shader failure is reported on every use, never drawn',()=>{
  let asked=0,used=0;
  const gl=new Proxy({},{get:(_,name)=>({
    createProgram:()=>({}),createShader:()=>({}),getShaderInfoLog:()=>'bad shader',
    getShaderParameter:()=>{asked++;return false;},useProgram:()=>used++,
  })[name]??(/^[A-Z_]+$/.test(name)?name:()=>{})});
  const program=new Program(gl,'','',true);
  assert.equal(asked,0);
  for(let i=0;i<3;i++)assert.throws(()=>program.use(),/bad shader/);
  assert.equal(used,0);
  assert.throws(()=>new Program(gl,'',''),/bad shader/);
});

test('a first stop fetches ahead once its own tiles have shown a quick link',async()=>{
  const before={Worker:globalThis.Worker,fetch:globalThis.fetch,window:globalThis.window,document:globalThis.document};
  const asked=[],city={bounds:[-4096,-4096,4096,4096],landmarks:[],origin:[-74,40.7],scale:[84000,111000]};
  globalThis.window=globalThis;globalThis.document={hidden:false};
  globalThis.Worker=class{postMessage(){}terminate(){}};
  globalThis.fetch=url=>{asked.push(url);return Promise.resolve(new Response(new ArrayBuffer(8)));};
  let stream;
  try{
    stream=new Stream({},city,'/',()=>{},e=>{throw e;},'worker.js');
    let checks=0;
    stream.wander=()=>{checks++;};
    const rest=stream.rest={camera:{},budget:[],timer:0};
    stream.queue=[{key:'x',url:'/x',priority:0}];
    await stream.collect(rest);
    assert.equal(stream.pace.roomy,false);
    assert.equal(checks,1,'it looks again after the visible tiles');
    stream.queue=[];
    await stream.collect(rest);
    assert.equal(checks,1,'a slow link is left alone');
    assert.equal(asked.length,0);
  }finally{stream?.destroy();Object.assign(globalThis,before);}
});

test('only a sustained group of quick model responses opens more slots',()=>{
  const pace=new Pace();
  for(let i=0;i<40;i++){
    pace.arrived(81,5000,'',true);
    pace.arrived(4,5000,'',true);
    pace.arrived(42,5000);
  }
  assert.equal(pace.window,3);
  for(let i=0;i<7;i++)pace.arrived(45,5000,'',true);
  assert.equal(pace.window,3);
  pace.arrived(45,5000,'',true);
  assert.equal(pace.window,10);
  for(let i=0;i<32;i++)pace.arrived(45,5000,'',true);
  assert.equal(pace.window,16);
  pace.arrived(780,5000,'',true);
  assert.equal(pace.window,8);
});

test('cached models and groups separated by a stall or a long gap cannot open slots',t=>{
  let now=1000,cached=true;
  t.mock.method(performance,'now',()=>now);
  t.mock.method(performance,'getEntriesByName',()=>[
    {startTime:now-50,encodedBodySize:10000,transferSize:cached?0:10300}
  ]);
  const pace=new Pace();
  const model=()=>pace.arrived(50,10000,'/landmark',true);
  for(let i=0;i<10;i++)model();
  assert.equal(pace.window,3);
  cached=false;
  model();model();model();
  now+=71; // 121 ms from the first request, including its round trip.
  model();
  assert.equal(pace.window,3);
  pace.stalled();
  model();model();model();
  assert.equal(pace.window,2);
  now+=69;
  model();
  assert.equal(pace.window,10);
});
