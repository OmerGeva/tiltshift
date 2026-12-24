// A hidden preview should only start drawing once its ground can be shown.
// If a deferred shader fails, the regular host must still take over.
import assert from 'node:assert/strict'
import {session,watch} from '../engine.mjs'

await session(async(browser,origin,family)=>{
  for(const broken of [false,true]){
    const page=await browser.newPage({viewport:{width:390,height:844},deviceScaleFactor:3,hasTouch:true,
      ...family==='firefox'?{}:{isMobile:true}})
    const errors=watch(page),release=Promise.withResolvers()
    await page.addInitScript(broken=>{
      const gl=WebGL2RenderingContext.prototype
      const state=window.preview={linked:0,checks:0,draws:0}
      const ours=ctx=>ctx.canvas.getAttribute?.('role')==='application'&&!ctx.canvas.classList.contains('maplibregl-canvas')
      const link=gl.linkProgram,check=gl.getProgramParameter,draw=gl.drawArrays
      gl.linkProgram=function(...args){
        if(ours(this))state.linked++
        return link.apply(this,args)
      }
      gl.getProgramParameter=function(p,name){
        if(name===this.LINK_STATUS&&ours(this)){
          state.checks++
          if(broken)return false
        }
        return check.call(this,p,name)
      }
      gl.drawArrays=function(...args){
        if(ours(this))state.draws++
        return draw.apply(this,args)
      }
    },broken)
    const ground=/\/tiles\/new-york\/\d+\/[^/]+\.bkt/
    await page.route(ground,async route=>{
      await release.promise
      await route.continue()
    })
    try{
      const waiting=page.waitForRequest(ground)
      await page.goto(origin+'/world.html?instant&local&view=-73.98966,40.74132,16.6,50,20,0',{waitUntil:'commit'})
      await page.waitForFunction(()=>window.preview.linked>0)
      await waiting
      await page.evaluate(()=>new Promise(done=>requestAnimationFrame(()=>requestAnimationFrame(done))))
      const before=await page.evaluate(()=>window.preview)
      assert.equal(before.checks,0)
      assert.equal(before.draws,0)
      release.resolve()
      await page.waitForFunction(()=>window.map?.tiltshift)
      await page.evaluate(()=>map.tiltshift.whenIdle())
      const {checks,draws}=await page.evaluate(()=>window.preview)
      assert.ok(checks>0)
      assert.equal(draws>0,!broken)
      assert.ok(await page.evaluate(()=>map.tiltshift.getStats().groundTiles>0))
      assert.equal(await page.locator('#map>div:not([class]) canvas[role=application]').count(),0)
      assert.deepEqual(errors,[])
      console.log(family,broken?'failed shader recovered':'preview rendered',{checks,draws})
    }finally{
      release.resolve()
      await page.close()
    }
  }
})
