// Which renderer a page picks by itself, and what it does without a GPU.
// Needs a WebGPU adapter. BROWSER=webkit runs it in WebKit.
import {strict as assert} from 'node:assert';
process.env.RENDERER='auto';
const {session,watch}=await import('../engine.mjs');

const phone={viewport:{width:390,height:844},deviceScaleFactor:3,isMobile:true,hasTouch:true};
const desktop={viewport:{width:1000,height:700}};
const place='city=new-york&place=flatiron&local';
const cases=[
  ['the map','/map?'+place,'webgpu'],
  ['the map at night','/map?theme=night&'+place,'webgpu'],
  ['the world','/world.html?'+place,'webgpu'],
  ['the drive','/navigation.html?local','webgpu'],
  ['the speed test','/speed.html','webgpu'],
  ['a phone','/map?'+place,'webgl2',{screen:phone,build:'npm'}],
  ['an explicit choice','/map?renderer=webgl2&'+place,'webgl2',{build:'npm'}],
  ['a phone that asks','/map?renderer=webgpu&'+place,'webgpu',{screen:phone}],
  ['Firefox','/map?'+place,'webgl2',{build:'npm',setup:()=>Object.defineProperty(navigator,'userAgent',{value:'Mozilla/5.0 Firefox/150.0'})}],
  ['no WebGPU','/map?'+place,'webgl2',{build:'npm',setup:()=>Object.defineProperty(navigator,'gpu',{value:undefined})}],
  ['no adapter','/map?'+place,'webgl2',{setup:()=>{GPU.prototype.requestAdapter=async()=>null;}}],
  ['a broken adapter','/map?'+place,'webgl2',{setup:()=>{GPU.prototype.requestAdapter=()=>Promise.reject(Error('simulated'));}}],
  ['a silent driver','/map?'+place,'webgl2',{setup:()=>{GPU.prototype.requestAdapter=()=>new Promise(()=>{});}}],
  ['a lost device','/map?'+place,'webgpu',{lose:true}]
];
await session(async(browser,origin,family)=>{
  const run=async([name,path,backend,{screen=desktop,build='fork',setup,lose}={}])=>{
    const page=await browser.newPage(screen),errors=watch(page),hosts=[];
    page.on('request',r=>{if(/maplibre-gl\.mjs/.test(r.url()))hosts.push(r.url().includes('maplibre-webgpu')?'fork':'npm');});
    if(setup)await page.addInitScript(setup);
    if(lose)await page.addInitScript(()=>{
      const request=GPUAdapter.prototype.requestDevice;
      GPUAdapter.prototype.requestDevice=async function(...args){return window.device=await request.apply(this,args);};
    });
    await page.goto(origin+path);
    const settle=async()=>{
      await page.waitForFunction(()=>window.map?.tiltshift?.getStats().groundTiles>0,null,{timeout:60000});
      await page.evaluate(()=>map.tiltshift.whenIdle());
    };
    await settle();
    const state=()=>page.evaluate(()=>[map.tiltshift.backend,map.tiltshift.getStats().errors]);
    assert.deepEqual(await state(),[backend,0],name);
    assert.deepEqual([...new Set(hosts)],[build],name+' loads one MapLibre build');
    if(lose){
      await page.evaluate(()=>device.destroy());
      await page.waitForFunction(()=>map.tiltshift.backend==='webgl2');
      await settle();
      await page.click('#light');
      await page.evaluate(()=>map.tiltshift.whenIdle());
      assert.deepEqual(await state(),['webgl2',0],name);
    }
    assert.deepEqual(errors,[],name);
    console.log(family,name,backend);
    await page.close();
  };
  // Four pages at a time keep the GPU busy without starving any of them.
  const queue=[...cases];
  await Promise.all(Array.from({length:4},async()=>{for(let c;c=queue.shift();)await run(c);}));
});
