// CHANNEL=chrome RENDERER=webgpu node tests/integration/webgpu-shadows.mjs
// Compare depth before water or postprocessing can hide a difference.
import assert from 'node:assert/strict';
import {session,watch} from '../engine.mjs';

await session(async(browser,origin)=>{
  const page=await browser.newPage({viewport:{width:960,height:720},reducedMotion:'reduce'});
  const errors=watch(page);
  await page.addInitScript(()=>{
    // Only the test needs permission to copy from depth.
    const create=GPUDevice.prototype.createTexture;
    GPUDevice.prototype.createTexture=function(desc){
      if(desc.format==='depth32float'&&(desc.sampleCount??1)===1)
        desc={...desc,usage:desc.usage|GPUTextureUsage.COPY_SRC};
      return create.call(this,desc);
    };
  });
  await page.goto(origin+'/world.html?local&hide&view=-73.981,40.7546,15.1,61,-10');
  await page.waitForFunction(()=>window.map?.tiltshift?.getStats().groundTiles);
  const result=await page.evaluate(async()=>{
    const layer=map.tiltshift;
    if(layer.backend!=='webgpu')throw Error('WebGPU required');
    layer.setTime(0).setLabels(false);
    await layer.whenIdle();
    const {stream,renderer,device,visible}=layer,clock=renderer.shadowClock;
    const {shade}=renderer,{width,height}=shade;
    const fixed=visible.filter(b=>!b.landmark&&!b.cover&&!b.motion);
    const models=visible.filter(b=>b.landmark&&!b.cover&&!b.motion);
    if(models.length<20||!fixed.length)throw Error('Need a dense city view');
    const buffer=device.createBuffer({size:width*height*4,usage:GPUBufferUsage.COPY_DST|GPUBufferUsage.MAP_READ});
    async function read(){
      const encoder=device.createCommandEncoder();
      encoder.copyTextureToBuffer({texture:shade,aspect:'depth-only'},{buffer,bytesPerRow:width*4},[width,height]);
      device.queue.submit([encoder.finish()]);
      await buffer.mapAsync(GPUMapMode.READ);
      const depth=new Uint32Array(buffer.getMappedRange()).slice();
      buffer.unmap();
      return depth;
    }
    // On older clocks exercise the contract independently by supplying
    // known indices. With a supporting clock, check its actual output.
    const native='added' in clock,due=clock.due,repaint=map.triggerRepaint;
    const plans=[];
    async function draw(n,old){
      const items=fixed.concat(models.slice(0,n));
      if(old===undefined){
        clock.place='';
        renderer.settled=undefined;
      }
      stream.draw=()=>items;
      const expected=n>old?Array.from({length:n-old},(_,i)=>fixed.length+old+i):undefined;
      if(!native)clock.due=function(...args){
        const changed=due.apply(this,args);
        this.added=expected;
        return changed;
      };
      const before=layer.frames;
      layer.dirty=true;
      map.redraw();
      if(layer.frames!==before+1||JSON.stringify(clock.added)!==JSON.stringify(expected))
        throw Error('Unexpected shadow update at '+n);
      return {triangles:layer.getStats().triangles,depth:await read()};
    }
    map.triggerRepaint=()=>{};
    device.pushErrorScope('validation');
    try{
      let old=0;
      await draw(0);
      for(const n of [5,10,20,8,16,models.length]){
        const part=await draw(n,old),all=await draw(n);
        if(!new Float32Array(all.depth.buffer).some(d=>d>0&&d<1))throw Error('Empty shadow map');
        if(!part.depth.every((v,i)=>v===all.depth[i]))throw Error('Shadow mismatch at '+n);
        if((n>old)!==(part.triangles<all.triangles))throw Error('Unexpected work at '+n);
        plans.push(n);
        old=n;
      }
      return {native,plans,error:(await device.popErrorScope())?.message};
    }finally{
      delete clock.due;
      delete stream.draw;
      map.triggerRepaint=repaint;
      buffer.destroy();
    }
  });
  assert.equal(result.error,undefined);
  assert.deepEqual(errors,[]);
  console.log('WebGPU depth matched complete draws including removal',result);
  await page.close();
});
