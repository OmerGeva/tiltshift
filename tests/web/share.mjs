// Run after build. Exercise user gestures without publishing a screenshot.
import assert from 'node:assert/strict'
import {once} from 'node:events'
import {session,watch} from '../engine.mjs'
import {server} from '../../scripts/serve.mjs'

await session(async browser=>{
  // WebKit does not expose a Blob upload through request.postDataBuffer().
  // Read the bytes the browser actually sent, on a loopback server.
  const app=server(),[serve]=app.listeners('request'),images=[]
  app.off('request',serve)
  app.on('request',async(req,res)=>{
    if(!req.url.startsWith('/snapshot?'))return serve(req,res)
    const chunks=[]
    for await(const chunk of req)chunks.push(chunk)
    images.push({method:req.method,type:req.headers['content-type'],data:Buffer.concat(chunks)})
    res.writeHead(200,{'content-type':'application/json'}).end(JSON.stringify({id:'a'.repeat(32)}))
  })
  app.listen(0,'127.0.0.1')
  await once(app,'listening')
  const origin='http://127.0.0.1:'+app.address().port
  try{await share(browser,origin,images)}
  finally{app.close();app.closeAllConnections()}
})

async function share(browser,origin,images){
  const page=await browser.newPage({viewport:{width:960,height:720}})
  const errors=watch(page)
  await page.addInitScript(()=>{
    Object.defineProperty(navigator,'clipboard',{value:{
      async write([item]){window.copied=await (await item.getType('text/plain')).text()},
      async writeText(text){window.copied=text}
    }})
  })
  await page.goto(origin+'/map?city=san-francisco&place=sentinel-building&local')
  const settle=async()=>{
    await page.waitForFunction(()=>window.map?.tiltshift?.city&&!map.isMoving()&&!document.querySelector('#share').disabled)
    await page.evaluate(()=>map.tiltshift.whenIdle())
  }
  await settle()
  await page.locator('#share').click()
  await page.waitForFunction(()=>document.querySelector('#notice').textContent==='Map link copied')
  assert.equal(images.length,0)
  await page.locator('#plus').click()
  await page.waitForFunction(()=>location.search.includes('view='))
  await settle()
  const address=new URL(page.url())
  assert.equal(address.searchParams.get('size'),'960x720')
  assert.equal(images.length,0)
  await page.locator('#share').click()
  await page.waitForFunction(()=>!document.querySelector('#share').disabled)
  const copied=new URL(await page.evaluate(()=>window.copied))
  assert.equal(images.length,1)
  const [{method,type,data}]=images
  assert.equal(method,'POST')
  assert.equal(type,'image/jpeg')
  assert.ok(data.length>5000)
  assert.equal(data.readUInt16BE(0),0xffd8)
  assert.equal(data.readUInt16BE(data.length-2),0xffd9)
  assert.equal(copied.searchParams.get('shot'),'a'.repeat(32))
  assert.equal(copied.searchParams.get('view'),address.searchParams.get('view'))
  assert.equal(page.url(),address.href)
  await page.setViewportSize({width:390,height:844})
  await page.waitForFunction(()=>location.search.includes('size=390x844'))
  assert.deepEqual(errors,[])
  console.log('Landmark, zoom, clipboard, capture and resize passed')
}
