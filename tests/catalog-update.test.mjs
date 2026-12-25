import assert from 'node:assert/strict'
import test from 'node:test'
import {withModels,placeLinks,withAudit} from '../scripts/catalog-update.mjs'

test('two builds of the same city keep both additions and the current home',()=>{
  const model=(id,order,group)=>({id,order,group,name:id})
  const a=model('a',1,'detail'),b=model('b',2,'place'),c=model('c',3,'place')
  const city=withModels({home:{id:'b'},landmarks:[b,c]},{landmarks:[a,c]},new Set(['a']))
  assert.deepEqual(city.home,{id:'a'})
  assert.deepEqual(city.landmarks,[a,b,c])
  assert.deepEqual(placeLinks(city.landmarks).map(p=>p.id),['b','c','a'])
})

test('rebase preserves a concurrently added source and removes unused building numbers',()=>{
  const model=(id,record)=>({id,sources:[{dataset:'nyc-footprints',record}]})
  const audit=(models,ids)=>({models,live:{cited:ids.length,buildings:Object.fromEntries(ids.map(id=>[id,{bin:id}]))}})
  const current=audit([model('a','1000001'),model('b','1000002')],['1000001','1000002'])
  const built=audit([model('a','1000003')],['1000003'])
  const result=withAudit(current,built,new Set(['a']))
  assert.deepEqual(result.models,[built.models[0],current.models[1]])
  assert.deepEqual(Object.keys(result.live.buildings),['1000002','1000003'])
  assert.equal(result.live.cited,2)
})
