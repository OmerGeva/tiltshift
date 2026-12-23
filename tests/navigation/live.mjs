import assert from 'node:assert/strict'

// Keep the first frame usable with a completely stalled pavement feed.
// Then test a sparse route provider crossing the junction on the same map.
export async function live(page,origin,family){
  await page.emulateMedia({reducedMotion:'no-preference'})
  await page.setViewportSize({width:390,height:765})
  let open
  const gate=new Promise(resolve=>{open=resolve})
  const paint='**/tiles/new-york/paint/*.bkt'
  await page.route(paint,async r=>{await gate;await r.continue()})
  try{
    await page.goto(origin+'/navigation.html?local&fixes=1&from=124',{waitUntil:'domcontentloaded'})
    await page.waitForFunction(()=>window.trip&&document.body.classList.contains('interactive')&&map.tiltshift.getStats().groundTiles>0)
    await page.evaluate(()=>{
      const b=map.tiltshift,p=b.pointer
      const widths=window.widths=[p.style.maxWidth]
      function read(){
        widths.push(p.style.maxWidth)
        if(p.style.maxWidth===p.limit)map.off('render',read)
      }
      map.on('render',read)
    })
  }finally{open()}
  await page.waitForFunction(()=>document.body.classList.contains('ready'))
  await page.unroute(paint)
  const widths=await page.evaluate(()=>window.widths)
  assert.equal(widths[0],4.4)
  assert.equal(widths.at(-1),6.1)
  assert.ok(widths.some(w=>w>4.4&&w<6.1))
  assert.ok(widths.every((w,i)=>!i||w>=widths[i-1]))
  const result=await page.evaluate(async()=>{
    const {follow,marker,model}=map.tiltshift.pointer
    const from=trip.junction-15
    trip.seek(from)
    await map.tiltshift.whenIdle()
    let last=from,n=0,maxError=0,maxStep=0,hidden=0,backwards=0
    const read=()=>{
      if(trip.position===last)return
      const d=trip.position,fix=marker.getLngLat(),[lng,lat]=trip.at(d)
      maxError=Math.max(maxError,Math.abs(fix.lng-lng)*85000,Math.abs(fix.lat-lat)*111100,Math.abs(follow.position-d),
        Math.abs(marker.getRotation()-follow.route.bearingAt(d)))
      if(!model.onRoad||!model.visible||marker.getElement().style.visibility==='hidden')hidden++
      if(d<last)backwards++
      maxStep=Math.max(maxStep,d-last)
      last=d
      n++
    }
    map.on('render',read)
    trip.play()
    const start=performance.now()
    while(trip.position<from+21&&performance.now()-start<6500)await new Promise(requestAnimationFrame)
    trip.stop()
    map.off('render',read)
    const stop=trip.position
    await new Promise(r=>setTimeout(r,220))
    const held=stop===trip.position
    // Resume with a fresh local clock. Duplicate and old observations
    // cannot hijack the camera or move the vehicle past the next fix.
    follow.track(stop,{timestamp:50,speed:10}).track(stop+2,{timestamp:250,speed:10})
    follow.track(stop+200,{timestamp:100,speed:10})
    await new Promise(r=>setTimeout(r,460))
    return {n,hidden,backwards,maxStep,maxError,held,travel:stop-from,
      resumed:trip.position-stop,done:!follow.frame&&!follow.sampling}
  })
  console.log(family,'one-second fixes',result.n,'moving frames,',result.maxStep.toFixed(2),'m largest step')
  assert.ok(result.n>10&&result.travel>=21&&result.maxStep<5,JSON.stringify(result))
  assert.ok(result.maxError<1e-5&&result.held&&result.done,JSON.stringify(result))
  assert.equal(result.hidden,0)
  assert.equal(result.backwards,0)
  assert.equal(result.resumed,2)

  for(const [width,height] of [[844,390],[568,320],[874,292],[390,765]]){
    await page.setViewportSize({width,height})
    await page.waitForFunction(w=>map.getCanvas().clientWidth===w,width)
    // Landscape Safari with its tabs, bottom inset and display cutout.
    const bars=width===874?await page.addStyleTag({content:
      ':root{--left:76px;--right:76px;--bottom:60px} nav{bottom:32px}'}):undefined
    if(bars)await page.evaluate(()=>map.fire('resize'))
    for(const d of [-124,-56,0,40,79]){
      const state=await page.evaluate(async d=>{
        trip.seek(trip.junction+d)
        await map.tiltshift.whenIdle()
        const b=map.tiltshift,p=b.pointer
        const [x,y]=b.project(trip.at(trip.position),.18)
        const free=[...document.querySelectorAll('nav,section,.back')].every(el=>{
          const rect=el.getBoundingClientRect()
          return x<rect.left-14||x>rect.right+14||y<rect.top-14||y>rect.bottom+14
        })
        const gl=map.getCanvas().getContext('webgl2'),solid=p.model.model
        const bead=gl.getUniform(solid.id,solid.locations.bead)
        const [u,v]=b.project(trip.at(trip.position+55))
        const ahead=u>10&&u<innerWidth-10&&v>10&&v<innerHeight-10
        return {free,x,y,bead,ahead,road:p.model.onRoad,visible:p.model.visible&&p.marker.getElement().style.visibility!=='hidden'}
      },d)
      assert.ok(state.x>20&&state.x<width-20&&state.y>20&&state.y<height-20)
      assert.ok(state.free&&state.visible&&state.road,JSON.stringify({width,d,state}))
      if(bars)assert.ok(state.bead<.05&&state.ahead,JSON.stringify({width,d,state}))
    }
    if(bars)await bars.evaluate(el=>el.remove())
  }
  await page.emulateMedia({reducedMotion:'reduce'})
  const cleanup=await page.evaluate(()=>{
    const b=map.tiltshift,{marker,follow}=b.pointer
    follow.update(100).track(100,{timestamp:500}).track(110,{timestamp:600})
    const immediate=follow.position===110&&!follow.frame
    follow.destroy()
    follow.track(130,{timestamp:700})
    const restored=!b.pointer&&marker.getElement().style.filter===''
    marker.remove()
    return {immediate,restored,position:follow.position}
  })
  assert.ok(cleanup.immediate&&cleanup.restored&&cleanup.position===110,JSON.stringify(cleanup))
}
