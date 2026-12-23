import assert from 'node:assert/strict'
import {session,watch} from '../engine.mjs'

// The menu keeps a place while the map shows it, even when the view looks at
// a point far above the ground, and lets go once the map moves away.
await session(async(browser,origin)=>{
  const open=async(place,viewport)=>{
    const page=await browser.newPage({viewport})
    const errors=watch(page)
    await page.goto((process.env.ORIGIN||origin)+'/map?local&place='+place)
    await page.waitForFunction(()=>window.map?.tiltshift?.city&&!map.isMoving())
    await page.evaluate(()=>map.tiltshift.whenIdle())
    return {page,errors}
  }
  const state=page=>page.evaluate(()=>({place:document.getElementById('place').value,
    ride:!document.getElementById('ride').hidden,url:new URLSearchParams(location.search).get('place')}))
  const tram={place:'roosevelt-tram',ride:true,url:'roosevelt-tram'}
  const gone={place:'',ride:false,url:null}
  const away=page=>page.evaluate(async()=>{
    const {lng,lat}=map.getCenter()
    map.easeTo({center:[lng-.02,lat],duration:200,essential:true})
    await map.once('moveend')
  })

  async function link(viewport){
    const {page,errors}=await open('roosevelt-tram',viewport)
    assert.deepEqual(await state(page),tram,'A link keeps the tram')
    await page.locator('#ride').click()
    await page.waitForFunction(()=>document.getElementById('ride').textContent==='Stop ride')
    await page.waitForTimeout(5000)
    await page.locator('#ride').click()
    // A small move after the ride looks at the cabin where it is now.
    await page.evaluate(async()=>{map.panBy([20,0],{duration:100,essential:true});await map.once('moveend')})
    assert.deepEqual(await state(page),tram,'The tram stays after a ride')
    await away(page)
    assert.deepEqual(await state(page),gone,'The tram goes once it is out of view')
    assert.deepEqual(errors,[])
  }
  async function menu(){
    const {page,errors}=await open('flatiron',{width:1280,height:800})
    for(const id of ['roosevelt-tram','edge']){
      const landed=page.evaluate(()=>new Promise(done=>map.once('moveend',()=>setTimeout(done,100))))
      await page.locator('#place').selectOption(id)
      await landed
      assert.deepEqual(await state(page),{place:id,ride:id==='roosevelt-tram',url:id},'The menu keeps '+id)
    }
    await away(page)
    assert.deepEqual(await state(page),gone)
    assert.deepEqual(errors,[])
  }
  const results=await Promise.allSettled([link({width:1280,height:800}),link({width:390,height:844}),menu()])
  const failed=results.filter(r=>r.status==='rejected').map(r=>r.reason)
  failed.forEach(e=>console.error(e))
  assert.equal(failed.length,0)
  console.log('Places stay selected while they are in view')
})
