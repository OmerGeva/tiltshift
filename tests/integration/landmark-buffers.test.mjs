import assert from 'node:assert/strict'
import test from 'node:test'
import {source} from '../modules.mjs'

const {MeshBatch}=await source('src/gpu/batch.ts')
// Node executes each test file in a separate process.
globalThis.GPUBufferUsage??={VERTEX:1,INDEX:2,COPY_DST:8}
const device={
  createBuffer({size,mappedAtCreation}){
    assert.ok(mappedAtCreation)
    const data=new ArrayBuffer(size)
    return {size,data,getMappedRange:()=>data,unmap(){},destroy(){this.released=true}}
  }
}
const input=()=>new Uint32Array([
  1,2,3,0xff817f04,0x11001140,0,0,0,
  4,5,6,0xfefd7f05,0x22002241,0,0,0,
  7,8,9,0x01020304,0x33003342,0,0,0
])
function upload(words,options={}) {
  return new MeshBatch(device,{upload(){}},{
    vertices:words.buffer,indices:new Uint32Array([2,1,0]),instances:[],labels:[],
    field:{values:new Uint16Array([1])},...options
  })
}
test('one packed model buffer serves both normal and highlighted draws',()=>{
  const src=input(),original=src.slice(),batch=upload(src)
  const packed=new Uint32Array(batch.vertices.data)
  assert.equal(batch.shape,'model')
  assert.equal(batch.vertexCount,3)
  assert.equal(batch.bytes,3*20+12+2)
  for(let i=0;i<3;i++)assert.deepEqual(packed.slice(i*5,i*5+5),src.slice(i*8,i*8+5))
  assert.deepEqual(src,original)
  batch.tint(new Uint8Array(12).fill(128))
  assert.equal(batch.shape,'paintedModel')
  const overlay=batch.colors
  assert.equal(overlay.size,3*4)
  batch.tint()
  assert.ok(overlay.released)
  assert.equal(batch.shape,'model')
  batch.destroy()
  assert.ok(batch.vertices.released)
})

test('textures and dimensions keep every vertex lane, including the sign of zero',()=>{
  for(const word of [21,22,23]){
    const src=input()
    src[word]=0x80000000
    const batch=upload(src)
    assert.equal(batch.shape,'full')
    assert.deepEqual(new Uint32Array(batch.vertices.data),src)
    batch.tint(new Uint8Array(12))
    assert.equal(batch.shape,'painted')
  }
})

test('terrain, instanced shapes and survey spans keep their original layouts',()=>{
  for(const options of [{field:undefined},{field:{spans:new Float32Array(6),values:new Uint16Array(1)}},
    {groundIndices:3},{compact:true}]){
    const src=input(),batch=upload(src,options)
    assert.equal(batch.shape,options.compact?'compact':'full')
    assert.deepEqual(new Uint32Array(batch.vertices.data),src)
  }
})
