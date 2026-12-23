// After npm run build, run with node tests/render/water-motion.mjs.
// RENDERER=webgpu exercises the other compositor and BROWSER=webkit tests WebKit.
import assert from 'node:assert/strict';
import {session,watch,webgpu} from '../engine.mjs';
import {sizes,scenes} from './scenes.mjs';

await session(async(browser,origin)=>{
  const page=await browser.newPage(webgpu?sizes.desktop:sizes.phone);
  const errors=watch(page);
  await page.goto(origin+'/world.html?local&hide&view=-73.97408,40.76602,18.58,58,-148,0');
  await page.waitForFunction(()=>window.map?.tiltshift?.getStats().groundTiles>0);
  await page.evaluate(()=>map.tiltshift.whenIdle());
  // Allow the host base style to finish its independent fade.
  await page.waitForTimeout(750);
  assert.equal(await page.evaluate(()=>map.tiltshift.backend),webgpu?'webgpu':'webgl2');

  // Read from the current drawing buffer before the browser discards it.
  // Keep the reads outside the interval used for the rate check.
  const result=await page.evaluate(async()=>{
    const layer=map.tiltshift,canvas=map.getCanvas(),size=64;
    const ctx=document.createElement('canvas').getContext('2d',{willReadFrequently:true});
    const sample=y=>{
      ctx.drawImage(canvas,(canvas.width-size)>>1,Math.round(canvas.height*y-size/2),size,size,0,0,size,size);
      return ctx.getImageData(0,0,size,size).data;
    };
    map.redraw();
    const bank=sample(.125),water=sample(.5),frames=layer.getStats().frames;
    const diff=(a,b)=>a.reduce((s,x,i)=>s+Math.abs(x-b[i]),0)/a.length;
    const calls=window.calls={};
    function count(obj,key,label=key){
      const fn=obj[key];
      obj[key]=function(...args){
        calls[label]=(calls[label]??0)+1;
        return fn.apply(this,args);
      };
    }
    count(map.painter,'render','map');
    count(layer.renderer,'render','city');
    count(layer.labels,'draw','labels');
    count(layer.pass,'draw','composite');
    if(layer.renderer.gl){
      for(const key of ['drawArrays','drawElements','drawArraysInstanced','drawElementsInstanced'])count(layer.renderer.gl,key);
    }else{
      for(const key of ['draw','drawIndexed','drawIndirect','drawIndexedIndirect'])count(GPURenderPassEncoder.prototype,key);
    }
    let first,last;
    const present=layer.pass.ripple;
    layer.pass.ripple=function(...args){
      present.apply(this,args);
      calls.present=(calls.present??0)+1;
      if(!first)first={water:sample(.5),bank:sample(.125)};
      if(calls.present===12)last={water:sample(.5),bank:sample(.125)};
    };
    const start=performance.now();
    await new Promise(resolve=>setTimeout(resolve,1450));
    return {calls,frames:layer.getStats().frames-frames,elapsed:performance.now()-start,
      land:last&&diff(bank,last.bank),still:last&&diff(first.bank,last.bank),
      surface:last&&diff(water,last.water),movement:last&&diff(first.water,last.water)};
  });
  console.log(JSON.stringify(result));
  const {present,...calls}=result.calls;
  assert.ok(present>=12 && present<=2+Math.ceil(result.elapsed*(webgpu?24:15)/1000));
  assert.deepEqual(calls,{[webgpu?'draw':'drawArrays']:present});
  assert.equal(result.frames,0);
  assert.equal(result.still,0,'The bank must stay still');
  assert.ok(result.land<.05,'Land changed when the animation took over');
  assert.ok(result.surface>.4 && result.movement>.4,'Water must move after the map goes idle');

  const count=()=>page.evaluate(()=>calls.present);
  const paused=async reason=>{
    await page.waitForTimeout(160);
    const frame=await count();
    await page.waitForTimeout(340);
    assert.equal(await count(),frame,reason);
  };
  const resume=async()=>page.waitForFunction(n=>calls.present>n,await count(),{timeout:5000});
  await page.emulateMedia({reducedMotion:'reduce'});
  await paused('Reduced motion');
  await page.emulateMedia({reducedMotion:'no-preference'});
  await resume();
  await page.evaluate(()=>map.getCanvas().style.transform='translateX(200vw)');
  await paused('Off screen');
  await page.evaluate(()=>map.getCanvas().style.transform='');
  await resume();
  await page.evaluate(()=>{map.addLayer({id:'top',type:'background',paint:{'background-opacity':.25}});});
  await paused('Host layer above the city');
  await page.evaluate(()=>{map.removeLayer('top');});
  await resume();
  await page.evaluate(()=>{
    window.pin=new lib.Marker().setLngLat(map.getCenter()).addTo(map);
    window.binding=map.tiltshift.positionMarker(pin);
  });
  await paused('3D position marker');
  await page.evaluate(()=>{binding.remove();pin.remove();});
  await resume();
  await page.evaluate(()=>{window.wet=map.tiltshift.getView();});
  await page.evaluate(([lng,lat,zoom,pitch,bearing])=>{
    map.jumpTo({center:[lng,lat],zoom,pitch,bearing});
    return map.tiltshift.whenIdle();
  },scenes.street[1].split(',').map(Number));
  await paused('Dry street');
  await page.evaluate(()=>{map.jumpTo(wet);return map.tiltshift.whenIdle();});
  await resume();
  await page.evaluate(()=>map.tiltshift.setTime(0).whenIdle());
  await paused('Manual clock');
  assert.equal(await page.evaluate(()=>map.tiltshift.getStats().errors),0);
  assert.deepEqual(errors,[]);
  await page.close();
});
