import assert from 'node:assert/strict'
import {session,watch} from '../engine.mjs'

// Three lots in one city, each a region of its own, share the menus.
const ground=[[-20,-20],[20,-20],[20,20],[-20,20]]
const lots=[['gate','Gate',13.38],['tower','Tower',13.41],['club','Club',13.44]].map(([id,name,lon])=>{
  const origin=[lon,52.52],place={id,name,center:origin,zoom:18,pitch:50,altitude:15,bearing:0}
  return {id:'test-'+id,name:'Berlin',origin,scale:[67700,111270],attribution:[],place,ground,replace:[ground]}
})
await session(async(browser,site)=>{
  async function open(query,options={}){
    const page=await browser.newPage({viewport:{width:1000,height:700},reducedMotion:'reduce',...options}),errors=watch(page)
    await page.route('**/ui/lots.json',r=>r.fulfill({json:lots.map(lot=>({lot}))}))
    for(const lot of lots){
      await page.route('**/tiles/'+lot.id+'/**/*.bkt',r=>{
        const [,level,x,y]=r.request().url().match(/\/(\d+)\/(-?\d+)_(-?\d+)\.bkt$/),data=Buffer.alloc(9)
        data.write('BK01');data[4]=+level;data.writeInt16LE(+x,5);data.writeInt16LE(+y,7)
        return r.fulfill({body:data})
      })
      await page.route('**/tiles/'+lot.id+'/city.json',r=>r.fulfill({json:{...lot,version:1,home:lot.place,bounds:[-512,-512,512,512],
        landmarks:[{...lot.place,position:[0,0,0],radius:26,height:36,masks:[],file:'../san-francisco/landmarks/sentinel-building.bkm'}]}}))
    }
    await page.goto(site+'/map?local&light'+query)
    await page.waitForFunction(()=>window.map?.tiltshift?.city&&!map.isMoving())
    return {page,errors,
      at:id=>page.waitForFunction(id=>map.tiltshift.city===id&&!map.isMoving(),id,{timeout:20000}),
      state:()=>page.evaluate(()=>({city:document.getElementById('city').value,place:document.getElementById('place').value,
        label:document.querySelector('#place-button span').textContent,url:new URLSearchParams(location.search).get('city')}))}
  }
  const {page,errors,at,state}=await open('&city=test-gate&place=gate')
  const rows=()=>page.locator('.menu li').allTextContents()
  const gate={city:'test-gate',place:'gate',label:'Gate',url:'test-gate'},tower={city:'test-tower',place:'tower',label:'Tower',url:'test-tower'}
  assert.deepEqual(await state(),gate)
  await page.locator('#place-button').click()
  assert.deepEqual(await rows(),['Club','Gate','Tower'])
  assert.equal(await page.locator('.menu [aria-selected=true]').textContent(),'Gate')
  // The list stays inside the window and clear of its button.
  const list=await page.locator('.menu:visible').boundingBox(),bar=await page.locator('nav').boundingBox()
  assert.ok(list.y>=0&&list.y+list.height<=bar.y,'opens above the bar')
  await page.locator('.menu li',{hasText:'Tower'}).click();await at('test-tower')
  assert.deepEqual(await state(),tower)
  // The arrows go round every lot of the city.
  await page.locator('#next').click();await at('test-club')
  await page.locator('#next').click();await at('test-gate')
  await page.locator('#prev').click();await at('test-club')
  // Keys: open, jump by letter, choose. Escape leaves the choice alone.
  await page.locator('#place-button').focus()
  await page.keyboard.press('ArrowDown');await page.keyboard.type('to');await page.keyboard.press('Enter');await at('test-tower')
  assert.deepEqual(await state(),tower)
  assert.equal(await page.evaluate(()=>document.activeElement.id),'place-button')
  await page.keyboard.press('Enter');await page.keyboard.press('Home');await page.keyboard.press('Escape')
  assert.equal(await page.locator('.menu:visible').count(),0)
  assert.deepEqual(await state(),tower)
  // A press on the map closes it too.
  await page.locator('#place-button').click();await page.mouse.click(120,350)
  assert.equal(await page.locator('.menu:visible').count(),0)
  // Three places are too few for the city menu. This one is only a guest.
  await page.locator('#city-button').click()
  assert.deepEqual((await rows()).filter(n=>n==='Berlin'),['Berlin'])
  await page.locator('.menu li',{hasText:'Boston'}).click();await at('boston')
  await page.locator('#city-button').click()
  assert.ok(!(await rows()).includes('Berlin'))
  assert.deepEqual(errors,[]);await page.close()

  for(const viewport of [{width:320,height:568},{width:667,height:330}]){
    const {page,errors}=await open('&city=new-york',{viewport,hasTouch:true})
    for(const id of ['city','place']){
      await page.locator('#'+id+'-button').tap()
      const box=await page.locator('.menu:visible').boundingBox()
      assert.ok(box.x>=0&&box.y>=0&&box.x+box.width<=viewport.width&&box.y+box.height<=viewport.height&&box.height>120,id+' fits '+viewport.width)
      await page.keyboard.press('Escape')
    }
    assert.deepEqual(errors,[]);await page.close()
  }
})
