// Paired WebGL 2 benchmark. Use the same local tiles and display for
// both builds, reverse the order on each lap, and count visible trees.
// See docs/render/trees.md for setup and the other renderer.
import assert from 'node:assert/strict'
import {execFile} from 'node:child_process'
import {access,writeFile} from 'node:fs/promises'
import {createServer} from 'node:http'
import {server} from '../../scripts/serve.mjs'
import {session,watch} from '../engine.mjs'

const [base,after='dist']=process.argv.slice(2)
if(!base)throw Error('Usage: node tests/render/trees.mjs BASE_DIST [AFTER_DIST]')
for(const dir of [base,after])await access(dir+'/tiltshift.js')
const {OUT,FRAMES='66',RUNS='8',QUALITY='auto',VIEW='390,844,3',SIMULATOR_ID,ONLY}=process.env
const [width,height,deviceScaleFactor]=VIEW.split(',').map(Number)
const scenes=[
  ['park',-73.9744,40.7736,16.65,52,28,0],
  ['grove',-73.9727,40.77216,18.35,60,28,0],
  ['close',-73.9727,40.77216,19.8,64,28,0],
  ['jersey',-74.05742,40.70175,18.25,56,44,0],
  ['river',-74.05742,40.70175,14.8,55,42,0],
  ['night',-73.9744,40.7736,17.55,58,28,1],
  ['distant',-73.9744,40.7736,15.5,50,28,0]
].filter(([name])=>!ONLY||ONLY.split(',').includes(name))
const settings={scenes,quality:QUALITY,runs:+RUNS,frames:+FRAMES}
assert.ok(scenes.length&&Number.isInteger(+FRAMES)&&+FRAMES>=12&&Number.isInteger(+RUNS)&&+RUNS>=2)
assert.ok(['auto','high','low'].includes(QUALITY))

// Run in one browser tab. Put the canvas being measured in front, and
// allow several frames for compositor changes before collecting samples.
async function compare({scenes,quality,runs,frames},report){
  const raf=()=>new Promise(requestAnimationFrame)
  const maps=[]
  for(let i=0;i<2;i++){
    const {TiltshiftMap}=await import('/'+i+'/tiltshift.js')
    const root=document.createElement('main')
    document.body.append(root)
    const m=new TiltshiftMap({container:root,city:'new-york',quality,labels:false,interactive:false})
    await m.ready
    maps.push({m,root})
  }
  for(const [name,x,y,zoom,pitch,bearing,night] of scenes){
    const view={center:[x,y],zoom,pitch,bearing,altitude:4}
    const tests=await Promise.all(maps.map(async({m,root})=>{
      m.setTheme(night?'night':'day',{duration:0}).jumpTo(view)
      const stats=await m.whenIdle()
      if(stats.errors||!stats.groundTiles)throw Error('Missing tiles')
      const {renderer,visible:batches,camera,canvas}=m
      const gl=renderer.gl,pixel=new Uint8Array(4)
      const sequence=Array.from({length:frames},(_,i)=>{
        const pose={...view,bearing:bearing+18*Math.sin(i*2*Math.PI/frames)}
        const lens=new camera.constructor(camera.city,pose,camera.width,camera.height)
        return {camera:lens,batches,night,time:0,aperture:0,focus:1}
      })
      const render=i=>renderer.render(sequence[i])
      const wait=()=>gl.readPixels(0,0,1,1,gl.RGBA,gl.UNSIGNED_BYTE,pixel)
      const counts=()=>{
        let trees=0,tris=0
        for(const g of renderer.instances.groups)if(g.kind<3){
          trees+=g.count
          tris+=g.count*renderer.objects[g.lod][g.kind].count/3
        }
        return [trees,tris]
      }
      const phase=renderer.phases[night]
      if(phase){
        const deadline=performance.now()+15000
        while(!phase.program&&performance.now()<deadline)await raf()
        if(!phase.program)throw Error('Specialized program did not finish')
        phase.program.finish()
      }
      return {root,render,wait,counts,gl,size:[canvas.width,canvas.height]}
    }))
    const order=[0,1]
    const data=tests.map(t=>({size:t.size,steps:[],work:[],visible:[],triangles:[],draws:0,cpu:0}))
    const front=k=>{tests[k].root.style.zIndex='1';tests[1-k].root.style.zIndex='0'}
    for(const t of tests){
      for(let i=0;i<28;i++){await raf();t.render(i%frames)}
      t.wait()
    }
    for(let r=0;r<runs;r++){
      for(const n of order){
        const {render,counts}=tests[n],d=data[n]
        front(n)
        for(let i=4;i>0;i--){await raf();render(frames-i)}
        let last=await raf()
        for(let i=0;i<frames;i++){
          const start=performance.now()
          const stats=render(i)
          d.cpu+=performance.now()-start
          if(!stats.triangles)throw Error('Cached frame')
          d.draws+=stats.drawCalls
          if(!r){
            const [count,triangles]=counts()
            d.visible.push(count)
            d.triangles.push(triangles)
          }
          const now=await raf()
          d.steps.push(now-last)
          last=now
        }
      }
      order.reverse()
    }
    // Establish idle refresh cadence. Separately measure headroom by
    // draining the GPU before and after 12 frames without waiting for RAF.
    const blank=[]
    let last=await raf()
    for(let i=0;i<60;i++){
      const now=await raf()
      blank.push(now-last)
      last=now
    }
    const burst=12
    for(let r=-2;r<Math.max(2*runs,12);r++){
      for(const n of order){
        const {render,wait}=tests[n]
        front(n)
        await raf()
        wait()
        const start=performance.now()
        for(let i=0;i<burst;i++)render(Math.floor(i*frames/burst))
        wait()
        if(r>=0)data[n].work.push((performance.now()-start)/burst)
      }
      order.reverse()
    }
    for(const t of tests)if(t.gl.getError())throw Error('GL error')
    await report({name,data,blank})
  }
  maps.forEach(({m})=>m.destroy())
}

