import assert from 'node:assert/strict'
import {watch} from '../engine.mjs'

// The route should appear before the map engine can run, at the same screen
// point. Simulate a phone rotating in the middle of that download.
export async function firstView(browser,origin,family){
  for(const [query,rotate] of [['theme=night&from=124',true],['from=56&overview',false],['from=-79&pitch=0',false]]){
    // WebKit can serve a modulepreload from a previous page even with a
    // route handler installed. Give each cold start its own network cache.
    const page=await browser.newPage({viewport:{width:390,height:765},deviceScaleFactor:2,isMobile:true,hasTouch:true})
    const errors=watch(page)
    try{
      await handoff(page,origin,family,query,rotate)
      assert.deepEqual(errors,[])
    }finally{await page.close()}
  }
  // Start each outage on a cold page, away from the earlier preload cache.
  for(const outage of ['module','catalog']){
    const cold=await browser.newPage({viewport:{width:390,height:765},isMobile:true,hasTouch:true})
    try{await retry3D(cold,origin,outage)}finally{await cold.close()}
  }
}

async function handoff(page,origin,family,query,rotate){
  await page.emulateMedia({reducedMotion:rotate?'no-preference':'reduce'})
  let unblock
  const gate=new Promise(resolve=>{unblock=resolve})
  const resources=['**/maplibre-gl.mjs','**/maplibre-gl.css']
  const hold=async r=>{await gate;await r.continue()}
  for(const url of resources)await page.route(url,hold)
  let prior
  try{
    // Verify that both downloads actually started before checking the frame.
    await Promise.all([
      ...resources.map(url=>page.waitForRequest(url)),
      page.goto(origin+'/navigation.html?local&'+query,{waitUntil:'commit'})
    ])
    await page.waitForFunction(()=>document.body?.classList.contains('planned'))
    if(rotate){
      await page.addStyleTag({content:':root{--left:76px;--right:76px;--bottom:60px} nav{bottom:32px}'})
      await page.setViewportSize({width:874,height:292})
      await page.waitForFunction(()=>document.querySelector('#plan canvas').width===1748)
    }
    prior=await page.evaluate(()=>{
      const canvas=document.querySelector('#plan canvas'),ctx=canvas.getContext('2d')
      const {e,f}=ctx.getTransform(),color=ctx.getImageData(Math.round(e),Math.round(f),1,1).data
      const ratio=canvas.width/innerWidth,x=e/ratio,y=f/ratio
      const clear=[...document.querySelectorAll('section,.back,#plan span,#plan small')].every(el=>{
        const r=el.getBoundingClientRect()
        return x<r.left-16||x>r.right+16||y<r.top-16||y>r.bottom+16
      })
      return {x,y,clear,blue:color[2]>color[0]+70&&color[3]===255,
        map:!!window.map?.tiltshift,distance:document.querySelector('#distance').innerText,
        night:document.body.classList.contains('night')}
    })
    assert.ok(!prior.map&&prior.blue&&prior.clear,JSON.stringify(prior))
    assert.equal(prior.night,query.includes('night'))
  }finally{unblock()}
  await page.waitForFunction(()=>window.trip&&document.body.classList.contains('ready')&&!document.getElementById('plan'))
  const next=await page.evaluate(()=>({
    point:map.tiltshift.project(trip.at(trip.position),.18),
    distance:document.querySelector('#distance').innerText
  }))
  const slip=Math.hypot(next.point[0]-prior.x,next.point[1]-prior.y)
  console.log(family,'first view',query,slip.toFixed(2),'px to surveyed ground')
  assert.ok(slip<2,JSON.stringify({prior,next}))
  assert.equal(next.distance,prior.distance)
}

async function retry3D(page,origin,outage){
  const errors=[]
  page.on('pageerror',e=>errors.push(e.message))
  if(outage==='module'){
    await page.route('**/map.js',r=>r.fulfill({contentType:'text/javascript',
      body:"throw Error('simulated 3D import failure')"}))
  }else{
    await page.route('**/tiles/catalog.json',r=>r.abort('connectionreset'))
  }
  const url=origin+'/navigation.html?local=1&theme=night&from=56'
  await page.goto(url,{waitUntil:'domcontentloaded'})
  const retry=page.getByRole('button',{name:'Retry 3D'})
  await retry.waitFor({timeout:10000})
  assert.ok(await page.locator('#plan canvas').isVisible())
  assert.equal(await page.locator('#distance').textContent(),'180 ft')
  await page.setViewportSize({width:874,height:292})
  await page.waitForFunction(()=>document.querySelector('#plan canvas').width===874*Math.min(2,devicePixelRatio))
  assert.ok((await retry.boundingBox()).x<280)
  await page.unrouteAll()
  await retry.click()
  await page.waitForFunction(()=>window.trip&&document.body.classList.contains('interactive')&&!document.getElementById('plan'))
  assert.equal(page.url(),url)
  assert.ok(await page.evaluate(()=>document.body.classList.contains('night')))
  assert.equal(await page.locator('#distance').textContent(),'180 ft')
  assert.deepEqual(errors,[])
}
