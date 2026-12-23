import test from 'node:test'
import assert from 'node:assert/strict'
import {source} from '../modules.mjs'

const {modelAsset}=await source('src/tiles/spatial.ts')
const light='small.bkm',full='full.bkm'
const landmark={position:[0,0,0],radius:50,height:100,detail:60,file:full,overview:light}
// The landmark covers focal/depth times its radius on screen.
const camera=(size,away)=>({target:[away,0,0],near:1,focal:1000,depth:()=>50*1000/size})
const pick=(size,away,compact,m=landmark)=>modelAsset(m,camera(size,away),compact).file

test('a small screen keeps surrounding landmarks light for twice as long',()=>{
  assert.equal(pick(59,500,false),light)
  assert.equal(pick(61,500,false),full)
  assert.equal(pick(61,500,true),light)
  assert.equal(pick(119,500,true),light)
  assert.equal(pick(121,500,true),full)
})

test('the landmark in the middle keeps its usual threshold',()=>{
  assert.equal(pick(59,0,true),light)
  assert.equal(pick(61,139,true),full)
  assert.equal(pick(61,140,true),light)
  // A large site counts as the subject anywhere on its grounds.
  assert.equal(modelAsset({...landmark,radius:300},{...camera(61,299),depth:()=>300*1000/61},true).file,full)
})

test('the opening preview and the stream agree on the subject',()=>{
  for(const size of [30,61,100,121])for(const away of [0,100,139])
    assert.equal(pick(size,away,true),pick(size,away))
})

test('a landmark with one model always uses it',()=>{
  assert.equal(pick(10,500,true,{...landmark,overview:undefined}),full)
})
