// An embedded scene can share files already requested by its page.
import assert from 'node:assert/strict'
import {session,watch} from '../engine.mjs'

await session(async(browser,origin,family)=>{
  const page=await browser.newPage({viewport:{width:390,height:844},hasTouch:true})
  const errors=watch(page),paths=[]
  page.on('request',req=>{
    const {pathname,search}=new URL(req.url())
    if(/\/(city\.json|terrain\.bkh|overview\.bka)$/.test(pathname))paths.push(pathname.split('/').pop()+search)
  })
  await page.route(origin+'/blank',route=>route.fulfill({contentType:'text/html',body:'<div id="map" style="height:540px"></div>'}))
  await page.goto(origin+'/blank')
  const result=await page.evaluate(async()=>{
    const {TiltshiftMap}=await import('/tiltshift.js')
    const root=location.origin+'/tiles/new-york/'
    const signals=new Set()
    const files=new Map(['city.json','terrain.bkh','overview.bka'].map(name=>[root+name,async signal=>{
      signals.add(signal)
      if(name!=='overview.bka')return fetch(root+name+'?earlier',{signal})
    }]))
    files.set(root+'elsewhere',()=>{throw Error('Wrong reader')})
    const map=new TiltshiftMap({container:'#map',place:'flatiron',initialFiles:files})
    await map.ready
    const first=await map.whenIdle()
    await map.setCity('new-york',{place:'flatiron'})
    const second=await map.whenIdle()
    map.destroy()
    return {first:first.groundTiles,second:second.groundTiles,left:[...files.keys()],signals:signals.size}
  })
  assert.ok(result.first>0&&result.second>0)
  assert.equal(result.signals,1)
  assert.deepEqual(result.left,[origin+'/tiles/new-york/elsewhere'])
  assert.deepEqual(paths.sort(),['city.json','city.json?earlier','overview.bka','overview.bka','terrain.bkh','terrain.bkh?earlier'])
  assert.deepEqual(errors,[])
  await page.close()
  console.log(family,'one-use initial scene files and fallback passed')
})
