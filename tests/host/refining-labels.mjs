// Hold back models after the streets have arrived. Check the search policy,
// independently of the speed of a frame or the number of labels on a roof.
import assert from 'node:assert/strict';
import {session,watch,webgpu} from '../engine.mjs';

await session(async(browser,origin,family)=>{
  for(const mode of ['host','standalone']){
    const page=await browser.newPage({viewport:{width:1440,height:900}});
    const errors=watch(page);
    await page.route('**/refining.html*',r=>r.fulfill({contentType:'text/html',body:`<!doctype html>
      <script src="/ui/host.js"></script>
      <style>body{margin:0}main{position:fixed;inset:0}</style><main id="map"></main>`}));
    await page.goto(origin+'/refining.html');
    const result=await page.evaluate(async({mode,renderer})=>{
      const read=window.fetch,delayed=Promise.withResolvers();
      let first=true;
      window.fetch=async(...args)=>{
        if(String(args[0]).endsWith('.bkm')){
          if(first){first=false;await delayed.promise;}
          else await new Promise(done=>setTimeout(done,30));
        }
        return read(...args);
      };
      const options={container:document.getElementById('map'),city:'new-york',center:[-73.981,40.7546],zoom:15.1,pitch:61,bearing:-10};
      const host=mode==='host'?await (await import('/map.js')).createMap({...options,renderer,world:false}):undefined;
      const view=host?.tiltshift??new (await import('/tiltshift.js')).TiltshiftMap(options);
      const labels=view.labels,draw=labels.draw,full=labels.layout,track=labels.track;
      let complete=0,limited=0,early=0,late=0,last='';
      labels.layout=function(...args){complete++;last='full';return full.apply(this,args);};
      labels.track=function(...args){limited++;last='tracked';return track.apply(this,args);};
      labels.draw=function(...args){
        const s=view.stream;
        const following=args[5];
        if(following&&s.refining)early++;
        if(following&&!s.pending)late++;
        return draw.apply(this,args);
      };
      if(!host)await view.ready;
      // Let the handoff run even on a browser that cannot make progress.
      const timer=setTimeout(()=>delayed.resolve(),10000);
      const until=performance.now()+8000;
      while(!limited&&performance.now()<until)await new Promise(requestAnimationFrame);
      const partial=labels.placements.length;
      delayed.resolve();
      clearTimeout(timer);
      const stats=await view.whenIdle();
      const data={backend:view.backend,complete,limited,early,late,last,partial,
        final:labels.placements.length,fading:labels.fading,pending:stats.pending,errors:stats.errors};
      if(host)host.remove();else view.destroy();
      return data;
    },{mode,renderer:webgpu?'webgpu':undefined});
    if(mode==='host'&&process.env.RENDERER!=='auto')assert.equal(result.backend,webgpu?'webgpu':'webgl2');
    assert.deepEqual(errors,[]);
    assert.ok(result.complete>0&&result.limited>0,JSON.stringify(result));
    assert.equal(result.early,0);
    assert.equal(result.late,0);
    assert.equal(result.last,'full');
    assert.equal(result.fading,false);
    assert.equal(result.pending,0);
    assert.equal(result.errors,0);
    assert.ok(result.partial>0&&result.final>0);
    console.log(family,mode,result);
    await page.close();
  }
});
