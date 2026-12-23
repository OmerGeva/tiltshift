// Count requests at the server. A browser's resource timing entries can
// include cache hits and are not proof of a second download.
import assert from 'node:assert/strict';
import {once} from 'node:events';
import {session,watch} from '../engine.mjs';
import {server} from '../../scripts/serve.mjs';

await session(async(browser,_origin,family)=>{
  const paths=[];
  const app=server();
  app.on('request',req=>{
    if(/^\/tiles\/.*\.(json|bkh|bka)$/.test(req.url))paths.push(req.url);
  });
  app.listen(0,'127.0.0.1');
  await once(app,'listening');
  const site='http://127.0.0.1:'+app.address().port;
  try{
    for(const [url,city] of [['/map','new-york'],['/speed.html','new-york'],['/map?city=boston','boston'],
      ['/map?city=boston&view=-73.9712,40.7736,16.65,52,28,0','new-york'],
      ['/map?city=boston&view=-73.9712,40.7736,16.65','boston'],
      ['/world.html?view=-71.0589,42.3601,16,50,0,0','boston'],['/world.html?place=flatiron','new-york']]){
      paths.length=0;
      const page=await browser.newPage({viewport:{width:390,height:844},deviceScaleFactor:3,isMobile:true,hasTouch:true});
      const errors=watch(page);
      await page.goto(site+url);
      await page.waitForFunction(id=>window.map?.borough?.city===id,city);
      await page.evaluate(()=>map.borough.whenIdle());
      const root='/tiles/'+city+'/';
      assert.deepEqual(paths.slice().sort(),['/tiles/catalog.json',root+'city.json',root+'overview.bka',root+'terrain.bkh'].sort(),url);
      assert.deepEqual(errors,[]);
      await page.close();
    }
    // A failed hint can retry. Changing cities must still abort an early
    // download after the region has taken over the request.
    const page=await browser.newPage();
    const errors=watch(page);
    await page.addInitScript(()=>{
      const send=window.fetch.bind(window);
      window.catalogReads=0;
      window.fetch=(path,init)=>{
        if(path==='/tiles/catalog.json'&&++window.catalogReads===1)
          return Promise.reject(new TypeError('simulated disconnect'));
        if(path==='/tiles/new-york/overview.bka'&&!window.held){
          window.held=init.signal;
          return new Promise((_,reject)=>init.signal.addEventListener('abort',()=>reject(init.signal.reason)));
        }
        return send(path,init);
      };
    });
    await page.goto(site+'/map?local=1');
    await page.waitForFunction(()=>window.held&&window.map?.borough?.covered);
    assert.equal(await page.evaluate(()=>window.catalogReads),2);
    await page.evaluate(()=>{map.jumpTo({center:[-71.0589,42.3601],zoom:16});});
    await page.waitForFunction(()=>window.held.aborted&&map.borough.city==='boston');
    await page.evaluate(()=>{map.jumpTo({center:[-73.9712,40.7736],zoom:16});});
    await page.waitForFunction(()=>map.borough.city==='new-york');
    const final=await page.evaluate(()=>map.borough.whenIdle());
    assert.equal(final.errors,0);
    assert.deepEqual(errors,[]);
    await page.close();
    console.log(family,'one download per startup file, free camera, retry, abort and city return passed');
  }finally{app.close();app.closeAllConnections();}
});
