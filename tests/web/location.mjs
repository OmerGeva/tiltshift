import assert from 'node:assert/strict'
import {session,watch} from '../engine.mjs'

await session(async(browser,origin,family)=>{
  const page=await browser.newPage({viewport:{width:390,height:844},deviceScaleFactor:2,isMobile:true,hasTouch:true})
  const errors=watch(page)
  await page.addInitScript(()=>{
    // Exercise the real MapLibre control without reading a device's location.
    window.requests=0
    Object.defineProperty(navigator,'geolocation',{configurable:true,value:{
      watchPosition(success,fail){window.fix=success;window.deny=fail;return ++window.requests},
      clearWatch(id){window.cleared=id;window.fix=undefined}
    }})
    Object.defineProperty(navigator,'permissions',{configurable:true,value:{query:async()=>({state:'prompt'})}})
  })
  await page.goto((process.env.ORIGIN||origin)+'/map?light&local&place=flatiron')
  const settle=async()=>{
    await page.waitForFunction(()=>window.map?.tiltshift?.city&&!map.isMoving())
    await page.evaluate(()=>map.tiltshift.whenIdle())
  }
  const locate=page.locator('#locate button')
  const supply=heading=>page.evaluate(heading=>fix({
    coords:{longitude:-73.98941,latitude:40.741825,accuracy:18,heading,speed:1.5},timestamp:Date.now()
  }),heading)
  await settle()
  assert.equal(await page.evaluate(()=>requests),0)
  await locate.click()
  await supply(0)
  await settle()
  const info=()=>page.evaluate(()=>{
    const p=map.tiltshift.pointer
    return {heading:p?.style.showHeading??false,angle:p?.marker.getRotation()??0,
      located:!!p?.model,under:!!map.getLayer('current-accuracy')&&!!map.tiltshift.surface?.result,
      private:!decodeURIComponent(location.search+document.querySelector('#drive').href).includes('40.741825')}
  })
  assert.deepEqual(await info(),{heading:true,angle:0,located:true,under:true,private:true})
  await page.evaluate(()=>{window.first=map.tiltshift.pointer.model})
  await supply(134)
  await settle()
  assert.equal((await info()).angle,134)
  await page.locator('#light').click()
  await supply(null)
  await settle()
  assert.deepEqual(await info(),{heading:false,angle:0,located:true,under:true,private:true})
  assert.ok(await page.evaluate(()=>first===map.tiltshift.pointer.model))
  await locate.click()
  await settle()
  assert.equal(await page.evaluate(()=>window.cleared),1)
  assert.deepEqual(await info(),{heading:false,angle:0,located:false,under:false,private:true})
  await locate.click()
  await page.evaluate(()=>deny({code:1,message:'denied'}))
  assert.match(await page.locator('#notice').textContent(),/Allow location/)
  assert.equal(await locate.isDisabled(),true)
  assert.equal(await page.evaluate(()=>window.cleared),2)
  assert.equal((await info()).located,false)

  for(const [width,height] of [[320,568],[844,390],[568,320],[390,844]]){
    await page.setViewportSize({width,height})
    await page.waitForFunction(w=>map.getCanvas().clientWidth===w,width)
    const issues=await page.evaluate(()=>{
      const hits=[]
      for(const el of document.querySelectorAll('button:not([hidden],#sources,#source-panel *),#drive,select')){
        const r=el.getBoundingClientRect(),id=el.id||el.className
        if(r.width<44||r.height<44||r.left<0||r.right>innerWidth||r.top<0||r.bottom>innerHeight)hits.push([id,r.toJSON()])
        const target=document.elementFromPoint(r.x+r.width/2,r.y+r.height/2)
        if(!el.contains(target))hits.push([id,target?.id])
      }
      return hits
    })
    assert.deepEqual(issues,[],width+'x'+height+' '+JSON.stringify(issues))
  }
  await page.evaluate(()=>{map.jumpTo({center:[-73.975,40.76],bearing:-22,pitch:36,zoom:14})})
  await settle()
  const before=await page.evaluate(()=>map.tiltshift.getView())
  for(const [id,z] of [['plus',16],['minus',14]]){
    await page.evaluate(id=>{document.getElementById(id).click();document.getElementById(id).click()},id)
    await settle()
    assert.ok(Math.abs(await page.evaluate(()=>map.getZoom())-z)<.002)
  }
  assert.ok(Math.abs(await page.evaluate(()=>map.getPitch())-before.pitch)<.01)
  await page.locator('#city').selectOption('boston')
  await page.waitForFunction(()=>map.tiltshift.city==='boston')
  await settle()
  assert.match(page.url(),/city=boston/)
  assert.equal(await page.evaluate(()=>map.getCanvas().getContext('webgl2').getError()),0)
  await page.locator('#drive').click()
  await page.waitForFunction(()=>window.trip&&document.body.classList.contains('ready'))
  assert.ok(await page.evaluate(()=>document.body.classList.contains('night')))
  await page.locator('.back').click()
  await settle()
  assert.equal(await page.evaluate(()=>map.tiltshift.city),'boston')
  assert.equal(await page.evaluate(()=>requests),0)
  assert.deepEqual(errors,[])
  console.log(family,'location, accuracy, privacy, zoom, touch targets and return from replay')
  await page.close()
})
