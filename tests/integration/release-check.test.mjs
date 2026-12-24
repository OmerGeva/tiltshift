import test from 'node:test'
import assert from 'node:assert/strict'
import {setImmediate} from 'node:timers/promises'
import {liveRelease,releaseNames} from '../../scripts/release-check.mjs'

const models=Array.from({length:1500},(_,i)=>['city','building-'+i])
const id='tiles-123',code='current script'
const pages={'/map':'map '+id,'/instant/chunk.js':code}
const paths=models.map(([city,id])=>'/home/license/records/'+city+'/'+id+'.json')

test('short releases keep their names and long ones fit a pull request title',()=>{
  assert.equal(releaseNames(models.slice(0,2)),'building-0, building-1')
  assert.equal(releaseNames(models),'1500 models')
})

test('an old map or script defers the whole license check',async()=>{
  for(const old of Object.keys(pages)){
    const calls=[]
    const text=path=>{calls.push(path);return old===path?'old':pages[path]}
    assert.equal(await liveRelease(models,{id,code,text,local:()=>assert.fail()}),false)
    assert.deepEqual(calls,Object.keys(pages))
  }
})

test('every record is checked once with a bounded number of open files and requests',async()=>{
  const local=[],remote=[]
  let active=0,peak=0
  const record=log=>async path=>{
    if(path in pages)return pages[path]
    log.push(path)
    peak=Math.max(peak,++active)
    await setImmediate()
    active--
    return 'record '+path
  }
  assert.ok(await liveRelease(models,{id,code,text:record(remote),local:record(local)}))
  assert.deepEqual(remote,paths)
  assert.deepEqual(local,paths)
  assert.ok(peak>2&&peak<=24)
  assert.equal(active,0)
})

test('a stale first or last record fails the check and a fresh retry can pass',async()=>{
  let calls=0,stale=paths[0]
  const text=path=>{
    if(path in pages)return pages[path]
    calls++
    return path===stale?'old':path
  }
  const check=()=>liveRelease(models,{id,code,text,local:path=>path})
  assert.equal(await check(),false)
  assert.ok(calls<=12)
  stale=paths.at(-1)
  assert.equal(await check(),false)
  stale=undefined
  assert.equal(await check(),true)
})
