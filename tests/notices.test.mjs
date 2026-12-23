import {readFile} from 'node:fs/promises'
import assert from 'node:assert/strict'
import test from 'node:test'
import {bundled} from '../scripts/notices.mjs'

test('both MapLibre builds ship a notice for all bundled code',async()=>{
  const names=await bundled()
  assert(names.includes('earcut')&&names.includes('murmurhash-js'))
  for(const file of ['dist/maplibre-license.txt','dist/maplibre-webgpu/LICENSE.txt']){
    const text=await readFile(file,'utf8')
    for(const name of names){
      const at=text.indexOf('\n'+name+' · ')
      assert(at>0,file+' misses '+name)
      assert.match(text.slice(at).split('-'.repeat(79))[0],/copyright/i,name)
    }
    for(const owner of ['MapLibre contributors','Evan Wallace','Mike Bostock','Gary Court','grid-index','whoots-js','Sideway Inc'])
      assert(text.includes(owner),file+' misses '+owner)
  }
})
