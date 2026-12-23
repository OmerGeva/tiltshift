import test from 'node:test'
import assert from 'node:assert/strict'
import {mkdir,mkdtemp,readFile,rm} from 'node:fs/promises'
import {tmpdir} from 'node:os'
import {join} from 'node:path'
import {gunzipSync} from 'node:zlib'
import {nearby} from '../../scripts/site.mjs'

test('the page gets an exact copy of every file a map opens with',async t=>{
  const out=await mkdtemp(join(tmpdir(),'tiltshift-near-'))
  t.after(()=>rm(out,{recursive:true,force:true}))
  await mkdir(out+'/start')
  const first=JSON.parse(await readFile('dist/start/first.json','utf8'))
  const names=Object.values(first).flatMap(home=>home.files.slice(0,2).map(f=>f.replace('/tiles/','')))
  assert.ok(first['new-york']&&names.length)
  const files={'catalog.json':['a',1],'new-york/city.json':['b',1],...Object.fromEntries(names.map(n=>[n,['c',1,1]]))}
  const {host,files:near}=await nearby(out,{pin:{id:'new'},base:'https://t/p/',files,folders:['new','old'],packed:1})
  assert.equal(host,'https://t/p/new/catalog.json')
  // The addresses are the ones that the page asks for after a release.
  for(const name of names){
    const file=near['https://t/p/old/'+name]
    assert.match(file,/^\/start\/[a-f0-9]{20}\.bk[mt]$/)
    assert.deepEqual(await readFile(out+file),await readFile('tiles/'+name))
    gunzipSync(await readFile(out+file))
  }
  assert.deepEqual(await readFile(out+near[host]),await readFile('tiles/catalog.json'))
  // A copied manifest must lead to the same folders as the published one.
  const city=JSON.parse(await readFile(out+near['https://t/p/new/new-york/city.json'],'utf8'))
  assert.equal(city.id,'new-york')
  assert.ok(city.store.folders.includes('../../old/new-york/'))
  assert.equal(city.store.packed.format,1)
})
