// Run after npm run build, and again with RENDERER=webgpu. It reads live map
// tiles and the hosted tram lot. A map building in front covers the model.
import assert from 'node:assert/strict';
import {session,watch,webgpu} from '../engine.mjs';

await session(async(browser,origin)=>{
  const page=await browser.newPage({viewport:{width:900,height:700}}),errors=watch(page);
  await page.goto(origin+'/map.html?theme=day&view=-110.8279,43.58754,18.6,66,197,0');
  await page.waitForFunction(()=>window.map?.tiltshift?.sites?.some(s=>s.among)&&map.areTilesLoaded(),null,{timeout:30000});
  assert.equal(await page.evaluate(()=>map.tiltshift.backend),webgpu?'webgpu':'webgl2');
  const shot=async(name,among,visible)=>{
    await page.evaluate(async({among,visible})=>{
      map.setLayoutProperty('tiltshift','visibility',visible?'visible':'none');
      const layer=map.tiltshift;layer.setWorldDepth=()=>{};layer.arrange(layer.sites.map(s=>({...s,among})));layer.move();
      await new Promise(done=>setTimeout(done,1200));
    },{among,visible});
    const path=process.env.SHOTS&&process.env.SHOTS+'/lot-depth-'+name+'.png';
    return (await page.screenshot(path?{path}:{})).toString('base64');
  };
  // The map alone, then with the lot among its buildings and on top of them.
  const images=[await shot('map',true,false),await shot('among',true,true),await shot('over',false,true)];
  const [among,over]=await page.evaluate(async images=>{
    const [map,...rest]=await Promise.all(images.map(async data=>{
      const image=new Image();image.src='data:image/png;base64,'+data;await image.decode();
      const c=new OffscreenCanvas(image.width,image.height).getContext('2d');
      c.drawImage(image,0,0);return c.getImageData(0,0,image.width,image.height).data;
    }));
    return rest.map(d=>{
      let n=0;
      for(let i=0;i<d.length;i+=4)if([0,1,2].reduce((sum,k)=>sum+Math.abs(d[i+k]-map[i+k]),0)>30)n++;
      return n;
    });
  },images);
  console.log(webgpu?'webgpu':'webgl2',{among,over});
  assert.ok(among>20000,'the tram is on the map');
  assert.ok(among<over*.95,'the building in front covers part of the tram');
  assert.deepEqual(errors,[]);
});
