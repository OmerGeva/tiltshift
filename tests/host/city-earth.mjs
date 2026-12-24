// The GeoJSON request comes from a MapLibre worker. Count it at the server.
import assert from 'node:assert/strict'
import {once} from 'node:events'
import {server} from '../../scripts/serve.mjs'
import {session,watch} from '../engine.mjs'

await session(async(browser,_,family)=>{
  const app=server()
  let requests=0
  app.prependListener('request',r=>{if(r.url==='/tiles/earth.geojson')requests++})
  app.listen(0,'127.0.0.1')
  await once(app,'listening')
  const origin='http://127.0.0.1:'+app.address().port
  try{
    for(const path of ['city','restored','globe']){
      const city=path!=='globe'
      requests=0
      const page=await browser.newPage({viewport:{width:390,height:844},isMobile:true,hasTouch:true})
      const errors=watch(page)
      const ready=()=>page.waitForFunction(()=>window.map?.tiltshift&&map.loaded()&&map.areTilesLoaded())
      const zoom=async level=>{
        await page.evaluate(zoom=>{map.jumpTo({zoom,pitch:0})},level)
        await ready()
      }
      await page.goto(origin+(city?'/map?local':'/world.html?local&view=-99,49.6,2.22,0,0,0'))
      await ready()
      if(city){
        await page.evaluate(()=>map.tiltshift.whenIdle())
        assert.equal(requests,0)
        await zoom(14)
        assert.equal(requests,0)
        if(path==='restored'){
          await page.evaluate(async()=>{
            const ext=map.getCanvas().getContext('webgl2').getExtension('WEBGL_lose_context')
            if(!ext)return
            const lost=map.once('webglcontextlost')
            ext.loseContext()
            await lost
            await new Promise(resolve=>setTimeout(resolve,160))
            const back=map.once('style.load')
            ext.restoreContext()
            await back
          })
          await ready()
        }
        await zoom(11)
        assert.equal(requests,1,path+' should load the globe before it is visible')
        await zoom(3)
      }
      assert.equal(requests,1)
      assert.ok(await page.evaluate(async()=>(await map.getSource('bk-earth').getData()).features.length>0))
      assert.deepEqual(errors,[])
      await page.close()
    }
    console.log(family,'city, zoom out, and direct globe passed')
  }finally{app.close();app.closeAllConnections()}
})
