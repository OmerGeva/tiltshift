import test from 'node:test'
import assert from 'node:assert/strict'
import {execFile} from 'node:child_process'
import {createServer} from 'node:http'
import {chmod,cp,mkdir,mkdtemp,readFile,rm,stat,writeFile} from 'node:fs/promises'
import {tmpdir} from 'node:os'
import {delimiter,join,resolve} from 'node:path'
import {promisify} from 'node:util'
import {build} from 'esbuild'
import {address} from '../scripts/site.mjs'

const run=promisify(execFile),script=resolve('scripts/tiles.mjs')
// Enough of the AWS CLI to upload into a folder, with its filter rules.
const fake=`#!${process.execPath}
const {cpSync,readdirSync,statSync,appendFileSync}=require('node:fs'),{join}=require('node:path')
const args=process.argv.slice(3),bucket=process.env.FAKE_BUCKET
const at=p=>p.startsWith('s3://')?join(bucket,p.replace(/^s3:..[^/]+/,'')):p
const [from,to]=[at(args[1]),at(args[2])]
appendFileSync(join(bucket,'log'),JSON.stringify(args)+'\\n')
appendFileSync(join(bucket,'profiles'),(process.env.AWS_PROFILE||'none')+'\\n')
if(!args.includes('--recursive'))cpSync(from,to,{recursive:true})
else for(const e of readdirSync(from,{recursive:true})){
  if(!statSync(join(from,e)).isFile())continue
  let use=true
  args.forEach((a,i)=>{
    const match=()=>new RegExp('^'+args[i+1].replace(/[.+]/g,'\\\\$&').replaceAll('*','.*')+'$').test(e)
    if(a==='--exclude'&&match())use=false
    if(a==='--include'&&match())use=true
  })
  if(use)cpSync(join(from,e),join(to,e),{recursive:true})
}
`
async function setup(t){
  const dir=await mkdtemp(join(tmpdir(),'tiltshift-tiles-')),bucket=join(dir,'bucket')
  t.after(()=>rm(dir,{recursive:true}))
  const put=async(root,file,data)=>{
    await mkdir(join(root,file,'..'),{recursive:true})
    await writeFile(join(root,file),data)
  }
  await mkdir(join(dir,'bin'))
  await mkdir(bucket)
  await writeFile(join(dir,'bin/aws'),fake)
  await chmod(join(dir,'bin/aws'),0o755)
  const server=createServer(async(q,r)=>{
    const data=await readFile(join(bucket,q.url)).catch(()=>undefined)
    r.writeHead(data?200:404).end(data)
  })
  await new Promise(done=>server.listen(0,'127.0.0.1',done))
  t.after(()=>server.close())
  const url=`http://127.0.0.1:${server.address().port}/`
  const call=(out,...args)=>run(process.execPath,[script,...args],{cwd:dir,env:{...process.env,
    TILTSHIFT_OUT:out,TILTSHIFT_TILES_URL:url,FAKE_BUCKET:bucket,PATH:join(dir,'bin')+delimiter+process.env.PATH}})
  const pin=async()=>JSON.parse(await readFile(join(dir,'tiles.json'),'utf8'))
  const source=join(dir,'source')
  await put(source,'catalog.json','{"version":1,"cities":[]}')
  await put(source,'earth/day/0/0/0.webp','earth')
  await put(source,'boston/city.json','{\n  "version": 1,\n  "id": "boston"\n}\n')
  await put(source,'boston/terrain.bkh','heights')
  for(let i=0;i<6;i++)await put(source,`boston/3/${i}_-4.bkt`,'tile '+i)
  await put(source,'boston/landmarks/fenway.bkm','ballpark')
  await put(source,'.DS_Store','ignored')
  return {dir,bucket,url,call,pin,put,source}
}

test('a release downloads, repairs damage, keeps local work and rejects a wrong file',async t=>{
  const {dir,bucket,call,pin,put,source}=await setup(t),copy=join(dir,'copy')
  await call(source,'publish')
  const {id,files}=await pin()
  assert.equal(files,11)
  await put(copy,'boston/3/1_-4.bkt','damaged')
  await put(copy,'mine.txt','local work')
  await assert.rejects(call(copy,'check'),/11 missing or changed and 1 extra/)
  await call(copy)
  assert.equal(await readFile(join(copy,'boston/3/1_-4.bkt'),'utf8'),'tile 1')
  assert.equal(await readFile(join(copy,'mine.txt'),'utf8'),'local work')
  await rm(join(copy,'mine.txt'))
  await call(copy,'check')
  // A file that differs from the pinned hash must never reach the folder.
  await put(bucket,`p/${id}/catalog.json`,'{"version":2}')
  await rm(join(copy,'catalog.json'))
  await assert.rejects(call(copy),/Wrong contents for catalog.json/)
  await assert.rejects(readFile(join(copy,'catalog.json')),{code:'ENOENT'})
  await put(bucket,`p/${id}.json`,'{}')
  await assert.rejects(call(copy),/does not match tiles.json/)
})

