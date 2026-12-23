// After npm run build, run with node tests/render/water.mjs. Set
// RENDERER=webgpu for desktop. Pass the previous dist directory as an
// argument to compare frame pacing on the same path in alternating turns.
import {strict as assert} from 'node:assert';
import {session,watch,webgpu} from '../engine.mjs';
import {server} from '../../scripts/serve.mjs';
import {sizes,scenes} from './scenes.mjs';

const viewport=webgpu?sizes.desktop:sizes.phone;
const views=[
  ['Hudson River',[-74.01715,40.743,17.6,53,-54],([r,g,b])=>b>g&&g>r+50],
  ['The Pond',[-73.97408,40.76602,18.58,58,-148],([r,g,b])=>g>r+55&&Math.abs(g-b)<39],
  ['Barton Springs',[-97.77071,30.26377,19.23,60,-60],([r,g,b])=>b>g+45&&g>r+18],
  ['Anacostia',[-77.00453,38.86967,17.15,58,-28],([r,g,b])=>r>g+12&&g>b+18],
  ['Hudson at night',[-74.01715,40.743,17.6,53,-54],([r,g,b])=>b>g&&g>r&&b<125,'night']
];

async function open(browser,origin,[,view,,theme='day']){
  const page=await browser.newPage(viewport);
  const errors=watch(page);
  await page.goto(origin+'/world.html?local&hide&theme='+theme+'&view='+view.join(','));
  await page.waitForFunction(()=>window.map?.tiltshift?.getStats().groundTiles>0);
  await page.evaluate(()=>map.tiltshift.whenIdle());
  assert.equal(await page.evaluate(()=>map.tiltshift.backend),webgpu?'webgpu':'webgl2');
  return {page,errors};
}

async function verify(browser,origin){
  // A second point in the same pool catches a blue tint leaking across
  // the entire surface, or a basin shifted away from the diving board.
  const shallows=['Barton shallows',[-97.770205,30.26386,19.23,60,-60],([r,g,b])=>g>r+75&&g>b-15];
  for(const scene of [...views,shallows]){
    const [name,,check]=scene;
    const {page,errors}=await open(browser,origin,scene);
    const result=await page.evaluate(async testRoute=>{
      const layer=map.tiltshift;
      const canvas=map.getCanvas(),size=64;
      const ctx=document.createElement('canvas').getContext('2d',{willReadFrequently:true});
      // Sample a small region of open water clear of text, banks and bridges.
      function sample(time){
        layer.setTime(time);
        map.redraw();
        ctx.drawImage(canvas,(canvas.width-size)>>1,(canvas.height-size)>>1,size,size,0,0,size,size);
        return ctx.getImageData(0,0,size,size).data;
      }
      const a=sample(0),b=sample(1.85),c=sample(0);
      const delta=p=>a.reduce((s,n,i)=>s+Math.abs(n-p[i]),0)/a.length;
      const rgb=[0,1,2].map(k=>Math.round(a.reduce((s,n,i)=>s+(i%4===k?n:0),0)/(size*size)));
      // Cover the central sample with a native line. Draping it onto
      // the map should reveal exactly the same water as the clear view.
      let over,draped;
      if(testRoute){
        const {lng,lat}=map.getCenter();
        map.addSource('line',{type:'geojson',data:{type:'Feature',properties:{},geometry:{
          type:'LineString',coordinates:[[lng-.01,lat],[lng+.01,lat]]}}});
        map.addLayer({id:'ink',type:'line',source:'line',paint:{'line-color':'#ff00ff','line-width':96}});
        await map.once('idle');
        over=delta(sample(0));
        layer.drape('ink');
        await layer.whenIdle();
        draped=delta(sample(0));
      }
      return {rgb,motion:delta(b),repeat:delta(c),over,draped,errors:layer.getStats().errors};
    },name==='Hudson River');
    console.log(name,JSON.stringify(result));
    assert.deepEqual(errors,[]);
    assert.equal(result.errors,0);
    assert.ok(check(result.rgb),name+' colour');
    if(name==='Hudson River'){
      assert.ok(result.over>40,'The test line must actually cover the sample');
      assert.ok(result.draped<.05,'Draped route paint must stay off the water');
    }
    assert.ok(result.motion>.1,'Scene time should move the water');
    assert.ok(result.repeat<.05,'Restoring the same time should restore the same water');
    await page.close();
  }
}

