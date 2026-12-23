// A pinch can stop without a touchend. Keep both fingers down until
// all visible pages refine, then continue the same pinch and remove it.
import assert from 'node:assert/strict';
import {setTimeout as wait} from 'node:timers/promises';
import {session,watch} from '../engine.mjs';

await session(async(browser,origin,family)=>{
  assert.equal(family,'chromium');
  const page=await browser.newPage({viewport:{width:390,height:844},isMobile:true,hasTouch:true,deviceScaleFactor:3});
  const errors=watch(page);
  const cdp=await page.context().newCDPSession(page);
  const send=(type,distance)=>cdp.send('Input.dispatchTouchEvent',{type,
    touchPoints:distance?[-1,1].map((sign,id)=>({x:195+sign*distance,y:422,id})):[]});
  const pinch=async(a,b)=>{
    for(let i=1;i<=18;i++){
      await wait(16);
      await send('touchMove',a*(b/a)**(i/18));
    }
  };
  await page.goto(origin+'/world.html?view=-73.9744,40.7736,16.65,52,28,0');
  await page.waitForFunction(()=>window.map?.tiltshift?.city);
  await page.evaluate(()=>map.tiltshift.whenIdle());
  await send('touchStart',158);
  await pinch(158,28);
  await page.waitForFunction(()=>map.getZoom()<14.35&&map.isMoving());
  // Waiting for MapLibre idle would require lifting both fingers.
  await page.waitForFunction(()=>{
    const s=map.tiltshift.getStats();
    return !s.pending&&!s.overview&&!s.refining&&s.groundTiles>0;
  },null,{timeout:5000});
  assert.equal(await page.evaluate(()=>map.isMoving()),true);
  await pinch(28,158);
  await send('touchEnd');
  await page.waitForFunction(()=>!map.isMoving());
  const final=await page.evaluate(()=>map.tiltshift.whenIdle());
  assert.equal(final.errors,0);
  assert.equal(final.pending,0);
  assert.equal(final.overview,false);
  assert.ok(await page.evaluate(()=>map.getZoom()>16));
  // Teardown during the next pinch must also retire its deadline.
  await send('touchStart',158);
  await pinch(158,28);
  await page.waitForFunction(()=>map.isMoving());
  await page.evaluate(()=>{
    const stream=map.tiltshift.stream;
    window.resumed=false;
    const update=stream.update.bind(stream);
    map.remove();
    stream.update=(...args)=>{window.resumed=true;return update(...args);};
  });
  await send('touchEnd');
  await page.waitForTimeout(400);
  assert.equal(await page.evaluate(()=>window.resumed),false);
  assert.deepEqual(errors,[]);
  console.log('Held pinch refined before lift, reverse and removal passed');
  await page.close();
});
