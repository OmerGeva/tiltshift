import assert from 'node:assert/strict'
import {session,watch} from '../engine.mjs'

await session(async(browser,origin,family)=>{
  const page=await browser.newPage({viewport:{width:390,height:844},deviceScaleFactor:2,isMobile:true,hasTouch:true})
  const errors=watch(page)
  const open=async path=>{
    await page.goto((process.env.ORIGIN||origin)+path)
    await page.waitForFunction(()=>!!(window.map?.tiltshift?.city||window.map?.city))
    await page.evaluate(async()=>{
      const b=map.tiltshift||map
      await b.whenIdle()
      window.current=()=>b.getView()
      window.wheel=async(x,y,count,delta,ctrl=true)=>{
        const el=map.tiltshift?map.getCanvas():map.canvas
        const done=new Promise((resolve,reject)=>{
          const timeout=setTimeout(()=>reject(Error('gesture never settled')),3500)
          const off=map.on('moveend',()=>{
            typeof off==='function'?off():off.unsubscribe()
            clearTimeout(timeout)
            resolve()
          })
        })
        for(let i=0;i<count;i++){
          el.dispatchEvent(new WheelEvent('wheel',{clientX:x,clientY:y,deltaY:delta,
            ctrlKey:ctrl,cancelable:true,bubbles:true}))
          await new Promise(requestAnimationFrame)
        }
        await done
        await b.whenIdle()
      }
    })
  }
  for(const [path,scene] of [['/world.html?local&view=-73.975,40.76,14,36,32,0',false],
      ['/render.html?quality=auto&place=flatiron',true]]){
    await open(path)
    const result=await page.evaluate(async scene=>{
      if(scene)map.jumpTo({center:[-73.975,40.76],altitude:0,zoom:14,pitch:36,bearing:32})
      else map.setPadding({left:52,top:43,bottom:91,right:12})
      const b=map.tiltshift||map
      await b.whenIdle()
      const p=[131,310],ll=map.unproject(p)
      let slip=0
      map.on('move',()=>{
        const point=map.project(ll)
        slip=Math.max(slip,Math.hypot((scene?point[0]:point.x)-p[0],(scene?point[1]:point.y)-p[1]))
      })
      const start=current()
      await wheel(...p,18,-3.5)
      const close=current()
      await wheel(...p,18,3.5)
      return {start,close,end:current(),slip}
    },scene)
    assert.ok(result.close.pitch>result.start.pitch+2)
    assert.ok(Math.abs(result.end.pitch-result.start.pitch)<.05)
    assert.ok(Math.abs(result.end.zoom-result.start.zoom)<.01)
    assert.ok(result.slip<.15,JSON.stringify(result))
    console.log(family,scene?'scene':'map','wheel drift',result.slip)
  }

  // Measure projections on the actual rendered model, not on the road
  // hundreds of metres behind the roof. Include separate wheel bursts.
  for(const place of ['edge','flatiron','200-clarendon','fenway-park']){
    await open('/world.html?local&place='+place)
    const result=await page.evaluate(async()=>{
      const b=map.tiltshift,c=b.camera,p=[195,422]
      const h=b.zoomAnchor(p)?.height??0
      const z=c.target[2]+h,k=h/(c.eye[2]-c.target[2])
      const [x,y]=c.framing.scale.map((scale,i)=>c.target[i]+k*(c.eye[i]-c.target[i])/scale)
      let worst=0
      map.on('render',()=>{
        const a=b.camera.matrix,d=a[3]*x+a[7]*y+a[11]*z+a[15]
        worst=Math.max(worst,Math.hypot((a[0]*x+a[4]*y+a[8]*z+a[12])*p[0]/d,
          (a[1]*x+a[5]*y+a[9]*z+a[13])*p[1]/d))
      })
      const start=current()
      for(const d of [-1,1,1,-1])await wheel(...p,18,d*4.25)
      return {h,worst,zoom:current().zoom-start.zoom,pitch:current().pitch-start.pitch}
    })
    console.log(family,place,result)
    if(place==='edge')assert.ok(result.h>250)
    assert.ok(result.worst<.1)
    assert.ok(Math.abs(result.zoom)<.002&&Math.abs(result.pitch)<.01)
  }

  // Low blocks. Over a tower the roof stays under the fingers instead.
  await open('/world.html?local&view=-73.99,40.725,14,36,32,0')
  if(family==='chromium'){
    const input=await page.context().newCDPSession(page)
    const touch=(type,points)=>input.send('Input.dispatchTouchEvent',
      {type,touchPoints:points.map(([x,y],id)=>({x,y,id}))})
    const pair=async(spread,dx,dy)=>{
      const points=i=>[[81+i*(dx-spread),310+i*dy],[181+i*(dx+spread),310+i*dy]]
      await touch('touchStart',points(0))
      for(let i=1;i<=12;i++){
        await touch('touchMove',points(i))
        await page.evaluate(()=>new Promise(requestAnimationFrame))
      }
      await page.waitForTimeout(220)
      await touch('touchEnd',[])
      await page.waitForFunction(()=>!map.isMoving())
    }
    const ll=await page.evaluate(()=>map.unproject([131,310]).toArray())
    await pair(4,1,2)
    const {v,screen}=await page.evaluate(ll=>({v:current(),screen:[map.project(ll).x,map.project(ll).y]}),ll)
    assert.ok(v.zoom>14.91&&v.pitch>42)
    assert.ok(Math.hypot(screen[0]-143,screen[1]-334)<.5,JSON.stringify(screen))
    await pair(0,0,-3)
    const tilt=await page.evaluate(()=>current())
    assert.ok(Math.abs(v.zoom-tilt.zoom)<.01&&tilt.pitch>v.pitch+8)

    // Repeat over a high facade, where the host's ground zoom differs
    // from the zoom on the subject held between the fingers.
    await open('/world.html?local&view=-73.975,40.76,14,36,32,0')
    const height=await page.evaluate(()=>{
      window.facade=map.tiltshift.zoomAnchor([131,310])
      return facade?.height
    })
    assert.ok(height>1)
    await pair(4,1,2)
    const drift=await page.evaluate(()=>{
      const v=current()
      // 100 px between the fingers at first, 196 px after twelve steps.
      const target=facade.at([143,334],v,facade.opticalZoom+Math.log2(196/100),v.altitude)
      const a=map.project(v.center),b=map.project(target.center)
      return {pitch:v.pitch,zoom:Math.abs(target.zoom-v.zoom),pixels:Math.hypot(a.x-b.x,a.y-b.y)}
    })
    console.log(family,'pinch on facade',drift)
    assert.ok(drift.pitch>42&&drift.zoom<.01&&drift.pixels<.5,JSON.stringify(drift))
  }
  await page.emulateMedia({reducedMotion:'reduce'})
  const reduced=await page.evaluate(async()=>{
    const before=current()
    await wheel(123,301,8,9,false)
    return [before,current()]
  })
  assert.equal(reduced[0].pitch,reduced[1].pitch)
  assert.ok(reduced[1].zoom<reduced[0].zoom)
  assert.deepEqual(errors,[])
  await page.close()
})
