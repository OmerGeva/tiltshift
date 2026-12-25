// The gallery must match what ships today and stay quick with a long list.
import assert from 'node:assert/strict';
import {createHash} from 'node:crypto';
import {readFile,readdir,access} from 'node:fs/promises';
import {session,watch} from '../engine.mjs';

const json=async path=>JSON.parse(await readFile(path,'utf8'));
const sha=async path=>createHash('sha256').update(await readFile(path)).digest('hex');
const list=await json('site/home/license/buildings.json'),shots=process.env.FRAMES;
const audit=Object.fromEntries((await json('tests/website/audit.json')).models.map(m=>[m.id,m]));
const expected=new Set(list.map(b=>b.city+'/'+b.id)),entries=[];
for(const city of await readdir('cities')){
  const ids=await readdir(`cities/${city}/landmarks`).catch(()=>[]);
  for(const id of ids.filter(n=>/^[a-z0-9]/.test(n)))entries.push([city,id]);
}
const models=entries.length;
async function checkRecord(city,id){
  const receipt=await json(`tiles/${city}/landmarks/${id}/source.json`),record=await json(`site/home/license/records/${city}/${id}.json`);
  const rerun=id+' changed. Rerun audit.py and license.mjs';
  assert.ok(expected.has(city+'/'+id),rerun);
  assert.equal(await sha('tiles'+record.file.slice(6)),record.sha256,rerun);
  assert.equal(await sha(`cities/${city}/landmarks/${id}/${receipt.build.recipe}`),audit[city+'/'+id].recipeSha256,rerun);
  assert.equal(record.data.length+record.reading.length,receipt.sources.length,rerun);
  for(const source of receipt.sources.filter(s=>s.terms==='CC-BY-4.0')){
    assert.ok(record.data.some(d=>d.credit===source.credit&&d.terms===source.termsUrl&&d.url===source.url),rerun);
    assert.equal(record.bundle.file,`/home/license/downloads/${city}/${id}.zip`,rerun);
    assert.equal(await sha('site'+record.bundle.file),record.bundle.sha256,rerun);
  }
  for(const theme of ['day','night'])await access(`site/home/license/portraits/${city}/${id}-${theme}.webp`);
}
const queue=entries.values();
await Promise.all(Array.from({length:16},async()=>{for(const [city,id] of queue)await checkRecord(city,id)}));
assert.equal(list.length,models);
await session(async(browser,origin)=>{
  const visit=async(name,width,height,theme)=>{
    const page=await browser.newPage({viewport:{width,height}}),errors=watch(page);
    // The static test server has no D1 binding. Exercise the gallery's public credit contract.
    await page.route('**/api/models/*/*/authors',route=>route.fulfill({json:[{login:'contributor',pr:154}]}));
    const flat=async()=>assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth-innerWidth),0,name+' overflows');
    const shot=async part=>{if(shots)await page.waitForTimeout(500),await page.screenshot({path:`${shots}/license-${name}-${part}.png`})};
    const cards=()=>page.locator('.card').count();
    // Filtering still pages at 60. Check the full count and the keys on
    // the first page even when several buildings share a name.
    const checkPage=async matches=>{
      const n=matches.length;
      assert.equal(await page.textContent('#count'),n.toLocaleString('en-US')+(n===1?' building':' buildings'));
      const keys=await page.locator('.card').evaluateAll(rows=>rows.map(row=>row.dataset.key));
      const expected=new Set(matches.map(b=>b.city+'/'+b.id));
      assert.equal(keys.length,Math.min(60,n));
      assert.equal(new Set(keys).size,keys.length);
      for(const key of keys)assert.ok(expected.has(key),key);
    };
    await page.goto(`${origin}/home/license/?theme=${theme}`);
    await page.waitForSelector('.card');
    assert.equal(await cards(),Math.min(60,models));await flat();await shot('1-all');
    const counts=(await page.locator('#cities small').allTextContents()).map(text=>parseInt(text.replaceAll(',',''),10));
    assert.equal(counts[0],models);
    assert.deepEqual(counts.slice(1),counts.slice(1).sort((a,b)=>b-a));
    assert.equal(counts.slice(1).reduce((sum,count)=>sum+count,0),models);
    await page.fill('#search','world trade');
    assert.ok(await cards()>=4);
    await page.fill('#search','flatiron');
    await checkPage(list.filter(b=>/flatiron/i.test(b.name+' '+b.find)));await shot('2-search');
    await page.click('[data-key="new-york/flatiron"]');await page.waitForSelector('#sheet[open]');
    assert.match(await page.textContent('#record'),/Commercial use\s*Allowed/);
    assert.ok(page.url().endsWith('#new-york/flatiron'));await shot('3-record');
    await page.keyboard.press('Escape');assert.equal(await page.locator('#sheet[open]').count(),0);
    await page.fill('#search','zzz');assert.ok(await page.isVisible('#none'));await shot('4-none');await page.click('#clear');
    assert.equal(await cards(),Math.min(60,models));
    await page.click('[data-city=Austin]');
    await checkPage(list.filter(b=>b.city==='austin'));
    await flat();
    await page.fill('#search','Texas State Capitol');
    await checkPage(list.filter(b=>b.city==='austin'&&['texas','state','capitol'].every(w=>(b.name+' '+b.find).toLowerCase().includes(w))));
    await page.click('[data-key="austin/texas-state-capitol"]');await page.waitForSelector('#sheet[open]');
    assert.equal(await page.textContent('#sheet-name'),'Texas State Capitol');
    assert.match(await page.textContent('#record'),/City of Austin Watershed Protection Department/);
    assert.match(await page.getAttribute('#record a.button','href'),/city=austin&place=texas-state-capitol/);
    await shot('4-austin');
    await page.keyboard.press('Escape');
    await page.fill('#search','');
    await page.click('[data-city=Boston]');
    await checkPage(list.filter(b=>b.city==='boston'));
    await page.click('[data-view=data]');await flat();await shot('5-data');
    await page.click('[data-view=software]');await flat();await shot('6-software');
    await page.locator('.answers').scrollIntoViewIfNeeded();await shot('7-answers');
    await page.click('#theme');
    assert.ok((await page.evaluate(()=>document.documentElement.classList.contains('night')))===(theme==='day'));
    await page.goto(origin+'/home/license/?city=washington-dc#washington-dc/smithsonian-castle');
    await page.waitForSelector('#sheet[open]');
    await page.waitForSelector('#record [data-authors] a');
    assert.equal(await page.getAttribute('#record [data-authors] a','href'),'https://github.com/tiltshift-maps/tiltshift/pull/154');
    assert.match(await page.textContent('#record'),/MIT notice and survey credits/);
    assert.match(await page.textContent('#record'),/third-party designs/);
    assert.equal(await page.locator('#record a[download]').getAttribute('href'),'/home/license/downloads/washington-dc/smithsonian-castle.zip');
    assert.ok(await page.locator('#record a[href="https://creativecommons.org/licenses/by/4.0/"]').count()>0);
    await flat();await shot('8-credits');
    await page.route('**/geist.woff2',async route=>{
      await new Promise(resolve=>setTimeout(resolve,350));
      await route.continue();
    });
    await page.goto(origin+'/home/license/#land-cover');
    await page.waitForSelector('#software:visible');
    await page.evaluate(()=>document.fonts.ready.then(()=>true));
    await page.waitForFunction(()=>{
      const box=document.getElementById('land-cover').getBoundingClientRect();
      return box.top>=document.querySelector('.bar').getBoundingClientRect().bottom&&box.bottom<=innerHeight;
    },null,{timeout:5000});
    await page.unroute('**/geist.woff2');
    assert.match(await page.innerText('#land-cover'),/Contains modified Copernicus Sentinel data/);
    assert.equal(await page.getAttribute('#land-cover a','href'),'https://tiles.tiltshiftmaps.com/cover/us-2021-v200/20261223-2/credits.txt');
    await page.goto(origin+'/home/license/?view=data&q=WorldCover');
    assert.match(await page.locator('#data tbody tr').innerText(),/CC BY 4.0/);
    await page.goto(origin+'/home/license/?view=data&city=world');
    await page.waitForSelector('#data tbody tr');
    assert.equal(await page.locator('#data tbody tr').count(),4);
    assert.match(await page.innerText('#data'),/Black Marble 2016/);
    await page.goto(origin+'/home/license/#globe');
    await page.waitForSelector('#software:visible');
    assert.match(await page.innerText('#globe'),/NASA Earth Observatory/);
    assert.equal(await page.getAttribute('#globe a','href'),'https://doi.org/10.25921/fd45-gt74');
    await page.goto(origin+'/home/license/#boston/fenway-park');
    await page.waitForSelector('#sheet[open]');
    await page.reload();await page.waitForSelector('#sheet[open]');
    // Only the Worker serves /buildings/. Here, check the record behind each page.
    const broken=await page.evaluate(async()=>(await Promise.all([...document.querySelectorAll('a')].map(a=>a.href.split('#')[0]).filter(u=>u.startsWith(location.origin))
      .map(u=>u.replace(/\/buildings\/([\w-]+\/[\w-]+)$/,'/home/license/records/$1.json')).map(async u=>(await fetch(u,{method:'HEAD'})).ok?'':u))).filter(Boolean));
    assert.deepEqual(broken,[]);assert.deepEqual(errors,[]);
    await page.close();
  };
  // Pretend the catalog has thousands of buildings.
  const crowd=async()=>{
    const page=await browser.newPage({viewport:{width:1360,height:850}});
    const many=Array.from({length:4000},(_,i)=>({...list[i%list.length],name:list[i%list.length].name+' '+i}));
    await page.route('**/buildings.json',r=>r.fulfill({json:many}));
    await page.goto(origin+'/home/license/');await page.waitForSelector('.card');
    assert.ok(await page.locator('.card').count()<=180);
    const ms=await page.evaluate(()=>{const i=document.querySelector('#search');i.value='tower 3999';const t=performance.now();i.dispatchEvent(new Event('input'));document.body.offsetHeight;return performance.now()-t});
    console.log('4,000 buildings searched in',ms.toFixed(1),'ms');
    assert.ok(ms<200);
    await page.fill('#search','');await page.evaluate(()=>scrollTo(0,document.querySelector('#more').offsetTop));
    await page.waitForFunction(()=>document.querySelectorAll('.card').length>60);
    await page.close();
  };
  await Promise.all([visit('desktop',1360,850,'day'),visit('dark',1360,850,'night'),visit('phone',390,844,'day'),crowd()]);
});
console.log('License gallery matches',models,'buildings');
