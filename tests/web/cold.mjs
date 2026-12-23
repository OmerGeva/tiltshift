// Run after npm run build. ORIGIN points to a comparison build. Each
// navigation gets a fresh storage partition. BPS is bytes per second.
// SCREEN=desktop RENDERER=auto measures the start on WebGPU.
import assert from 'node:assert/strict';
import {session,watch} from '../engine.mjs';
const {BPS='187500',RTT='150',ORIGIN,SCREEN='phone'}=process.env;
const screen=SCREEN==='desktop'?{viewport:{width:1440,height:900},deviceScaleFactor:2}:
  {viewport:{width:390,height:844},deviceScaleFactor:3,isMobile:true,hasTouch:true};

await session(async(browser,origin,family)=>{
  const network=family==='chromium'&&+BPS>0?{offline:false,latency:+RTT,downloadThroughput:+BPS,
    uploadThroughput:187500,connectionType:'cellular4g'}:undefined;
  for(const [name,query] of [
    ['flatiron',''],['bethesda','place=bethesda&view=-73.97120,40.7736,16.65,52,28,0&theme=night'],
    ['fenway-park','city=boston']
  ]){
    const page=await browser.newPage(screen);
    const errors=watch(page);
    if(network){
      const cdp=await page.context().newCDPSession(page);
      await cdp.send('Network.enable');
      await cdp.send('Network.setCacheDisabled',{cacheDisabled:true});
      await cdp.send('Network.emulateNetworkConditions',network);
    }
    await page.addInitScript(name=>{
      const marks=window.marks={};
      const draw=()=>{
        const now=Math.round(performance.now());
        const b=window.map?.tiltshift,s=b?.getStats();
        if(b)marks.host??=now;
        const preview=!b&&document.getElementById('status')?.hidden&&document.querySelector('#map canvas[role="application"]');
        if(preview||s?.groundTiles||s?.overview)marks.first??=now;
        // On the explorer, "first" is the draggable preview callback. Track
        // completion of the model transfer separately from the visible map.
        const assets=performance.getEntriesByType('resource');
        const model=assets.find(r=>r.name.endsWith('/'+name+'.bkm'));
        if(model?.responseEnd)marks.model??=Math.round(model.responseEnd);
        if(s?.groundTiles&&!s.pending&&!s.refining){marks.idle=now;return;}
        requestAnimationFrame(draw);
      };
      requestAnimationFrame(draw);
    },name);
    await page.goto((ORIGIN||origin)+'/map?local&'+query,{waitUntil:'commit'});
    await page.waitForFunction(()=>window.marks?.idle,null,{timeout:90000});
    const result=await page.evaluate(()=>{
      const {first}=window.marks;
      const entries=[...performance.getEntriesByType('navigation'),...performance.getEntriesByType('resource')];
      const sum=list=>list.reduce((n,r)=>n+r.encodedBodySize,0);
      const finished=entries.filter(r=>r.responseEnd>0&&r.responseEnd<=first);
      return {...window.marks,bytesCompleteAtFirst:sum(finished),bytesAtIdle:sum(entries),
        backend:map.tiltshift.backend,gl:map.tiltshift.renderer.gl?.getError()??0,errors:map.tiltshift.getStats().errors};
    });
    console.log(JSON.stringify({name,family,bps:network?.downloadThroughput??null,rtt:network?.latency??null,...result}));
    assert.deepEqual(errors,[]);
    assert.equal(result.gl+result.errors,0);
    assert.ok(result.model&&result.first);
    if(!ORIGIN){
      assert.ok(result.first<result.host,'the city is usable before the host');
      assert.ok(result.model<=result.first+220,'the focal model was left behind');
      // A fast connection can finish the whole neighborhood within one
      // frame. Compare this budget only on the specified slow link.
      if(network?.downloadThroughput===187500&&network.latency===150&&SCREEN==='phone')
        assert.ok(result.bytesCompleteAtFirst<(name==='flatiron'?245000:350000),'opening transfer budget');
    }
    await page.close();
  }
});
