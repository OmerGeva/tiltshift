// CHANNEL=chrome node tests/integration/first-touch.mjs
// A cold phone viewport on Chromium, with a real browser touch sequence as
// soon as the explorer opens. Count preview presentations, not animation
// callbacks or the frame rate of a map that has already finished loading.
import assert from 'node:assert/strict'
import {setTimeout as wait} from 'node:timers/promises'
import {session,watch} from '../engine.mjs'

const {ORIGIN,QUERY='local',BPS='500000',RTT='80',CPU='1',RUNS='1'}=process.env
await session(async(browser,origin,family)=>{
  assert.equal(family,'chromium','This benchmark uses Chrome DevTools touch and network emulation.')
  for(let i=0;i<+RUNS;i++){
    const page=await browser.newPage({viewport:{width:390,height:844},deviceScaleFactor:3,isMobile:true,hasTouch:true})
    const errors=watch(page)
    const session=await page.context().newCDPSession(page)
    await session.send('Network.enable')
    if(+BPS)await session.send('Network.emulateNetworkConditions',{offline:false,latency:+RTT,
      downloadThroughput:+BPS,uploadThroughput:187500,connectionType:'cellular4g'})
    if(+CPU>1)await session.send('Emulation.setCPUThrottlingRate',{rate:+CPU})
    await page.addInitScript(()=>{
      const track=window.track={presents:[],moves:0}
      performance.setResourceTimingBufferSize(2000)
      // The preview resolves its final full-screen pass into the default
      // framebuffer. Track bindings in JS to avoid a synchronous GPU query.
      const gl=WebGL2RenderingContext.prototype,offscreen=new WeakSet()
      const bind=gl.bindFramebuffer,draw=gl.drawArrays
      gl.bindFramebuffer=function(target,buffer){
        if(target!==this.READ_FRAMEBUFFER){
          if(buffer)offscreen.add(this)
          else offscreen.delete(this)
        }
        return bind.apply(this,arguments)
      }
      gl.drawArrays=function(mode,start,count){
        const result=draw.apply(this,arguments)
        if(count===3&&!offscreen.has(this)&&this.canvas.getAttribute?.('role')==='application')
          track.presents.push(performance.now())
        return result
      }
      addEventListener('pointerdown',e=>{
        if(e.pointerType==='touch'&&e.target.getAttribute('role')==='application')track.down=performance.now()
      },true)
      addEventListener('pointermove',e=>{if(e.pointerType==='touch')track.moves++},true)
      addEventListener('pointerup',()=>track.up=performance.now(),true)
      const tick=()=>{
        if(document.getElementById('status')?.hidden&&document.querySelector('#map canvas[role=application]'))
          track.first??=performance.now()
        if(window.map?.tiltshift)track.host=performance.now()
        else requestAnimationFrame(tick)
      }
      requestAnimationFrame(tick)
    })
    await page.goto((ORIGIN||origin)+'/map?'+QUERY,{waitUntil:'commit'})
    await page.waitForFunction(()=>window.track?.first,null,{timeout:60000})
    const touch=(type,x,y)=>session.send('Input.dispatchTouchEvent',{
      type,touchPoints:type==='touchEnd'?[]:[{x,y,id:1,force:.7}]})
    await touch('touchStart',145,520)
    const start=performance.now(),duration=1800,samples=216
    // Sample a continuous swipe at 120 Hz. Waiting for an acknowledgement
    // after every move can skip a refresh even on an idle device. Bound
    // outstanding moves and skip late samples so they never build up.
    const pending=new Set()
    let submitted=0,inputError
    for(let step=1;step<=samples;){
      await wait(Math.max(0,start+step*duration/samples-performance.now()))
      const fraction=step/samples
      if(pending.size<5){
        const move=touch('touchMove',145+95*fraction+32*Math.sin(fraction*6.28),520-200*fraction)
          .catch(error=>{inputError=error})
        pending.add(move)
        move.then(()=>pending.delete(move))
        submitted++
      }
      step=Math.max(step+1,Math.ceil((performance.now()-start)*samples/duration))
    }
    await Promise.all(pending)
    if(inputError)throw inputError
    await touch('touchEnd')
    await page.waitForFunction(()=>window.track?.host&&map.tiltshift.getStats().groundTiles,null,{timeout:90000})
    const summary=await page.evaluate(async()=>{
      const {first,down,up,moves,host,presents}=window.track
      const drawn=presents.filter(t=>t>down&&t<=up)
      const gaps=[...drawn,up].map((t,i)=>t-(drawn[i-1]??down)).sort((a,b)=>a-b)
      const assets=[...performance.getEntriesByType('navigation'),...performance.getEntriesByType('resource')]
      const complete=assets.filter(a=>a.responseEnd&&a.responseEnd<=first)
      const stats=await map.tiltshift.whenIdle()
      return {first:Math.round(first),host:Math.round(host),down:Math.round(down),up:Math.round(up),moves,
        sameOriginBytesAtFirst:complete.filter(r=>new URL(r.name).origin===location.origin)
          .reduce((bytes,r)=>bytes+r.encodedBodySize,0),
        frames:drawn.length,fps:+(drawn.length*1000/(up-down)).toFixed(1),
        p95:+gaps[Math.floor(gaps.length*.95)].toFixed(1),worst:+gaps.at(-1).toFixed(1),
        ground:stats.groundTiles,errors:stats.errors,gl:map.tiltshift.renderer.gl?.getError()??0}
    })
    console.log(JSON.stringify({run:i+1,network:[+BPS,+RTT],cpu:+CPU,submitted,...summary}))
    assert.deepEqual(errors,[])
    assert.equal(summary.errors+summary.gl,0)
    assert.ok(summary.first<=summary.down&&summary.up<summary.host,'drag should begin and end in the preview')
    assert.ok(summary.moves>0&&summary.frames>1&&summary.ground>0,'preview must draw through the drag and hand over')
    await page.close()
  }
})
