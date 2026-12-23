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
    await page.waitForFunction(()=>window.map?.tiltshift?.getStats().groundTiles>0,null,{timeout:60000});
    await page.evaluate(()=>map.tiltshift.whenIdle());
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
    assert.equal(await a.page.evaluate(()=>map.tiltshift.backend),'webgl2');
    assert.equal(await b.page.evaluate(()=>map.tiltshift.backend),'webgpu');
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
      const [x,y,w,hidden]=await page.evaluate(()=>[...map.tiltshift.project(trip.at(trip.position),.18),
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
  // Away from the 3D cities the names come from the host map.
  // Its buildings are lit the same way in both.
  for(const theme of ['day','night']){
    const names=[];
    for(const setup of [hide,undefined]){
      const page=await browser.newPage({viewport:{width:700,height:600}}),errors=watch(page);
      if(setup)await page.addInitScript(setup);
      await page.goto(origin+'/world.html?theme='+theme+'&view=-75.163,39.952,14.5,50,10');
      await page.waitForFunction(()=>window.map?.tiltshift&&map.getSource('bk-planet')&&map.areTilesLoaded());
      await page.evaluate(()=>new Promise(r=>{map.once('idle',r);map.triggerRepaint();}));
      names.push(await pixels(page));
      assert.deepEqual(errors,[]);
      await page.close();
    }
    const gap=names[0].reduce((sum,v,i)=>sum+Math.abs(v-names[1][i]),0)/names[0].length;
    console.log(family,'host labels',{theme,mean:+gap.toFixed(3)});
    assert.ok(gap<.3,'The host labels or buildings disagree');
  }
  // A covered street needs nothing from the world map while shaders compile.
  {
    const page=await browser.newPage({viewport:{width:700,height:600}}),remote=[];
    page.on('request',r=>{if(!r.url().startsWith(origin)&&/^http/.test(r.url()))remote.push(r.url());});
    await page.goto(origin+'/world.html?view='+views[1][1]);
    await idle(page);
    assert.equal(await page.evaluate(()=>map.tiltshift.backend),'webgpu');
    assert.deepEqual(remote,[]);
    await page.close();
  }
  // A line with more data than a GPU has vertex buffers leaves the rest alone.
  {
    const {page,errors}=await open(views[0][1],'day'),before=await pixels(page);
    await page.evaluate(()=>{
      const n=['get','a'],c=map.getCenter();
      map.addSource('s',{type:'geojson',lineMetrics:true,data:{type:'Feature',properties:{a:3,c:'#f00'},
        geometry:{type:'LineString',coordinates:[[c.lng-.004,c.lat],[c.lng+.004,c.lat]]}}});
      map.addLayer({id:'s',type:'line',source:'s',paint:{'line-width':['*',n,2],'line-color':['get','c'],
        'line-opacity':['/',n,4],'line-blur':n,'line-gap-width':n,'line-offset':n,'line-dasharray':[2,1]}});
      return new Promise(r=>map.once('idle',r));
    });
    const after=await pixels(page);
    assert.ok(before.reduce((sum,v,i)=>sum+Math.abs(v-after[i]),0)/before.length<1,'The city is gone');
    assert.deepEqual(errors,[]);
    await page.close();
  }
  // Straight from one city to the next, whose tile masks differ in size.
  {
    const {page,errors}=await open(views[3][1],'day');
    for(const [city,center] of [['new-york',[-73.98966,40.74132]],['san-francisco',[-122.4,37.79]]]){
      await page.evaluate(center=>map.jumpTo({center}),center);
      await page.waitForFunction(city=>map.tiltshift.city===city,city);
      await idle(page);
      const {mask,size}=await page.evaluate(()=>{
        const {pages}=map.tiltshift.renderer,[w,s,e,n]=map.tiltshift.stream.city.bounds;
        return {mask:[pages.width,pages.height],size:[(e-w)/512,(n-s)/512]};
      });
      assert.deepEqual(mask,size,'The tile mask belongs to another city');
    }
    assert.deepEqual(errors,[]);
    await page.close();
  }
  // A GPU that cannot build the shaders leaves the map to WebGL.
  {
    const {page}=await open(views[0][1],'day',()=>{
      GPUDevice.prototype.createComputePipelineAsync=()=>Promise.reject(Error('simulated compiler failure'));
    });
    assert.deepEqual(await page.evaluate(()=>[map.tiltshift.backend,map.tiltshift.getStats().errors]),['webgl2',0]);
    await page.close();
    // On a device of the host's own, the layer reports it and settles.
    const own=await browser.newPage({viewport:{width:700,height:600}});
    await own.addInitScript(()=>{GPUDevice.prototype.createComputePipelineAsync=()=>Promise.reject(Error('simulated compiler failure'));});
    await own.goto(origin+'/world.html?local&hide&view=-30,30,3,0,0');
    const stats=await own.evaluate(async()=>{
      const [{TiltshiftLayer},{Map,requestWebGPUDevice}]=await Promise.all([import('./map.js'),import('maplibre-gl')]);
      const el=document.body.appendChild(document.createElement('div'));
      el.style.cssText='position:fixed;inset:0';
      const host=new Map({container:el,webgpuDevice:await requestWebGPUDevice(),center:[-73.98966,40.74132],zoom:16,
        style:{version:8,sources:{},layers:[]}});
      await host.once('style.load');
      const layer=new TiltshiftLayer({tiles:'/tiles/'});
      host.addLayer(layer);
      const {errors}=await layer.whenIdle();
      return {errors,backend:layer.backend,covered:layer.covered};
    });
    assert.deepEqual(stats,{errors:1,backend:'webgpu',covered:false});
    await own.close();
  }
  // A crash of the GPU process also clears the canvas with the city's names.
  if(family==='chromium'){
    const {page}=await visit('/world.html?local&view='+views[1][1]);
    const ink=()=>page.evaluate(()=>{
      const cv=document.querySelector('.tiltshift-labels'),copy=document.createElement('canvas');
      copy.width=cv.width;copy.height=cv.height;
      const c=copy.getContext('2d');c.drawImage(cv,0,0);
      return c.getImageData(0,0,copy.width,copy.height).data.filter((v,i)=>i%4===3&&v>20).length;
    });
    const before=await ink();
    assert.ok(before>500,'No street names');
    await page.evaluate(()=>{window.wiped=0;document.querySelector('.tiltshift-labels').addEventListener('contextrestored',()=>wiped++);});
    const cdp=await browser.newBrowserCDPSession();
    const {processInfo}=await cdp.send('SystemInfo.getProcessInfo');
    process.kill(processInfo.find(x=>x.type==='GPU').id,'SIGKILL');
    await page.waitForFunction(()=>map.tiltshift.backend==='webgl2');
    await page.waitForFunction(()=>wiped);
    await page.waitForTimeout(300);
    await idle(page);
    const after=await ink();
    console.log(family,'names after a GPU crash',{before,after});
    assert.ok(Math.abs(after/before-1)<.2,'The names did not come back');
    await page.close();
  }
  const grab=()=>{
    const request=GPUAdapter.prototype.requestDevice;
    GPUAdapter.prototype.requestDevice=async function(...args){return window.device=await request.apply(this,args);};
  };
  const {page}=await open(views[0][1],'night',grab);
  await page.evaluate(()=>device.destroy());
  await page.waitForFunction(()=>map.tiltshift.backend==='webgl2');
  await idle(page);
  const after=await pixels(page);
  assert.ok(after.some((v,i)=>i%4!==3&&v>150),'No city after the device was lost');
  console.log(family,'device loss continues with',await page.evaluate(()=>map.tiltshift.backend));
  await page.close();
  // The drive goes on after the loss, with its route, arrow and camera mode.
  const drive=(await visit('/navigation.html?local',grab)).page;
  await drive.waitForFunction(()=>window.trip&&document.body.classList.contains('ready'));
  const state=()=>drive.evaluate(()=>{const b=map.tiltshift;return {backend:b.backend,mode:trip.mode,route:!!map.getLayer('path')&&!!b.surface?.result,
    arrow:!!b.pointer?.model,labels:document.querySelectorAll('.tiltshift-labels').length};});
  assert.deepEqual(await state(),{backend:'webgpu',mode:'follow',route:true,arrow:true,labels:1});
  await drive.evaluate(()=>{trip.play();device.destroy();});
  await drive.waitForFunction(()=>map.tiltshift.backend==='webgl2');
  const metres=await drive.evaluate(()=>trip.position);
  await drive.waitForFunction(m=>trip.position>m+3,metres);
  await drive.evaluate(()=>trip.stop());
  await idle(drive);
  assert.deepEqual(await state(),{backend:'webgl2',mode:'follow',route:true,arrow:true,labels:1});
  assert.equal(await drive.evaluate(()=>{const b=map.tiltshift;map.remove();return !b.pointer&&!b.anchors&&!b.map;}),true);
  console.log(family,'the drive continues after the loss');
  await drive.close();
});
