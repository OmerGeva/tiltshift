// What can go wrong between the preview and the map that replaces it.
import assert from 'node:assert/strict';
import {once} from 'node:events';
import {session,watch} from '../engine.mjs';
import {server} from '../../scripts/serve.mjs';

await session(async(browser,_origin,family)=>{
  const app=server(),[reply]=app.listeners('request');
  app.removeAllListeners('request');
  // Each page names its own rules, so that they can run side by side.
  const rules=new Map();
  app.on('request',async(req,res)=>{
    const path=req.url.split('?')[0],rule=rules.get(req.headers['x-case']);
    rule?.paths.push(path);
    const action=rule?.on(path);
    if(action==='hang')return;
    if(action==='fail'){res.writeHead(503).end();return;}
    if(action)await action;
    reply(req,res);
  });
  app.listen(0,'127.0.0.1');
  await once(app,'listening');
  const site='http://127.0.0.1:'+app.address().port;
  const view='-73.98966,40.74132,16.6,50,20,0',url='/world.html?instant=1&theme=day&view='+view;
  let cases=0;
  async function open(path,on=()=>{},options={}) {
    const id=String(++cases),rule={paths:[],on};
    rules.set(id,rule);
    const page=await browser.newPage({viewport:{width:700,height:700},extraHTTPHeaders:{'x-case':id},...options});
    const errors=watch(page);
    // Keep the device of a map on WebGPU, so that a test can take it away.
    await page.addInitScript(()=>{
      if(!navigator.gpu)return;
      const request=GPUAdapter.prototype.requestDevice;
      GPUAdapter.prototype.requestDevice=async function(...args){return window.device=await request.apply(this,args);};
    });
    if(path)await page.goto(site+path);
    return {page,errors,rule};
  }
  const taken=(page,timeout=9000)=>page.waitForFunction(()=>window.map?.tiltshift,null,{timeout});
  const wait=ms=>new Promise(done=>setTimeout(done,ms));
  const gate=test=>{let go;const opened=new Promise(done=>{go=done;});return {on:path=>test.test(path)?opened:undefined,go};};
  const library=/maplibre-gl\.mjs$/;
  /** A page without a map of its own, for direct calls. */
  async function blank(on,options) {
    const opened=await open(undefined,on,options);
    await opened.page.route(/\/blank\.html(?:\?.*)?$/,r=>r.fulfill({contentType:'text/html',body:`<!doctype html>
      <script type="importmap">{"imports":{"maplibre-gl":"/maplibre-gl.mjs"}}</script>
      <style>body{margin:0}div{width:350px;height:500px;float:left}</style><div id="a"></div><div id="b"></div>`}));
    await opened.page.goto(site+'/blank.html');
    return opened;
  }

  const tests={
    async 'a tap stops a glide without stopping the handover'(){
      const g=gate(library),{page,errors}=await open(url,g.on);
      await page.waitForFunction(()=>window.firstView);
      await page.mouse.move(400,300);await page.mouse.down();
      for(let i=1;i<=8;i++)await page.mouse.move(400,300+i*16);
      await page.mouse.up();await page.waitForTimeout(60);
      await page.mouse.down();await page.mouse.up();
      g.go();await taken(page);
      assert.deepEqual(errors,[]);
      await page.close();
    },
    async 'a city that hangs leaves a usable map'(){
      const {page,rule}=await open(url,path=>/\.bkt$/.test(path)?'hang':undefined);
      await taken(page,12000);
      assert.ok(rule.paths.some(p=>library.test(p)));
      await page.close();
    },
    async 'the preview waits for a far shore, but not for ever'(){
      for(const stalled of [false,true]){
        const {page,errors}=await open(undefined,undefined,{viewport:{width:390,height:844}}),held=[];
        const empty=route=>route.fulfill({contentType:'application/x-protobuf',body:Buffer.alloc(0)});
        let hold=true;
        await page.route('https://tiles.openfreemap.org/**',route=>{
          if(route.request().url().endsWith('/planet'))return route.fulfill({json:{tilejson:'3.0.0',
            tiles:['https://tiles.openfreemap.org/{z}/{x}/{y}.pbf'],minzoom:0,maxzoom:14}});
          return hold?void held.push(route):empty(route);
        });
        await page.goto(site+'/world.html?instant=1&theme=day&city=new-york&place=edge');
        await page.waitForFunction(()=>window.firstView);
        const end=Date.now()+9000;
        while(!held.length&&Date.now()<end)await wait(20);
        assert.ok(held.length,'no far shore requested');
        await wait(1700);
        assert.equal(await page.evaluate(()=>!!window.map?.tiltshift),false,'the preview left early');
        if(!stalled){
          hold=false;
          await Promise.all(held.map(empty));
        }
        await taken(page);
        assert.deepEqual(errors,[]);
        await page.close();
      }
    },
    async 'focus moves on to the map'(){
      const {page}=await open(url,gate(/none/).on);
      await page.waitForFunction(()=>window.firstView);
      await page.evaluate(()=>document.querySelector('#map canvas[role=application]')?.focus());
      await taken(page);
      assert.equal(await page.evaluate(()=>document.activeElement===map.getCanvas()),true);
      await page.close();
    },
    async 'an early city wins over an early zoom'(){
      const g=gate(library),{page,errors}=await open('/map?city=boston&local',g.on);
      await page.locator('#status').waitFor({state:'hidden'});
      await page.locator('#city').selectOption('new-york');
      await page.locator('#plus').click();
      g.go();
      await page.waitForFunction(()=>window.map?.tiltshift?.city==='new-york'&&!map.isMoving(),null,{timeout:15000});
      assert.deepEqual(errors,[]);
      await page.close();
    },
    async 'options and callbacks'(){
      const {page}=await blank();
      const result=await page.evaluate(async()=>{
        const {createMap}=await import('/instant/instant.js');
        const map=await createMap({container:'a',city:'new-york',elevation:60});
        const height=map.getCenterElevation();
        map.remove();
        const error=await createMap({container:'b',city:'new-york',onFirstView(){throw Error('mine');}}).catch(e=>e.message);
        return {height,error,left:document.querySelectorAll('#b canvas').length};
      });
      assert.deepEqual(result,{height:60,error:'mine',left:0});
      await page.close();
    },
    async 'two maps keep their own options'(){
      const {page,errors}=await blank();
      const found=await page.evaluate(async()=>{
        const {createMap,loadCatalog}=await import('/instant/instant.js');
        const catalog=await loadCatalog(),city='new-york';
        const maps=await Promise.all([createMap({container:'a',catalog,city,terrain:false,streetDetail:false}),createMap({container:'b',catalog,city})]);
        await Promise.all(maps.map(m=>m.tiltshift.whenIdle()));
        return maps.map(m=>[!!m.tiltshift.stream.city.relief,!!m.tiltshift.stream.city.pavement]);
      });
      assert.deepEqual(found,[[false,false],[true,true]]);
      assert.deepEqual(errors,[]);
      await page.close();
    },
    async 'no second context, no noise'(){
      const {page,errors}=await open();
      await page.addInitScript(()=>{
        const get=HTMLCanvasElement.prototype.getContext;let first=true;
        HTMLCanvasElement.prototype.getContext=function(type,...rest){
          if(type==='webgl2'&&first){first=false;return null;}
          return get.call(this,type,...rest);
        };
      });
      await page.goto(site+url);
      await taken(page);
      await page.evaluate(()=>map.tiltshift.whenIdle());
      assert.deepEqual(errors,[]);
      await page.close();
    },
    async 'a lost overview is reported, retried and leaves no names behind'(){
      let down=true,slow=false;
      const held=[];
      const {page,rule}=await open(url,path=>/overview\.bka$/.test(path)&&down?'fail':slow&&/\.bkt$/.test(path)?new Promise(done=>{held.push(done);}):undefined);
      await taken(page);
      await page.waitForFunction(()=>map.tiltshift.getStats().errors>0);
      slow=true;
      await page.evaluate(()=>{map.jumpTo({center:[-73.95,40.8]});});
      await page.waitForTimeout(500);
      const ink=()=>page.evaluate(()=>{
        const c=map.tiltshift.overlay,data=c.getContext('2d').getImageData(0,0,c.width,c.height).data;
        let n=0;for(let i=3;i<data.length;i+=4)n+=data[i]>0;
        return n;
      });
      assert.equal(await ink(),0,'no names over an empty city');
      down=false;
      await page.evaluate(()=>dispatchEvent(new Event('online')));
      // The held tiles use every connection that the browser allows.
      slow=false;for(const go of held)go();
      await page.waitForFunction(()=>map.tiltshift.stream.resident.has('overview'));
      assert.ok(rule.paths.filter(p=>/overview/.test(p)).length>=3);
      await page.close();
    },
    async 'a slow link downloads each tile once'(){
      let seed=7;
      const {page,errors,rule}=await open(url,path=>/\.bk[tm]$/.test(path)?wait(3500*(.4+(seed=seed*16807%2147483647)/2147483647)):undefined);
      await taken(page,40000);
      await page.evaluate(()=>map.tiltshift.whenIdle());
      const files=rule.paths.filter(p=>/^\/tiles\/new-york\//.test(p));
      assert.deepEqual(files.filter((p,i)=>files.indexOf(p)!==i),[]);
      assert.deepEqual(errors,[]);
      await page.close();
    },
    async 'a new theme keeps every name with reduced motion'(){
      const {page}=await open('/world.html?theme=day&view='+view,undefined,{reducedMotion:'reduce'});
      await taken(page);
      await page.evaluate(()=>map.tiltshift.whenIdle());
      const counts=await page.evaluate(async()=>{
        const l=map.tiltshift.labels,fade=l.fade,out=[];
        l.fade=function(...a){const r=fade.apply(this,a);out.push([...this.active.values()].filter(p=>p.alpha>.02).length);return r;};
        const before=[...l.active.values()].filter(p=>p.alpha>.02).length;
        map.tiltshift.setTheme('night');
        await map.tiltshift.whenIdle();
        l.fade=fade;
        return [before,...out];
      });
      assert.ok(counts.length>1&&Math.min(...counts)>=counts[0]-1,'names after a theme change: '+counts);
      await page.close();
    }
  };
  Object.assign(tests,{
    async 'every start reports a first view once'(){
      const {page,errors}=await blank();
      const counts=await page.evaluate(async()=>{
        const {createMap}=await import('/instant/instant.js'),out=[];
        const center=[-73.98966,40.74132],pose={center,pitch:50,bearing:20};
        for(const o of [{city:'new-york'},{...pose,zoom:9},{city:'new-york',maxZoom:20},{...pose,zoom:16,elevation:800}]){
          let n=0;
          const map=await createMap({container:'a',...o,onFirstView(){n++;}});
          out.push([n,Math.round(map.getCenterElevation())]);
          map.remove();
        }
        return out;
      });
      assert.deepEqual(counts.map(c=>c[0]),[1,1,1,1]);
      assert.equal(counts[3][1],800);
      assert.deepEqual(errors,[]);
      await page.close();
    },
    async 'a context lost under the preview comes back'(){
      const {page}=await open(url,path=>/\.bk[tm]$/.test(path)?wait(500):undefined);
      const lost=await page.evaluate(async()=>{
        const find=()=>document.querySelector('.maplibregl-canvas');
        while(!find())await new Promise(requestAnimationFrame);
        const early=!window.map?.tiltshift;
        if(window.device){device.destroy();return early;}
        const ext=find().getContext('webgl2').getExtension('WEBGL_lose_context');
        ext.loseContext();
        await new Promise(done=>setTimeout(done,300));
        ext.restoreContext();
        return early;
      });
      assert.ok(lost,'lost before the handover');
      await taken(page,20000);
      await page.waitForFunction(()=>map.tiltshift.getStats().groundTiles>0);
      assert.equal(await page.evaluate(()=>map.tiltshift.backend),'webgl2');
      assert.equal(await page.locator('.maplibregl-canvas').count(),1);
      await page.close();
    },
    async 'tiles later than any patience arrive once'(){
      const slow=new Set(),seen=new Set();
      const {page,errors,rule}=await open(url,path=>{
        if(!/\.bkt$/.test(path))return;
        seen.add(path);
        if(seen.size>2&&seen.size<=6)slow.add(path);
        return slow.has(path)?wait(13000):undefined;
      });
      await taken(page,30000);
      await page.evaluate(()=>map.tiltshift.whenIdle());
      // A second request may start, but its answer must not be awaited.
      const spent=await page.evaluate(()=>performance.now());
      assert.ok(spent<21000,'idle after '+Math.round(spent)+' ms');
      assert.ok(rule.paths.length);
      assert.deepEqual(errors,[]);
      await page.close();
    },
    async 'a preview without tiles shares its downloads'(){
      const {page,errors,rule}=await open(url,path=>/\.bkt$/.test(path)?wait(6500):undefined);
      await taken(page,20000);
      await page.waitForFunction(()=>map.tiltshift.getStats().groundTiles>0);
      const at=await page.evaluate(()=>performance.now());
      assert.ok(at<10000,'city after '+Math.round(at)+' ms');
      const files=rule.paths.filter(p=>/\.bkt$/.test(p)&&!p.includes('paint'));
      assert.deepEqual(files.filter((p,i)=>files.indexOf(p)!==i),[]);
      assert.deepEqual(errors,[]);
      await page.close();
    },
    async 'the map lets go of the preview'(){
      const {page}=await open(url);
      await taken(page);
      await page.evaluate(()=>map.tiltshift.whenIdle());
      await page.waitForFunction(()=>!map.tiltshift.stream.trailing&&!map.tiltshift.stream.twin);
      await page.close();
    },
    async 'an early press on location works later'(){
      const g=gate(library),{page}=await open(undefined,g.on);
      await page.addInitScript(()=>{
        window.asked=0;
        navigator.geolocation.watchPosition=()=>++window.asked;
      });
      await page.goto(site+'/map?city=boston&local');
      await page.locator('#status').waitFor({state:'hidden'});
      await page.locator('#locate').click();
      g.go();
      await page.waitForFunction(()=>window.asked>0);
      await page.close();
    }
  });
  try{
    // Three at a time. Most of these wait for the network.
    const queue=Object.entries(tests),failures=[];
    await Promise.all([0,1,2].map(async()=>{
      for(let next;next=queue.shift();)try{await next[1]();}catch(e){failures.push(next[0]+': '+e.message);}
    }));
    assert.deepEqual(failures,[]);
    console.log(family,Object.keys(tests).length+' handover cases passed');
  }finally{app.close();app.closeAllConnections();}
});
