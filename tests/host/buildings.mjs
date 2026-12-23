import assert from 'node:assert/strict'
import {session,watch,webgpu} from '../engine.mjs'

await session(async(browser,origin,family)=>{
  const page=await browser.newPage({viewport:{width:900,height:560},reducedMotion:'reduce'})
  const errors=watch(page)
  await page.goto(origin+'/world.html?local&place=flatiron&hide')
  await page.waitForFunction(()=>window.map?.tiltshift)
  const result=await page.evaluate(async()=>{
    const b=map.tiltshift
    b.setLabels(false)
    await b.whenIdle()
    const model=b.buildingAt({x:450,y:280}),survey=b.buildingAt([180,330])
    const read=async()=>{
      await b.whenIdle()
      if(!map.loaded())await map.once('idle')
      return new Promise(resolve=>{
        map.once('render',()=>{
          const gl=map.getCanvas().getContext('webgl2')
          resolve([[450,280],[180,330],[422,454]].map(([x,y])=>{
            const pixel=new Uint8Array(4)
            gl.readPixels(x,559-y,1,1,gl.RGBA,gl.UNSIGNED_BYTE,pixel)
            return [...pixel.slice(0,3)]
          }))
        })
        map.triggerRepaint()
      })
    }
    const original=await read()
    const baseBytes=b.getStats().residentBytes
    const warm=b.highlightBuilding('flatiron',{color:'#ff2200'})
    const cold=b.highlightBuilding(survey,{color:'#10ff43'})
    const both=await read()
    const paintedBytes=b.getStats().residentBytes
    const later=b.highlightBuilding(model,{color:'#1710ff'})
    const override=await read()
    later.remove();later.remove();later.update({color:'#aaa'})
    const again=await read()
    const [lng,lat]=model.center
    const square=r=>[[lng-r,lat-r],[lng-r,lat+r],[lng+r,lat+r],[lng+r,lat-r]]
    const zone=b.highlightArea([square(.005),square(.00028)],{color:'#ff00ff',buildingOpacity:.8})
    const refused=[]
    for(const f of [
      ()=>warm.update({opacity:1.5}),()=>cold.update({color:'pink'}),()=>zone.update({buildingOpacity:-1}),
      ()=>b.highlightBuilding('missing-landmark'),()=>b.highlightBuilding([0,0]),
      ()=>b.popover({...model,center:[NaN,0]}),()=>b.highlightBuilding(null),
      ()=>b.popover(model,{color:'blue'}),()=>b.popover([0,90])
    ])try{f();refused.push(false)}catch(e){refused.push(e instanceof RangeError)}
    const top=await read()
    warm.remove();cold.remove()
    const cut=await read()
    zone.update({coordinates:square(.005),color:'#001aff'})
    const filled=await read()
    zone.remove()
    const clear=await read()
    const clearBytes=b.getStats().residentBytes
    return {baseBytes,paintedBytes,clearBytes,backend:b.backend,model,survey,miss:!!b.buildingAt([-1,120]),original,both,override,again,refused,top,cut,filled,clear}
  })
  const {backend,model,survey,miss,original,both,override,again,refused,top,cut,filled,clear}=result
  console.log(family,backend,{original,both,override,top,cut,filled,clear})
  assert.equal(backend,webgpu?'webgpu':'webgl2')
  assert.ok(result.paintedBytes>result.baseBytes)
  assert.equal(result.clearBytes,result.baseBytes,'clearing the last selection releases its buffer')
  assert.equal(model.id,'flatiron')
  assert.ok(survey.height>10&&!survey.id&&!miss)
  assert.ok(both[0][0]>both[0][2]+100&&both[1][1]>both[1][0]+100)
  assert.deepEqual(both[2],original[2],'pedestrian plaza stays unpainted')
  assert.ok(override[0][2]>override[0][0]+80)
  assert.deepEqual(again,both)
  assert.ok(refused.every(Boolean))
  assert.deepEqual(top.slice(0,2),both.slice(0,2))
  assert.deepEqual(cut[0],original[0])
  assert.ok(cut[1][0]>cut[1][1]+85&&cut[1][2]>cut[1][1]+85)
  assert.ok(filled[0][2]>filled[0][0]+80)
  assert.deepEqual(clear,original)
  const card=page.getByRole('group',{name:'Flatiron Building'})
  // An initial, programmatic card can be dismissed on the first click off a building.
  const empty=await page.evaluate(async()=>{
    const b=map.tiltshift
    b.popover('flatiron')
    b.inspectBuildings(()=>false)
    await b.whenIdle()
    for(let y=500;y>350;y-=10)for(let x=50;x<850;x+=10)
      if(!b.buildingAt([x,y])&&document.elementFromPoint(x,y)===map.getCanvas())return [x,y]
  })
  assert.ok(empty)
  await card.waitFor({state:'visible'})
  await page.mouse.click(450,280)
  assert.equal(await card.count(),1,'a filtered hit leaves the current card alone')
  await page.mouse.click(...empty)
  await card.waitFor({state:'detached'})
  await page.evaluate(()=>{window.stopInspect=map.tiltshift.inspectBuildings()})
  await page.mouse.click(450,280)
  await card.waitFor({state:'visible'})
  assert.match(await card.textContent(),/94 m/)
  const anchor=()=>page.evaluate(()=>{
    const b=map.tiltshift,box=document.querySelector('.tiltshift-popover').getBoundingClientRect()
    const m=b.buildingAt([450,280])
    return {x:box.x,y:box.y,expected:m&&b.project(m.center,m.height)}
  })
  const initial=await anchor()
  assert.ok(Math.abs(initial.x-initial.expected[0])<1&&Math.abs(initial.y-initial.expected[1])<1)
  await page.evaluate(async()=>{
    map.jumpTo({center:[-73.98965,40.7411],zoom:16.97,bearing:-100,pitch:54,elevation:42})
    await map.tiltshift.whenIdle()
  })
  const moved=await anchor()
  assert.ok(Math.abs(moved.y-initial.y)>40)
  await page.setViewportSize({width:375,height:620})
  await page.waitForFunction(()=>map.getCanvas().width===375)
  const box=await card.boundingBox()
  assert.ok(box.x>=0&&box.y>=0&&box.x+box.width<=375&&box.y+box.height<620)
  await card.getByRole('button').focus()
  await page.keyboard.press('Escape')
  await card.waitFor({state:'detached'})
  const content=await page.evaluate(async()=>{
    const b=map.tiltshift
    window.stopInspect()
    const node=document.createElement('strong')
    node.textContent='A live node'
    const old=b.popover('flatiron')
    const current=b.popover('flatiron',{title:'<img src=x>',content:node})
    old.remove()
    current.update({description:'Updated',color:'#0767ee',highlight:false})
    await b.whenIdle()
    return [current.element.textContent,!!current.element.querySelector('img'),node.isConnected,old.element.isConnected]
  })
  assert.deepEqual(content,['<img src=x>Updated×A live node',false,true,false])
  await page.getByRole('button',{name:'Close popover'}).click()
  assert.equal(await page.locator('.tiltshift-popover').count(),0)
  await page.evaluate(()=>{
    const b=map.tiltshift
    b.inspectBuildings()
    b.popover('flatiron')
    map.removeLayer(b.id)
  })
  assert.equal(await page.locator('.tiltshift-popover').count(),0)
  await page.evaluate(()=>map.remove())
  assert.deepEqual(errors,[])
})
