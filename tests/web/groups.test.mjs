import assert from 'node:assert/strict'
import test from 'node:test'
import {groupCities,groupOf,placesOf} from '../../site/ui/groups.js'

const lot=(id,name,origin,place=id)=>({id,name,origin,places:[{id,name:place}]})
const berlin=[13.38,52.52]

test('separate lots in one city make one entry',()=>{
  const groups=groupCities([lot('gate','Berlin',berlin,'Gate'),lot('hall','London',[-.1,51.5]),lot('club','Berlin',[13.44,52.51],'Club')])
  assert.deepEqual(groups.map(g=>[g.name,g.regions.length]),[['Berlin',2],['London',1]])
  assert.equal(groupOf(groups,'club'),groups[0])
  assert.equal(groupOf(groups,'nowhere'),undefined)
  assert.deepEqual(placesOf(groups[0]),[{city:'club',id:'club',name:'Club'},{city:'gate',id:'gate',name:'Gate'}])
})
test('a longer form of a name joins the city and leaves its short name',()=>{
  const groups=groupCities([lot('a','Miami, Florida',[-80.19,25.77]),lot('b','Miami',[-80.2,25.78]),lot('c','Miami Beach, Florida',[-80.13,25.79])])
  assert.deepEqual(groups.map(g=>g.name),['Miami','Miami Beach, Florida'])
})
test('towns far apart can share a name',()=>{
  const groups=groupCities([lot('green','Lexington, Massachusetts',[-71.23,42.45]),lot('farm','Lexington, Kentucky',[-84.5,38.04])])
  assert.equal(groups.length,2)
})
test('a pack keeps its own order and hides details',()=>{
  const pack={id:'p',name:'Pack',origin:[0,0],places:[{id:'z',name:'Z'},{id:'d',name:'D',group:'detail'},{id:'a',name:'A'}]}
  const [group]=groupCities([pack])
  assert.deepEqual(placesOf(group).map(p=>p.id),['z','a'])
  assert.deepEqual(placesOf(group,'d').map(p=>p.id),['z','d','a'])
})
