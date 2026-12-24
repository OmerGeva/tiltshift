import test from 'node:test'
import assert from 'node:assert/strict'
import {source} from '../modules.mjs'

const {Batch}=await source('src/gl/renderer.ts')

// Reconstruct what the VAO will read from the actual uploaded buffer.
function upload(words,extra={}) {
  let bytes
  const attributes=[],divisors=[]
  const gl={
    ARRAY_BUFFER:1,ELEMENT_ARRAY_BUFFER:2,BYTE:3,FLOAT:4,UNSIGNED_BYTE:5,UNSIGNED_SHORT:6,
    createVertexArray(){return {}},createBuffer(){return {}},
    bindBuffer(){},bindVertexArray(){},enableVertexAttribArray(){},
    bufferData(target,data){if(target===1)bytes=new Uint8Array(data.buffer??data)},
    vertexAttribPointer(i,n,type,normalized,stride,offset){
      const length=n*(type===this.FLOAT?4:type===this.UNSIGNED_SHORT?2:1)
      attributes[i]={length,stride:stride||length,offset}
    },
    vertexAttribDivisor(i,d){divisors[i]=d}
  }
  const indices=new Uint32Array([0,1,2])
  const batch=new Batch(gl,{vertices:words.buffer,indices,instances:[],labels:[],
    field:{values:new Uint16Array(1)},...extra})
  function read(i) {
    return attributes.flatMap(({stride,offset,length},slot)=>{
      const at=offset+stride*(divisors[slot]?0:i)
      return [...bytes.subarray(at,at+length)]
    })
  }
  return {batch,bytes,read,divisors}
}

const triangle=()=>new Uint32Array([
  1,2,3,0xffabc123,0x80809047,0,0,0,
  4,5,6,0x80000876,0x11223340,0,0,0,
  7,8,9,0x88776655,0xfedcba41,0,0,0
])

test('plain model draws reuse zero attributes without changing any vertex',()=>{
  const words=triangle(),expected=new Uint8Array(words.buffer.slice(0))
  const {batch,bytes,read,divisors}=upload(words)
  assert.equal(batch.vertexCount,3)
  assert.equal(bytes.length,8+3*20)
  assert.equal(batch.bytes,bytes.length+12+2)
  assert.deepEqual(divisors.slice(3),[1,1])
  assert.deepEqual([0,1,2].flatMap(read),[...expected])
  assert.deepEqual(new Uint8Array(words.buffer),expected)
})

test('any UV or dimension keeps the original layout, even on the final corner',()=>{
  for(const offset of [5,6,7]){
    const words=triangle()
    words[16+offset]=0x80000000
    const {bytes,read,divisors}=upload(words)
    assert.equal(bytes.buffer,words.buffer)
    assert.equal(divisors.length,0)
    assert.deepEqual([0,1,2].flatMap(read),[...new Uint8Array(words.buffer)])
  }
})

test('instance prototypes, survey vertex ranges and terrain retain their own strides',()=>{
  for(const extra of [{field:undefined},{field:{values:new Uint16Array(1),spans:new Float32Array(6)}},
      {groundIndices:3},{compact:true}]){
    const words=triangle()
    const {bytes,divisors}=upload(words,extra)
    assert.equal(bytes.buffer,words.buffer)
    assert.equal(divisors.length,0)
  }
})
