// A late custom building should not keep a visible preview from fetching
// the host. Let the preview finish its work before handing the camera over.
import assert from 'node:assert/strict';
import {session,watch} from '../engine.mjs';

await session(async(browser,origin,family)=>{
  const page=await browser.newPage({viewport:{width:390,height:844},deviceScaleFactor:2});
  const errors=watch(page);
  let resume,held=false,imports=0;
  const release=new Promise(resolve=>{resume=resolve;});
  await page.route(/\/landmarks\/.*\.bkm(\?|$)/,async route=>{
    if(!held){held=true;await release;}
    await route.continue();
  });
  page.on('request',request=>{
    if(new URL(request.url()).pathname.endsWith('/maplibre-gl.mjs'))imports++;
  });
  try{
    await page.goto(origin+'/world.html?instant=1&view=-73.98966,40.74132,16.6,50,20,0',{waitUntil:'domcontentloaded'});
    await page.waitForFunction(()=>window.firstView);
    // The preview gives up on a stalled tile after four seconds. The
    // request should already have started well before that fallback.
    if(!imports)await page.waitForRequest(req=>new URL(req.url()).pathname.endsWith('/maplibre-gl.mjs'),{timeout:2500});
    assert.ok(held,'one visible model is still pending');
    assert.equal(await page.evaluate(()=>!!window.map?.tiltshift),false);
  }finally{resume();}
  await page.waitForFunction(()=>window.map?.tiltshift);
  await page.evaluate(()=>map.tiltshift.whenIdle());
  assert.equal(imports,1,'a single host import');
  assert.deepEqual(errors,[]);
  console.log(family,'preview and host overlap passed');
});
