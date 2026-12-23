// A draggable city appears before MapLibre, which then takes over without
// a jump, a second download or a lost gesture.
import assert from 'node:assert/strict';
import {once} from 'node:events';
import {session,watch} from '../engine.mjs';
import {server} from '../../scripts/serve.mjs';

await session(async(browser,_origin,family)=>{
  const paths=[],held=[];
  let hold=false;
  const app=server(),[reply]=app.listeners('request');
  app.removeAllListeners('request');
  app.on('request',(req,res)=>{
    const path=req.url.split('?')[0];
    paths.push(path);
    if(hold&&/maplibre-gl\.mjs$/.test(path))held.push(()=>reply(req,res));
    else reply(req,res);
  });
  app.listen(0,'127.0.0.1');
  await once(app,'listening');
  const site='http://127.0.0.1:'+app.address().port;
  const phone={viewport:{width:390,height:844},deviceScaleFactor:2,hasTouch:true,...family==='firefox'?{}:{isMobile:true}};
  const view='-73.98966,40.74132,16.6,50,20,0',url='/world.html?instant=1&theme=day&view='+view;
  const open=async(path,options=phone)=>{
    paths.length=held.length=0;
    const page=await browser.newPage(options);
    const errors=watch(page);
    await page.goto(site+path);
    return {page,errors};
  };
  const release=()=>{hold=false;for(const go of held.splice(0))go();};
  const taken=page=>page.waitForFunction(()=>window.map?.borough);
  const camera=page=>page.evaluate(()=>{const v=map.borough.getView();return [...v.center,v.zoom,v.pitch,v.bearing];});
  const near=(a,b,e)=>a.forEach((n,i)=>assert.ok(Math.abs(n-b[i])<(i<2?e*1e-5:e*.01),`${a} is not ${b}`));
  try{
    // Without a gesture, the same view and one download of everything.
    let {page,errors}=await open(url);
    await taken(page);
    near(await camera(page),view.split(',').map(Number),1);
    await page.evaluate(()=>map.borough.whenIdle());
    const once=paths.filter(p=>/^\/tiles\/new-york\//.test(p));
    assert.deepEqual(once.filter((p,i)=>once.indexOf(p)!==i),[],'nothing in the city is read twice');
    assert.equal(await page.locator('#map canvas').count(),await page.evaluate(()=>document.querySelectorAll('#map .maplibregl-canvas-container canvas').length),'the preview is gone');
    assert.deepEqual(errors,[]);
    await page.close();

    // Drag while MapLibre is still on its way.
    hold=true;
    ({page,errors}=await open(url));
    await page.waitForFunction(()=>window.firstView);
    assert.equal(await page.evaluate(()=>!!window.map?.borough),false);
    await page.mouse.move(200,400);await page.mouse.down();
    for(let i=1;i<=12;i++)await page.mouse.move(200-i*8,400+i*10);
    // The finger stays down. Everything arrives, and nothing may change.
    release();
    await page.waitForTimeout(1500);
    assert.equal(await page.evaluate(()=>!!window.map?.borough),false,'a held gesture is not interrupted');
    await page.mouse.move(100,524);await page.waitForTimeout(200);await page.mouse.up();
    await taken(page);
    const [lng,lat,zoom,pitch,bearing]=await camera(page),start=view.split(',').map(Number);
    assert.ok(Math.hypot((lng-start[0])*84000,(lat-start[1])*111000)>60,'the drag carries over');
    near([zoom,pitch,bearing],[16.6,50,20],1);
    assert.deepEqual(errors,[]);
    // The map underneath now takes the input.
    const before=await camera(page);
    await page.mouse.move(200,400);await page.mouse.down();await page.mouse.move(260,460,{steps:6});await page.mouse.up();
    await page.waitForFunction(x=>Math.abs(map.getCenter().lng-x)>1e-5,before[0]);
    await page.close();

    // Views with nothing to preview start as they always did.
    for(const path of ['/world.html?instant=1&view=2.35,48.85,12,0,0','/world.html?instant=1&view=-73.98,40.75,9,0,0']){
      ({page,errors}=await open(path));
      await taken(page);
      assert.equal(await page.evaluate(()=>window.firstView),undefined);
      await page.close();
    }
    // A preview that fails leaves no trace.
    page=await browser.newPage(phone);
    await page.addInitScript(()=>{
      const get=HTMLCanvasElement.prototype.getContext;let first=true;
      HTMLCanvasElement.prototype.getContext=function(type,...rest){
        if(type==='webgl2'&&first){first=false;return null;}
        return get.call(this,type,...rest);
      };
    });
    await page.goto(site+url);
    await taken(page);
    assert.equal((await page.evaluate(()=>map.borough.whenIdle())).errors,0);
    await page.close();

    // The explorer keeps its own controls and the shared link.
    ({page,errors}=await open('/?city=boston'));
    await page.waitForFunction(()=>window.map?.borough?.city==='boston');
    await page.locator('#next').click();
    await page.waitForFunction(()=>new URLSearchParams(location.search).get('place')!==null&&!map.isMoving());
    assert.equal(await page.locator('#status').isHidden(),true);
    assert.deepEqual(errors,[]);
    await page.close();
    console.log(family,'preview, drag, held finger, handover, fallback and explorer passed');
  }finally{app.close();app.closeAllConnections();}
});
