// The landing page opens at / and the map at /map. Links shared while the
// map was at / must still reach the same view.
import assert from 'node:assert/strict';
import {session,watch} from '../engine.mjs';

await session(async(browser,origin,family)=>{
  const at=page=>page.url().slice(origin.length);
  await Promise.all([
    (async()=>{
      // A shared link shows a still and a film.
      const page=await browser.newPage();
      await page.goto(origin+'/');
      const tags=await page.evaluate(()=>Object.fromEntries([...document.querySelectorAll('meta[property^="og:"]')].map(m=>[m.getAttribute('property'),m.content])));
      const still=tags['og:image'],site='https://tiltshiftmaps.com/';
      assert.ok(still.startsWith(site),still);
      const file=await page.request.get(origin+new URL(still).pathname);
      assert.equal(file.status(),200,still);
      assert.equal(file.headers()['content-type'],tags['og:image:type']);
      const size=await page.evaluate(async src=>{
        const i=new Image();i.src=src;await i.decode();return [i.naturalWidth,i.naturalHeight];
      },origin+new URL(still).pathname);
      assert.deepEqual(size,[+tags['og:image:width'],+tags['og:image:height']]);
      // The film is in R2, since the site's host can't send part of a file and
      // Safari needs that to play. Its name holds a hash, so it never goes stale.
      // Set LIVE to check the hosted file too.
      assert.match(tags['og:video'],/^https:\/\/media\.tiltshiftmaps\.com\/film-[0-9a-f]{10}\.mp4$/);
      assert.equal(tags['og:video:secure_url'],tags['og:video']);
      if(process.env.LIVE){
        const part=await page.request.get(tags['og:video'],{headers:{range:'bytes=0-99'}});
        assert.equal(part.status(),206);
        assert.equal(part.headers()['content-type'],tags['og:video:type']);
        assert.equal((await part.body()).length,100);
      }
      await page.close();
    })(),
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
      const heading=(await page.textContent('h1')).replace(/\s+/g,' ').trim();
      assert.match(heading,/^Beautiful\b.*\bmaps$/);
      assert.equal(await page.title(),'Tiltshift · Open-source 3D maps for the web');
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
