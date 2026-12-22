// One real tile stalls while the other three are ready. Watch the
// frames displayed during refinement, including reversals with a warm cache.
import {strict as assert} from 'node:assert';
import {session,watch} from './engine.mjs';

const env=process.env;
await session(async(browser,origin,family)=>{
  const page=await browser.newPage({viewport:{width:390,height:844},deviceScaleFactor:2});
  const errors=watch(page);
  page.setDefaultTimeout(25000);
  let allow,requested;
  const blocked=new Promise(r=>allow=r),arrival=new Promise(r=>requested=r);
  await page.route('**/tiles/new-york/2/1_1.bkt',async route=>{
    requested(true);
    await blocked;
    await route.continue();
  });
  await page.goto((env.ORIGIN||origin)+'/render.html?quality=auto&city=new-york&place=flatiron');
  await page.waitForFunction(()=>window.map?.city);
  await page.evaluate(async theme=>{
    const m=window.map,{origin,scale}=m.camera.city;
    const center=origin.map((q,i)=>q+1024/scale[i]);
    m.setTheme(theme,{duration:0});
    m.jumpTo({center,zoom:14.2,altitude:0,bearing:0,pitch:0});
    await m.whenIdle();
    if(!m.stream.lastCells.some(t=>t.key==='1/0_0'))throw Error('District not resident');
    m.jumpTo({zoom:15.65});
  },env.THEME||'night');
  await Promise.race([arrival,page.waitForTimeout(4000).then(()=>{throw Error('Expected tile was not requested');})]);
  await page.waitForFunction(()=>map.getStats().pending===1);
  const read=()=>page.evaluate(()=>{
    const m=window.map,keys=m.stream.lastCells.map(c=>c.key);
    const batch=m.stream.resident.get('1/0_0').batch;
    return {keys,
      pages:[[100,100],[100,1200],[1500,100],[1500,1100]].map(([x,y])=>batch.cover?.replaced(x,y)),
      gl:m.renderer.gl.getError(),missing:m.getStats().refining};
  });
  const held=await read();
  console.log(family,'held',held);
  assert.equal(held.gl,0);
  assert.equal(held.missing,0);
  assert.deepEqual(held.pages,[true,true,true,false]);
  assert.ok(held.keys.includes('1/0_0'));
  assert.equal(held.keys.filter(k=>k.startsWith('2/')).length,3);
  await page.evaluate(async()=>{
    for(const step of [-1,1,-1,1]){
      const v=map.getView();
      map.jumpTo({center:[v.center[0]+step*.000125,v.center[1]]});
      await new Promise(requestAnimationFrame);
    }
  });
  assert.deepEqual((await read()).keys,held.keys);
  allow();
  await page.evaluate(()=>map.whenIdle());
  const done=await read();
  assert.equal(done.gl,0);
  assert.equal(done.missing,0);
  assert.equal(done.keys.includes('1/0_0'),false);
  assert.equal(done.keys.filter(k=>k.startsWith('2/')).length,4);
  assert.deepEqual(errors,[]);
  await page.close();
});
