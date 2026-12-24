// Run after npm run build, and again with RENDERER=webgpu CHANNEL=chrome. It
// needs the local tile cache. The world map is empty, so everything on screen is a lot.
import assert from 'node:assert/strict';
import {session,watch,webgpu} from '../engine.mjs';

const scale=[73300,111200],start=[2.36,48.857],away=(x,y)=>[start[0]+x/scale[0],start[1]+y/scale[1]];
const square=[[-16,-16],[16,-16],[16,16],[-16,16]];
const make=(id,x,y)=>{
  const origin=away(x,y),place={id:id+'-house',name:id,center:origin,zoom:18,pitch:55,bearing:0,altitude:0};
  return {id,name:id,origin,scale,place,ground:square,replace:[square],attribution:[{name:'Survey '+id,url:'https://example.com/'+id}]};
};
// Two on a street, one behind them and one 3 km from here.
const lots=[make('one',0,0),make('two',45,0),make('three',10,50),make('far',3000,0)];

await session(async(browser,origin)=>{
  const page=await browser.newPage({viewport:{width:900,height:700}}),errors=watch(page),asked=[];
  await page.route(/lots\.html/,r=>r.fulfill({contentType:'text/html',body:`<link rel="icon" href="data:,">
    <script type="importmap">{"imports":{"maplibre-gl":"${webgpu?'/maplibre-webgpu/maplibre-gl.mjs':'/maplibre-gl.mjs'}"}}</script>
    <div id="map" style="width:880px;height:680px"></div>`}));
  for(const lot of lots){
    await page.route('**/tiles/'+lot.id+'/city.json',r=>{asked.push(lot.id);return r.fulfill({json:{...lot,version:1,home:lot.place,
      bounds:[-512,-512,512,512],landmarks:[{...lot.place,position:[0,0,0],radius:21,height:36,masks:[],group:'building',
        file:'landmarks/house.bkm'}]}});});
    await page.route('**/tiles/'+lot.id+'/landmarks/house.bkm',async r=>r.fulfill({response:
      await r.fetch({url:origin+'/tiles/san-francisco/landmarks/sentinel-building.bkm'})}));
    await page.route('**/tiles/'+lot.id+'/3/*.bkt',r=>{
      const [,x,y]=r.request().url().match(/(-?\d+)_(-?\d+)\.bkt$/),data=Buffer.alloc(9);
      data.write('BK01');data[4]=3;data.writeInt16LE(+x,5);data.writeInt16LE(+y,7);
      return r.fulfill({body:data});
    });
  }
  await page.goto(origin+'/lots.html');
  const state=()=>page.evaluate(async lots=>{
    const layer=map.tiltshift;await layer.whenIdle();
    return {city:layer.city,shown:layer.lots.map(r=>r.id).sort(),credits:layer.regions.flatMap(r=>r.attribution).length,
      drift:Math.max(...lots.map(l=>{const p=map.project(l.origin),[x,y]=layer.project(l.origin);return Math.hypot(p.x-x,p.y-y);})),
      picks:lots.map(l=>layer.landmarkAt(layer.project(l.origin,17))?.id)};
  },lots.slice(0,3));
  await page.evaluate(async({lots,center})=>{
    const {createMap,lotRegion}=await import('/map.js');
    window.map=await createMap({container:'map',center,zoom:18,pitch:55,bearing:0,catalog:{version:1,cities:lots.map(l=>lotRegion(l))},
      renderer:new URLSearchParams(location.search).get('renderer')??undefined,centerClampedToGround:true,
      style:{version:8,sources:{},layers:[]},labels:false,attributionControl:false});
  },{lots,center:away(20,15)});
  // All of them appear without a move of the camera.
  assert.equal(await page.evaluate(()=>map.tiltshift.backend),webgpu?'webgpu':'webgl2');
  let now=await state();
  assert.deepEqual(now.shown,['one','three','two']);
  assert.deepEqual(now.picks,['one-house','two-house','three-house']);
  assert.equal(now.credits,3);
  assert.ok(now.drift<1,'they line up with the map');
  assert.ok(!asked.includes('far'),'a lot out of view stays unread');

  // A walk along the street names each lot and loads nothing again.
  const before=asked.length;
  await page.evaluate(()=>{window.scene=map.tiltshift.stream;});
  for(const [spot,id] of [[away(45,0),'two'],[away(10,50),'three'],[away(0,0),'one']]){
    await page.evaluate(c=>map.jumpTo({center:c}),spot);
    now=await state();
    assert.equal(now.city,id);
    assert.deepEqual(now.shown,['one','three','two']);
  }
  assert.ok(await page.evaluate(()=>window.scene===map.tiltshift.stream),'the scene stays while its lots do');
  assert.equal(asked.length,before);

  // On a slope, each lot stands at its own height. The WebGPU host has no
  // terrain.
  if(!webgpu){
    const png=await page.evaluate(()=>{
      const canvas=document.createElement('canvas');canvas.width=canvas.height=256;
      const c=canvas.getContext('2d');
      for(let x=0;x<256;x++){
        const h=100000+5*x; // Mapbox RGB, in tenths of a metre.
        c.fillStyle='rgb('+(h>>16)+','+((h>>8)&255)+','+(h&255)+')';c.fillRect(x,0,1,256);
      }
      return canvas.toDataURL().split(',')[1];
    });
    await page.route('**/hill/*',r=>r.fulfill({contentType:'image/png',body:Buffer.from(png,'base64')}));
    await page.evaluate(async center=>{
      map.addSource('hill',{type:'raster-dem',tiles:[location.origin+'/hill/{z}-{x}-{y}.png'],tileSize:256,minzoom:14,maxzoom:14});
      map.setTerrain({source:'hill'});map.jumpTo({center,bearing:20});
      await new Promise(done=>map.once('idle',done));
      // The new levels arrive once the camera rests.
      await new Promise(done=>setTimeout(done,1000));
    },away(20,15));
    now=await state();
    const levels=await page.evaluate(()=>Object.fromEntries(map.tiltshift.sites.map(s=>[s.region.id,s.level])));
    const ground=await page.evaluate(lots=>lots.map(l=>map.queryTerrainElevation(l.origin)),lots);
    assert.ok(ground[1]-ground[0]>1,'the test slope is steep enough: '+ground);
    assert.ok(Math.abs(levels.two-levels.one-(ground[1]-ground[0]))<.2,JSON.stringify({levels,ground}));
    assert.ok(now.drift<1.5,'they follow the slope: '+now.drift);
    assert.deepEqual(now.picks,['one-house','two-house','three-house']);
  }

  // Far away there is another scene, with one lot.
  await page.evaluate(c=>map.jumpTo({center:c}),lots[3].origin);
  now=await state();
  assert.deepEqual([now.city,now.shown],['far',['far']]);
  assert.deepEqual(errors,[]);
});
