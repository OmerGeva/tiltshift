// Run with npm run bench after building. Results describe this browser, not
// physical mobile hardware. Frame timing includes JS, map updates and rAF pacing.
import {session,watch} from './engine.mjs';
import {writeFile} from 'node:fs/promises';

const env=process.env;
const runs=Number(env.RUNS||1);
const duration=Number(env.DURATION||3200);
const quality=env.QUALITY||'auto';
const labels=env.LABELS!=='0';
const tests=env.CITIES?.split(',')||['new-york','boston'];
const sizes={phone:[390,844,2],desktop:[1440,900,1]};
const report={quality,labels,duration,runs,results:[]};
const network=env.NETWORK==='1';
await session(async(browser,origin,family)=>{
  report.browser=family+' '+browser.version();
  if(network&&family!=='chromium')throw Error('CDP network simulation requires Chromium.');
  const views=env.VIEW?.split(',')||['phone','desktop'];
  for(const size of views)for(const city of tests)for(let i=1;i<=runs;i++){
    const [width,height,deviceScaleFactor]=sizes[size];
    const page=await browser.newPage({viewport:{width,height},deviceScaleFactor});
    const errors=watch(page);
    const url=origin+'/render.html?'+new URLSearchParams({city,quality,theme:env.THEME||'day',
      ...labels?{labels:'1'}:{},...env.PLACE?{place:env.PLACE}:{}});
    if(network) {
      const cdp=await page.context().newCDPSession(page);
      await cdp.send('Network.enable');
      await cdp.send('Network.setCacheDisabled',{cacheDisabled:true});
      const profile=report.network={offline:false,latency:80,downloadThroughput:500000,uploadThroughput:187500,connectionType:'cellular4g'};
      await cdp.send('Network.emulateNetworkConditions',profile);
    }
    await page.addInitScript(()=>{
      const samples=window.samples=[];
      const tap=t=>{
        const s=window.map?.getStats?.();
        if(s&&s.frames&&samples.at(-1)?.frames!==s.frames)samples.push({...s,t});
        requestAnimationFrame(tap);
      };
      requestAnimationFrame(tap);
    });
    await page.goto(url);
    await page.waitForFunction(()=>window.map?.city);
    const sample=await page.evaluate(async duration=>{
      const m=await window.map.ready;
      const raf=()=>new Promise(requestAnimationFrame);
      const mean=xs=>xs.reduce((a,b)=>a+b,0)/Math.max(1,xs.length);
      const pct=(xs,q)=>[...xs].sort((a,b)=>a-b)[Math.floor(xs.length*q)]||0;
      const init=await m.whenIdle();
      await raf();
      const idle=Math.round(performance.now());
      const entries=performance.getEntriesByType('resource');
      const gl=m.canvas.getContext('webgl2');
      const ext=gl.getExtension('WEBGL_debug_renderer_info');
      const device=ext?gl.getParameter(ext.UNMASKED_RENDERER_WEBGL):gl.getParameter(gl.RENDERER);
      const cold={stats:init,requests:entries.length,transfer:entries.reduce((t,r)=>t+r.transferSize,0),
        firstMap:Math.round(samples.find(s=>s.groundTiles>0)?.t||idle),idle};
      async function run(name,v) {
        const begin=m.getStats(),frames=samples.length;
        m.flyTo(v,{duration,essential:true});
        const start=performance.now();
        while(performance.now()-start<duration)await raf();
        const data=samples.slice(frames).filter(s=>s.t>=start&&s.t<=start+duration);
        const beforeSettle=performance.now();
        const settled=await m.whenIdle();await raf();
        const steps=data.slice(1).map((s,i)=>s.t-data[i].t);
        return {name,fps:+(data.length*1000/duration).toFixed(1),medianMs:+pct(steps,.5).toFixed(2),
          p95Ms:+pct(steps,.95).toFixed(2),worstMs:Math.round(Math.max(...steps)),
          over25ms:steps.filter(x=>x>25).length,frames:data.length,
          empty:data.filter(x=>!x.groundTiles).length,
          triangles:Math.round(mean(data.map(d=>d.triangles))),draws:Math.round(mean(data.map(d=>d.drawCalls))),
          maxGPU:Math.max(...data.map(s=>s.residentBytes)),bytes:settled.bytes-begin.bytes,
          settleMs:Math.round(performance.now()-beforeSettle),errors:settled.errors};
      }
      const view=m.getView();
      const actions=[];
      if(duration>0) {
        actions.push(await run('orbit',{bearing:view.bearing+135,pitch:51}));
        actions.push(await run('overview',{zoom:12.8,bearing:view.bearing+158,altitude:0,pitch:29}));
        actions.push(await run('return',view));
      }
      return {device,cold,actions,gl:gl.getError()};
    },duration);
    const row={city,size,run:i,...sample,errors};
    report.results.push(row);
    console.log(city,size,i,sample.device,'first map / idle',sample.cold.firstMap,sample.cold.idle,'ms,',sample.cold.transfer,'bytes');
    console.table(sample.actions);
    if(errors.length||sample.gl||sample.cold.stats.errors||sample.actions.some(x=>x.errors)){
      console.error(errors,'gl',sample.gl);process.exitCode=1;
    }
    await page.close();
  }
});
if(env.OUT)await writeFile(env.OUT,JSON.stringify(report,null,2)+'\n');
