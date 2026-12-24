// CHANNEL=chrome CPU=4 RUNS=3 node tests/website/opening-frames.mjs
// Set ORIGIN to a staged site to include its early scene requests.
// An average frame rate can hide a single long stall as the full globe
// arrives. Count the final WebGL passes for each animation separately.
import assert from 'node:assert/strict'
import {session,watch} from '../engine.mjs'

const {ORIGIN,CPU='4',RUNS='1',BPS='500000',RTT='80',THEME='day'}=process.env
await session(async(browser,local,family)=>{
  for(let run=1;run<=+RUNS;run++){
    const page=await browser.newPage({viewport:{width:390,height:844},deviceScaleFactor:3,isMobile:true,hasTouch:true})
    const errors=watch(page)
    const network=family==='chromium'?[+BPS,+RTT]:null
    if(network){
      const client=await page.context().newCDPSession(page)
      await client.send('Network.enable')
      if(+BPS)await client.send('Network.emulateNetworkConditions',{offline:false,latency:+RTT,
        downloadThroughput:+BPS,uploadThroughput:187500,connectionType:'cellular4g'})
      if(+CPU>1)await client.send('Emulation.setCPUThrottlingRate',{rate:+CPU})
    }
    await page.addInitScript(()=>{
      const data=window.opening={globe:[],city:[]}
      const gl=WebGL2RenderingContext.prototype,bound=new WeakSet()
      const bind=gl.bindFramebuffer,draw=gl.drawArrays,tex=gl.texImage2D
      gl.bindFramebuffer=function(target,buffer){
        if(target!==this.READ_FRAMEBUFFER){
          if(buffer)bound.add(this)
          else bound.delete(this)
        }
        return bind.apply(this,arguments)
      }
      gl.texImage2D=function(...args){
        if(this.canvas.id!=='planet'||args.length!==6)return tex.apply(this,args)
        const name=args.at(-1).width>1800?'full':'small',start=performance.now()
        const result=tex.apply(this,args)
        data[name]=Math.round(start)
        data[name+'Upload']=Math.round(performance.now()-start)
        return result
      }
      gl.drawArrays=function(mode,start,count){
        const result=draw.apply(this,arguments)
        if(count===3&&!bound.has(this)){
          if(this.canvas.id==='planet')data.globe.push(performance.now())
          else if(this.canvas.getAttribute?.('role')==='application')data.city.push(performance.now())
        }
        return result
      }
      const tick=()=>{
        if(document.getElementById('hero')&&!document.documentElement.classList.contains('wait'))
          data.reveal=Math.round(performance.now())
        else requestAnimationFrame(tick)
      }
      requestAnimationFrame(tick)
    })
    await page.goto((ORIGIN||local)+'/?theme='+THEME,{waitUntil:'commit'})
    await page.waitForFunction(()=>window.opening?.full&&performance.now()>opening.reveal+3650,null,{timeout:60000})
    const {globe,city,...marks}=await page.evaluate(()=>window.opening)
    const stats=(times,start,duration)=>{
      const end=start+duration,frames=times.filter(t=>t>=start&&t<end)
      assert.ok(frames.length>1)
      const gaps=[...frames,end].map((t,i)=>t-(frames[i-1]??start)).sort((a,b)=>a-b)
      return {fps:+(frames.length*1000/duration).toFixed(1),p95:Math.round(gaps[Math.floor(.95*gaps.length)]),
        worst:Math.round(gaps.at(-1)),over50:gaps.filter(n=>n>50).length}
    }
    console.log(JSON.stringify({run,family,network,cpu:network?+CPU:null,theme:THEME,...marks,
      globe:stats(globe,marks.small,3000),city:stats(city,marks.reveal,3600)}))
    assert.deepEqual(errors,[])
    await page.close()
  }
})
