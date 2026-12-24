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
    // The preview is the only canvas that lies outside of MapLibre.
    await page.addInitScript(()=>{
      window.veiled=false;
      new MutationObserver(()=>{window.veiled||=!!document.querySelector('#map>div:not([class]) canvas[role=application]');})
        .observe(document,{childList:true,subtree:true});
    });
    await page.goto(site+path);
    return {page,errors};
  };
  const release=()=>{hold=false;for(const go of held.splice(0))go();};
  const taken=page=>page.waitForFunction(()=>window.map?.tiltshift);
  const camera=page=>page.evaluate(()=>{const v=map.tiltshift.getView();return [...v.center,v.zoom,v.pitch,v.bearing];});
  const near=(a,b,e)=>a.forEach((n,i)=>assert.ok(Math.abs(n-b[i])<(i<2?e*1e-5:e*.01),`${a} is not ${b}`));
  try{
    // Without a gesture, the same view and one download of everything.
    let {page,errors}=await open(url);
    await taken(page);
    near(await camera(page),view.split(',').map(Number),1);
    assert.equal(await page.evaluate(()=>window.veiled),true);
    await page.evaluate(()=>map.tiltshift.whenIdle());
    const once=paths.filter(p=>/^\/tiles\/new-york\//.test(p));
    assert.deepEqual(once.filter((p,i)=>once.indexOf(p)!==i),[],'nothing in the city is read twice');
    assert.equal(await page.locator('#map canvas').count(),await page.evaluate(()=>document.querySelectorAll('#map .maplibregl-canvas-container canvas').length),'the preview is gone');
    assert.deepEqual(errors,[]);
    await page.close();

    // Drag while MapLibre is still on its way.
    hold=true;
    ({page,errors}=await open(url));
    await page.waitForFunction(()=>window.firstView);
    assert.equal(await page.evaluate(()=>!!window.map?.tiltshift),false);
    await page.mouse.move(200,400);await page.mouse.down();
    for(let i=1;i<=12;i++)await page.mouse.move(200-i*8,400+i*10);
    // The finger stays down. Everything arrives, and nothing may change.
    release();
    await page.waitForTimeout(1500);
    assert.equal(await page.evaluate(()=>!!window.map?.tiltshift),false,'a held gesture is not interrupted');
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

    // Somebody who never stops swiping still gets the map, and the touch
    // that lands on it moves it.
    if(family==='chromium'){
      ({page,errors}=await open(url));
      const cdp=await page.context().newCDPSession(page);
      const touch=(type,y)=>cdp.send('Input.dispatchTouchEvent',{type,touchPoints:y===undefined?[]:[{x:195,y}]});
      await page.waitForFunction(()=>window.firstView);
      await page.evaluate(()=>{
        window.jumps=[];let last;
        const read=()=>{
          const v=window.map?.tiltshift?.getView?.();
          if(v&&last)jumps.push(Math.hypot((v.center[0]-last[0])*84000,(v.center[1]-last[1])*111000));
          last=v?.center;requestAnimationFrame(read);
        };
        read();
      });
      const start=Date.now();
      let swipes=0;
      while(!await page.evaluate(()=>!!window.map?.tiltshift)){
        assert.ok(Date.now()-start<12000,'constant swiping keeps the map away');
        const d=swipes++%2?1:-1;
        await touch('touchStart',420);
        for(let i=1;i<=20;i++){await touch('touchMove',420+d*i*9);await page.waitForTimeout(12);}
        await touch('touchEnd');await page.waitForTimeout(400);
      }
      assert.ok(await page.evaluate(()=>Math.max(0,...jumps))<120,'the camera never leaps');
      assert.deepEqual(errors,[]);
      await page.close();
    }

    // Views with nothing to preview start as they always did.
    for(const path of ['/world.html?instant=1&view=2.35,48.85,12,0,0','/world.html?instant=1&view=-73.98,40.75,9,0,0']){
      ({page,errors}=await open(path));
      await taken(page);
      // The callback still runs, for whoever waits with a spinner.
      assert.equal(await page.evaluate(()=>typeof window.firstView),'number');
      assert.equal(await page.evaluate(()=>window.veiled),false);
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
    assert.equal((await page.evaluate(()=>map.tiltshift.whenIdle())).errors,0);
    await page.close();

    // The explorer keeps its own controls and the shared link.
    ({page,errors}=await open('/map?city=boston'));
    await page.waitForFunction(()=>window.map?.tiltshift?.city==='boston');
    await page.locator('#next').click();
    await page.waitForFunction(()=>new URLSearchParams(location.search).get('place')!==null&&!map.isMoving());
    assert.equal(await page.locator('#status').isHidden(),true);
    await page.close();
    // A single tap during preview must still be reflected after
    // handover, both for a default night map and an explicit daytime link.
    for(const [suffix,night] of [['',true],['&light',false]]){
      hold=true;
      ({page,errors}=await open('/map?city=boston'+suffix));
      await page.locator('#status').waitFor({state:'hidden'});
      const dark=()=>page.evaluate(()=>document.body.classList.contains('night'));
      assert.equal(await dark(),night);
      const first=await page.locator('#place').inputValue();
      await page.locator('#next').click();await page.locator('#light').click();
      assert.equal(await page.evaluate(()=>!!window.map?.tiltshift),false,'the tap occurs during preview');
      release();
      await page.waitForFunction(before=>window.map?.tiltshift&&document.body.classList.contains('night')!==before,night);
      assert.equal(await page.evaluate(first=>{const p=document.getElementById('place');return p.options[p.selectedIndex-1]?.value===first;},first),true);
      assert.deepEqual(errors,[]);
      await page.close();
    }
    console.log(family,'preview, drag, held finger, handover, fallback and explorer passed');
  }finally{app.close();app.closeAllConnections();}
});
