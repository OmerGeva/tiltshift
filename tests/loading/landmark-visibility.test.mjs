import test from 'node:test'
import assert from 'node:assert/strict'
import {bytes,json,source} from '../modules.mjs'

const {Camera,mercator}=await source('src/camera.ts')
const {parseRelief,groundAt}=await source('src/terrain.ts')
const {shownModels}=await source('src/tiles/spatial.ts')

const city=json('tiles/new-york/city.json')
city.relief=parseRelief(bytes('tiles/new-york/terrain.bkh'))
function phone(view){
  return new Camera(city,view,390,844,undefined,undefined,
    {focal:844*1.58,offset:[0,0],scale:mercator(city,view.center[1])})
}

test('a long park clears the Flatiron view but stays on screen at its own stop',()=>{
  const camera=phone({center:[-73.990086,40.740681],zoom:17.802,bearing:-138,pitch:54,altitude:0})
  const flatiron=city.landmarks.find(m=>m.id==='flatiron')
  const park=city.landmarks.find(m=>m.id==='high-line')
  assert.ok(shownModels(camera).includes(park),'its enclosing square crosses a clipping plane')
  const visible=shownModels(camera,true)
  assert.ok(visible.includes(flatiron))
  assert.ok(!visible.includes(park))
  assert.ok(shownModels(phone(park),true).includes(park))
})

test('keep the edge of a site, its shadow, moving features and custom shots',()=>{
  // A diagonal side of the view falls between the disc and its enclosing
  // square. Move the side in and out without changing the projection.
  const model={position:[0,0,0],height:30,radius:1000}
  const shot=(distance,m=model,shot)=>({
    city:{landmarks:[m]},planes:[[1,1,0,-distance*Math.SQRT2]],view:{zoom:18},
    intersects:()=>true,depth:()=>1,focal:1,shot
  })
  assert.deepEqual(shownModels(shot(1200),true),[])
  assert.deepEqual(shownModels(shot(1000),true),[model])
  assert.deepEqual(shownModels(shot(1080),true),[model])
  assert.equal(shownModels(shot(1200,{...model,motion:[[0,0,0,0]]}),true).length,1)
  assert.equal(shownModels(shot(1200,model,{}),true).length,1)
})

test('cached tops follow the city when the preview gains the rest of its terrain',()=>{
  const tower={position:[0,0,0],radius:20,height:45}
  const grid=value=>({x:0,y:0,width:2,height:2,step:8,values:new Int16Array(4).fill(value)})
  const c={city:{landmarks:[tower],relief:grid(0)},view:{zoom:18},
    intersects:(_x,_y,_radius,top)=>top>50,focal:1,depth:()=>1}
  assert.deepEqual(shownModels(c),[])
  c.city.relief=grid(32)
  assert.deepEqual(shownModels(c),[tower])
})

test('keep the survey order and all visible discs as a phone turns',()=>{
  for(const zoom of [14,16,18])for(let bearing=-180;bearing<180;bearing+=15){
    const c=phone({center:[-73.989,40.746],zoom,pitch:60,bearing,altitude:0})
    const visible=shownModels(c,true)
    const expected=city.landmarks.filter(m=>{
      if(m.consist&&zoom<15.5)return false
      const [x,y,z]=m.position,top=groundAt(city.relief,x,y)+z+m.height
      return c.intersects(x,y,m.radius,top)&&Math.max(m.radius,m.height*.5)/
        Math.max(.001,c.depth(x,y,top*.55)/c.focal)>.7
    })
    assert.deepEqual(shownModels(c),expected)
    assert.deepEqual(visible,expected.filter(m=>visible.includes(m)))
    for(const m of expected)if(!visible.includes(m)){
      const [x,y,z]=m.position,top=groundAt(city.relief,x,y)+z+m.height
      assert.ok(c.planes.some(([a,b,h,d])=>
        a*x+b*y+Math.max(0,h*top)+d+(m.radius+m.height)*Math.hypot(a,b)<0),m.id)
    }
  }
})

test('a low sun on the first frame or after a lighting change keeps distant casters',async t=>{
  const {Stream}=await source('src/stream.ts')
  const camera=phone({center:[-73.990086,40.740681],zoom:17.802,bearing:-138,pitch:54,altitude:0})
  const before={Worker:globalThis.Worker,window:globalThis.window}
  t.after(()=>Object.assign(globalThis,before))
  globalThis.window=globalThis
  globalThis.Worker=class{postMessage(){}terminate(){}}
  t.mock.method(globalThis,'fetch',()=>new Promise(()=>{}))
  const renderer={quality:'auto',sceneLight:{sun:[0,0,1]}}
  const stream=new Stream(renderer,city,'/',()=>{},e=>{throw e},'worker.js')
  t.after(()=>stream.destroy())
  for(const [altitude,wanted] of [[undefined,true],[9,true],[51,false],[19,true],[30,false]]){
    camera.sunAltitude=altitude
    stream.update(camera,false)
    assert.equal(stream.models.some(([file])=>file.includes('high-line')),wanted,'sun '+altitude)
  }
})
