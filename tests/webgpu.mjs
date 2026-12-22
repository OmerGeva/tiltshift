// Compare the two renderers on the same views, then take the GPU away.
// Needs a WebGPU adapter. Run with RENDERER=webgpu for the browser flags.
import {strict as assert} from 'node:assert';
import {session,watch,webgpu} from './engine.mjs';

assert.ok(webgpu,'Run with RENDERER=webgpu');
const views=[['day','-73.98966,40.74132,16.2,55,31'],['night','-73.98966,40.74132,17.4,64,31'],
  ['day','-73.9712,40.7721,16.3,62,-30'],['day','-71.0589,42.3601,15.6,55,20']];
await session(async(browser,origin,family)=>{
  const visit=async(path,setup)=>{
    const page=await browser.newPage({viewport:{width:700,height:600}});
    const errors=watch(page);
    if(setup)await page.addInitScript(setup);
    await page.goto(origin+path);
    await idle(page);
    return {page,errors};
  };
  const open=(view,theme,setup)=>visit('/world.html?local&hide&theme='+theme+'&view='+view,setup);
  const idle=async page=>{
    await page.waitForFunction(()=>window.map?.borough?.getStats().groundTiles>0,null,{timeout:60000});
    await page.evaluate(()=>map.borough.whenIdle());
  };
  // A page without navigator.gpu gets the WebGL renderer from the same build.
  const hide=()=>Object.defineProperty(navigator,'gpu',{value:undefined});
  const pixels=page=>page.evaluate(async()=>{
    const cv=map.getCanvas(),copy=document.createElement('canvas');
    copy.width=cv.width;copy.height=cv.height;
    const c=copy.getContext('2d',{willReadFrequently:true});
    await new Promise(r=>{map.once('render',()=>{c.drawImage(cv,0,0);r();});map.triggerRepaint();});
    return Array.from(c.getImageData(0,0,copy.width,copy.height).data);
  });
  for(const [theme,view] of views){
    const a=await open(view,theme,hide),b=await open(view,theme);
    assert.equal(await a.page.evaluate(()=>map.borough.backend),'webgl2');
    assert.equal(await b.page.evaluate(()=>map.borough.backend),'webgpu');
    const [x,y]=[await pixels(a.page),await pixels(b.page)];
    assert.equal(x.length,y.length);
    let sum=0,far=0;
    for(let i=0;i<x.length;i++){const d=Math.abs(x[i]-y[i]);sum+=d;if(d>48)far++;}
    const result={theme,view,mean:+(sum/x.length).toFixed(3),far:+(far/x.length).toFixed(5)};
    console.log(family,result);
    // Edges differ, because the sample positions of a pixel are mirrored.
    assert.ok(result.mean<4&&result.far<.004,'The renderers disagree');
    assert.deepEqual([...a.errors,...b.errors],[]);
    await a.page.close();await b.page.close();
  }
  // The route and its arrow, on the street and as a dot in the overview.
  for(const [theme,query] of [['day','from=124'],['night','from=36'],['day','overview']]){
    const path='/navigation.html?local&theme='+theme+'&'+query;
    const a=await visit(path,hide),b=await visit(path),crops=[];
    for(const {page,errors} of [a,b]){
      await page.waitForFunction(()=>window.trip&&document.body.classList.contains('ready'));
      const all=await pixels(page);
      const [x,y,w,hidden]=await page.evaluate(()=>[...map.borough.project(trip.at(trip.position),.18),
        map.getCanvas().width,document.querySelector('.vehicle').style.visibility==='hidden']);
      assert.equal(hidden,false);
      const crop=[],r=24;
      for(let j=Math.round(y)-r;j<y+r;j++)for(let i=Math.round(x)-r;i<x+r;i++)crop.push(...all.slice(4*(j*w+i),4*(j*w+i)+3));
      crops.push(crop);
      assert.deepEqual(errors,[]);
    }
    const [p,q]=crops,mean=p.reduce((sum,v,i)=>sum+Math.abs(v-q[i]),0)/p.length;
    const blue=q.filter((v,i)=>i%3===2&&v>200&&q[i-2]<90).length;
    console.log(family,'arrow',{theme,query,mean:+mean.toFixed(3),blue});
    assert.ok(mean<4,'The arrows disagree');
    assert.ok(blue>40,'No arrow');
    await a.page.close();await b.page.close();
  }
  const grab=()=>{
    const request=GPUAdapter.prototype.requestDevice;
    GPUAdapter.prototype.requestDevice=async function(...args){return window.device=await request.apply(this,args);};
  };
  const {page}=await open(views[0][1],'night',grab);
  await page.evaluate(()=>device.destroy());
  await page.waitForFunction(()=>map.borough.backend==='webgl2');
  await idle(page);
  const after=await pixels(page);
  assert.ok(after.some((v,i)=>i%4!==3&&v>150),'No city after the device was lost');
  console.log(family,'device loss continues with',await page.evaluate(()=>map.borough.backend));
  await page.close();
  // The drive goes on after the loss, with its route, arrow and camera mode.
  const drive=(await visit('/navigation.html?local',grab)).page;
  await drive.waitForFunction(()=>window.trip&&document.body.classList.contains('ready'));
  const state=()=>drive.evaluate(()=>{const b=map.borough;return {backend:b.backend,mode:trip.mode,route:!!map.getLayer('path')&&!!b.surface?.result,
    arrow:!!b.pointer?.model,labels:document.querySelectorAll('.borough-labels').length};});
  assert.deepEqual(await state(),{backend:'webgpu',mode:'follow',route:true,arrow:true,labels:1});
  await drive.evaluate(()=>{trip.play();device.destroy();});
  await drive.waitForFunction(()=>map.borough.backend==='webgl2');
  const metres=await drive.evaluate(()=>trip.position);
  await drive.waitForFunction(m=>trip.position>m+3,metres);
  await drive.evaluate(()=>trip.stop());
  await idle(drive);
  assert.deepEqual(await state(),{backend:'webgl2',mode:'follow',route:true,arrow:true,labels:1});
  assert.equal(await drive.evaluate(()=>{const b=map.borough;map.remove();return !b.pointer&&!b.anchors&&!b.map;}),true);
  console.log(family,'the drive continues after the loss');
  await drive.close();
});
