import {readFile} from 'node:fs/promises'
import assert from 'node:assert/strict'
import test from 'node:test'
import {execFileSync} from 'node:child_process'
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

test('the npm package carries every license, and its notice has no dead links',async()=>{
  const [{files}]=JSON.parse(execFileSync('npm',['pack','--dry-run','--json','--ignore-scripts'],{encoding:'utf8',shell:process.platform==='win32'}))
  const paths=files.map(f=>f.path)
  for(const file of ['LICENSE','NOTICE.md','dist/maplibre-webgpu/LICENSE.txt'])assert(paths.includes(file),'Missing '+file)
  // Earcut is compiled into all of these. The route entry has only our code.
  for(const file of paths.filter(f=>/^dist\/(?!types|maplibre-webgpu|route).*\.js$/.test(f)))
    assert.match(await readFile(file,'utf8'),/^\/\*! Earcut\s+ISC License\s+Copyright \(c\) \d+, Mapbox/,file)
  for(const [,link] of (await readFile('NOTICE.md','utf8')).matchAll(/\]\(([^)]+)\)/g))assert.match(link,/^https:/,link)
})
