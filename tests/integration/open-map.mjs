// Run after npm run site, with the page, explorer and SDK changes together.
// Follow the landing link in the same tab so the real browser cache is used.
import assert from 'node:assert/strict'
import {once} from 'node:events'
import {readFile} from 'node:fs/promises'
import {server} from '../../scripts/serve.mjs'
import {watch} from '../engine.mjs'
import {chromium,webkit} from 'playwright'

const site=process.env.SITE||'.cache/site'
const html=await readFile(site+'/index.html','utf8')
const scene=JSON.parse(html.match(/__SCENE__=(.*)<\/script>/)[1])
const pair=scene.files['city.json']
// A fresh persistent profile keeps the HTTP cache enabled on WebKit.
// Playwright creates and removes a temporary directory for each run.
const family=process.env.BROWSER||'chromium'
async function visit(){
  const app=server({site}),[serve]=app.listeners('request')
  let transfers=0,broken=false
  const scripts=[]
  app.removeAllListeners('request')
  app.on('request',(req,res)=>{
    if(/^\/instant\/(chunk|instant)\.js$/.test(req.url))res.once('finish',()=>{
      if(res.statusCode===200)scripts.push(req.url)
    })
    if(req.url===pair){
      transfers++
      if(broken){
        res.writeHead(200,{'content-type':'application/json'})
        res.end('{')
        return
      }
      // Apply the production /start/* rule from hosting/_headers.
      const send=res.writeHead
      res.writeHead=function(...args){
        this.setHeader('Cache-Control','public, max-age=31536000, immutable')
        return send.apply(this,args)
      }
    }
    serve(req,res)
  })
  app.listen(0,'127.0.0.1')
  await once(app,'listening')
  const origin='http://127.0.0.1:'+app.address().port
  try{
    for(broken of [false,true]){
      transfers=0
      scripts.length=0
      const profile=await ({chromium,webkit})[family].launchPersistentContext('',{
        viewport:{width:390,height:844},deviceScaleFactor:3,isMobile:true,hasTouch:true,
        // Exercise a restored page as well as engines that reload on Back.
        ...(family==='chromium'?{channel:process.env.CHANNEL,ignoreDefaultArgs:['--disable-back-forward-cache'],
          args:['--enable-gpu','--ignore-gpu-blocklist']}:{})
      })
      try{
        const page=await profile.newPage()
        const errors=watch(page),urls=[]
        page.on('request',req=>{if(req.method()==='GET')urls.push(req.url())})
        await page.goto(origin+'/',{waitUntil:'commit'})
        await page.waitForFunction(()=>!document.documentElement.classList.contains('wait'))
        await page.locator('#hero-map canvas[role=application]').waitFor()
        assert.equal(transfers,1)
        const count=file=>urls.filter(url=>url===scene.root+file).length
        assert.equal(count('city.json'),Number(broken))
        for(const name of ['overview.bka','terrain.bkh'])assert.equal(count(name),1,name)
        assert.deepEqual(scripts.slice().sort(),['/instant/chunk.js','/instant/instant.js'])
        assert.ok(!urls.some(url=>url.endsWith('/tiltshift.js')||url.endsWith('/maplibre-gl.mjs')))
        if(!broken){
          // Tap during the zoom while more detailed streets are arriving.
          await page.locator('[data-map]').tap()
          await page.waitForURL(url=>url.pathname==='/map')
          await page.waitForFunction(()=>window.map?.tiltshift?.getStats().groundTiles>0)
          const stats=await page.evaluate(()=>map.tiltshift.whenIdle())
          assert.equal(stats.errors,0)
          assert.equal(transfers,1,'the explorer must reuse the landing page response')
          assert.equal(count('city.json'),0)
          assert.deepEqual(scripts.sort(),['/instant/chunk.js','/instant/instant.js'])
          assert.ok(!urls.some(url=>url.endsWith('/catalog.json')))
          // A cached page gets pageshow instead of a second load event.
          // It must still fetch new landmarks after pausing for navigation.
          await page.goBack({waitUntil:'commit'})
          await page.waitForFunction(home=>location.href===home&&
            document.querySelector('#hero-map canvas[role=application]')&&
            !document.documentElement.classList.contains('wait')&&
            getComputedStyle(document.querySelector('#stage')).transform==='none',origin+'/')
          await page.locator('#next').tap()
          await page.waitForFunction(()=>document.querySelector('#place').textContent.includes('Chrysler')&&
            performance.getEntriesByType('resource').some(r=>/chrysler.*\.bkm/.test(r.name)&&r.responseEnd>0))
          await page.locator('#theme').tap()
          await page.waitForFunction(()=>document.documentElement.classList.contains('night'))
        }else{
          // A listener registered after the page can still cancel the trip.
          // Confirm that the opening scene then finishes loading as usual.
          await page.evaluate(()=>addEventListener('click',e=>e.preventDefault(),{once:true}))
          await page.locator('[data-map]').tap()
          await page.waitForFunction(()=>performance.getEntriesByType('resource').some(r=>
            r.name.endsWith('/landmarks/flatiron.bkm')&&r.responseEnd>0))
          assert.equal(page.url(),origin+'/')
        }
        assert.deepEqual(errors,[])
      }finally{await profile.close()}
      console.log(family,broken?'invalid pair fell back to the full manifest':'landing and explorer shared one transfer')
    }
  }finally{
    app.close()
    app.closeAllConnections()
  }
}
await visit()
