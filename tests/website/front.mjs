// The landing page opens at / and the map at /map. Links shared while the
// map was at / must still reach the same view.
import assert from 'node:assert/strict';
import {session,watch} from '../engine.mjs';

await session(async(browser,origin,family)=>{
  const at=page=>page.url().slice(origin.length);
  await Promise.all([
    ...['?city=boston&place=fenway-park&theme=night','?place=chrysler','?view=-71.0589,42.3601,16.000,50.00,0.00,0.0&labels=0','?local&place=flatiron'].map(async query=>{
      const page=await browser.newPage(),errors=watch(page),old=new URLSearchParams(query);
      await page.goto(origin+'/'+query,{waitUntil:'commit'});
      await page.waitForURL(url=>url.pathname==='/map');
      await page.waitForFunction(()=>window.map?.tiltshift);
      const now=new URL(page.url()).searchParams;
      for(const [key,value] of old)if(key!=='view')assert.equal(now.get(key),value,query);
      if(old.has('view'))assert.equal(await page.evaluate(()=>map.tiltshift.city),'boston');
      assert.deepEqual(errors,[]);
      await page.close();
    }),
    (async()=>{
      // Other queries stay on the landing page.
      const page=await browser.newPage(),errors=watch(page);
      await page.goto(origin+'/?theme=night&utm_source=city');
      assert.equal(at(page),'/?theme=night&utm_source=city');
      assert.match(await page.textContent('h1'),/miniature/);
      await page.waitForFunction(()=>!document.documentElement.classList.contains('wait'));
      const links=await page.evaluate(()=>[...new Set([...document.querySelectorAll('a')].map(a=>a.href))]);
      for(const link of links.filter(l=>l.startsWith(origin)))assert.equal((await page.request.get(link)).status(),200,link);
      await page.click('[data-map]');
      await page.waitForURL(url=>url.pathname==='/map');
      await page.waitForFunction(()=>window.map?.tiltshift);
      assert.deepEqual(errors,[]);
      await page.click('header a');
      await page.waitForURL(origin+'/');
      await page.close();
    })(),
    (async()=>{
      // The drive returns to the map, not to the landing page.
      const page=await browser.newPage(),errors=watch(page);
      await page.goto(origin+'/map?city=new-york&place=chrysler');
      await page.waitForFunction(()=>window.map?.tiltshift&&new URLSearchParams(location.search).get('place')==='chrysler');
      await page.click('#drive');
      await page.waitForURL(/navigation/);
      await page.waitForFunction(()=>/place=chrysler/.test(document.querySelector('.back').href));
      await page.click('.back');
      await page.waitForURL(url=>url.pathname==='/map'&&url.searchParams.get('place')==='chrysler');
      assert.deepEqual(errors,[]);
      await page.close();
    })()
  ]);
  console.log(family,'front page, old links and the way back passed');
});
