// The faster shaders draw the same city, and names settle under a finger
// that rests on the map.
import assert from 'node:assert/strict';
import {session,watch,webgpu} from '../engine.mjs';

await session(async(browser,origin,family)=>{
  const page=await browser.newPage({viewport:{width:390,height:844},deviceScaleFactor:2});
  const errors=watch(page);
  let gpu;
  for(const theme of ['day','night']){
    await page.goto(origin+'/world.html?theme='+theme+'&view=-73.98966,40.74132,16.6,50,20,0');
    await page.waitForFunction(()=>window.map?.tiltshift?.asleep&&map.tiltshift.getStats().groundTiles);
    await page.waitForTimeout(1700);
    gpu=await page.evaluate(()=>map.tiltshift.backend==='webgpu');
    if(webgpu)assert.ok(gpu,'Requested the WebGPU path');
    // Poll through frames, as a drag would.
    if(!gpu)await page.waitForFunction(()=>{
      map.tiltshift.renderer.settled=undefined;map.tiltshift.invalidate();
      const phase=map.tiltshift.renderer.phases[map.tiltshift.night];
      return phase?.program&&!phase.program.shaders.length;
    });
    for(const view of [[-73.98966,40.74132,16.6,50,20],[-73.9665,40.7812,16,45,60],[-74.0165,40.7033,15.6,60,30]]){
      const worst=await page.evaluate(gpu?compareGPU:async([x,y,zoom,pitch,bearing])=>{
        map.jumpTo({center:[x,y],zoom,pitch,bearing});
        const layer=map.tiltshift;
        await layer.whenIdle();
        const r=layer.renderer,gl=r.gl,phases=r.phases,w=390,h=844;
        const output=new (layer.pass.target(8,8).constructor)(gl,w,h);
        const shoot=(fast,some)=>{
          const covers=layer.visible.map(b=>b.cover);
          if(some)layer.visible.slice(0,3).forEach(b=>{b.cover={level:9,replaced:()=>false};});
          r.phases=fast?phases:[];r.specialize=fast;r.settled=undefined;
          r.render({camera:layer.camera,batches:layer.visible,output,night:layer.night,time:0,aperture:0,focus:1});
          r.phases=phases;r.specialize=true;layer.visible.forEach((b,i)=>{b.cover=covers[i];});
          gl.bindFramebuffer(gl.FRAMEBUFFER,output.draw);
          const pixels=new Uint8Array(w*h*4);
          gl.readPixels(0,0,w,h,gl.RGBA,gl.UNSIGNED_BYTE,pixels);
          return pixels;
        };
        const general=shoot(false);
        const different=image=>image.reduce((n,v,i)=>n+(Math.abs(v-general[i])>4),0);
        const result={all:different(shoot(true)),some:different(shoot(true,true)),error:gl.getError()};
        output.destroy();
        return result;
      },view);
      assert.ok(worst.all<40&&worst.some<40&&worst.error===0,theme+' '+view+' '+JSON.stringify(worst));
    }
  }
  // WebGPU exercises its fallback in compareGPU.
  if(!gpu)await page.evaluate(()=>{
    const r=map.tiltshift.renderer;
    r.phases=[];r.phases[map.tiltshift.night]={program:{shaders:[1],done(p){return !!p&&this.shaders.length>0;},
      finish(){throw Error('broken');},destroy(){}}};
    r.settled=undefined;map.jumpTo({bearing:31});
    return map.tiltshift.whenIdle();
  });
  assert.equal(await page.evaluate(()=>map.tiltshift.getStats().errors),0);

  // Drag, then hold still. The names must become those of a full search.
  await page.mouse.move(200,300);await page.mouse.down();
  for(let i=1;i<=30;i++){await page.mouse.move(200-i*3,300+i*6);await page.waitForTimeout(16);}
  await page.waitForTimeout(900);
  const held=await page.evaluate(()=>{
    const l=map.tiltshift.labels,names=list=>[...list].map(p=>p.key).sort();
    const shown=names([...l.active.values()].filter(p=>p.alpha>.02));
    return {shown,full:names(l.layout(map.tiltshift.camera,map.tiltshift.visible).filter(p=>p.opacity>.02)),moving:map.isMoving(),fading:l.fading};
  });
  assert.ok(held.shown.length>4,'names stay visible in a drag');
  assert.deepEqual(held.shown,held.full);
  assert.equal(held.fading,false);
  await page.mouse.up();
  await page.evaluate(()=>map.tiltshift.whenIdle());
  await page.evaluate(()=>{map.tiltshift.setLabels(false);map.tiltshift.setLabels(true);return map.tiltshift.whenIdle();});
  assert.deepEqual(errors,[]);
  console.log(family,gpu?'webgpu':'webgl2','specialised day and night, broken shader and resting finger passed');
});

// Compare the actual host canvas. A specialized WebGPU pipeline can be
// pending or fail, in which case Programs.paint must use its general one.
async function compareGPU([x,y,zoom,pitch,bearing]){
  map.jumpTo({center:[x,y],zoom,pitch,bearing});
  const layer=map.tiltshift;
  await layer.whenIdle();
  const renderer=layer.renderer,programs=renderer.kit.programs;
  const {paint,pipelines,compile}=programs;
  const cv=map.getCanvas(),copy=document.createElement('canvas');
  copy.width=cv.width;copy.height=cv.height;
  const ctx=copy.getContext('2d',{willReadFrequently:true});
  const specialized=new Set();
  const shoot=async general=>{
    programs.paint=function(options){
      const {phase,plain,softness,...base}=options;
      const slow=paint.call(this,base);
      if(general)return slow;
      const chosen=paint.call(this,options);
      if(chosen!==slow)specialized.add(chosen);
      return chosen;
    };
    renderer.settled=undefined;
    await new Promise(done=>{
      map.once('render',()=>{ctx.drawImage(cv,0,0);done();});
      layer.invalidate();
    });
    return ctx.getImageData(0,0,cv.width,cv.height).data;
  };
  try{
    await shoot(false);
    await Promise.all(programs.pending.values());
    const reference=await shoot(true);
    if(!reference.some((v,i)=>!(i%4)&&Math.abs(v-reference[0])>12))
      throw Error('Empty WebGPU reference frame');
    const different=image=>image.reduce((n,v,i)=>n+(Math.abs(v-reference[i])>4),0);
    const all=different(await shoot(false));
    if(!specialized.size)throw Error('No specialized WebGPU pipeline exercised');
    programs.pipelines=new Map([...pipelines].filter(([,pipeline])=>!specialized.has(pipeline)));
    let rejected=0;
    programs.compile=()=>{rejected++;return Promise.reject(Error('broken shader'));};
    const some=different(await shoot(false));
    if(!rejected)throw Error('No fallback exercised');
    return {all,some,error:layer.getStats().errors};
  }finally{
    Object.assign(programs,{paint,pipelines,compile});
    renderer.settled=undefined;
  }
}
