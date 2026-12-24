// CHANNEL=chrome node tests/website/opening-handoff.mjs after npm run build.
// Hold the renderer past the whole entrance. The globe may skip pixels
// only once the opaque, full-size card actually covers them.
import assert from 'node:assert/strict'
import {session,watch} from '../engine.mjs'

await session(async(browser,site,family)=>{
  for(const [width,height,theme] of [[390,844,'day'],[1360,850,'night']]){
    const phone=width<600
    const page=await browser.newPage({viewport:{width,height},deviceScaleFactor:phone?3:1,isMobile:phone,hasTouch:phone})
    const errors=watch(page),gate=Promise.withResolvers()
    await page.route('**/tiltshift.js',async route=>{await gate.promise;await route.continue()})
    await page.addInitScript(()=>{
      const gl=WebGL2RenderingContext.prototype,uniform=gl.uniform4f,draw=gl.drawArrays
      const result=window.entrance={early:0,covered:0,live:0}
      gl.uniform4f=function(location,x,y,right,bottom){
        if(this.canvas.id==='planet'&&right>x){
          const style=getComputedStyle(document.getElementById('stage'))
          if(style.transform!=='none'||style.opacity!=='1'||style.visibility!=='visible')result.early++
          result.covered++
        }
        return uniform.apply(this,arguments)
      }
      gl.drawArrays=function(){
        if(this.canvas.getAttribute('role')==='application'&&!document.getElementById('opening'))result.live++
        return draw.apply(this,arguments)
      }
    })
    try{
      await page.goto(site+'/?theme='+theme,{waitUntil:'commit'})
      await page.waitForFunction(()=>!document.documentElement.classList.contains('wait')&&
        getComputedStyle(document.getElementById('stage')).transform!=='none')
      const picture=page.locator('#opening')
      assert.equal(await picture.getAttribute('src'),'/home/opening-'+theme+'-'+(phone?440:790)+'.webp')
      assert.ok(await picture.evaluate(img=>img.complete&&img.naturalWidth>0))
      await page.waitForFunction(()=>entrance.covered>0)
      assert.equal(await page.evaluate(()=>entrance.early),0)
      assert.ok(await picture.isVisible())
      assert.equal(await page.locator('#hero-map canvas').count(),0)
      gate.resolve()
      await page.waitForFunction(()=>entrance.live>5)
      assert.equal(await picture.count(),0)
      assert.equal(await page.locator('#hero-map canvas').first().evaluate(c=>getComputedStyle(c).opacity),'1')
      assert.deepEqual(errors,[])
      console.log(family,theme,'decoded frame, covered globe and live camera passed')
    }finally{gate.resolve();await page.close()}
  }
  const page=await browser.newPage(),errors=watch(page)
  await page.route('**/home/opening-*',r=>r.fulfill({contentType:'image/webp',body:'broken'}))
  await page.goto(site+'/')
  await page.waitForFunction(()=>getComputedStyle(document.getElementById('stage')).opacity==='1')
  assert.equal(await page.locator('#opening').count(),0)
  assert.ok(await page.locator('#hero-map canvas').first().isVisible())
  assert.deepEqual(errors,[])
  await page.close()
  console.log(family,'broken still left a live preview')
})
