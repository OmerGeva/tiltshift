import assert from 'node:assert/strict'
import {session,watch} from '../engine.mjs'

await session(async(browser,origin,family)=>{
  for(const sparse of [false,true])await recovery(browser,origin,family,sparse)
})

async function recovery(browser,origin,family,sparse){
  const page=await browser.newPage({viewport:{width:390,height:765},deviceScaleFactor:2,isMobile:true,hasTouch:true})
  const errors=watch(page)
  await page.goto((process.env.ORIGIN||origin)+'/navigation.html?theme=night&local'+(sparse?'&fixes=1':''))
  await page.waitForFunction(()=>window.trip&&document.body.classList.contains('ready'))
  const result=await page.evaluate(async sparse=>{
    const b=map.tiltshift,gl=map.getCanvas().getContext('webgl2'),ext=gl.getExtension('WEBGL_lose_context')
    if(!ext)return null
    const samples=[],problems=[]
    map.on('error',e=>problems.push(e.error.message))
    const next=()=>new Promise(requestAnimationFrame)
    const snapshot=()=>samples.push({
      city:b.city,route:!!map.getLayer('path')&&!!b.surface?.result,
      marker:!!b.pointer?.model,canvases:document.querySelectorAll('.tiltshift-labels').length,
      host:!!map.getLayer(b.id),mode:trip.mode,glError:gl.getError()
    })
    const waitForMotion=async from=>{
      const end=performance.now()+4500
      while(trip.position<=from&&performance.now()<end)await next()
      if(trip.position<=from)throw Error('Route position stalled')
    }
    snapshot()
    for(const playing of [true,false]){
      if(playing){
        trip.play()
        await waitForMotion(trip.position)
      }
      await next();await next()
      const loss=map.once('webglcontextlost')
      ext.loseContext()
      await loss
      const metres=trip.position
      await new Promise(r=>setTimeout(r,140))
      if(trip.position!==metres)throw Error('Route skipped ahead while hidden')
      const ready=map.once('style.load')
      ext.restoreContext()
      await ready
      if(playing)await waitForMotion(metres)
      else await new Promise(r=>setTimeout(r,sparse?1150:150))
      if((trip.position>metres)!==playing)throw Error('Replay lost play/pause intent')
      trip.stop()
      await b.whenIdle()
      snapshot()
    }
    map.remove()
    return {samples,problems,disposed:!b.pointer&&!b.anchors&&!b.map}
  },sparse)
  if(result){
    assert.deepEqual(result.problems,[])
    assert.equal(result.disposed,true)
    assert.equal(result.samples.length,3)
    for(const data of result.samples)assert.deepEqual(data,{
      city:'new-york',route:true,marker:true,canvases:1,host:true,mode:'follow',glError:0
    })
    console.log(family,sparse?'one-second fixes':'replay','restored marker, city and route after two WebGL context losses')
  }else console.log(family,'WEBGL_lose_context unavailable')
  assert.deepEqual(errors,[])
  await page.close()
}
