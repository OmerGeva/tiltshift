// Run with node --test tests/website/opening-speed.test.mjs
import assert from 'node:assert/strict'
import test from 'node:test'
import {fastOpening} from '../../site/home/planet.js'

const file=(size,start,end)=>({startTime:start-80,responseStart:start,responseEnd:end,
  encodedBodySize:size,transferSize:size+300})
const globe=file(80000,220,620),script=file(84000,200,640)

test('the small texture shares the opening connection with page scripts',()=>{
  assert.equal(fastOpening(globe,[globe]),false)
  assert.equal(fastOpening(globe,[globe,script]),true)
  const slow=file(80000,220,1200)
  assert.equal(fastOpening(slow,[slow,script]),false)
})

test('a cached or revalidated body is not a fresh download',()=>{
  assert.equal(fastOpening(globe,[globe,{...script,transferSize:0}]),false)
  assert.equal(fastOpening(globe,[globe,{...script,transferSize:300}]),false)
  assert.equal(fastOpening({...globe,transferSize:0},[script]),false)
})

test('unrelated transfers and unavailable timing cannot delay the opening city',()=>{
  assert.equal(fastOpening(globe,[globe,file(300000,80,210),file(300000,720,900)]),false)
  assert.equal(fastOpening(undefined,[script]),false)
  assert.equal(fastOpening({...globe,responseStart:0},[script]),false)
  assert.equal(fastOpening(file(80000,220,220),[script]),false)
})
