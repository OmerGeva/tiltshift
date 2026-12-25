// Two local regions compete for the same view. The large survey is first.
import assert from 'node:assert/strict';
import {session,watch,webgpu} from '../engine.mjs';
import {json} from '../modules.mjs';

await session(async(browser,origin)=>{
  const page=await browser.newPage({viewport:{width:390,height:844}});
  const errors=watch(page);
  await page.route('**/choice.html*',r=>r.fulfill({contentType:'text/html',body:`
    <link rel="icon" href="data:,">
    <script type="importmap">{"imports":{"maplibre-gl":"/${webgpu?"maplibre-webgpu/":""}maplibre-gl.mjs"}}</script>
    <style>html,body,#map {height:100%;margin:0}</style><div id="map"></div>`}));
  const pack=json('tiles/catalog.json').cities.find(c=>c.id==='san-francisco');
  const source=pack.places.find(p=>p.id==='sentinel-building');
  const place={...source,id:'chosen',zoom:18,pitch:50,altitude:15};
  const ground=[[-14,-14],[14,-14],[14,14],[-14,14]];
  const lot={id:'test-lot',name:'Test lot',origin:place.center,scale:pack.scale,attribution:[],
    place,ground,replace:[ground]};
  const model={...place,position:[0,0,0],radius:22,height:36,masks:[],
    file:'../san-francisco/landmarks/sentinel-building.bkm'};
  await page.route('**/tiles/test-lot/city.json',r=>r.fulfill({json:{...lot,version:1,
    home:place,bounds:[-512,-512,512,512],landmarks:[model]}}));
  await page.route('**/tiles/test-lot/**/*.bkt',r=>{
    const [,level,x,y]=r.request().url().match(/\/(\d+)\/(-?\d+)_(-?\d+)\.bkt$/);
    const data=Buffer.alloc(9);
    data.write('BK01');data[4]=+level;data.writeInt16LE(+x,5);data.writeInt16LE(+y,7);
    return r.fulfill({body:data});
  });
  await page.goto(origin+'/choice.html');
  const result=await page.evaluate(async({pack,source,lot,renderer})=>{
    const {createMap,lotRegion}=await import('/map.js');
    const catalog={version:1,cities:[pack,lotRegion(lot)]};
    const opts={container:'map',catalog,renderer,labels:false,attributionControl:false,
      style:{version:8,sources:{},layers:[]},city:lot.id,place:lot.place.id};
    const map=await createMap(opts);
    const layer=map.tiltshift;
    const sequence=[];
    const check=async()=>{
      await new Promise(requestAnimationFrame);
      const s=await layer.whenIdle();
      sequence.push([layer.city,s.errors]);
    };
    await check();
    const start=map.getCenter().toArray();
    // Looking up a different camera alone must leave the selection intact.
    layer.viewFor(source.id,pack.id);
    map.triggerRepaint();
    await check();
    map.jumpTo({center:[start[0]+.004,start[1]]});
    await check();
    map.jumpTo({center:start});
    await check();
    layer.show(lot.place.id,{city:lot.id,duration:0});
    await check();
    layer.show(source.id,{city:pack.id,duration:0});
    await check();
    layer.show(lot.place.id,{city:lot.id,duration:150});
    if(map.isMoving())await map.once('moveend');
    await check();
    map.remove();
    const placed=await createMap({...opts,center:start,zoom:18,pitch:50});
    await placed.tiltshift.whenIdle();
    const fallback=placed.tiltshift.city;
    placed.remove();
    return {sequence,fallback};
  },{pack,source,lot,renderer:webgpu?'webgpu':'webgl2'});
  assert.deepEqual(result.sequence,[lot,lot,pack,pack,lot,pack,lot].map(r=>[r.id,0]));
  assert.equal(result.fallback,pack.id);
  assert.deepEqual(errors,[]);
  console.log('Named lot opening, pan, return, show and explicit center passed');
});
