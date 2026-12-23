// Run after npm run build. The globe is bundled for both themes and works
// offline, including the visible tiles on either side of the dateline.
import assert from 'node:assert/strict';
import {session,watch,webgpu} from '../engine.mjs';

await session(async(browser,origin,family)=>{
  const page=await browser.newPage({viewport:{width:843,height:743},deviceScaleFactor:2});
  const errors=watch(page),tiles=[],remote=[];
  page.on('request',r=>{
    const url=new URL(r.url());
    if(/^https?:/.test(url.protocol)&&url.origin!==origin)remote.push(url.href);
    if(url.pathname.includes('/earth/'))tiles.push(url.pathname.split('/earth/')[1]);
  });
  const ready=()=>page.waitForFunction(()=>window.map?.tiltshift&&map.getLayer('bk-atmosphere')&&
    map.loaded()&&map.areTilesLoaded()&&!map.isMoving());
  await page.goto(origin+'/world.html?local&view=-99,49.6,2.22,0,0,0');
  await ready();
  if(webgpu)assert.equal(await page.evaluate(()=>map.tiltshift.backend),'webgpu');
  assert.ok(tiles.some(path=>path.startsWith('day/2/')));
  assert.ok(tiles.every(path=>/^day\/[0-4]\/\d+\/\d+\.webp$/.test(path)));
  const credits=await page.locator('.maplibregl-ctrl-attrib').innerText();
  for(const name of ['Natural Earth','NASA Earth Observatory','NOAA ETOPO'])assert.ok(credits.includes(name),name);
  assert.deepEqual(await page.evaluate(()=>map.getFilter('bk-borders')),['==',['get','k'],'border']);
  assert.equal(await page.evaluate(()=>{
    map.tiltshift.setLabels(false);
    return map.getLayoutProperty('bk-countries','visibility');
  }),'none');
  // Hold the incoming imagery off the wire. No blank frame, even on the
  // first switch. The current pass must survive until the new one is ready.
  let release;
  const stalled=new Promise(resolve=>{release=resolve;});
  await page.route('**/earth/night/**',async route=>{await stalled;await route.continue();});
  const requested=page.waitForRequest(r=>r.url().includes('/earth/night/2/'));
  const settled=night=>page.waitForFunction(night=>map.getGlobalState()['bk-light']===+night&&
    map.getLayoutProperty(night?'bk-relief':'bk-relief-night','visibility')==='none',night);
  await page.evaluate(()=>{
    map.tiltshift.setLabels(true);
    window.lightSamples=[];
    // Sample the Pacific on the actual canvas, not just the animation clock.
    const canvas=map.getCanvas(),pixel=document.createElement('canvas');
    const {x,y}=map.project([-136,36]);
    pixel.width=pixel.height=1;
    const ctx=pixel.getContext('2d',{willReadFrequently:true});
    window.ocean=[];
    map.on('render',()=>{
      const value=map.getGlobalState()['bk-light'];
      lightSamples.push(value);
      const phase=value===0?0:value===1?2:value>.28&&value<.72?1:-1;
      if(phase<0||ocean[phase]!==undefined)return;
      ctx.drawImage(canvas,x*canvas.width/canvas.clientWidth,y*canvas.height/canvas.clientHeight,4,4,0,0,1,1);
      ocean[phase]=ctx.getImageData(0,0,1,1).data[1];
    });
    map.tiltshift.setTheme('night');
  });
  try{
    await requested;
    await page.evaluate(()=>new Promise(done=>requestAnimationFrame(()=>requestAnimationFrame(done))));
    assert.deepEqual(await page.evaluate(()=>[map.getGlobalState()['bk-light'],
      map.getLayoutProperty('bk-relief','visibility')]),[0,'visible']);
  }finally{release();}
  await settled(true);
  await ready();
  const samples=await page.evaluate(()=>lightSamples.slice());
  assert.ok(new Set(samples.filter(s=>s>0&&s<1)).size>=3,'intermediate light levels');
  assert.ok(samples.every((s,i)=>!i||s>=samples[i-1]),'monotonic fade');
  const [day,dusk,night]=await page.evaluate(()=>ocean);
  assert.ok(day>dusk+10&&dusk>night+10,'Pacific fade '+[day,dusk,night]);
  assert.deepEqual(await page.evaluate(()=>[map.getGlobalState()['bk-night'],
    map.getLayoutProperty('bk-countries','visibility')]),[true,'visible']);
  // A second tap reverses from the currently rendered light level.
  await page.evaluate(()=>{
    lightSamples.length=0;
    const reverse=()=>{
      const value=map.getGlobalState()['bk-light'];
      if(value>=.8)return;
      map.off('render',reverse);
      window.turn=value;
      map.tiltshift.setTheme('night');
    };
    map.on('render',reverse);
    map.tiltshift.setTheme('day',{duration:1000});
  });
  await page.waitForFunction(()=>window.turn!==undefined);
  await settled(true);
  assert.ok(await page.evaluate(()=>turn>0&&Math.min(...lightSamples)===turn),'reversal without a jump');
  await page.emulateMedia({reducedMotion:'reduce'});
  assert.equal(await page.evaluate(()=>{
    map.tiltshift.setTheme('day');return map.getGlobalState()['bk-light'];
  }),0);
  await page.emulateMedia({reducedMotion:'no-preference'});
  assert.equal(await page.evaluate(()=>{
    map.tiltshift.setTheme('night',{duration:0});return map.getGlobalState()['bk-light'];
  }),1);
  await ready();
  tiles.length=0;
  await page.evaluate(()=>{map.jumpTo({center:[179,7],zoom:3.3});});
  await ready();
  for(const x of [0,7])assert.ok(tiles.some(path=>path.startsWith('night/3/'+x+'/')),x);
  assert.ok(tiles.every(path=>path.startsWith('night/')),'retired tiles must stay hidden on pan');
  await page.evaluate(()=>{map.jumpTo({center:[12,43],zoom:7.6});});
  await ready();
  assert.ok(!await page.locator('.maplibregl-ctrl-attrib').innerText().then(c=>c.includes('NASA Earth Observatory')));
  assert.deepEqual(remote,[]);
  assert.deepEqual(errors,[]);
  console.log(family,await page.evaluate(()=>map.tiltshift.backend),'globe fades, reversal, reduced motion, credits and dateline');
  await page.close();
});
