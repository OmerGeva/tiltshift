// npm run build, then node tests/loading/ground-first.mjs. The first
// street grid and the later roofs can arrive in either order on real links.
import assert from 'node:assert/strict';
import {PbfWriter} from 'pbf';
import {session,watch,webgpu} from '../engine.mjs';

// A river, a field and a motorway on their common edge. At z13 one
// opaque building covers the tile. No live provider or fonts required.
function vector(features){
  const tile=new PbfWriter();
  for(const [name,geometry,kind] of features)tile.writeMessage(3,(_,layer)=>{
    layer.writeVarintField(15,2);
    layer.writeStringField(1,name);
    layer.writeVarintField(5,4096);
    if(kind){
      layer.writeStringField(3,'class');
      layer.writeMessage(4,(_,value)=>value.writeStringField(1,kind));
    }
    layer.writeMessage(2,(_,feature)=>{
      if(kind)feature.writePackedVarint(2,[0,0]);
      feature.writeVarintField(3,name==='transportation'?2:3);
      feature.writePackedVarint(4,geometry);
    });
  });
  return Buffer.from(tile.finish());
}
const streets=vector([
  ['water',[9,0,0,26,8192,0,0,4096,8191,0,15]],
  ['landuse',[9,0,4096,26,8192,0,0,4096,8191,0,15],'grass'],
  ['transportation',[9,0,4096,10,8192,0],'motorway']
]);
const roof=vector([['building',[9,0,0,26,8192,0,0,8192,8191,0,15]]]);
const together=Buffer.concat([streets,roof]);
const rgb=(a,b)=>Math.max(...a.map((v,i)=>Math.abs(v-b[i])));

