// Pinch, pan north through Central Park, reverse and zoom back in while
// detail is still arriving. Run after npm run build. Network rates are
// bytes per second. Time and traffic are observations, not CI thresholds.
import assert from 'node:assert/strict';
import {setTimeout as wait} from 'node:timers/promises';
import {writeFile} from 'node:fs/promises';
import {session,watch} from '../engine.mjs';

const {BPS='187500',RTT='150',CPU='1',THEME='day',VIEW='390,844,3',OUT,ORIGIN}=process.env;
const [width,height,deviceScaleFactor]=VIEW.split(',').map(Number);
await session(async(browser,origin,family)=>{
  assert.equal(family,'chromium','The touch replay uses Chromium input and network emulation');
  const page=await browser.newPage({viewport:{width,height},isMobile:true,hasTouch:true,deviceScaleFactor});
  const errors=watch(page);
  page.setDefaultTimeout(90000);
  const cdp=await page.context().newCDPSession(page);
  const requests=new Map();
  cdp.on('Network.requestWillBeSent',({requestId,request})=>{
    if(/\.bk[mt]$/.test(request.url))requests.set(requestId,{url:request.url,bytes:0});
  });
  cdp.on('Network.dataReceived',({requestId,encodedDataLength})=>{
    const job=requests.get(requestId);
    if(job)job.bytes+=encodedDataLength;
  });
  cdp.on('Network.loadingFailed',({requestId,canceled})=>{
    const job=requests.get(requestId);
    if(job)job.canceled=canceled;
  });
  await cdp.send('Network.enable');
  if(+CPU>1)await cdp.send('Emulation.setCPUThrottlingRate',{rate:+CPU});
  await cdp.send('Network.setCacheDisabled',{cacheDisabled:true});
  await cdp.send('Network.emulateNetworkConditions',{offline:false,latency:+RTT,
    downloadThroughput:+BPS,uploadThroughput:187500,connectionType:'cellular4g'});
  await page.goto((ORIGIN||origin)+'/world.html?view=-73.9744,40.7736,16.65,52,28,0&theme='+THEME,
    {waitUntil:'domcontentloaded'});
  await page.waitForFunction(()=>{
    const s=window.map?.tiltshift?.getStats();
    return s&&(s.overview||s.groundTiles);
  });
  const initial=await page.evaluate(()=>{
    const layer=map.tiltshift;
    const frames=window.framesSeen=[];
    let last=0,gesture=0,touch;
    map.on('movestart',()=>gesture++);
    map.on('touchmove',e=>{touch=e.originalEvent.timeStamp;});
    map.on('render',()=>{
      const s=layer.getStats();
      if(last===s.frames)return;
      last=s.frames;
      const [x,y]=layer.camera.target;
      let level=-1;
      for(const c of layer.stream.lastCells){
        if(Math.abs(c.x-x)<=c.size/2&&Math.abs(c.y-y)<=c.size/2)level=Math.max(level,c.level);
      }
      const t=performance.now();
      frames.push({t,gesture,moving:map.isMoving(),zoom:map.getZoom(),lat:map.getCenter().lat,
        input:touch==null?null:t-touch,ground:s.overview||s.groundTiles>0,level});
      touch=undefined;
    });
    return layer.getStats();
  });
  const send=(type,points)=>cdp.send('Input.dispatchTouchEvent',
    {type,touchPoints:points.map(([x,y],id)=>({x:x*width,y:y*height,id}))});
  const gesture=async(points,count)=>{
    const start=performance.now(),pending=[];
    await send('touchStart',points(0));
    for(let i=1;i<=count;i++){
      await wait(Math.max(0,start+i*1000/60-performance.now()));
      const u=i/count;
      pending.push(send('touchMove',points(u*u*(3-2*u))));
    }
    await Promise.all(pending);
    await wait(63);
    await send('touchEnd',[]);
    await wait(110);
  };
  const pinch=(a,b,n)=>gesture(t=>{
    const s=a*(b/a)**t;
    return [[.5-s,.5],[.5+s,.5]];
  },n);
  const pan=(a,b,n)=>gesture(t=>[[.49+.02*t,a+(b-a)*t]],n);
  await pinch(.40,.067,50);
  await pan(.22,.78,42);
  await pan(.27,.68,40);
  await pinch(.067,.305,45);
  await pan(.72,.32,30);
  await pinch(.32,.066,32);
  await pan(.78,.21,45);
  await pan(.69,.21,36);
  await pinch(.063,.39,45);
  await page.waitForFunction(()=>!map.isMoving());
  const {frames,settle,after,backend,gl}=await page.evaluate(async()=>{
    const start=performance.now(),after=await map.tiltshift.whenIdle();
    const backend=map.tiltshift.backend??'webgl2';
    return {frames:window.framesSeen,settle:Math.round(performance.now()-start),after,backend,
      gl:backend==='webgpu'?null:map.tiltshift.renderer.gl.getError()};
  });
  const moving=frames.filter(f=>f.moving);
  const input=moving.filter(f=>f.input!==null);
  const pct=(a,p)=>+a.sort((x,y)=>x-y)[Math.floor(p*(a.length-1))].toFixed(1);
  // Exclude the programmed pauses between touches and the stationary
  // hold before lift. Measure rendered updates during continuous input.
  const gaps=input.slice(1).flatMap((f,i)=>f.gesture===input[i].gesture?[f.t-input[i].t]:[]);
  assert.ok(input.length&&gaps.length,'Touch events produced no continuous rendered updates');
  const jobs=[...requests.values()];
  const sum=list=>list.reduce((n,j)=>n+j.bytes,0);
  const canceled=jobs.filter(j=>j.canceled);
  const summary={theme:THEME,backend,cpu:+CPU,bps:+BPS,latency:+RTT,initialPending:initial.pending,
    frames:moving.length,inputFrames:input.length,p95:pct(gaps,.95),p99:pct(gaps,.99),worst:pct(gaps,1),
    inputToRenderP95:pct(input.map(f=>f.input),.95),missing:frames.filter(f=>!f.ground).length,
    centerDetail:moving.filter(f=>f.level>=0).length,centerDistrictOrBetter:moving.filter(f=>f.level>=1).length,
    settle,requests:jobs.length,
    repeated:jobs.length-new Set(jobs.map(j=>j.url)).size,canceled:canceled.length,
    tileAndModelBytes:sum(jobs),canceledBytes:sum(canceled),gl,errors};
  console.log(JSON.stringify(summary));
  if(OUT)await writeFile(OUT,JSON.stringify({summary,frames,jobs,initial,after}));
  assert.ok(moving.some(f=>f.lat>40.795)&&moving.some(f=>f.zoom<14.4),'Did not reach north park');
  assert.ok(frames.at(-1).zoom>16&&frames.at(-1).lat<40.78,'Did not return south');
  assert.equal(summary.missing,0);
  assert.equal(after.errors,0);
  assert.equal(after.pending,0);
  assert.equal(after.overview,false);
  assert.equal(backend,process.env.RENDERER==='webgpu'?'webgpu':'webgl2');
  if(backend==='webgl2')assert.equal(gl,0);
  assert.deepEqual(errors,[]);
  await page.close();
});
