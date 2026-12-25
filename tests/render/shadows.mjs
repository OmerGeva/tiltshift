// On real city batches compare each incremental pass with a full redraw.
// Run in Chrome or WebKit with WebGL 2.
import assert from 'node:assert/strict';
import {session,watch} from '../engine.mjs';

await session(async(browser,origin,family)=>{
  const page=await browser.newPage({viewport:{width:960,height:720},reducedMotion:'reduce'});
  const errors=watch(page);
  await page.goto(origin+'/world.html?local&hide&view=-73.981,40.7546,15.1,61,-10');
  await page.waitForFunction(()=>window.map?.tiltshift?.getStats().groundTiles);
  const results=await page.evaluate(async()=>{
    const layer=map.tiltshift;
    layer.setTime(0);
    await layer.whenIdle();
    const {stream,renderer,visible}=layer,clock=renderer.shadowClock;
    const canvas=map.getCanvas(),gl=canvas.getContext('webgl2');
    const read=()=>{
      const pixels=new Uint8Array(canvas.width*canvas.height*4);
      gl.readPixels(0,0,canvas.width,canvas.height,gl.RGBA,gl.UNSIGNED_BYTE,pixels);
      return pixels;
    };
    function draw(batches,clear){
      if(clear){
        clock.place='';
        renderer.settled=undefined;
      }
      const before=layer.frames;
      stream.draw=()=>batches;
      layer.dirty=true;
      map.redraw();
      if(layer.frames!==before+1)throw Error('Frame missing');
      return {ink:read(),added:clock.added?.length,triangles:layer.getStats().triangles};
    }
    const models=visible.filter(b=>b.landmark&&!b.motion&&!b.cover);
    const fixed=visible.filter(b=>!b.landmark&&!b.cover);
    if(models.length<20||!fixed.length)throw Error('Need a dense city view');
    const runs=[];
    try{
      draw(fixed,true);
      for(const end of [5,10,20,8,16,models.length]){
        const items=fixed.concat(models.slice(0,end));
        const part=draw(items,false),all=draw(items,true);
        if(!all.ink.some((v,i)=>!(i%4)&&Math.abs(v-all.ink[0])>8))throw Error('Blank frame');
        if(!part.ink.every((v,i)=>v===all.ink[i]))throw Error('Shadow mismatch at '+end);
        runs.push({end,added:part.added??0,fewer:part.triangles<all.triangles});
      }
    }finally{delete stream.draw;}
    return {runs,error:gl.getError(),models:models.length};
  });
  assert.equal(results.error,0);
  assert.deepEqual(results.runs.map(r=>r.added),[5,5,10,0,8,results.models-16]);
  assert.ok(results.runs.every(r=>r.fewer===(r.added>0)));
  assert.deepEqual(errors,[]);
  console.log(family,'WebGL shadows matched a full draw, including removal',results);
  await page.close();
});
