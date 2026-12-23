import assert from 'node:assert/strict'
import {session,watch,webgpu} from '../engine.mjs'

await session(async(browser,origin,family)=>{
  const page=await browser.newPage({viewport:{width:800,height:560}})
  const errors=watch(page)
  await page.goto(origin+'/world.html?local&hide&place=flatiron')
  await page.waitForFunction(()=>window.map?.tiltshift)
  const result=await page.evaluate(async webgpu=>{
    const b=map.tiltshift,trip=await import('./navigation.js')
    const center=trip.at(231)
    map.jumpTo({center,pitch:0,zoom:19.1,bearing:0,elevation:0})
    const shifted=(x,y)=>[center[0]+x/84466,center[1]+y/111049]
    const square=r=>[shifted(-r,-r),shifted(-r,r),shifted(r,r),shifted(r,-r)]
    const trace=[shifted(-14,0),shifted(0,0),shifted(14,0)]
    const read=async(points)=>{
      await b.whenIdle()
      if(!map.loaded())await map.once('idle')
      return new Promise(resolve=>{
        map.once('render',()=>{
          const gl=map.getCanvas().getContext('webgl2')
          const pixels=points.map(ll=>{
            const [x,y]=b.project(ll,.2)
            const pixel=new Uint8Array(4)
            gl.readPixels(Math.round(x),559-Math.round(y),1,1,gl.RGBA,gl.UNSIGNED_BYTE,pixel)
            return [...pixel.slice(0,3)]
          })
          resolve(pixels)
        })
        map.triggerRepaint()
      })
    }
    const blank=await read([center])
    const start=map.getLayersOrder()
    const colors=['#ff0011','#2200ff']
    const route=b.addPolyline(trace,{width:10,color:colors})
    const gradient=await read([trace[0],center,trace[2]])
    route.update({progress:.5,remainingColor:'#00ff28'})
    const progress=await read([shifted(-8,0),shifted(8,0)])
    const area=b.highlightArea([square(25),square(5)],{color:'#ff00ff',opacity:.8,outlineWidth:0})
    route.update({color:'#0044ff',progress:1,coordinates:[shifted(-14,4),shifted(14,4)]})
    const layered=await read([center,shifted(0,4),shifted(0,9)])
    const refused=[]
    for(const run of [
      ()=>b.addPolyline([[0,2],[0,2]]),()=>b.highlightArea([[0,0],[1,1],[2,2]]),
      ()=>route.update({coordinates:[[22,120],[0,3]]}),()=>route.update({color:[]}),
      ()=>route.update({width:Infinity}),()=>area.update({color:'oops'}),()=>area.update({opacity:-1})
    ]){
      try{run();refused.push(false)}catch(e){refused.push(e instanceof RangeError)}
    }
    const stayed=await read([center,shifted(0,4),shifted(0,9)])
    area.update({coordinates:square(29),color:'#00FFFF',opacity:.9})
    const filled=await read([center])
    const gl=map.getCanvas().getContext('webgl2')
    const ext=!webgpu&&gl.getExtension('WEBGL_lose_context')
    let restored
    if(ext){
      const lost=map.once('webglcontextlost')
      ext.loseContext()
      await lost
      await new Promise(r=>setTimeout(r,140))
      const back=map.once('style.load')
      ext.restoreContext()
      await back
      restored=await read([center,shifted(0,4)])
    }
    map.addSource('mine',{type:'geojson',data:trip.route})
    map.addLayer({id:'mine',type:'line',source:'mine'})
    b.drape('mine')
    route.remove();route.remove()
    route.update({color:'#fff'})
    const order=map.getLayersOrder()
    area.remove();area.remove()
    const native=map.getLayersOrder()
    b.drape([])
    map.removeLayer('mine');map.removeSource('mine')
    const clean=map.getLayersOrder()
    const live=b.highlightArea(square(5))
    map.removeLayer(b.id)
    const detached=map.getLayersOrder()
    live.remove()
    map.remove()
    return {blank,gradient,progress,layered,refused,stayed,filled,restored,order,native,start,clean,detached}
  },webgpu)
  const {blank,gradient,progress,layered,refused,stayed,filled,restored,order,native,start,clean,detached}=result
  console.log(family,{blank,gradient,progress,layered,filled,restored})
  assert.ok(gradient[0][0]>200&&gradient[2][2]>200&&gradient[1][0]>90&&gradient[1][2]>90)
  assert.ok(progress[1][1]>200&&progress[0][1]<50)
  assert.ok(layered[0].every((v,i)=>Math.abs(v-blank[0][i])<5))
  assert.ok(layered[1][2]>200&&layered[1][0]<60)
  assert.ok(layered[2][0]>190&&layered[2][2]>190&&layered[2][1]<70)
  assert.ok(refused.every(Boolean))
  assert.deepEqual(stayed,layered)
  assert.ok(filled[0][0]<50&&filled[0][1]>200&&filled[0][2]>200)
  if(restored)assert.ok(restored[0][1]>200&&restored[1][2]>200&&restored[1][0]<60)
  for(const ids of [order,native]){
    assert.ok(ids.indexOf('tiltshift-ink-start')<ids.indexOf('mine')&&ids.indexOf('mine')<ids.indexOf('tiltshift-ink-end'))
  }
  assert.deepEqual(clean,start)
  assert.deepEqual(detached,start.filter(id=>id!=='tiltshift'))
  assert.deepEqual(errors,[])
})
