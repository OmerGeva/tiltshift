// Run after build. Exercise user gestures without publishing a screenshot.
import assert from 'node:assert/strict'
import {session} from '../engine.mjs'
await session(async(browser,origin)=>{
  const page=await browser.newPage({viewport:{width:960,height:720}})
  await page.addInitScript(()=>{
    Object.defineProperty(navigator,'clipboard',{value:{
      async write([item]){window.copied=await (await item.getType('text/plain')).text()},
      async writeText(text){window.copied=text}
    }})
  })
  let images=0
  await page.route('**/snapshot?*',async route=>{
    const request=route.request()
    assert.equal(request.method(),'POST')
    assert.equal(request.headers()['content-type'],'image/jpeg')
    assert.ok(request.postDataBuffer().length>5000)
    images++
    await route.fulfill({json:{id:'a'.repeat(32)}})
  })
  await page.goto(origin+'/map?city=san-francisco&place=sentinel-building&local')
  const settle=async()=>{
    await page.waitForFunction(()=>window.map?.tiltshift?.city&&!map.isMoving()&&!document.querySelector('#share').disabled)
    await page.evaluate(()=>map.tiltshift.whenIdle())
  }
  await settle()
  await page.locator('#share').click()
  await page.waitForFunction(()=>document.querySelector('#notice').textContent==='Map link copied')
  assert.equal(images,0)
  await page.locator('#plus').click()
  await page.waitForFunction(()=>location.search.includes('view='))
  await settle()
  const address=new URL(page.url())
  assert.equal(address.searchParams.get('size'),'960x720')
  assert.equal(images,0)
  await page.locator('#share').click()
  await page.waitForFunction(()=>!document.querySelector('#share').disabled)
  const copied=new URL(await page.evaluate(()=>window.copied))
  assert.equal(images,1)
  assert.equal(copied.searchParams.get('shot'),'a'.repeat(32))
  assert.equal(copied.searchParams.get('view'),address.searchParams.get('view'))
  assert.equal(page.url(),address.href)
  await page.setViewportSize({width:390,height:844})
  await page.waitForFunction(()=>location.search.includes('size=390x844'))
  console.log('Landmark, zoom, clipboard, capture and resize passed')
})
