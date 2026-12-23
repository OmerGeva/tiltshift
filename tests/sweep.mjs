// Zoom out from the Flatiron, sweep through Central Park, then turn
// back toward the skyline. Count uncovered in-bounds ground samples in
// every displayed frame. Run after npm run build. No real app analytics.
import {session,watch} from './engine.mjs';
import {writeFile} from 'node:fs/promises';
const report={};
const env=process.env;
const [width,height,deviceScaleFactor]=(env.VIEW||'390,844,2').split(',').map(Number);
const route=[
  [-73.98966,40.74132,17.25,55,31,0],
  [-73.98365,40.75849,12.8,48,27,1200],
  [-73.97358,40.77155,14.25,48,21,1000],
  [-73.9662,40.7870,15.4,52,3,1000],
  [-73.9531,40.8006,14.7,52,-54,1000],
  [-73.9705,40.7788,13.4,36,-98,950],
  [-73.9771,40.7684,16.55,55,-152,1300],
];
await session(async(browser,origin,family)=>{
  report.browser=family+' '+browser.version();
  report.viewport={width,height,deviceScaleFactor};
  const page=await browser.newPage({viewport:{width,height},deviceScaleFactor});
  const errors=watch(page);
  page.setDefaultTimeout(90000);
  if(family==='chromium'&&env.NETWORK!=='0'){
    const cdp=await page.context().newCDPSession(page);
    await cdp.send('Network.enable');
    await cdp.send('Network.setCacheDisabled',{cacheDisabled:true});
    const profile=report.network={offline:false,latency:+(env.RTT||80),downloadThroughput:+(env.BPS||500000),uploadThroughput:187500,connectionType:'cellular4g'};
    await cdp.send('Network.emulateNetworkConditions',profile);
  }
  await page.addInitScript(()=>{
    window.stats=[];
    const tap=t=>{
      const m=window.map,s=m?.getStats?.();
      if(s&&s.frames&&stats.at(-1)?.frames!==s.frames){
        const c=window.lastPaint||m.camera,tiles=m.stream.lastCells,[west,south,east,north]=c.city.bounds;
        const mask=s.overview?m.visible[0]?.cover:undefined;
        let missing=0,total=0,blank=0;
        for(let i=0;i<9;i++)for(let j=0;j<19;j++){
          const [x,y]=c.ground([c.width*(i+.5)/9,c.height*(j+.5)/19]);
          if(x<west||x>east||y<south||y>north)continue;
          total++;
          if(!tiles.some(cell=>Math.abs(cell.x-x)<=cell.size*.5&&Math.abs(cell.y-y)<=cell.size*.5)){
            missing++;
            // PageMask owns the grid lookup. A coarse sample is blank
            // only if the overview is absent or hidden by a finer page.
            if(!mask||mask.replaced(x,y))blank++;
          }
        }
        const coarse=missing/Math.max(1,total);
        stats.push({...s,z:c.view.zoom,coarse,blank:blank/Math.max(1,total),t});
      }
      requestAnimationFrame(tap);
    };
    requestAnimationFrame(tap);
  });
  let calls=0,failed=0;
  page.on('request',()=>calls++);page.on('requestfailed',()=>failed++);
  await page.goto((env.ORIGIN||origin)+'/render.html?place=flatiron&labels=1&quality=auto&theme='+(env.THEME||'day'));
  await page.waitForFunction(()=>window.map?.city);
  const start=report.start=await page.evaluate(async()=>{
    await map.ready;
    const render=map.renderer.render.bind(map.renderer);
    map.renderer.render=frame=>{window.lastPaint=frame.camera;return render(frame);};
    window.lastPaint=map.camera;
    await map.whenIdle();
    return {ms:performance.now(),...map.getStats()};
  });
  report.first=await page.evaluate(()=>stats.find(s=>s.groundTiles||s.overview));
  if(env.OFFLINE==='1')await page.context().setOffline(true);
  const timing=await page.evaluate(async route=>{
    const start=performance.now();
    for(const [lon,lat,zoom,pitch,bearing,duration] of route)
      await new Promise(resolve=>{
        const off=map.on('moveend',()=>{off();resolve();});
        map.flyTo({center:[lon,lat],altitude:0,bearing,zoom,pitch},{duration,essential:true});
      });
    const end=performance.now(),endState=map.getStats();
    await map.whenIdle();
    return {start,end,endState,idle:performance.now(),finish:map.getStats()};
  },route);
  const trace=await page.evaluate(()=>stats);
  const frames=trace.filter(s=>s.t>=timing.start&&s.t<=timing.end);
  const deltas=frames.slice(1).map((s,i)=>s.t-frames[i].t).sort((a,b)=>a-b);
  const pct=p=>Math.round(deltas[Math.floor((deltas.length-1)*p)]*10)/10;
  const measures=key=>frames.map(s=>s[key]);
  const avg=key=>measures(key).reduce((a,b)=>a+b,0)/frames.length;
  Object.assign(report,{
    fps:Math.round(10000*frames.length/(timing.end-timing.start))/10,p95:pct(.95),p99:pct(.99),worst:pct(1),
    uncoveredFrames:frames.filter(s=>s.blank).length,frames:frames.length,
    maxBlank:Math.max(...measures('blank')),avgBlank:avg('blank'),avgOverview:avg('coarse'),
    peakMB:Math.round(Math.max(...measures('residentBytes'))/1e5)/10,
    peakTriangles:Math.max(...measures('triangles')),meanTriangles:Math.round(avg('triangles')),
    settle:Math.round(timing.idle-timing.end),ms:Math.round(timing.end-timing.start),
    startMB:Math.round(start.bytes/1000)/1000,endMB:Math.round(timing.finish.bytes/1000)/1000,
    flightMB:Math.round((timing.endState.bytes-start.bytes)/1000)/1000,
    calls,failed,errors:errors.slice(0,5)
  });
  if(env.OUT)await writeFile(env.OUT,JSON.stringify({...report,timing,trace},null,2));
  console.log(JSON.stringify(report,null,2));
  await page.close();
  if(env.OFFLINE!=='1'&&(errors.length||report.uncoveredFrames))process.exitCode=1;
});
