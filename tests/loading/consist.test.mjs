import test from 'node:test'
import assert from 'node:assert/strict'
import {source} from '../modules.mjs'

const {trailingCars}=await source('src/tiles/consist.ts')
const {displacement}=await source('src/camera.ts')
test('cars share a mesh but sample their own grade across the loop boundary',()=>{
  const lead={id:23,offset:[0,0,0],motion:[[0,0,0,0],[3,0,30,3],[6,0,60,0],[12,0,0,0]]}
  const cars=trailingCars(lead,[8,1.5])
  assert.equal(cars.length,7)
  cars.forEach((car,i)=>{
    assert.equal(car.id,lead.id)
    assert.notEqual(car.offset,lead.offset)
    assert.ok(car.motion.every(([t],j)=>!j||t>car.motion[j-1][0]))
    for(let t=0;t<=12;t+=.25){
      const expected=displacement(lead.motion,(12+t-(i+1)*1.5)%12)
      displacement(car.motion,t).forEach((v,k)=>assert.ok(Math.abs(v-expected[k])<1e-9))
    }
  })
  assert.deepEqual(trailingCars(lead,[99,.01]),[])
})
