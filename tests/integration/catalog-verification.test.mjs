import test from 'node:test'
import assert from 'node:assert/strict'
import {mkdir,mkdtemp,rm,writeFile} from 'node:fs/promises'
import {tmpdir} from 'node:os'
import {dirname,join} from 'node:path'
import {verifyCatalog} from '../../scripts/catalog-publish.mjs'

const site='https://tiltshiftmaps.com',names=['clock','hall']
const models=names.map(id=>['town',id])
const catalog={tiles:'new-tiles',lots:['new-lot'],models,places:models,
  index:[{id:'town',places:names.map(id=>({id,revision:'new-image',portrait:true}))}]}

async function fixture(t,stale){
  const out=await mkdtemp(join(tmpdir(),'staged-catalog-check-'))
  t.after(()=>rm(out,{recursive:true,force:true}))
  const pages=new Map([
    ['/map','new-tiles'],
    ['/instant/chunk.js','new source'],
    ['/ui/lots.json',JSON.stringify([{tiles:'new-lot'}])]
  ])
  for(const id of names){
    pages.set('/home/license/records/town/'+id+'.json','record '+id)
    for(const theme of ['day','night']){
      const file='/home/license/portraits/town/'+id+'-'+theme+'.webp'
      pages.set(file+'?v=new-image','pixels '+id+theme)
      pages.set('/map?city=town&place='+id+(theme==='day'?'&light':''),'<meta property="og:image" content="'+site+file+'?v=new-image">')
    }
  }
  for(const [url,bytes] of pages){
    if(url.startsWith('/map'))continue
    const path=join(out,url.split('?')[0])
    await mkdir(dirname(path),{recursive:true})
    await writeFile(path,bytes)
  }
  const waits=[],passes=[[]]
  const request=async(url,options)=>{
    assert.equal(options.cache,'no-store')
    const key=url.slice(site.length)
    assert.ok(pages.has(key),key)
    passes.at(-1).push(key)
    return new Response(stale(passes.length,key)?'old revision':pages.get(key))
  }
  const verify=()=>verifyCatalog(catalog,out,{request,wait:async ms=>{waits.push(ms);passes.push([])}})
  const checked=()=>{for(const calls of passes)assert.deepEqual(calls.slice().sort(),[...pages.keys()].sort())}
  return {verify,checked,waits}
}

test('post-activation retries re-read every catalog record and both cards for every place',async t=>{
  const f=await fixture(t,(attempt,key)=>attempt===1&&key==='/home/license/records/town/hall.json'||
    attempt===2&&key==='/home/license/portraits/town/clock-day.webp?v=new-image')
  await f.verify()
  assert.deepEqual(f.waits,[1000,2000])
  f.checked()
})

test('persistent alternating catalog and card mismatches never combine into a pass',async t=>{
  const f=await fixture(t,(attempt,key)=>attempt%2?key==='/instant/chunk.js':key==='/map?city=town&place=hall&light')
  await assert.rejects(f.verify,/failed after 5 attempts: Staged content differs at \/instant\/chunk\.js/)
  assert.deepEqual(f.waits,[1000,2000,4000,8000])
  f.checked()
})

test('a stale standalone directory blocks verification even when the map matches',async t=>{
  const f=await fixture(t,(_attempt,key)=>key==='/ui/lots.json')
  await assert.rejects(f.verify,/Staged content differs at \/ui\/lots\.json/)
  f.checked()
})
