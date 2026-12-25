// The first New York frame can arrive while standalone lots are still
// on the wire. A place link needs its record before choosing a camera.
import assert from 'node:assert/strict'
import {session,watch} from '../engine.mjs'

const origin=[-3,51],ground=[[-20,-20],[20,-20],[20,20],[-20,20]]
const place={id:'arcade-hall',name:'Arcade Hall',center:origin,zoom:18,pitch:50,altitude:15,bearing:0}
const lot={id:'test-arcade',name:'Test district',origin,scale:[70000,111195],attribution:[],place,ground,replace:[ground]}
const model={...place,position:[0,0,0],radius:26,height:36,masks:[],
  file:'../san-francisco/landmarks/sentinel-building.bkm'}

await session(async(browser,site)=>{
  async function open(query,{failures=0,holdHost=false}={}){
    const page=await browser.newPage({viewport:{width:390,height:844},reducedMotion:'reduce'})
    const errors=watch(page)
    let requests=0,release
    const held=new Promise(ok=>{release=ok})
    if(holdHost)await page.route('**/maplibre-gl.mjs',async r=>{
      await held
      await r.continue()
    })
    await page.route('**/ui/lots.json',async r=>{
      requests++
      await held
      if(requests<=failures)return r.fulfill({json:{}})
      await r.fulfill({json:[{lot},{lot}]})
    })
    await page.route('**/search?*',r=>r.fulfill({json:[]}))
    await page.route('**/tiles/test-arcade/city.json',r=>r.fulfill({json:{...lot,version:1,
      home:place,bounds:[-512,-512,512,512],landmarks:[model]}}))
    await page.route('**/tiles/test-arcade/**/*.bkt',r=>{
      const [,level,x,y]=r.request().url().match(/\/(\d+)\/(-?\d+)_(-?\d+)\.bkt$/)
      const data=Buffer.alloc(9)
      data.write('BK01');data[4]=+level;data.writeInt16LE(+x,5);data.writeInt16LE(+y,7)
      return r.fulfill({body:data})
    })
    const requested=page.waitForRequest('**/ui/lots.json')
    await page.goto(site+'/map?local&light'+query,{waitUntil:'domcontentloaded'})
    if(holdHost){
      await page.locator('#status').waitFor({state:'hidden'})
      assert.equal(requests,0)
      await page.locator('#search input').fill('Arcade Hall')
    }
    await requested
    return {page,release,async check(){
      await page.waitForFunction(()=>window.map?.tiltshift?.city==='test-arcade'&&!window.map.isMoving())
      const data=await page.evaluate(async()=>{
        const layer=window.map.tiltshift,s=await layer.whenIdle()
        return [layer.catalog.cities.filter(r=>r.id==='test-arcade').length,s.errors,document.querySelector('#place').value]
      })
      assert.deepEqual(data,[1,0,place.id])
      assert.equal(requests,failures+1)
      assert.deepEqual(errors,[])
      await page.close()
    }}
  }

  const first=await open('')
  await first.page.waitForFunction(()=>window.map?.tiltshift?.city==='new-york')
  assert.equal(await first.page.locator('#place').inputValue(),'flatiron')
  const input=first.page.locator('#search input')
  await input.fill('Arcade Hall')
  first.release()
  await first.page.locator('#search li:visible b').filter({hasText:'Arcade Hall'}).first().click()
  await first.check()
  // Focusing search while MapLibre is still loading requests the list early.
  const early=await open('',{holdHost:true})
  assert.equal(await early.page.evaluate(()=>!!window.map?.tiltshift),false)
  early.release()
  await early.page.locator('#search li:visible b').filter({hasText:'Arcade Hall'}).first().click()
  await early.check()

  for(const view of ['','&view=-3,51,18,50,0,15']){
    const link=await open('&city=test-arcade&place=arcade-hall'+view)
    assert.equal(await link.page.evaluate(()=>!!window.map?.tiltshift),false)
    link.release()
    await link.check()
  }

  const retry=await open('&city=new-york&place=flatiron',{failures:2})
  retry.release()
  await retry.page.locator('#notice').filter({hasText:'Open search'}).waitFor()
  assert.equal(await retry.page.locator('#place').inputValue(),'flatiron')
  await retry.page.locator('#search input').fill('Arcade Hall')
  await retry.page.locator('#search li:visible b').filter({hasText:'Arcade Hall'}).first().click()
  await retry.check()

  const missing=await open('&city=test-arcade&place=arcade-hall',{failures:2})
  missing.release()
  await missing.page.locator('#status a').filter({hasText:'Reset map'}).waitFor()
  assert.equal(await missing.page.evaluate(()=>!!window.map?.tiltshift),false)
  await missing.page.close()
  console.log('Flatiron, late search results, directory retry and standalone links passed')
})