await session(async(browser,origin,family)=>{
  const page=await browser.newPage({viewport:{width:515,height:401},reducedMotion:'reduce'});
  const errors=watch(page);
  let ground,buildings;
  const vegetation=Promise.withResolvers();
  await page.route('https://cover.tiltshiftmaps.com/index.json',async route=>{
    await vegetation.promise;
    await route.fulfill({json:{version:1,tileSize:1024,minzoom:4,maxzoom:12,rows:{}}});
  });
  const requests=[];
  await page.route('https://tiles.openfreemap.org/**',async route=>{
    const url=route.request().url();
    if(url.endsWith('/planet'))return route.fulfill({json:{
      tilejson:'3.0.0',tiles:['https://tiles.openfreemap.org/{z}/{x}/{y}.pbf'],minzoom:0,maxzoom:14
    }});
    const zoom=+url.split('/').at(-3);
    requests.push(zoom);
    await (zoom===13?buildings:ground).promise;
    await route.fulfill({contentType:'application/x-protobuf',body:zoom===14?together:zoom===13?roof:streets});
  });
  // Observe the first complete grid in the render callback itself. When
  // roofs and roads travel together a later screenshot could miss it.
  const observe=()=>page.evaluate(()=>{
    const canvas=map.getCanvas(),copy=document.createElement('canvas');
    copy.width=canvas.width;copy.height=canvas.height;
    const ctx=copy.getContext('2d',{willReadFrequently:true});
    const pixels=()=>{
      ctx.drawImage(canvas,0,0);
      return [140,200,260].map(y=>Array.from(ctx.getImageData(257,y,1,1).data.slice(0,3)));
    };
    const first=()=>{
      if(!map.isSourceLoaded('bk-planet'))return;
      map.off('render',first);
      window.firstGrid=pixels();
      window.streetReady=map.tiltshift.worldGround;
    };
    map.on('render',first);
    window.nextGrid=()=>new Promise(resolve=>{
      map.once('render',()=>resolve(pixels()));
      map.triggerRepaint();
    });
  });
  // Centre the camera on the motorway in each grid. At z12 roofs use
  // a separate z13 request. At z14 they arrive in the street tile.
  for(const [zoom,lat] of [[12.29,39.943436462],[14.3,39.951858927]])for(const theme of ['day','night']){
    requests.length=0;
    ground=Promise.withResolvers();buildings=Promise.withResolvers();
    await page.goto(origin+'/world.html?hide&cover&view=-75.163,'+lat+','+zoom+',0,0&theme='+theme);
    await page.waitForFunction(()=>window.map?.getSource?.('bk-planet'));
    if(webgpu)assert.equal(await page.evaluate(()=>map.tiltshift.backend),'webgpu');
    assert.equal(await page.evaluate(()=>!!map.getSource('bk-blocks')),false);
    await observe();
    ground.resolve();
    await page.waitForFunction(()=>window.firstGrid);
    assert.equal(await page.evaluate(()=>window.streetReady),'ready','roofs can start while vegetation is pending');
    vegetation.resolve();
    assert.equal(requests[0],Math.floor(zoom));
    assert.equal(await page.evaluate(()=>!!map.getSource('bk-blocks')),zoom<13);
    const [water,road,grass]=await page.evaluate(()=>window.firstGrid);
    const night=theme==='night';
    assert.ok(rgb(water,night?[12,52,122]:[88,188,223])<=3,'water '+water);
    assert.ok(rgb(grass,night?[32,99,101]:[183,217,145])<=3,'grass '+grass);
    // At z14.3 the motorway is 1.3/3 of the way to the close-up palette.
    const surface=zoom<13?(night?[182,127,96]:[145,155,166]):(night?[148,113,101]:[148,158,169]);
    assert.ok(rgb(road,surface)<=3,'road '+road);
    buildings.resolve();
    await page.waitForFunction(()=>map.loaded()&&map.areTilesLoaded());
    const [house]=await page.evaluate(()=>window.nextGrid());
    assert.ok(rgb(house,water)>15,'buildings never appeared');
    console.log(family,theme,zoom,{water,road,grass,house});
  }

  // The explorer must not dismiss the loader on the empty background
  // frame, or wait for buildings after the streets are usable.
  ground=Promise.withResolvers();buildings=Promise.withResolvers();
  await page.goto(origin+'/map?view=-75.163,39.943436462,12.29,0,0,0');
  await page.waitForFunction(()=>window.map?.getSource?.('bk-planet'));
  assert.equal(await page.locator('#status').isVisible(),true);
  ground.resolve();
  await page.locator('#status').waitFor({state:'hidden'});
  assert.ok(await page.evaluate(()=>map.isSourceLoaded('bk-planet')&&!map.isSourceLoaded('bk-blocks')));
  buildings.resolve();
  await page.waitForFunction(()=>map.loaded()&&map.areTilesLoaded());

  // Inside the survey a single tile holds roads AND low-rise buildings.
  // Release just the central street tile. Roofs on this block should
  // appear one frame later while the neighbours and cover are stalled.
  const tiles=Promise.withResolvers(),neighbours=Promise.withResolvers(),index=Promise.withResolvers();
  await page.route('**/*.bkt',async route=>{
    const central=route.request().url().endsWith('/3/0_0.bkt');
    await (central?tiles:neighbours).promise;
    await route.continue();
  });
  await page.route('https://cover.tiltshiftmaps.com/cities.json',async route=>{
    await index.promise;
    await route.fulfill({json:{}});
  });
  await page.goto(origin+'/world.html?hide&cover&view=-73.98966,40.74132,16.6,50,20');
  await page.waitForFunction(()=>window.map?.tiltshift?.city==='new-york');
  await page.evaluate(()=>{
    const canvas=map.getCanvas(),copy=document.createElement('canvas');
    copy.width=canvas.width;copy.height=canvas.height;
    const ctx=copy.getContext('2d',{willReadFrequently:true});
    window.streetFrame=()=>{
      ctx.drawImage(canvas,0,0);
      const {data}=ctx.getImageData(0,0,canvas.width,canvas.height);
      let land=0,roads=0;
      for(let i=0;i<data.length;i+=4){
        const [r,g,b]=[data[i],data[i+1],data[i+2]];
        if(r>228&&g>223&&b>211&&r>b)land++;
        if(r>142&&r<174&&g>r&&b>g&&b-r<26)roads++;
      }
      const {frames,refining}=map.tiltshift.getStats();
      return {frames,refining,land:land*4/data.length,roads:roads*4/data.length,
        models:map.tiltshift.visible.filter(b=>b.landmark).length};
    };
    map.on('render',()=>{
      if(!map.tiltshift.getStats().groundTiles||window.nextSurface)return;
      if(!window.surface){window.surface=streetFrame();map.triggerRepaint();}
      else window.nextSurface=streetFrame();
    });
  });
  tiles.resolve();
  await page.waitForFunction(()=>window.nextSurface);
  const [first,next]=await page.evaluate(()=>[window.surface,window.nextSurface]);
  neighbours.resolve();
  const stats=await page.evaluate(()=>map.tiltshift.whenIdle());
  index.resolve();
  assert.equal(stats.errors,0);
  const last=await page.evaluate(()=>new Promise(resolve=>{
    map.once('render',()=>resolve(streetFrame()));
    map.triggerRepaint();
  }));
  console.log(family,{first,next,last});
  assert.equal(next.frames,first.frames+1);
  assert.ok(next.refining>0&&next.land<first.land-.1,'buildings visible while neighbours are still loading');
  assert.ok(first.land>.45&&first.roads>.04,'land and streets visible together');
  assert.equal(first.models,0);
  assert.ok(last.models>0&&last.land<first.land-.25,'buildings appear after the streets');
  assert.deepEqual(errors,[]);
  await page.close();
});
