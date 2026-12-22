import test from 'node:test'
import assert from 'node:assert/strict'
import {source} from '../modules.mjs'
const {pointerMesh}=await source('src/gl/pointer/mesh.ts')

test('a compact rounded arrow with a matching circular outline, no textures',()=>{
  const {vertices,indices}=pointerMesh()
  assert.ok(indices instanceof Uint16Array)
  assert.ok(vertices.byteLength+indices.byteLength<46000)
  assert.equal(vertices.length%10,0)
  assert.ok(vertices.every(Number.isFinite))
  const body=[]
  for(let i=0;i<vertices.length;i+=10){
    const [x,y,z,nx,ny,nz,finish,dx,dy]=vertices.subarray(i,i+10)
    assert.ok(Math.abs(Math.hypot(nx,ny,nz)-1)<1e-5)
    assert.ok(Math.abs(Math.hypot(dx,dy)-1)<1e-5)
    if(finish>=0)body.push([x,y,z])
  }
  const dimensions=[0,1,2].map(j=>{
    const p=body.map(v=>v[j])
    return Math.max(...p)-Math.min(...p)
  })
  const [width,length,depth]=dimensions
  assert.ok(width<1&&width>.85)
  assert.ok(length>width&&length/width<1.08)
  assert.ok(depth>.24&&depth<.35)
  assert.ok(indices.every(i=>i<vertices.length/10))
  // Every triangle is real in both forms, including the concave heel.
  for(const dot of [0,.5,1]){
    const vertex=i=>{
      const [x,y,z,,,,,a,b,r]=vertices.subarray(10*i,10*i+10)
      return [x*(1-dot)+dot*a*r*.5,y*(1-dot)+dot*b*r*.5,z]
    }
    for(let i=0;i<indices.length;i+=3){
      const a=vertex(indices[i])
      const delta=j=>vertex(indices[i+j]).map((k,n)=>k-a[n])
      const [x,y,z]=delta(1),[u,v,w]=delta(2)
      assert.ok(Math.hypot(y*w-z*v,z*u-x*w,x*v-y*u)>1e-7)
    }
  }
})
