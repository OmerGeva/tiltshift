import test from 'node:test'
import assert from 'node:assert/strict'
import {readFile} from 'node:fs/promises'
import {source} from '../modules.mjs'

const {Camera}=await source('src/camera.ts')
const {crowded,visibleCells,limits,mobile}=await source('src/tiles/spatial.ts')
const city=JSON.parse(await readFile('tiles/new-york/city.json','utf8'))
const leaves=cells=>cells.flatMap(c=>c.children.length?leaves(c.children):[c])
const levels=(zoom,budget)=>{
  const view={center:[-73.9845,40.7549],zoom,pitch:55,bearing:29,altitude:0}
  const count=[0,0,0,0]
  for(const c of leaves(visibleCells(new Camera(city,view,390,844),budget)))count[c.level]++
  return count
}

test('a phone holds few kilometre tiles over Midtown until it is close',()=>{
  // Each of these tiles can take 5 MB of the 44 MB that a phone may use.
  assert.ok(levels(15,mobile)[2]<=2)
  assert.ok(levels(15.5,mobile)[2]<=3)
  assert.ok(levels(15.5,mobile)[2]<levels(15.5,limits)[2])
})

test('a phone still gets street detail up close',()=>{
  assert.ok(levels(17,mobile)[3]>0)
  assert.equal(levels(18,mobile)[0]+levels(18,mobile)[1],0)
})

test('only tower districts wait, not hills or low neighbourhoods',async()=>{
  assert.equal(crowded(city,0,0),true)
  for(const id of ['boston','austin','san-francisco','washington-dc']){
    const other=JSON.parse(await readFile(`tiles/${id}/city.json`,'utf8')),view={...other.home,zoom:15,pitch:55,bearing:29,altitude:0}
    const camera=new Camera(other,view,390,844)
    assert.ok(leaves(visibleCells(camera,mobile)).some(c=>c.level===2),id+' lost its kilometre tiles')
  }
  assert.equal(crowded({...city,ceilings:undefined},0,0),false)
})
