// Exercise the real host, coverage texture and layer lifecycle. Stub only
// the remote service so the assertions never depend on a tile provider.
import assert from 'node:assert/strict';
import {session,watch} from '../engine.mjs';

await session(async(browser,origin,family)=>{
  const page=await browser.newPage({viewport:{width:390,height:844},isMobile:true,hasTouch:true,deviceScaleFactor:3});
  const errors=watch(page),requested=[];
  await page.route('https://tiles.openfreemap.org/**',route=>{
    const url=route.request().url();
    requested.push(url);
    return url.endsWith('/planet')?route.fulfill({json:{
      tilejson:'3.0.0',tiles:['https://tiles.openfreemap.org/{z}/{x}/{y}.pbf'],minzoom:0,maxzoom:14
    }}):route.fulfill({contentType:'application/x-protobuf',body:Buffer.alloc(0)});
  });
  const inside={center:[-73.9662,40.787],zoom:15.4,pitch:52,bearing:3};
  // A moving camera near the north end of the park. Only the extreme
  // upper right is within the fade to the worldwide map.
  const corner={center:[-73.957326,40.795306],zoom:14.213,pitch:46,bearing:-70.485};
  const open=async()=>{
    await page.goto(origin+'/world.html?view=-73.9662,40.787,15.4,52,3');
    await page.waitForFunction(()=>window.map?.tiltshift?.covered&&map.tiltshift.city);
    await page.evaluate(()=>map.tiltshift.whenIdle());
  };
  // Keep a passing swipe on consecutive frames. A round trip to the
  // test runner can otherwise outlast the 150 ms quiet period.
  const moves=(...poses)=>page.evaluate(async poses=>{
    const states=[];
    for(const pose of poses){
      const rendered=map.once('render');
      map.jumpTo(pose);
      await rendered;
      states.push({covered:map.tiltshift.covered,world:!!map.getSource('bk-planet')});
    }
    return states;
  },poses);
  const move=async pose=>(await moves(pose))[0];
  const installed=()=>page.evaluate(()=>!!map.getSource('bk-planet'));
  await open();
  assert.deepEqual(await moves(corner,inside),[
    {covered:false,world:false},{covered:true,world:false}
  ]);
  await page.waitForTimeout(240);
  assert.equal(await installed(),false);
  assert.equal(requested.length,0,'a passing edge started a network request');

  await move(corner);
  await page.waitForFunction(()=>!!map.getSource('bk-planet'));
  await page.waitForFunction(()=>map.isSourceLoaded('bk-planet'));
  assert.ok(requested.some(url=>url.endsWith('.pbf')),'settled fringe never loaded');
  await move(inside);
  await page.waitForFunction(()=>map.getLayoutProperty('bk-houses','visibility')==='none');

  // A genuine exit bypasses the quiet period, including on re-entry
  // after the previously used vector layers went to sleep.
  const paris={center:[2.35,48.856],zoom:14,pitch:32,bearing:0};
  await move(paris);
  assert.equal(await page.evaluate(()=>map.getLayoutProperty('bk-houses','visibility')),'visible');
  // Finish the intercepted Paris requests before navigating away. WebKit
  // reports a tile error if the navigation cancels an in-flight response.
  await page.waitForFunction(()=>map.isSourceLoaded('bk-planet'));
  await open();
  await move(corner);
  assert.deepEqual(await move(paris),{covered:false,world:true});
  await page.waitForFunction(()=>map.isSourceLoaded('bk-planet'));
  assert.equal(await page.evaluate(()=>map.tiltshift.city),undefined);
  // The survey can cover the entire viewport before a single local
  // pixel exists. Keep the previous map until its replacement arrives.
  let release;
  const held=new Promise(resolve=>{release=resolve;});
  await page.route('**/new-york/overview.bka',async route=>{
    await held;
    await route.continue();
  });
  await move(inside);
  await page.waitForFunction(()=>map.tiltshift.covered&&map.tiltshift.getStats().pending);
  await page.waitForTimeout(950);
  assert.equal(await page.evaluate(()=>map.tiltshift.city),undefined);
  assert.notEqual(await page.evaluate(()=>map.getLayoutProperty('bk-houses','visibility')),'none',
    'world disappeared before local ground arrived');
  await page.evaluate(()=>{map.easeTo({center:[-73.973,40.775],duration:3000,essential:true});});
  release();
  await page.waitForFunction(()=>map.getLayoutProperty('bk-houses','visibility')==='none');
  const hidden=await page.evaluate(()=>{
    const stats=map.tiltshift.getStats();
    return {moving:map.isMoving(),ground:stats.overview||stats.groundTiles>0};
  });
  assert.deepEqual(hidden,{moving:true,ground:true});
  await page.evaluate(()=>map.stop().getZoom());
  await move({center:[5,26],zoom:1.7,pitch:0,bearing:0});
  await page.waitForFunction(()=>map.queryRenderedFeatures().some(f=>f.layer.id==='bk-land'));
  assert.deepEqual(errors,[]);
  console.log(family,'corner, settled edge, city exit, slow return and globe passed');
  await page.close();
});
