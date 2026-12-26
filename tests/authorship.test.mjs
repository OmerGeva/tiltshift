import {test} from 'node:test'
import assert from 'node:assert/strict'
import {DatabaseSync} from 'node:sqlite'
import {readFileSync} from 'node:fs'
import {createHash} from 'node:crypto'
import {authorship} from '../hosting/authorship/api.js'
import {correction} from '../scripts/credit.mjs'
import {gzipSync} from 'node:zlib'
import {inventory,fingerprint} from '../scripts/authorship.mjs'

function database(){
  const sql=new DatabaseSync(':memory:')
  sql.exec('PRAGMA foreign_keys=ON')
  sql.exec(readFileSync('hosting/authorship/schema.sql','utf8'))
  return {sql,prepare(query){
    const statement=sql.prepare(query)
    return {first:()=>statement.get(),all:()=>({results:statement.all()}),bind:(...args)=>({
      run:()=>statement.run(...args),all:()=>({results:statement.all(...args)})
    })}
  },batch(batch){
    sql.exec('BEGIN')
    try{const result=batch.map(query=>query.run?query.run():query.all());sql.exec('COMMIT');return result}
    catch(error){sql.exec('ROLLBACK');throw error}
  }}
}
const model='paris-eiffel-tower/eiffel-tower'
const credits=[1,2].map(n=>({identity:'github:'+n,pr:n,commit:'commit'+n,evidence:'pull'}))
const record=(fingerprint,authors=credits)=>({model,fingerprint,authors})
const secret='Bearer test-fixture'
const proof=createHash('sha256').update(secret).digest('hex')
const publish=(db,id,parent,models,authorization=secret)=>authorship(new Request('https://site/api/authorship/commit',
  {method:'POST',headers:{authorization},body:'{"authors":["forged"]}'}),db,{id,parent,revision:id,tiles:'tiles',proof,models})
const history=async(db,key=model)=>(await authorship(new Request('https://site/api/models/'+key+'/history'),db,{})).json()

test('only a confirmed deploy can append. Retries, stale deploys and UI edits add no versions',async()=>{
  const db=database()
  assert.equal((await publish(db,'a','',[record('a')],'bad')).status,403)
  assert.equal(db.sql.prepare('SELECT count(*) AS n FROM deployments').get().n,0)
  await publish(db,'a','',[record('a')])
  await publish(db,'a','',[record('a')])
  assert.equal((await publish(db,'b','',[])).status,409)
  await publish(db,'c','a',[record('a')])
  await publish(db,'d','c',[record('b',[credits[1]])])
  await publish(db,'e','d',[record('a')])
  await publish(db,'f','e',[])
  await publish(db,'g','f',[record('b')])
  const data=await history(db)
  assert.deepEqual(data.versions.map(v=>v.action),['baseline','updated','restored','removed','restored'])
  assert.equal(data.authors.length,2)
  assert.equal(data.versions[0].reconstructed,true)
  assert.deepEqual(data.versions[0].pullRequests.sort(),[1,2])
  assert.ok(!JSON.stringify(data).includes('github:'))
  assert.equal(data.versions[1].authors[0].id,data.versions[0].authors[1].id)
})

test('owner edits append an audit record, preserve PR evidence and never expose user IDs',async()=>{
  const db=database()
  await publish(db,'a','',[record('a')])
  const edit={model,version:1,reason:"Owner's correction",authors:[{identity:'user:secret',provider:'OpenAI',model:'gpt',reasoningLevel:'high'}]}
  assert.throws(()=>correction(2,edit))
  db.sql.exec(correction(1890341,edit))
  const data=await history(db)
  assert.ok(!JSON.stringify(data).includes('secret'))
  assert.equal(data.versions[0].authors[0].reasoningLevel,'high')
  assert.equal(data.authors.length,1)
  db.sql.exec(correction(1890341,{...edit,authors:[{identity:'github:1'},{identity:'github:2'}]}))
  assert.equal((await history(db)).authors.length,2)
  for(const table of ['version_authors','credit_edits'])assert.equal(db.sql.prepare('SELECT count(*) AS n FROM '+table).get().n,2)
})

test('initial inventory fits in a single batch and failures roll back',async()=>{
  const db=database()
  const models=Array.from({length:724},(_,i)=>({...record('a'),model:'city/tower-'+i}))
  await assert.rejects(publish(db,'a','',[...models,models[0]]))
  assert.equal(db.sql.prepare('SELECT count(*) AS n FROM deployments').get().n,0)
  await publish(db,'a','',models)
  assert.equal(db.sql.prepare('SELECT count(*) AS n FROM model_versions').get().n,724)
  assert.equal((await history(db,'city/tower-723')).authors.length,2)
})