test('a new model uploads a few files and shares the rest with older releases',async t=>{
  const {dir,bucket,url,call,pin,put,source}=await setup(t),copy=join(dir,'copy')
  await call(source,'publish')
  const first=(await pin()).id
  await call(source,'publish')
  assert.equal((await pin()).id,first,'nothing changed, so nothing is published')

  const manifest='{\n  "version": 1,\n  "id": "boston",\n  "landmarks": ["citgo"]\n}\n'
  await put(source,'boston/landmarks/citgo.bkm','sign')
  await put(source,'boston/city.json',manifest)
  const before=await readFile(join(dir,'tiles.json'),'utf8')
  assert.match((await call(source,'publish','--dry-run')).stdout,/2 changed · 2 to upload/)
  assert.equal(await readFile(join(dir,'tiles.json'),'utf8'),before)
  await call(source,'publish')
  const second=(await pin()).id
  await assert.rejects(stat(join(bucket,'p',second,'boston/3/0_-4.bkt')),{code:'ENOENT'})
  // What the map asks for before it knows of any other folder.
  for(const f of ['catalog.json','boston/terrain.bkh','earth/day/0/0/0.webp'])await stat(join(bucket,'p',second,f))

  // Change a file of the first release, then read a chain of three.
  await put(source,'boston/3/5_-4.bkt','rebuilt')
  await call(source,'publish')
  const third=(await pin()).id
  await call(copy)
  await call(copy,'check')
  assert.equal(await readFile(join(copy,'boston/city.json'),'utf8'),manifest,'the local manifest has no release details')

  // The map's own lookup finds the same bytes from the published manifest.
  const {outputFiles}=await build({entryPoints:['src/tiles/store.ts'],bundle:true,write:false,format:'esm'})
  const {tileURL}=await import('data:text/javascript;base64,'+Buffer.from(outputFiles[0].contents).toString('base64'))
  const root=`${url}p/${third}/boston/`
  const city=await (await fetch(root+'city.json')).json()
  for(const [file,id] of [['3/0_-4.bkt',first],['landmarks/fenway.bkm',first],['landmarks/citgo.bkm',second],['3/5_-4.bkt',third]]){
    const at=tileURL(city,root,file)
    assert.equal(at,`${url}p/${id}/boston/${file}`)
    assert.deepEqual(Buffer.from(await (await fetch(at)).arrayBuffer()),await readFile(join(source,'boston',file)))
  }
  assert.equal(tileURL({},'/tiles/boston/','3/0_-4.bkt'),'/tiles/boston/3/0_-4.bkt')

  // An incomplete local folder must not remove tiles from the public map.
  await rm(join(source,'boston/3/0_-4.bkt'))
  await assert.rejects(call(source,'publish'),/1 files of .* are missing here/)
  assert.equal((await pin()).id,third)
  await call(source,'publish','--allow-removals')
  assert.equal((await pin()).files,11)
})

test('a failed upload leaves the pinned release alone and can run again',async t=>{
  const {dir,bucket,call,pin,put,source}=await setup(t)
  await call(source,'publish')
  const {id}=await pin(),aws=join(dir,'bin/aws')
  await put(source,'boston/3/2_-4.bkt','new')
  await cp(aws,aws+'.good')
  await writeFile(aws,`#!${process.execPath}\nprocess.exit(1)\n`)
  await assert.rejects(call(source,'publish'),/upload stopped/)
  assert.equal((await pin()).id,id)
  await cp(aws+'.good',aws)
  await call(source,'publish')
  assert.notEqual((await pin()).id,id)
  const log=(await readFile(join(bucket,'log'),'utf8')).trim().split('\n').map(JSON.parse)
  assert.match(log.at(-1)[2],/p\/[a-f0-9]{16}\.json$/,'the list is last and marks a complete release')
  assert.ok(log.filter(a=>!a[1].startsWith('s3://')).every(a=>a.includes('--cache-control')))
})

test('a key in the environment is used instead of a saved profile',async t=>{
  const {bucket,call,source}=await setup(t),keys=['AWS_PROFILE','AWS_ACCESS_KEY_ID'],old=keys.map(k=>process.env[k])
  t.after(()=>keys.forEach((k,i)=>old[i]===undefined?delete process.env[k]:process.env[k]=old[i]))
  delete process.env.AWS_PROFILE
  process.env.AWS_ACCESS_KEY_ID='example'
  await call(source,'publish')
  assert.deepEqual(new Set((await readFile(join(bucket,'profiles'),'utf8')).trim().split('\n')),new Set(['none']))
})

test('the site reads whole files from the folder that has them',()=>{
  const list={folders:['old','new'],files:{'catalog.json':['a',1,1],'boston/3/0_0.bkt':['b',1]}}
  const go=text=>address(text,list,'https://t/p/','new')
  assert.equal(go(`fetch("/tiles/catalog.json")`),`fetch("https://t/p/new/catalog.json")`)
  assert.equal(go(`["/tiles/boston/3/0_0.bkt"]`),`["https://t/p/old/boston/3/0_0.bkt"]`)
  assert.equal(go("(base='/tiles/')=>base"),"(base='https://t/p/new/')=>base")
  assert.equal(go(`tiles: <s>'/tiles/'</s>`),`tiles: <s>'/tiles/'</s>`)
})
