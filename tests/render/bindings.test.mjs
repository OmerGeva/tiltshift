import test from 'node:test'
import assert from 'node:assert/strict'
import {source} from '../modules.mjs'

const {Instances}=await source('src/gl/instances.ts')
const {Program}=await source('src/gl/renderer.ts')

test('a linked shader queries the driver once for its uniform count',()=>{
  const names=['sun','opacity','shadow']
  let counts=0,used=0
  const gl=new Proxy({
    getProgramParameter(_,p){
      if(p==='LINK_STATUS')return true
      assert.equal(p,'ACTIVE_UNIFORMS')
      counts++
      return names.length
    },
    getShaderParameter(){assert.fail('a linked program has already compiled both shaders')},
    getActiveUniform(_,i){return {name:names[i]}},
    getUniformLocation(_,name){return name},
    useProgram(){used++}
  },{get:(o,name)=>o[name]??(/^[A-Z_]+$/.test(name)?name:()=>{})})
  const p=new Program(gl,'','',true)
  assert.equal(counts,0)
  assert.deepEqual(Object.keys(p.use()),names)
  p.use()
  assert.equal(used,2)
  assert.equal(counts,1)
})

test('shadow, scene and light passes keep separate arrays and upload the current instances',()=>{
  let vao,buffer
  const layouts=new Map(),uploads=[],deleted=[]
  const gl={
    FLOAT:1,ARRAY_BUFFER:2,STREAM_DRAW:3,
    createBuffer:()=>({}),deleteBuffer:b=>deleted.push(b),
    bindVertexArray:v=>{vao=v},
    bindBuffer:(_,b)=>{buffer=b},
    bufferData:(_target,data,_usage,offset,length)=>uploads.push([vao,buffer,data[offset],length]),
    enableVertexAttribArray:i=>assert.ok(i===5||i===6),
    vertexAttribDivisor:(i,divisor)=>assert.equal(divisor,1),
    vertexAttribPointer(i,n,format,normalized,stride,start){
      assert.deepEqual([n,format,normalized,stride,start],[i===5?4:3,gl.FLOAT,false,28,i===5?0:16])
      if(!layouts.has(vao))layouts.set(vao,new Map())
      const row=layouts.get(vao)
      assert.ok(!row.has(i),'set up each attribute once per array')
      row.set(i,buffer)
    }
  }
  const objects=[7,3,1,1,1].map((length,lod)=>Array.from({length},(_,kind)=>({vao:{kind,lod}})))
  const glow={},instances=new Instances(gl,'auto',objects,glow)
  const [pole,halo]=instances.lights
  const send=(list,value)=>{
    list.count=0
    list.append(new Float32Array(7).fill(value),0,7)
    list.bind(true)
  }
  for(let frame=1;frame<=3;frame++){
    send(pole,-frame) // shadow
    send(pole,frame)  // scene
    pole.bind(false)  // the pole's light uses that same scene buffer
    assert.equal(vao,objects[0][4].vao)
    send(halo,frame+10)
    assert.equal(vao,glow)
  }
  assert.equal(layouts.size,2)
  assert.notEqual(layouts.get(glow).get(5),layouts.get(objects[0][4].vao).get(5))
  assert.deepEqual(uploads.map(u=>u[2]),[-1,1,11,-2,2,12,-3,3,13])
  for(const [v,b,,length] of uploads){
    assert.equal(length,7)
    for(const i of [5,6])assert.equal(layouts.get(v).get(i),b)
  }
  instances.destroy()
  assert.ok(uploads.every(([,b])=>deleted.includes(b)))
})