test('camera-only changes do not affect the geometry or placement fingerprint',()=>{
  const key=fingerprint({position:[0,0,0]},['a'])
  assert.equal(key,fingerprint({position:[0,0,0],zoom:18},['a']))
  assert.notEqual(key,fingerprint({position:[1,0,0]},['a']))
  assert.notEqual(key,fingerprint({position:[0,0,0]},['b']))
})

test('a private PR override can be prepared before deployment without losing other authors',async()=>{
  const db=database()
  const edit={model,pr:2,reason:'Agent submission',authors:[{identity:'user:member-9',model:'test'}]}
  assert.throws(()=>correction(1890341,{...edit,version:1}))
  db.sql.exec(correction(1890341,edit))
  assert.equal(db.sql.prepare('SELECT count(*) AS n FROM model_versions').get().n,0)
  await publish(db,'a','',[record('a')])
  const result=await history(db)
  assert.equal(result.authors.length,2)
  assert.ok(result.versions[0].authors.some(a=>a.model==='test'))
  assert.ok(!JSON.stringify(result).includes('member-9'))
})

test('each model keeps its last release boundary across unrelated deploys',async()=>{
  const db=database()
  await publish(db,'a','',[record('a')])
  await publish(db,'b','a',[record('a'),{...record('b'),model:'other/tower'}])
  const r=await authorship(new Request('https://site/api/authorship/head'),db,{})
  const data=await r.json()
  assert.equal(data.id,'b')
  assert.deepEqual(data.since,{[model]:'a','other/tower':'b'})
  assert.ok(!JSON.stringify(data).includes('github:'))
})

test('license credits link each public author to their own PR and honor overrides',async t=>{
  const db=database()
  await publish(db,'a','',[record('a',[...credits,{identity:'github:3',pr:null,commit:'direct',evidence:'commit'}])])
  t.mock.method(globalThis,'fetch',async url=>Response.json({login:'author'+url.split('/').pop()}))
  const read=async()=>(await authorship(new Request('https://site/api/models/'+model+'/authors'),db,{})).json()
  assert.deepEqual(await read(),[{login:'author3',pr:null},{login:'author1',pr:1},{login:'author2',pr:2}])
  db.sql.exec(correction(1890341,{model,pr:1,reason:'Corrected attribution',authors:[{identity:'github:4'},{identity:'user:private'}]}))
  assert.deepEqual(await read(),[{login:'author3',pr:null},{login:'author4',pr:1},{login:'author2',pr:2}])
  db.sql.exec(correction(1890341,{model,version:1,reason:'Version attribution',authors:[{identity:'github:2'}]}))
  assert.deepEqual(await read(),[{login:'author2',pr:2}])
})

test('standalone verification bounds concurrent reads and preserves order, hashes and credits',async()=>{
  const lots=Array.from({length:30},(_,i)=>({tiles:'https://tiles.tiltshiftmaps.com/examples/'+i+'/',lot:{id:'lot-'+i,place:{id:'house'}}}))
  const load=async path=>path==='tiles/catalog.json'?{cities:[]}:lots
  let active=0,peak=0,calls=0
  const request=async url=>{
    const [,id,file]=url.match(/\/(lot-\d+)\/(.+)$/)
    calls++
    peak=Math.max(peak,++active)
    await new Promise(done=>setTimeout(done,id==='lot-0'?8:1))
    active--
    return file==='city.json'?Response.json({id,landmarks:[{id:'house',file:'landmarks/a.bkm',overview:'landmarks/b.bkm'}]}):
      new Response(gzipSync(id+file))
  }
  const authors=new Map([['lot-0/house',new Map([[1,credits[0]]])]])
  const result=await inventory(authors,{load,request})
  assert.equal(calls,90)
  assert.equal(peak,12)
  assert.deepEqual(result.lots,lots.map(l=>l.tiles))
  assert.deepEqual(result.models,lots.map(({lot},i)=>({
    model:lot.id+'/house',authors:i?[]:[credits[0]],
    fingerprint:fingerprint({},['a','b'].map(name=>createHash('sha256').update(lot.id+'landmarks/'+name+'.bkm').digest('hex')),lot)
  })))
  await assert.rejects(inventory(authors,{load,request:url=>url.endsWith('lot-2/landmarks/b.bkm')?
    Promise.reject(Error('missing overview')):request(url)}),/missing overview/)
  assert.equal(active,0)
  lots[0].tiles='https://example.org/'
  await assert.rejects(inventory(authors,{load,request}),/Unexpected lot URL/)
})
