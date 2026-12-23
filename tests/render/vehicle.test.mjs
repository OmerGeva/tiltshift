import test from 'node:test'
import assert from 'node:assert/strict'
import {source} from '../modules.mjs'
const {rgb}=await source('src/gl/color.ts')
const {navigationMesh}=await source('src/gl/pointer/vehicle.ts')
const {drawRange,place}=await source('src/gl/pointer/pose.ts')

test('cab and position dot share one bounded upload and switch at road scale',()=>{
  const art=navigationMesh('taxi')
  const {vertices,indices,split}=art
  assert.ok(vertices.every(Number.isFinite))
  assert.ok(indices.every(i=>i<vertices.length/10))
  const style={art,kind:'navigation',size:41,maxWidth:4,showHeading:true}
  for(const [mpp,street] of [[.1,true],[.5,false]]){
    const {onRoad,uniforms}=place(style,400,300,{pixel:[200,150],ll:[0,0],night:0,heading:60,bearing:25,pitch:35,mpp})
    assert.equal(onRoad,street)
    assert.equal(uniforms.bead,+!street)
    const {first,count}=drawRange(style,indices.length,onRoad)
    assert.equal(first,street?split:0)
    assert.ok(count>300&&count<6000)
    for(const index of indices.slice(first,first+count)){
      const [x,y,z,nx,ny,nz,finish]=vertices.subarray(index*10,index*10+7)
      if(finish<0)continue
      assert.equal(finish>=3,street)
      assert.ok(Math.abs(x)<=.501&&Math.abs(y)<=1.01&&z<=.88&&z>=0)
      assert.ok(Math.abs(Math.hypot(nx,ny,nz)-1)<1e-5)
    }
  }
  assert.deepEqual(drawRange({},42,true),{first:0,count:42})
  assert.equal(navigationMesh('arrow'),undefined)
})

test('custom geometry is centered and grounded without mutating the input',()=>{
  const positions=Float32Array.of(1,2,3, 3,2,3, 2,6,3)
  const art=navigationMesh({parts:[{positions,indices:Uint16Array.of(0,1,2),color:'#abc'}]})
  const start=art.indices[art.split]*10
  assert.deepEqual([...art.vertices.slice(start,start+10)].map(x=>+x.toFixed(3)),
    [-.5,-1,.012,0,0,1,3,.667,.733,.8])
  assert.equal(positions[0],1)
  assert.deepEqual(rgb('#aBC'),rgb('#aabbcc'))
  assert.doesNotThrow(()=>navigationMesh({parts:[{positions,color:'#f31'}]}))
  const invalid=(part)=>assert.throws(()=>navigationMesh({parts:[{positions,color:'#f31',...part}]}),RangeError)
  invalid({indices:[0,1,3]})
  invalid({indices:[0,0,0]})
  invalid({positions:[0,0,0,0]})
  invalid({positions:[0,0,1,0,1,2,NaN,0,1]})
  invalid({indices:new Float32Array(60003)})
  invalid({color:'red'})
  assert.throws(()=>navigationMesh('unknown'),RangeError)
})

test('OBJ models support Y-up or Z-up, relative indices, UVs and quads',()=>{
  const color='#abc'
  const obj=['# model','mtllib ignored.mtl','v 1 2 3','v 3 2 3','v 3 6 3','v 1 6 3',
    'f 1/1/3 2//1 -2/8 -1 # top'].join('\r\n')
  const reference=navigationMesh({parts:[{color,positions:[1,2,3,3,2,3,3,6,3,1,6,3],indices:[0,1,2,0,2,3]}]})
  assert.deepEqual(navigationMesh({obj,up:'z',color}),reference)
  const yUp='v 1 3 -2\nv 3 3 -2\nv 3 3 -6\nv 1 3 -6\nf 1 2 3 4'
  assert.deepEqual(navigationMesh({obj:yUp,color}),reference)
  for(const bad of ['', 'v 0 x 4', 'f 1 2 3',obj+'\nf -5 1 2',obj+'\nf 1 2',obj+'\nf 0 2 3',
    obj+'\nf 1.5 2 3',obj+'\nf 1 2 3'.repeat(20000),'x'.repeat(2097153)])
    assert.throws(()=>navigationMesh({obj:bad}),RangeError)
  assert.throws(()=>navigationMesh({obj,up:'x'}),RangeError)
})
