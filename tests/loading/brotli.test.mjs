import test from 'node:test'
import assert from 'node:assert/strict'
import {mkdir,mkdtemp,readFile,readdir,rm,writeFile} from 'node:fs/promises'
import {tmpdir} from 'node:os'
import {join} from 'node:path'
import {brotliDecompressSync} from 'node:zlib'
import {pack} from '../../scripts/delivery.mjs'
import worker,{brotli} from '../../hosting/worker.js'

test('the build leaves an exact compressed copy beside each script',async t=>{
  const out=await mkdtemp(join(tmpdir(),'tiltshift-br-'))
  t.after(()=>rm(out,{recursive:true,force:true}))
  await mkdir(out+'/start')
  const text='const a=1;\n'.repeat(1000)
  for(const file of ['a.js','start/c.json','other.json'])await writeFile(join(out,file),text+file)
  await writeFile(out+'/small.js','1')
  assert.equal(await pack(out),2)
  for(const file of ['a.js','start/c.json'])
    assert.equal(brotliDecompressSync(await readFile(join(out,file+'.br')))+'',text+file)
  assert.ok(!(await readdir(out)).includes('other.json.br'))
})

test('only a browser that takes Brotli gets the copy, and any trouble leads to the plain file',async()=>{
  for(const yes of ['br','gzip, deflate, br, zstd','GZIP, BR;q=0.5'])assert.ok(brotli(yes),yes)
  for(const no of ['','gzip','br;q=0','br; q=0.000','brotli'])assert.ok(!brotli(no),no)
  const asked=[]
  const env=answer=>({ASSETS:{async fetch(r){
    const path=new URL(r.url).pathname
    asked.push(path)
    return path.endsWith('.br')?answer():new Response('plain')
  }}})
  const ok=()=>new Response('small',{headers:{etag:'"x"','cache-control':'public'}})
  const get=(path,answer=ok,headers={},method='GET')=>
    worker.fetch(new Request('https://t'+path,{method,headers:{'accept-encoding':'gzip, br',...headers}}),env(answer))
  const small=await get('/a.js?v=1')
  assert.equal(asked.at(-1),'/a.js.br')
  assert.equal(small.headers.get('content-encoding'),'br')
  assert.match(small.headers.get('content-type'),/javascript/)
  assert.equal(small.headers.get('etag'),'"x"')
  assert.equal(small.headers.get('cache-control'),'public')
  assert.equal((await get('/a.js',()=>new Response(null,{status:304}))).status,304)
  for(const plain of [
    get('/a.js',()=>new Response('no',{status:404})),
    get('/a.js',()=>{throw Error('down')}),
    get('/a.js',ok,{'accept-encoding':'gzip'}),
    get('/a.js',ok,{range:'bytes=0-1'}),
    get('/a.txt'),
    get('/a.js',ok,{},'POST')
  ]){
    const r=await plain
    assert.equal(await r.text(),'plain')
    assert.equal(r.headers.get('content-encoding'),null)
  }
})
