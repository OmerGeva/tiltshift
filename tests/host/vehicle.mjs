// Exercise model swaps on the moving marker, using only the public SDK.
import assert from 'node:assert/strict'
import {session,watch,webgpu} from '../engine.mjs'

await session(async(browser,origin,family)=>{
  const page=await browser.newPage({viewport:{width:720,height:460}})
  const errors=watch(page)
  await page.goto(origin+'/world.html?local&place=flatiron&hide')
  await page.waitForFunction(()=>window.map?.tiltshift)
  const result=await page.evaluate(async()=>{
    const {RouteFollower}=await import('./map.js')
    const {camera,at,direction}=await import('./navigation.js')
    const b=map.tiltshift
    const driver=new RouteFollower(map,camera)
    const marker=new lib.Marker({anchor:'center'}).setLngLat(at(0)).addTo(map)
    const el=marker.getElement()
    el.style.filter='grayscale(1)'
    const model=b.positionMarker(marker,{follow:driver,size:62,maxWidth:5.5})
    const track=metres=>{
      driver.update(metres)
      driver.release()
      map.jumpTo({center:at(metres),bearing:direction(metres)+10,zoom:20.2,pitch:46,elevation:1})
    }
    track(220)
    await b.whenIdle()
    const read=()=>new Promise(done=>{
      map.once('render',()=>{
        const canvas=map.getCanvas(),gl=canvas.getContext('webgl2')
        const pixels=new Uint8Array(110*110*4)
        gl.readPixels(305,175,110,110,gl.RGBA,gl.UNSIGNED_BYTE,pixels)
        let gold=0,pink=0,blue=0
        for(let k=0;k<pixels.length;k+=4){
          const r=pixels[k],g=pixels[k+1],b=pixels[k+2]
          if(r>145&&g>90&&b<65)gold++
          if(r>135&&g<70&&b>80)pink++
          if(b>190&&r<70&&g<200)blue++
        }
        done({gold,pink,blue,error:gl.getError()})
      })
      map.triggerRepaint()
    })
    model.update({model:'taxi'})
    const cab=await read()
    let rejected=false
    try{model.update({model:{parts:[]}})}catch(e){rejected=e instanceof RangeError}
    const kept=await read()
    track(231)
    await b.whenIdle()
    model.update({model:{parts:[{positions:[0,1,.5,-.5,-1,0,.5,-1,0],color:'#fc12cb',emissive:true}]}})
    const custom=await read()
    model.update({model:'arrow'})
    const arrow=await read()
    const distance=marker.getLngLat().distanceTo(lib.LngLat.convert(at(231)))
    driver.destroy()
    model.remove()
    const restored=el.style.filter
    marker.remove()
    const backend=b.backend
    map.remove()
    return {backend,cab,kept,custom,arrow,distance,rejected,restored}
  })
  console.log(family,result)
  assert.equal(result.backend,webgpu?'webgpu':'webgl2')
  assert.ok(result.cab.gold>350&&result.kept.gold>350&&result.rejected)
  assert.ok(result.custom.pink>300&&result.custom.gold<40)
  assert.ok(result.arrow.blue>200&&result.arrow.pink<30)
  assert.ok(result.distance<.1)
  assert.equal(result.restored,'grayscale(1)')
  for(const frame of [result.cab,result.kept,result.custom,result.arrow])assert.equal(frame.error,0)
  assert.deepEqual(errors,[])
})