// Move throughout the run. A repeated still frame can reuse the entire scene.
// Keep readback out of this path. Redraw measures host submission, while
// animation frame timestamps include the wait for the next screen refresh.
async function sweep(frames){
  const layer=map.tiltshift;
  const {center,bearing,zoom,mpp}=window.startView??={...layer.getView(),mpp:layer.camera.mpp};
  const [sx,sy]=layer.stream.city.scale;
  const next=()=>new Promise(requestAnimationFrame);
  const intervals=[];
  let submit=0,calls=0,triangles=0;
  const moving=map.isMoving;
  map.isMoving=()=>true;
  try {
    let time=await next(),last=layer.getStats().frames;
    for(let i=0;i<frames;i++){
      const a=i*2*Math.PI/frames;
      map.jumpTo({bearing:bearing+13*Math.sin(a),zoom:zoom+.1*Math.sin(a),
        center:[center[0]+42*mpp*Math.sin(a)/sx,center[1]+24*mpp*Math.sin(2*a)/sy]});
      const start=performance.now();
      map.redraw();
      submit+=performance.now()-start;
      const s=layer.getStats();
      if(s.errors||!s.groundTiles||s.triangles<2||s.frames===last)throw Error('Incomplete frame');
      last=s.frames;
      calls+=s.drawCalls;
      triangles+=s.triangles;
      const stamp=await next();
      intervals.push(stamp-time);
      time=stamp;
    }
  } finally {map.isMoving=moving;}
  return {intervals,submit,calls,triangles};
}

// Renderer main-thread CPU time excludes time asleep between frames.
async function clock(page){
  if(page.context().browser().browserType().name()!=='chromium')return ()=>undefined;
  const cdp=await page.context().newCDPSession(page);
  await cdp.send('Performance.enable',{timeDomain:'threadTicks'});
  return async()=>1000*(await cdp.send('Performance.getMetrics')).metrics.find(m=>m.name==='ThreadTime').value;
}

async function compare(browser,origin,site){
  const old=server({site});
  await new Promise(resolve=>old.listen(0,'127.0.0.1',resolve));
  try {
    const before='http://127.0.0.1:'+old.address().port;
    const controls=[['Brooklyn Bridge',[-73.99637,40.7056,16.89,64,-55]],['Midtown',scenes.midtown[1].split(',')]];
    for(const scene of [...views,...controls]){
      const pair=[];
      for(const url of [before,origin]){
        const tab=await open(browser,url,scene);
        await tab.page.evaluate(sweep,120);
        pair.push({...tab,samples:[],cpu:await clock(tab.page)});
      }
      for(let round=0;round<4;round++){
        for(const i of round%2?[1,0]:[0,1]){
          const {page,samples,cpu}=pair[i];
          await page.bringToFront();
          await page.evaluate(sweep,30);
          const begin=await cpu();
          const result=await page.evaluate(sweep,120);
          if(begin!==undefined)result.cpu=await cpu()-begin;
          samples.push(result);
        }
      }
      for(const [i,{page,errors,samples}] of pair.entries()){
        const times=samples.flatMap(r=>r.intervals).sort((a,b)=>a-b);
        const mean=k=>samples.reduce((n,r)=>n+r[k],0)/times.length;
        console.log(scene[0],i?'after':'before',JSON.stringify({
          fps:1000*times.length/times.reduce((a,b)=>a+b,0),p95:times[Math.floor(.95*times.length)],
          max:times.at(-1),over25:times.filter(t=>t>25).length,frames:times.length,
          cpuMs:samples[0].cpu===undefined?undefined:mean('cpu'),submitMs:mean('submit'),draws:mean('calls'),triangles:mean('triangles')
        }));
        assert.deepEqual(errors,[]);
        await page.close();
      }
    }
  } finally {old.close();old.closeAllConnections();}
}

const previous=process.argv[2];
await session((browser,origin)=>previous?compare(browser,origin,previous):verify(browser,origin));
