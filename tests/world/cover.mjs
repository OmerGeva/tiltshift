// npm run build, then node tests/world/cover.mjs. Set COVER_DIR to the
// compiler's tiles directory to exercise a self-hosted release before upload.
import assert from 'node:assert/strict';
import {join} from 'node:path';
import {session,watch} from '../engine.mjs';

await session(async(browser,origin,family)=>{
  const page=await browser.newPage({viewport:{width:1152,height:850}});
  const errors=watch(page),files=[];
  const root=process.env.COVER_DIR;
  if(root)await page.route('**/cover/us-2021-v200/**',async route=>{
    const file=new URL(route.request().url()).pathname.split('/').slice(4).join('/');
    assert.match(file,/^(index\.json|cities\.json|cities\/[a-z0-9-]+\.png|\d+\/\d+\/\d+\.png)$/);
    await route.fulfill({path:join(root,file),headers:{'access-control-allow-origin':'*'}});
  });
  page.on('response',r=>{
    if(r.url().includes('/cover/us-2021-v200/'))files.push(new URL(r.url()).pathname.split('/').slice(4).join('/'));
  });
  const view='view=-122.4785,37.8181,14.2,46,65,0';
  await page.goto(origin+'/world.html?cover&local&'+view);
  await page.waitForFunction(()=>window.map?.tiltshift?.getStats().groundTiles>0);
  await page.evaluate(()=>map.tiltshift.whenIdle());
  assert.deepEqual(files,[],'local mode never contacts the public layer');

  const image=page.waitForResponse(r=>r.url().endsWith('/cities/san-francisco-full.png'));
  await page.goto(origin+'/world.html?cover&'+view);
  assert.ok((await image).ok());
  await page.waitForFunction(()=>window.map?.tiltshift?.getStats().groundTiles>0);
  await page.evaluate(()=>map.tiltshift.whenIdle());
  assert.equal(await page.locator('.maplibregl-ctrl-attrib a[href$="/credits.txt"]').count(),1);

  const overview=page.waitForResponse(r=>/\/cover\/.*\/\d+\/\d+\/\d+\.png$/.test(r.url()));
  await page.evaluate(()=>map.jumpTo({center:[-119.6,37.74],zoom:11.8,pitch:0,bearing:0}));
  assert.ok((await overview).ok());
  await page.waitForFunction(()=>map.areTilesLoaded()&&map.getLayer('bk-land-cover')!==undefined);
  const order=await page.evaluate(()=>map.getStyle().layers.map(l=>l.id));
  const at=order.indexOf('bk-land-cover');
  assert.ok(at>order.indexOf('bk-parks')&&at<order.indexOf('bk-river')&&at<order.indexOf('bk-water'));
  await page.evaluate(()=>map.tiltshift.setTheme('night'));
  await page.waitForFunction(()=>map.tiltshift.getTheme()==='night');
  assert.equal(files.filter(f=>f==='cities/san-francisco-full.png').length,1);
  console.log(family,await page.evaluate(()=>map.tiltshift.backend),'cover files',files.length);
  assert.deepEqual(errors,[]);
  await page.close();

  const abroad=await browser.newPage({viewport:{width:640,height:480}});
  const outside=[];
  abroad.on('request',r=>{if(r.url().includes('/cover/'))outside.push(r.url());});
  await abroad.goto(origin+'/world.html?cover&view=2.35,48.85,12,0,0');
  await abroad.waitForFunction(()=>window.map?.getSource?.('bk-planet')&&map.areTilesLoaded());
  assert.deepEqual(outside,[]);
  await abroad.close();
});
