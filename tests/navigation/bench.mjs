import {session,watch} from '../engine.mjs'
import assert from 'node:assert/strict'

// Run separately from other GPU work. Throttle a cold browser, not the CPU.
// Capture consecutive frames with a new position, excluding the initial hold.
const {THEME,ORIGIN,BPS='500000',RTT='80',FIXES='1',MS='11000'}=process.env
assert.ok(+MS>=3000,'Sample at least three seconds to include a moving fix')
await session(async(browser,origin,family)=>{
  for(const theme of THEME?[THEME]:['day','night']){
    const page=await browser.newPage({viewport:{width:390,height:765},deviceScaleFactor:3,isMobile:true,hasTouch:true})
    const errors=watch(page)
    page.setDefaultTimeout(90000)
    const site=new URL(ORIGIN||origin).origin
    const remote=new Set()
    page.on('request',r=>{if(r.url().startsWith('http')&&!r.url().startsWith(site+'/'))remote.add(r.url())})
    const throttle=family==='chromium'
    if(throttle){
      const session=await page.context().newCDPSession(page)
      await session.send('Network.enable')
      await session.send('Network.setCacheDisabled',{cacheDisabled:true})
      await session.send('Network.emulateNetworkConditions',
        {offline:false,latency:+RTT,downloadThroughput:+BPS,uploadThroughput:187500,connectionType:'cellular4g'})
    }
    await page.addInitScript(()=>{
      performance.setResourceTimingBufferSize(2000)
      const measure=()=>{
        const b=window.map?.tiltshift,stats=b?.getStats()
        if(!window.planAt&&document.body?.classList.contains('planned'))window.planAt=performance.now()
        if(!window.readyAt&&stats?.frames&&document.body.classList.contains('interactive')){
          window.readyAt=performance.now()
        }else if(!window.readyAt)requestAnimationFrame(measure)
      }
      requestAnimationFrame(measure)
    })
    await page.goto(site+'/navigation.html?theme='+theme+'&from=58&fixes='+FIXES+'&play',{waitUntil:'domcontentloaded'})
    await page.waitForFunction(()=>window.readyAt)
    const result=await page.evaluate(async ms=>{
      const b=map.tiltshift,start=trip.position,frames=[]
      let old=start,hidden=0,missing=0,slip=0,reverse=0
      const read=()=>{
        if(trip.position===old)return
        const p=b.pointer
        if(!p.model.visible||p.marker.getElement().style.visibility==='hidden')hidden++
        if(!b.getStats().groundTiles&&!b.getStats().overview)missing++
        if(old>trip.position)reverse++
        const [x,y]=b.project(trip.at(trip.position),.18)
        const crop=p.model.crop
        slip=Math.max(slip,Math.hypot((crop[0]+1)*innerWidth/2-x,(1-crop[1])*innerHeight/2-y))
        old=trip.position
        frames.push(performance.now())
      }
      map.on('render',read)
      await new Promise(resolve=>setTimeout(resolve,ms))
      trip.stop()
      map.off('render',read)
      await b.whenIdle()
      const stats=b.getStats()
      const assets=[...performance.getEntriesByType('navigation'),...performance.getEntriesByType('resource')]
      const transfer=filter=>assets.reduce((total,r)=>total+(r.name.startsWith(location.origin+'/')&&filter(r)?r.transferSize:0),0)
      if(frames.length<2)throw Error('No movement during the sampling interval')
      const elapsed=frames.at(-1)-frames[0]
      const intervals=frames.slice(1).map((t,i)=>t-frames[i]).sort((a,b)=>a-b)
      const pct=q=>+intervals[Math.floor((intervals.length-1)*q)].toFixed(1)
      return {plan:Math.round(window.planAt),planBytes:transfer(r=>r.responseEnd<=window.planAt),ui:Math.round(window.readyAt),firstBytes:transfer(r=>r.responseEnd<=window.readyAt),
        fullBytes:transfer(()=>true),paintBytes:transfer(r=>r.name.includes('/paint/')),models:stats.modelBytes,
        binary:stats.bytes,frames:frames.length,elapsed:Math.round(elapsed),distance:+(trip.position-start).toFixed(2),
        movingFps:+(intervals.length*1000/elapsed).toFixed(2),p50:pct(.5),p95:pct(.95),max:pct(1),over33:intervals.filter(g=>g>33.5).length,
        hidden,missing,reverse,slip,gl:map.getCanvas().getContext('webgl2').getError()}
    },+MS)
    const network=throttle?{bytesPerSecond:+BPS,rtt:+RTT}:null
    console.log(JSON.stringify({theme,family,fixes:FIXES,network,...result,remote:remote.size,errors:errors.slice(0,4)}))
    assert.ok(result.plan<=result.ui&&result.distance>0)
    assert.ok(!result.hidden&&!result.missing&&!result.reverse&&result.slip<.1&&!result.gl)
    assert.deepEqual(errors,[])
    await page.close()
  }
})
