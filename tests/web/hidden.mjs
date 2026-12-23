import assert from 'node:assert/strict'
import {session,watch} from '../engine.mjs'

// Automated tabs always count as visible. Hold frames back like a browser does
// in a background tab, while timers, workers and the network carry on.
function background(){
  const queue=new Map(),request=requestAnimationFrame.bind(window),cancel=cancelAnimationFrame.bind(window)
  let hidden=false,next=-1
  Object.defineProperty(document,'hidden',{configurable:true,get:()=>hidden})
  Object.defineProperty(document,'visibilityState',{configurable:true,get:()=>hidden?'hidden':'visible'})
  const held=new Map()
  window.requestAnimationFrame=fn=>{
    const id=next--
    const run=t=>{held.delete(id);if(hidden)queue.set(id,fn);else fn(t)}
    held.set(id,request(run))
    return id
  }
  window.cancelAnimationFrame=id=>{queue.delete(id);if(held.has(id))cancel(held.get(id));held.delete(id)}
  window.hide=on=>{
    hidden=on
    document.dispatchEvent(new Event('visibilitychange',{bubbles:true}))
    if(!on){const waiting=[...queue.values()];queue.clear();waiting.forEach(fn=>requestAnimationFrame(fn))}
  }
  window.draws=0
  for(const name of ['drawElements','drawElementsInstanced','drawArrays','drawArraysInstanced']){
    const draw=WebGL2RenderingContext.prototype[name]
    WebGL2RenderingContext.prototype[name]=function(...args){window.draws++;return draw.apply(this,args)}
  }
  // Labels have a canvas of their own.
  for(const name of ['clearRect','drawImage','fillText','strokeText']){
    const draw=CanvasRenderingContext2D.prototype[name]
    CanvasRenderingContext2D.prototype[name]=function(...args){window.draws++;return draw.apply(this,args)}
  }
}

await session(async(browser,origin)=>{
  const open=async path=>{
    // A window of its own keeps each page independent of the others.
    const page=await browser.newPage({viewport:{width:800,height:600}})
    const errors=watch(page)
    await page.addInitScript(background)
    await page.goto((process.env.ORIGIN||origin)+path)
    return {page,errors}
  }
  const away=async(page,read,ms=3500)=>{
    const draws=await page.evaluate(()=>{hide(true);return window.draws})
    const before=await page.evaluate(read)
    await page.waitForTimeout(ms)
    const after=await page.evaluate(read)
    assert.equal(await page.evaluate(()=>window.draws),draws,'Nothing is drawn')
    return [before,after]
  }

  async function feed(){
    const {page,errors}=await open('/navigation.html?local&fixes=1&from=124')
    await page.waitForFunction(()=>window.trip&&document.body.classList.contains('ready'))
    await page.evaluate(()=>trip.play())
    await page.waitForFunction(()=>trip.position>trip.junction-105)
    const [before,after]=await away(page,()=>trip.position)
    const back=await page.evaluate(async()=>{
      hide(false)
      await new Promise(done=>setTimeout(done,300))
      return trip.position
    })
    const resumed=await page.waitForFunction(from=>trip.position>from+15,back,{timeout:5000}).then(()=>true,()=>false)
    assert.deepEqual(errors,[])
    return {before,after,back,resumed}
  }

  async function ride(){
    const {page,errors}=await open('/map?local&place=roosevelt-tram')
    await page.waitForFunction(()=>window.map?.tiltshift?.city&&!map.isMoving())
    await page.evaluate(()=>map.tiltshift.whenIdle())
    await page.evaluate(()=>{
      const {tiltshift}=map,set=tiltshift.setTime
      tiltshift.setTime=function(t){window.rideTime=t;return set.call(this,t)}
    })
    // The map can deselect the tram on arrival, since its view looks at a cabin
    // high above the place. This test only concerns the ride itself.
    await page.evaluate(()=>{
      document.getElementById('place').value='roosevelt-tram'
      document.getElementById('ride').click()
    })
    await page.waitForFunction(()=>window.rideTime>1)
    const [before,after]=await away(page,()=>rideTime)
    const back=await page.evaluate(async()=>{
      hide(false)
      await new Promise(done=>setTimeout(done,300))
      return rideTime
    })
    const resumed=await page.waitForFunction(from=>rideTime>from+.5,back,{timeout:5000}).then(()=>true,()=>false)
    assert.deepEqual(errors,[])
    return {before,after,back,resumed}
  }

  async function lighthouse(){
    const {page,errors}=await open('/home/')
    await page.locator('#build').scrollIntoViewIfNeeded()
    const step=()=>[...document.querySelectorAll('#steps button')].findIndex(b=>b.getAttribute('aria-pressed')==='true')
    await page.waitForFunction(()=>document.querySelector('#steps button[aria-pressed=true]'))
    const [before,after]=await away(page,step)
    await page.evaluate(()=>hide(false))
    const resumed=await page.waitForFunction(from=>[...document.querySelectorAll('#steps button')]
      .findIndex(b=>b.getAttribute('aria-pressed')==='true')>from,after,{timeout:4000}).then(()=>true,()=>false)
    assert.deepEqual(errors,[])
    return {before,after,resumed}
  }

  async function pan(){
    const {page,errors}=await open('/map?local&place=flatiron')
    await page.waitForFunction(()=>window.map?.tiltshift?.city&&!map.isMoving())
    await page.evaluate(()=>map.tiltshift.whenIdle())
    // The same pan without a break shows where it should end.
    const end=await page.evaluate(async()=>{
      const from=map.getCenter()
      map.panBy([500,0],{duration:200,essential:true})
      await map.once('moveend')
      const {lng}=map.getCenter()
      map.jumpTo({center:from})
      await map.tiltshift.whenIdle()
      return lng
    })
    await page.evaluate(()=>new Promise(done=>{
      map.panBy([500,0],{duration:1500,essential:true})
      let frames=0
      // Leave right after a frame, with the label search still to come.
      map.on('render',function read(){if(++frames===12){map.off('render',read);done()}})
    }))
    const [before,after]=await away(page,()=>map.getCenter().lng,1200)
    const back=await page.evaluate(async()=>{
      const count=draws
      hide(false)
      await map.tiltshift.whenIdle()
      return {moving:map.isMoving(),drawn:draws>count,lng:map.getCenter().lng}
    })
    assert.deepEqual(errors,[])
    return {before,after,back,end}
  }

  const results=await Promise.allSettled([feed(),ride(),lighthouse(),pan()])
  const [a,b,c,d]=results.map(r=>{if(r.status==='rejected')console.error(r.reason);return r.value})
  console.log({feed:a,ride:b,lighthouse:c,pan:d})
  assert.ok(a&&b&&c&&d)
  // The marker may coast to the fix it already has, never to a new one.
  assert.equal(a.after,a.before,'The feed waits')
  assert.ok(a.back-a.before<16,'The marker continues from where it was')
  assert.ok(a.resumed)
  assert.equal(b.after,b.before)
  assert.ok(b.back-b.before<1,'The ride continues from where it was')
  assert.ok(b.resumed)
  assert.equal(c.after,c.before,'The lighthouse waits')
  assert.ok(c.resumed)
  assert.equal(d.after,d.before)
  assert.ok(d.back.drawn&&!d.back.moving&&d.before!==d.end&&Math.abs(d.back.lng-d.end)<1e-6,'The pan arrives')
})
