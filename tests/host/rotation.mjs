import assert from 'node:assert/strict'
import {session,watch} from '../engine.mjs'

await session(async(browser,origin)=>{
  const page=await browser.newPage({viewport:{width:900,height:600}})
  const errors=watch(page)
  await page.goto(origin+'/world.html?local&view=-73.985,40.75,16,40,0')
  await page.waitForFunction(()=>window.map?.tiltshift?.city)
  await page.evaluate(()=>map.tiltshift.whenIdle())
  const view=()=>page.evaluate(()=>map.tiltshift.getView())
  const start=await view()
  await page.mouse.move(450,320)
  await page.keyboard.down('Meta')
  await page.mouse.down()
  await page.mouse.move(510,280,{steps:20})
  await page.waitForTimeout(140)
  await page.mouse.up()
  await page.keyboard.up('Meta')
  const drag=await view()
  console.log(await page.evaluate(()=>map.tiltshift.backend),drag)
  assert.ok(Math.abs(drag.bearing)>10&&drag.pitch>start.pitch+5)
  assert.deepEqual(drag.center,start.center)
  await page.mouse.wheel(60,3)
  await page.waitForTimeout(260)
  const swipe=await view()
  assert.ok(Math.abs(swipe.bearing-drag.bearing)>10)
  assert.equal(swipe.zoom,drag.zoom)
  await page.mouse.wheel(0,-40)
  await page.waitForTimeout(500)
  const zoom=await view()
  assert.ok(zoom.zoom>swipe.zoom)
  assert.equal(zoom.bearing,swipe.bearing)
  await page.keyboard.down('Meta')
  await page.mouse.wheel(0,40)
  await page.keyboard.up('Meta')
  await page.waitForTimeout(220)
  const tilt=await view()
  assert.ok(tilt.pitch<zoom.pitch-5)
  assert.equal(tilt.zoom,zoom.zoom)
  const gesture=(steps)=>page.evaluate(async steps=>{
    const canvas=map.getCanvas()
    canvas.dispatchEvent(new Event('gesturestart'))
    for(const [rotation,scale] of steps){
      canvas.dispatchEvent(Object.assign(new Event('gesturechange',{cancelable:true}),{rotation,scale}))
      await new Promise(requestAnimationFrame)
    }
  },steps)
  // The first clear motion wins. The five degrees that decide are not applied.
  await gesture([[5,1],[12,1.01],[20,1.2]])
  await page.waitForTimeout(260)
  const twist=await view()
  assert.ok(Math.abs(twist.bearing-tilt.bearing+15)<.01)
  await gesture([[1,1.1],[12,1.3],[20,1.5]])
  await page.waitForTimeout(260)
  assert.equal((await view()).bearing,twist.bearing)
  // A long swipe is one movement. Safari limits how often a page may update
  // its address, which pages do when a movement ends.
  const [starts,ends,turned]=await page.evaluate(async()=>{
    let starts=0,ends=0
    map.on('movestart',()=>starts++);map.on('moveend',()=>ends++)
    const canvas=map.getCanvas(),before=map.getBearing()
    for(let i=0;i<120;i++){
      canvas.dispatchEvent(new WheelEvent('wheel',{deltaX:1,clientX:450,clientY:320,bubbles:true,cancelable:true}))
      await new Promise(requestAnimationFrame)
    }
    await new Promise(done=>setTimeout(done,300))
    return [starts,ends,(map.getBearing()-before+540)%360-180]
  })
  assert.ok(starts<=3&&ends<=3,`${starts} starts, ${ends} ends`)
  assert.ok(Math.abs(turned-36)<.1,String(turned))
  // An embedded map must leave swipes to the page around it.
  const rest=await view()
  await page.evaluate(()=>map.cooperativeGestures.enable())
  await page.mouse.wheel(60,3)
  await page.waitForTimeout(260)
  assert.equal((await view()).bearing,rest.bearing)
  assert.deepEqual(errors,[])
})
