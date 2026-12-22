import test from 'node:test'
import assert from 'node:assert/strict'
import {source} from '../modules.mjs'

const {RouteMotion}=await source('src/camera/motion.ts')

test('each fix moves along the route, stops at the last observation and rejects stale progress',()=>{
  const motion=new RouteMotion(),stamp=1788040080000
  assert.ok(motion.push(14,{timestamp:stamp,speed:10},40,11))
  assert.equal(motion.sample(40).metres,14)
  assert.ok(motion.push(24,{timestamp:stamp+1000,speed:10},1040,11))
  assert.equal(motion.sample(1040).metres,14)
  const middle=motion.sample(1540)
  assert.ok(middle.metres>16&&middle.metres<21&&!middle.done)
  assert.equal(motion.push(52,{timestamp:stamp+950},1540,11),false)
  assert.equal(motion.push(55,{timestamp:stamp+1000},1540,11),false)
  assert.deepEqual(motion.sample(1540),middle)
  assert.equal(motion.sample(2040).metres,24)
  assert.equal(motion.sample(22040).metres,24)
  assert.equal(motion.sample(22040).done,true)
  assert.equal(motion.sample(22040).velocity,0)
  motion.push(22.1,{timestamp:stamp+23000,speed:0},23100,11)
  assert.equal(motion.sample(24500).metres,24)
  assert.throws(()=>motion.push(40,{timestamp:NaN},24000,11),RangeError)
  assert.throws(()=>motion.push(40,{speed:-1},24000,11),RangeError)
  assert.throws(()=>motion.push(Infinity,{},24000,11),RangeError)
})

test('arriving mid-segment preserves position and velocity with no frame-rate dependency',()=>{
  function make(){
    const motion=new RouteMotion()
    motion.push(0,{speed:11},0,11)
    motion.push(11,{speed:11},1000,11)
    const a=motion.sample(1780)
    motion.push(21,{speed:10},1780,11)
    const b=motion.sample(1780)
    assert.equal(a.metres,b.metres)
    assert.ok(Math.abs(a.velocity-b.velocity)<1e-8)
    assert.equal(a.speed,b.speed)
    return motion
  }
  const at60=make(),at120=make()
  for(let i=0;i<=60;i++){
    const t=1780+1000*i/60
    at120.sample(t-1000/120)
    assert.deepEqual(at60.sample(t),at120.sample(t))
  }
  assert.equal(at60.sample(3000).metres,21)
  assert.ok(at60.sample(3000).speed>10)
})

test('a fresh fix after a dropout restarts from rest, capped at 1100 ms',()=>{
  const motion=new RouteMotion()
  motion.push(12,{speed:10},0,11)
  motion.push(22,{speed:10},1000,11)
  motion.push(63.7,{speed:8},6500,11)
  assert.equal(motion.sample(6500).metres,22)
  assert.equal(motion.sample(6500).velocity,0)
  assert.ok(motion.sample(6750).metres>22)
  assert.equal(motion.sample(7600).metres,63.7)
  assert.equal(motion.sample(7600).done,true)
})

test('uneven fixes cannot reverse, overshoot, or oscillate at a stop',()=>{
  const motion=new RouteMotion()
  let m=0,time=0,high=0,previous=0
  for(let i=0;i<200;i++){
    time+=[250,970,20,1022,550,1150,89][i%7]
    m+=[.1,9,0,8,1,2,-.8,.1,10][i%9]
    const measured=i%3===0?{}:{speed:i%2?0:22}
    high=Math.max(high,m)
    const prior=motion.sample(time)
    motion.push(m,measured,time,10)
    if(i)assert.equal(motion.sample(time).metres,prior.metres)
    const next=[250,970,20,1022,550,1150,89][(i+1)%7]
    for(let t=0;t<next;t+=5){
      const {metres,speed}=motion.sample(time+t)
      assert.ok(metres>=previous-1e-8&&metres<=high+1e-8)
      assert.ok(speed>=0&&speed<=65)
      previous=metres
    }
  }
  assert.ok(Math.abs(motion.sample(time+5000).metres-high)<1e-8)
  assert.ok(motion.push(1000,{timestamp:time+1},time+1,11,true))
  assert.equal(motion.sample(time+1).metres,1000)
  assert.ok(motion.sample(time+1).done)
})
