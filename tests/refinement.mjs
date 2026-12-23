// Simulate a late landmark. Compare its temporal response with a hard
// swap at the same camera, for the standalone and MapLibre render paths.
import {strict as assert} from 'node:assert';
import {session,watch,webgpu} from './engine.mjs';

const env=process.env;
await session(async(browser,origin,family)=>{
  for(const host of webgpu?[true]:[false,true]){
    const page=await browser.newPage({viewport:{width:390,height:760},deviceScaleFactor:2});
    const errors=watch(page);
    let allow;
    const block=new Promise(r=>allow=r);
    await page.route('**/landmarks/flatiron.bkm',async r=>{await block;await r.continue();});
    await page.goto((env.ORIGIN||origin)+(host?'/world.html':'/render.html')+'?place=flatiron&city=new-york&hide&local&quality=auto&theme='+(env.THEME||'night'));
    await page.waitForFunction(()=>window.map?.tiltshift||window.map?.city);
    await page.waitForFunction(()=>{
      const b=map.tiltshift||map;
      return b.stream?.busy.has('m/landmarks/flatiron.bkm') && b.getStats().pending===1 && !b.renderer.refining;
    });
    await page.evaluate(async()=>{
      const b=map.tiltshift||map;
      const cv=map.tiltshift?map.getCanvas():b.renderer.gl.canvas;
      const canvas=document.createElement('canvas');
      const w=canvas.width=104,h=canvas.height=192;
      const ctx=canvas.getContext('2d',{willReadFrequently:true});
      window.trace=[];
      function capture(){
        ctx.drawImage(cv,0,0,w,h);
        const data=ctx.getImageData(0,0,w,h).data;
        const y=new Float32Array(w*h);
        for(let i=0;i<y.length;i++)y[i]=(data[4*i]+2*data[4*i+1]+data[4*i+2])*.25;
        trace.push({y,t:performance.now(),anim:b.renderer.refining});
      }
      if(map.tiltshift){
        map.on('render',capture);
      }else{
        const render=b.renderer.render.bind(b.renderer);
        b.renderer.render=f=>{const result=render(f);capture();return result;};
      }
      b.invalidate();
      await new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)));
    });
    allow();
    await page.evaluate(()=>(map.tiltshift||map).whenIdle());
    const result=await page.evaluate(()=>{
      const b=map.tiltshift||map;
      const start=trace[0].y,end=trace.at(-1).y;
      const roi=[];
      for(let i=0;i<start.length;i++)if(Math.abs(start[i]-end[i])>12)roi.push(i);
      const l1=(a,b)=>roi.reduce((sum,i)=>sum+Math.abs(a[i]-b[i]),0);
      const denom=l1(start,end);
      const path=trace.map(({y})=>l1(start,y)/denom);
      const jumps=trace.slice(1).map(({y},i)=>l1(y,trace[i].y)/denom);
      const gl=b.renderer.gl?.getError()??0;
      return {gl,pixels:roi.length,path:path.map(v=>+v.toFixed(3)),
        maxJump:Math.max(...jumps),frames:trace.filter(f=>f.anim).length,ms:Math.round(trace.at(-1).t-trace[0].t)};
    });
    console.log(family,host?'map':'scene',result);
    assert.equal(result.gl,0);
    assert.ok(result.pixels>200,'Model was not in frame');
    assert.ok(result.frames>=4,'Expected interpolated frames');
    assert.ok(result.maxJump<.4,'Detail landed in a single jump');
    assert.ok(result.path.slice(1).every((v,i)=>v>=result.path[i]-.012),'Flash detected');
    assert.deepEqual(errors,[]);
    await page.close();
  }
});
