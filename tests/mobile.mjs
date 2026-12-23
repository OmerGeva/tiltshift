// The same route as /speed.html. Includes the host, worker scripts,
// city data and any world requests. Collect real transfer bytes for the
// same-origin files separately from logical SDK payloads.
import {strict as assert} from 'node:assert';
import {writeFile} from 'node:fs/promises';
import {session,watch} from './engine.mjs';

const env=process.env;
const [width,height,deviceScaleFactor]=(env.VIEW||'390,844,3').split(',').map(Number);
await session(async(browser,origin,family)=>{
  const page=await browser.newPage({viewport:{width,height},deviceScaleFactor,isMobile:true,hasTouch:true});
  const errors=watch(page);
  const network=family==='chromium'&&env.NETWORK!=='0'?{
    offline:false,latency:+(env.RTT||80),downloadThroughput:+(env.BPS||500000),
    uploadThroughput:187500,connectionType:'cellular4g'
  }:undefined;
  if(network){
    const session=await page.context().newCDPSession(page);
    await session.send('Network.enable');
    await session.send('Network.setCacheDisabled',{cacheDisabled:true});
    await session.send('Network.emulateNetworkConditions',network);
  }
  const query=new URLSearchParams({auto:'1',theme:env.THEME||'day',...env.SCENE?{scene:'1'}:{}});
  const site=env.ORIGIN||origin;
  const requests=[];
  page.on('request',r=>requests.push(r.url()));
  page.setDefaultTimeout(90000);
  await page.goto(site+'/speed.html?'+query,{waitUntil:'domcontentloaded'});
  await page.waitForFunction(()=>window.report||document.querySelector('#status')?.textContent.includes('failed'));
  const report=await page.evaluate(()=>{
    const nav=performance.getEntriesByType('navigation');
    const assets=[...nav,...performance.getEntriesByType('resource')].map(r=>({
      url:r.name,start:Math.round(r.startTime),ms:Math.round(r.duration),bytes:r.transferSize||0,body:r.encodedBodySize||0
    }));
    return {...window.report,assets};
  });
  assert.ok(report.frames>0);
  const initial=report.assets.filter(r=>r.start+r.ms<=report.first);
  const sum=list=>list.reduce((n,v)=>n+v.bytes,0);
  const remote=requests.filter(url=>!url.startsWith(site+'/')&&url.startsWith('http'));
  const summary={browser:family,network,engine:report.engine,theme:query.get('theme'),first:report.first,
    firstBytes:sum(initial),totalBytes:sum(report.assets),requests:requests.length,remote:remote.length,
    fps:report.fps,p95:report.p95,worst:report.worst,settle:report.settle,missing:report.missing,
    models:report.initial.modelBytes,binary:report.initial.bytes,peakMB:report.peakMB,errors};
  console.log(JSON.stringify(summary));
  if(env.OUT)await writeFile(env.OUT,JSON.stringify({summary,report,requests},null,2));
  assert.equal(report.missing,0,'A frame had no ground');
  assert.equal(report.interrupted,false);
  assert.equal(report.after.errors,0);
  assert.deepEqual(errors,[]);
  assert.equal(await page.evaluate(()=>{const b=map.tiltshift||map;return b.renderer.gl?.getError()??0}),0);
  await page.close();
});
