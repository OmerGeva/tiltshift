// At high pitch, looking down the avenues used to hide every cross street.
import assert from 'node:assert/strict';
import {session,watch} from '../engine.mjs';

await session(async(browser,origin)=>{
  const page=await browser.newPage({viewport:{width:1100,height:720}});
  const errors=watch(page);
  for(const bearing of [18,108,48]){
    await page.goto(origin+'/world.html?local&view=-73.989,40.746,15.2,60,'+bearing+'&theme=night');
    await page.waitForFunction(()=>window.map?.tiltshift?.getStats().groundTiles);
    const roads=await page.evaluate(async()=>{
      const layer=map.tiltshift;
      await layer.whenIdle();
      return [...layer.labels.active.values()].filter(p=>p.alpha>.5&&p.anchor.role===0).map(p=>p.text);
    });
    const cross=roads.filter(name=>name.endsWith(' St'));
    console.log(bearing,roads);
    assert.ok(roads.length>=8&&roads.length<=12);
    assert.ok(cross.length>=4&&roads.length-cross.length>=4);
    assert.ok(cross.some(name=>name.endsWith('23rd St')));
    assert.ok(cross.some(name=>name.endsWith('34th St')));
    assert.ok(!roads.includes('Dyer Ave'));
  }
  assert.deepEqual(errors,[]);
  await page.close();
});