const rows=[]
const sum=a=>a.reduce((s,x)=>s+x,0)
const mean=a=>sum(a)/a.length
const sorted=a=>a.slice().sort((a,b)=>a-b)
function median(work){
  const w=sorted(work)
  return (w[w.length/2-1]+w[w.length/2])/2
}
function summary({steps,work,cpu,visible,triangles,draws,ms=median(work)}){
  return {fps:1000/mean(steps),p95:sorted(steps)[Math.ceil(.95*steps.length)-1],long:steps.filter(t=>t>25).length,
    cpu:cpu/steps.length,ms,trees:mean(visible),tris:mean(triangles),calls:draws/steps.length}
}
const round=(k,v)=>typeof v==='number'?+v.toFixed(3):v
function record(row){
  const [a,b]=row.data
  assert.deepEqual(a.size,b.size)
  assert.deepEqual(a.visible,b.visible,'visible tree counts differ')
  assert.ok(a.visible.length===+FRAMES&&a.visible.every(n=>n>0))
  assert.ok(a.triangles.every((n,i)=>n>=b.triangles[i]),'tree triangle count increased')
  row.summary=row.data.map(summary)
  assert.ok(row.summary.every(v=>v.ms>0&&v.fps>0))
  rows.push(row)
  console.log(row.name,JSON.stringify(row.summary,round))
}

// Serve both SDKs on loopback. A booted iOS simulator can run the exact
// same page in Safari. Both clients send raw timings back to this process.
const sites=[base,after].map(site=>server({site}))
let finish,fail
const done=new Promise((resolve,reject)=>{finish=resolve;fail=reject})
const host=createServer(async(req,res)=>{
  if(req.url==='/result'&&req.method==='POST'){
    try{
      let body=''
      for await(const chunk of req)body+=chunk
      const message=JSON.parse(body)
      if(message.error)throw Error(message.error)
      if(message.name)record(message)
      if(message.done)finish()
      res.end()
    }catch(error){res.writeHead(400).end();fail(error)}
    return
  }
  if(req.url==='/'){
    res.writeHead(200,{'Content-Type':'text/html','Cache-Control':'no-store'})
    return res.end(`<!doctype html><meta name="viewport" content="width=device-width,initial-scale=1">
      <link rel="icon" href="data:,"><style>body{margin:0}main{position:fixed;inset:0}</style>
      <body><script type="module">
      const report=data=>fetch('/result',{method:'POST',body:JSON.stringify(data)})
      const compare=${compare.toString()}
      try{await compare(${JSON.stringify(settings)},report);await report({done:true})}
      catch(e){await report({error:String(e)})}
      </script>`)
  }
  const site=sites[req.url.startsWith('/1/')?1:0]
  req.url=req.url.replace(/^\/[01]\//,'/')
  site.emit('request',req,res)
})
await new Promise(resolve=>host.listen(0,'127.0.0.1',resolve))
const url='http://127.0.0.1:'+host.address().port+'/'
const timer=setTimeout(()=>fail(Error('Benchmark timed out')),120000+scenes.length*(30000+200*FRAMES*RUNS))
try{
  if(SIMULATOR_ID){
    assert.match(SIMULATOR_ID,/^[0-9a-f-]{36}$/i)
    execFile('xcrun',['simctl','openurl',SIMULATOR_ID,url],e=>{if(e)fail(e)})
    await done
  }else await session(async browser=>{
    const page=await browser.newPage({viewport:{width,height},deviceScaleFactor,isMobile:deviceScaleFactor>1,hasTouch:deviceScaleFactor>1})
    const errors=watch(page)
    await page.goto(url,{waitUntil:'commit'})
    await done
    assert.deepEqual(errors,[])
    await page.close()
  })
  assert.equal(rows.length,scenes.length)
  const totals=[0,1].map(i=>{
    const all=rows.map(row=>row.data[i])
    return summary({
      steps:all.flatMap(a=>a.steps),ms:mean(rows.map(row=>row.summary[i].ms)),
      cpu:sum(all.map(a=>a.cpu)),draws:sum(all.map(a=>a.draws)),
      visible:all.flatMap(a=>a.visible),triangles:all.flatMap(a=>a.triangles)
    })
  })
  console.log('all',JSON.stringify(totals,round))
  if(OUT)await writeFile(OUT,JSON.stringify({settings,rows,totals},null,1)+'\n')
}finally{
  clearTimeout(timer)
  host.close()
  host.closeAllConnections()
}
