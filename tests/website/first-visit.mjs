// Keep the globe and theme switch usable over a stalled city download.
// Count requests at the server, including unconsumed fetch preloads in WebKit.
import assert from 'node:assert/strict'
import {once} from 'node:events'
import {session,watch} from '../engine.mjs'
import {server} from '../../scripts/serve.mjs'

await session(async(browser,_origin,family)=>{
  const app=server(),[serve]=app.listeners('request')
  const requests=[],city=Promise.withResolvers()
  app.removeAllListeners('request')
  app.on('request',(req,res)=>{
    requests.push(req.url)
    if(req.url==='/tiltshift.js')city.promise.then(()=>serve(req,res))
    else serve(req,res)
  })
  app.listen(0,'127.0.0.1')
  await once(app,'listening')
  const site='http://127.0.0.1:'+app.address().port
  const page=await browser.newPage({viewport:{width:390,height:844},isMobile:true,hasTouch:true,deviceScaleFactor:3})
  const errors=watch(page)
  try{
    await page.addInitScript(()=>{
      // Refuse one bitmap. Its image fallback must reuse the download.
      // The later uploads should release their decoded bitmaps.
      const bitmap=window.createImageBitmap
      let refuse=true
      window.createImageBitmap=async(...args)=>{
        if(refuse){refuse=false;throw Error('Bitmap decoder unavailable')}
        return bitmap.apply(window,args)
      }
      window.pictures={received:0,stopped:0}
      window.Worker=class extends Worker{
        constructor(url,...rest){
          super(url,...rest)
          if(!String(url).endsWith('/home/texture.js'))return
          this.picture=true
          this.addEventListener('message',e=>{if(e.data instanceof ImageBitmap)pictures.received++})
        }
        terminate(){if(this.picture)pictures.stopped++;super.terminate()}
      }
      window.textures=[]
      const gl=WebGL2RenderingContext.prototype,draw=gl.drawArrays,tex=gl.texImage2D
      gl.texImage2D=function(...args){
        if(this.canvas.id==='planet'&&args.length===6)textures.push(args.at(-1))
        return tex.apply(this,args)
      }
      gl.drawArrays=function(...args){
        if(this.canvas.id==='planet')window.globeFrames=(window.globeFrames||0)+1
        return draw.apply(this,args)
      }
    })
    await page.goto(site+'/',{waitUntil:'commit'})
    await page.waitForFunction(()=>window.globeFrames>2)
    assert.equal(await page.locator('#stage').isVisible(),false)
    await page.tap('#theme')
    await page.waitForFunction(()=>document.querySelector('#theme').getAttribute('aria-checked')==='true')
    assert.match(await page.getAttribute('[data-map]','href'),/theme=night/)
    assert.ok(requests.includes('/tiltshift.js'))
    assert.equal(requests.some(url=>url.startsWith('/tiles/')),false)
    city.resolve()
    await page.waitForFunction(()=>!document.documentElement.classList.contains('wait'))
    await page.waitForFunction(()=>getComputedStyle(document.querySelector('#stage')).transform==='none')
    assert.equal(await page.locator('#hero-map a').count()>0,true)
    await page.waitForFunction(()=>textures.length===4)
    assert.deepEqual(await page.evaluate(()=>pictures),{received:2,stopped:2})
    assert.deepEqual(await page.evaluate(()=>textures.map(x=>x instanceof HTMLImageElement?'image':
      x.width?'open':'closed').sort()),['closed','closed','closed','image'])
    for(const theme of ['day','night'])for(const size of ['-small','']){
      const path='/home/earth-'+theme+size+'.webp'
      assert.equal(requests.filter(r=>r===path).length,1,path)
    }
    for(const name of ['city.json','terrain.bkh','overview.bka']){
      assert.equal(requests.filter(r=>r==='/tiles/new-york/'+name).length,1,name)
    }
    assert.equal(requests.some(url=>/^\/home\/(sdk|make|stills)\//.test(url)),false)
    // The clouds continue moving. A stationary marker needs no more SVG work.
    const after=await page.evaluate(()=>{
      window.changes=0
      window.markerWatch=new MutationObserver(records=>window.changes+=records.length)
      markerWatch.observe(document.querySelector('#beam'),{attributes:true,subtree:true})
      return window.globeFrames
    })
    await page.waitForFunction(n=>window.globeFrames>=n+4,after)
    assert.equal(await page.evaluate(()=>{markerWatch.disconnect();return window.changes}),0)
    await page.locator('#landmarks').scrollIntoViewIfNeeded()
    await page.waitForFunction(()=>document.querySelector('.gallery img.dark')?.naturalWidth)
    await page.locator('#extend').scrollIntoViewIfNeeded()
    await page.locator('#examples button').first().waitFor()
    assert.deepEqual(errors,[])
    console.log(family,'opening globe, delayed map, single city fetches and deferred gallery passed')
  }finally{
    city.resolve()
    await page.close()
    app.close()
    app.closeAllConnections()
  }
})


await session(async(browser,site,family)=>{
  const page=await browser.newPage({viewport:{width:390,height:844},isMobile:true,hasTouch:true})
  const errors=watch(page)
  await page.addInitScript(()=>{
    const get=HTMLCanvasElement.prototype.getContext
    HTMLCanvasElement.prototype.getContext=function(kind,...rest){
      return kind==='webgl2'?null:get.call(this,kind,...rest)
    }
  })
  await page.goto(site+'/')
  await page.waitForFunction(()=>document.querySelector('#hero-map img')?.naturalWidth)
  await page.locator('#stage').waitFor()
  assert.equal(await page.textContent('#place'),'Chrysler Building')
  await page.tap('#theme')
  await page.tap('#next')
  await page.waitForFunction(()=>document.querySelector('#hero-map img')?.naturalWidth)
  assert.match(await page.getAttribute('#hero-map img','src'),/oculus-night/)
  assert.match(await page.getAttribute('[data-map]','href'),/place=oculus&theme=night/)
  assert.deepEqual(errors,[])
  await page.close()
  console.log(family,'no-WebGL tour passed')
})

// A blocked or suspended worker must not leave the globe at half resolution.
await session(async(browser,site,family)=>{
  const page=await browser.newPage(),errors=watch(page)
  const files=[]
  page.on('request',r=>{if(r.url().endsWith('.webp'))files.push(new URL(r.url()).pathname)})
  await page.route('**/blank',r=>r.fulfill({contentType:'text/html',body:'<!doctype html><canvas></canvas>'}))
  await page.goto(site+'/blank')
  const counts=await page.evaluate(async()=>{
    const {createPlanet}=await import('/home/planet.js')
    let started=0,stopped=0,uploaded=0
    window.Worker=class{
      constructor(){if(++started===1)throw Error('Worker blocked')}
      postMessage(){} // No result before the deadline.
      terminate(){stopped++}
    }
    const canvas=document.querySelector('canvas'),gl=canvas.getContext('webgl2')
    const tex=gl.texImage2D.bind(gl)
    gl.texImage2D=(...args)=>{
      if(args.length===6&&args.at(-1).width>1800)uploaded++
      return tex(...args)
    }
    const planet=createPlanet(canvas,{theme:'day'})
    await Promise.all([planet.load('day'),planet.load('night')])
    const end=performance.now()+5000
    while(uploaded<2&&performance.now()<end)await new Promise(r=>setTimeout(r,20))
    return {uploaded,started,stopped}
  })
  assert.deepEqual(counts,{uploaded:2,started:2,stopped:1})
  assert.equal(files.length,4)
  assert.equal(new Set(files).size,4)
  assert.deepEqual(errors,[])
  await page.close()
  console.log(family,'blocked and suspended globe workers used the downloaded WebPs')
})

// A browser can create a WebGL context but still refuse the decoder.
// A failed first tile must not uncover an empty black canvas.
await session(async(browser,site,family)=>{
  const page=await browser.newPage({viewport:{width:390,height:844},isMobile:true,hasTouch:true})
  const errors=[]
  page.on('pageerror',error=>errors.push(error.message))
  await page.addInitScript(()=>{
    window.Worker=class {
      constructor(){setTimeout(()=>this.onerror(new ErrorEvent('error',{message:'test decoder failure'})),0)}
      postMessage(){}
      terminate(){window.decoderReleased=true}
    }
  })
  await page.goto(site+'/')
  await page.waitForFunction(()=>window.decoderReleased&&document.querySelector('#hero-map img')?.naturalWidth)
  await page.locator('#stage').waitFor()
  assert.equal(await page.locator('#hero-map canvas').count(),0)
  assert.match(await page.getAttribute('[data-map]','href'),/place=chrysler/)
  assert.deepEqual(errors,[])
  await page.close()
  console.log(family,'decoder failure left a usable tour')
})
