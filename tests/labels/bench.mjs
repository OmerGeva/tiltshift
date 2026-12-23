// Alternate labels on/off over the same warm flight through Midtown.
// Report submitted 3D frames. Run separately from instrumented visual tests.
import assert from 'node:assert/strict';
import {session,watch} from '../engine.mjs';

const cpu=Number(process.env.CPU||1);
await session(async(browser,origin,family)=>{
  const page=await browser.newPage({viewport:{width:390,height:844},deviceScaleFactor:3,isMobile:true,hasTouch:true});
  const errors=watch(page);
  if(cpu>1){
    assert.equal(family,'chromium','CPU throttling requires Chromium');
    const cdp=await page.context().newCDPSession(page);
    await cdp.send('Emulation.setCPUThrottlingRate',{rate:cpu});
  }
  const rows=[];
  for(const theme of ['day','night']){
    await page.goto(origin+'/map?local&view=-73.98365,40.75849,14.25,38,27,0&theme='+theme);
    await page.waitForFunction(()=>window.map?.tiltshift?.getStats().groundTiles);
    const order=theme==='day'?[true,false,false,true]:[false,true,true,false];
    for(const [i,labels] of [true,...order].entries()){
      const result=await page.evaluate(async labels=>{
        const layer=map.tiltshift;
        layer.setLabels(labels);
        const a={center:[-73.98365,40.75849],zoom:14.25,pitch:38,bearing:27};
        const b={center:[-73.97959,40.76284],zoom:15.6,pitch:51,bearing:10};
        map.jumpTo(a);
        await layer.whenIdle();
        let previous=layer.getStats().frames,missing=0,visible=0;
        const gaps=[];
        const start=performance.now();
        let last=start;
        const record=()=>{
          const s=layer.getStats();
          if(s.frames===previous)return;
          previous=s.frames;
          const now=performance.now();
          gaps.push(now-last);last=now;
          if(!s.overview&&!s.groundTiles)missing++;
          if(layer.labels.active.size)visible++;
        };
        map.on('render',record);
        for(const end of [b,a]){
          const done=new Promise(resolve=>map.once('moveend',resolve));
          map.easeTo({...end,duration:1900,essential:true});
          await done;
        }
        const fps=1000*gaps.length/(performance.now()-start);
        map.off('render',record);
        const {errors}=await layer.whenIdle();
        gaps.sort((x,y)=>x-y);
        const p95=gaps[Math.floor(.95*(gaps.length-1))];
        return {fps,p95,frames:gaps.length,missing,errors,visible};
      },labels);
      assert.ok(result.frames>0);
      assert.equal(result.visible>0,labels);
      assert.equal(result.missing,0);
      assert.equal(result.errors,0);
      if(i)rows.push({theme,labels,...result});
    }
  }
  assert.deepEqual(errors,[]);
  console.log(JSON.stringify({family,cpu,rows}));
  await page.close();
});
