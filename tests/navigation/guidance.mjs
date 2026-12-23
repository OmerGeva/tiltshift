// Read only the pointer's own small render target in tests. This catches a
// clipped silhouette even if the transparent MapLibre element is centred.
import assert from 'node:assert/strict'
import {session,watch} from '../engine.mjs'
import {live} from './live.mjs'
import {firstView} from './plan.mjs'

await session(async(browser,origin,family)=>{
  const page=await browser.newPage({viewport:{width:390,height:765},deviceScaleFactor:2,isMobile:true,hasTouch:true})
  const errors=watch(page)
  await page.goto((process.env.ORIGIN||origin)+'/navigation.html?local&from=124')
  await page.waitForFunction(()=>window.trip&&document.body.classList.contains('ready'))
  const mode=()=>page.evaluate(()=>trip.mode)
  const control=id=>page.locator('#'+id).click()
  const finish=()=>page.waitForFunction(()=>!trip.transitioning)
  const settle=()=>page.evaluate(()=>map.tiltshift.whenIdle())
  const footprints=(canopy=false)=>page.evaluate(async canopy=>{
    const b=map.tiltshift,gl=map.getCanvas().getContext('webgl2')
    const {tile,crop}=b.pointer.model,body=new Uint8Array(tile.w*tile.h*4)
    const mask=()=>{
      const prior=gl.getParameter(gl.READ_FRAMEBUFFER_BINDING)
      gl.bindFramebuffer(gl.READ_FRAMEBUFFER,tile.read)
      gl.readPixels(0,0,tile.w,tile.h,gl.RGBA,gl.UNSIGNED_BYTE,body)
      gl.bindFramebuffer(gl.READ_FRAMEBUFFER,prior)
      let x0=tile.w,x1=-1,y0=tile.h,y1=-1,n=0,green=0
      const scale=crop[2]*innerWidth/tile.w
      for(let i=0;i<tile.h;i++)for(let j=0;j<tile.w;j++){
        const k=4*(i*tile.w+j)
        if(body[k+3]<220)continue // Exclude the contact shadow and direction fan.
        x0=Math.min(x0,j);x1=Math.max(x1,j);y0=Math.min(y0,i);y1=Math.max(y1,i)
        green+=body[k+1];n++
      }
      const hidden=document.querySelector('.vehicle').style.visibility==='hidden'||!b.pointer.model.visible
      const [x,y]=b.project(trip.at(trip.position),.18)
      const slip=Math.hypot((1+crop[0])*innerWidth*.5-x,(1-crop[1])*innerHeight*.5-y)
      return {width:(x1-x0+1)*scale,height:(y1-y0+1)*scale,area:n*scale*scale,green:green/n,hidden,slip}
    }
    const samples=[]
    const distances=Array.from({length:41},(_,i)=>i/40*trip.length)
    // The view ray crosses the Flatiron roof just before the turn.
    for(let i=-36;i<=36;i+=2)distances.push(trip.junction+i)
    for(let i=54;i<=90;i+=2)distances.push(trip.junction+i)
    // A low canopy reaches over the route. The street is a constant
    // width here, so the opaque body should retain its full silhouette.
    const underTrees=Array.from({length:33},(_,i)=>trip.junction+211+i*.5)
    for(const m of canopy?underTrees:distances.sort((a,b)=>a-b)){
      samples.push(await new Promise(resolve=>{
        map.once('render',()=>resolve(mask()))
        trip.seek(m);map.triggerRepaint()
      }))
    }
    const range=key=>[Math.min(...samples.map(s=>s[key])),Math.max(...samples.map(s=>s[key]))]
    return {width:range('width'),height:range('height'),area:range('area'),slip:range('slip')[1],
      hidden:samples.filter(s=>s.hidden).length,green:samples.reduce((a,s)=>a+s.green,0)/samples.length,
      samples:samples.length,error:gl.getError()}
  },canopy)
  const checkCanopy=async()=>{
    const {area,hidden,error}=await footprints(true)
    assert.equal(hidden,0)
    assert.equal(error,0)
    assert.ok(area[0]>.93*area[1],`Clipped arrow under tree, area ${area}`)
  }
  const checks=[]
  for(const theme of ['day','night']){
    if(theme==='night'){
      await control('theme')
      await settle()
    }
    for(const state of ['follow','overview']){
      if(await mode()!==state){
        await control('overview')
        await finish()
        await settle()
      }
      assert.equal(await mode(),state)
      const s=await footprints()
      console.log(family,theme,state,s.samples,'positions',s.width.map(v=>v.toFixed(1)),'px')
      assert.equal(s.hidden,0)
      assert.equal(s.error,0)
      assert.ok(s.slip<.1,JSON.stringify(s))
      const wide=state==='overview'
      assert.ok(s.width[0]>(wide?13:12)&&s.width[1]<(wide?16:23),JSON.stringify(s))
      assert.ok(s.height[0]>(wide?13:11.5)&&s.height[1]<(wide?16:21),JSON.stringify(s))
      assert.ok(s.area[0]>(wide?150:95)&&s.area[1]<(wide?185:290),JSON.stringify(s))
      checks.push(s)
    }
  }
  assert.ok(checks[2].green>checks[0].green+10&&checks[3].green>checks[1].green+10)
  // Keep the camera still and move only the solid across the street
  // behind Flatiron. It should disappear completely and reappear intact.
  await page.evaluate(()=>trip.seek(trip.junction-97))
  await control('recenter')
  await finish()
  await settle()
  const visibility=await page.evaluate(async()=>{
    const {marker,model,follow}=map.tiltshift.pointer,states=[]
    follow.release()
    for(const d of [3,21,30,36,51,60]){
      // Keep the correct heading on the cross street while the camera
      // stays on Fifth Avenue. The long axis affects curb clearance.
      follow.update(trip.junction+d)
      await new Promise(resolve=>{map.once('render',resolve);map.triggerRepaint()})
      if(!model.visible||!model.onRoad)throw Error('Lost road-scale marker at '+d)
      states.push(marker.getElement().style.visibility!=='hidden')
    }
    follow.follow({duration:0})
    return states
  })
  assert.deepEqual(visibility,[true,false,false,false,true,true])
  await checkCanopy()
  await control('overview')
  await finish()
  await page.evaluate(()=>trip.seek(0))
  await settle()
  // Geographic centre interpolation used to swing the arrow off the
  // right edge, then hide it behind buildings for part of the rotation.
  for(const button of ['recenter','overview']){
    const samples=await page.evaluate(async button=>{
      const b=map.tiltshift,points=[]
      const read=()=>{
        const [x,y]=b.project(trip.at(0),.18)
        const hidden=document.querySelector('.vehicle').style.visibility==='hidden'
        points.push([x,y,hidden])
      }
      read()
      map.on('render',read)
      document.getElementById(button).click()
      while(trip.transitioning)await new Promise(requestAnimationFrame)
      await b.whenIdle()
      map.off('render',read)
      return points
    },button)
    assert.ok(samples.length>3)
    assert.ok(samples.every(([x,y,hidden])=>x>20&&x<370&&y>90&&y<640&&!hidden))
    const distance=([x,y],[u,v])=>Math.hypot(x-u,y-v)
    const length=samples.slice(1).reduce((sum,p,i)=>sum+distance(p,samples[i]),0)
    assert.ok(length<distance(samples[0],samples.at(-1))+4)
  }
  await page.evaluate(()=>trip.seek(trip.junction-124))
  await control('recenter')
  await finish()
  await control('play')
  const initial=await page.evaluate(()=>trip.position)
  await page.mouse.move(97,400)
  await page.mouse.down()
  await page.mouse.move(193,347,{steps:6})
  await page.waitForTimeout(225)
  await page.mouse.up()
  await page.waitForFunction(()=>trip.mode==='free'&&!map.isMoving())
  const free=await page.evaluate(()=>map.tiltshift.getView())
  await page.waitForFunction(d=>trip.position>d+5,initial)
  assert.deepEqual(await page.evaluate(()=>map.tiltshift.getView()),free)
  await control('recenter')
  await finish()
  assert.equal(await mode(),'follow')
  const [x,y]=await page.evaluate(()=>map.tiltshift.project(trip.at(trip.position)))
  assert.ok(x>120&&x<260&&y>400&&y<555)
  await control('overview')
  await page.waitForTimeout(100)
  await page.evaluate(()=>map.getCanvas().dispatchEvent(new WheelEvent('wheel',
    {clientX:200,clientY:390,deltaY:3,bubbles:true,cancelable:true,ctrlKey:true})))
  await page.waitForFunction(()=>trip.mode==='free'&&!map.isMoving())
  await control('play')
  await page.emulateMedia({reducedMotion:'reduce'})
  await control('overview')
  assert.ok(await page.evaluate(()=>map.getPitch()<=14&&trip.mode==='overview'))
  await page.setViewportSize({width:844,height:390})
  await page.waitForFunction(()=>map.getCanvas().clientWidth===844)
  await settle()
  assert.equal(await mode(),'overview')
  await control('recenter')
  assert.equal(await mode(),'follow')
  await page.evaluate(()=>trip.seek(trip.length))
  assert.equal(await page.locator('#distance').textContent(),'Arrived')
  // Block city detail, leaving only the bundled overview. Unlock the
  // controls on the first usable frame and accept input while loading.
  let unlock
  const wait=new Promise(resolve=>{unlock=resolve})
  await page.route('**/tiles/new-york/*/*.bkt',async route=>{
    await wait
    await route.continue()
  })
  try{
    await page.goto((process.env.ORIGIN||origin)+'/navigation.html?local&overview&from=22',
      {waitUntil:'domcontentloaded'})
    await page.waitForFunction(()=>window.trip&&document.body.classList.contains('interactive')&&map.tiltshift.getStats().pending>0)
    assert.equal(await mode(),'overview')
    assert.ok(await page.evaluate(()=>map.tiltshift.getStats().overview&&!document.body.classList.contains('ready')))
    await control('play')
    await page.waitForFunction(()=>trip.position>trip.junction-21)
    await control('play')
  }finally{
    unlock()
  }
  await settle()
  await page.setViewportSize({width:320,height:568})
  await page.goto((process.env.ORIGIN||origin)+'/navigation.html?local&pitch=0&from=-214')
  await page.waitForFunction(()=>window.trip&&document.body.classList.contains('ready'))
  assert.equal(await page.evaluate(()=>map.getPitch()),0)
  await checkCanopy()
  await live(page,process.env.ORIGIN||origin,family)
  assert.deepEqual(errors,[])
  await page.close()
  await firstView(browser,process.env.ORIGIN||origin,family)
})
