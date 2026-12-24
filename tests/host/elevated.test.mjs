import {test} from 'node:test'
import assert from 'node:assert/strict'
import {source} from '../modules.mjs'
const {ElevatedRoute}=await source('src/camera/elevated.ts')

test('bridge stripe and rounded arrow use the same grade and landmark datum',()=>{
  const city={origin:[0,0],scale:[100000,100000],landmarks:[{id:'span',position:[0,0,4]}]}
  const route=new ElevatedRoute('span',[[0,0,8],[0,.001,18],[0,.002,12]])
  const uploaded=[],released=[]
  const engine={upload(mesh){
    const batch={mesh,destroy(){released.push(this)}}
    uploaded.push(batch)
    return batch
  }}
  const first=route.trip.distanceAt(1)
  const scene=[]
  route.update(first/2)
  route.draw(engine,city,scene)
  const [stripe,arrow]=scene
  const vertices=new Float32Array(stripe.mesh.vertices)
  assert.ok(Math.abs(vertices[2]-12.085)<.001)
  assert.ok(Math.abs(vertices[6*8+2]-22.085)<.001)
  assert.ok(arrow.mesh.indices.length>1000)
  assert.deepEqual(arrow.offset,[0,50,17.12])
  assert.equal(route.elevation(first/2,city),17)
  route.update(first*.9)
  route.draw(engine,city,[])
  assert.equal(uploaded.length,2)
  route.update(route.trip.length)
  route.draw(engine,city,[])
  assert.deepEqual(uploaded[2].offset,[0,200,16.12])
  route.release()
  assert.deepEqual(released,[arrow,stripe,uploaded[2]])
})
