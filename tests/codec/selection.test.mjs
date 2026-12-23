import assert from 'node:assert/strict'
import test from 'node:test'
import {bytes,json} from '../modules.mjs'
import {city,typescript,decodeModel} from './compare.mjs'

const {terrain,ways,masks}=city('new-york')
const tile=level=>typescript(bytes('tiles/new-york/'+level+'/0_0.bkt'),masks(level,'0_0.bkt'),terrain,ways)

test('detailed tiles still point to entire individual buildings after compaction',()=>{
  const coarse=tile('1')
  assert.equal(coarse.field?.owners,undefined)
  for(const level of ['2','3']){
    const mesh=tile(level)
    const {owners,spans,values}=mesh.field
    assert.equal(owners.length,values.length)
    assert.equal(spans.length%6,0)
    assert.ok(spans.length>6)
    const v=new Uint32Array(mesh.vertices)
    const z=new Float32Array(mesh.vertices)
    const used=new Set()
    for(let i=0;i<owners.length;i++)if(owners[i]){
      const k=(owners[i]-1)*6
      assert.ok(k<spans.length&&values[i]>0&&values[i]<=spans[k+3]*10+1)
      used.add(k)
    }
    assert.ok(used.size>1)
    let end=0
    for(let k=0;k<spans.length;k+=6){
      const first=spans[k+4],last=spans[k+5]
      assert.ok(first>=end&&first<=last&&last<=v.length/8)
      if(used.has(k))assert.ok(first<last)
      for(let i=first;i<last;i++){
        const material=v[8*i+4]
        assert.ok((material&255)>=32&&(material&255)<48)
        assert.equal((material>>>8)&255,spans[k+2])
        assert.ok(z[8*i+2]<=spans[k+3]+.001)
      }
      end=last
    }
  }
})

test('the Flatiron plaza keeps its drape flag separate from the tower and the material',()=>{
  const model=json('tiles/new-york/city.json').landmarks.find(m=>m.id==='flatiron')
  const mesh=decodeModel(bytes('tiles/new-york/'+model.file),model.position,terrain)
  const v=new Uint8Array(mesh.vertices)
  let draped=0,solid=0
  for(let i=0;i<v.length;i+=32){
    assert.ok(v[i+16]<128)
    if(v[i+15])draped++
    else solid++
  }
  assert.ok(draped>0&&solid>0)
  for(let i=0;i<mesh.indices.length;i+=3){
    // Terrain subdivision adds new vertices along the plaza.
    const flag=j=>v[mesh.indices[i+j]*32+15]
    assert.equal(flag(0),flag(1))
    assert.equal(flag(0),flag(2))
  }
  assert.equal(mesh.field.owners,undefined)
  assert.equal(mesh.field.spans,undefined)
})
