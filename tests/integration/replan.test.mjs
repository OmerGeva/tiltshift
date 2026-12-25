import test from 'node:test'
import assert from 'node:assert/strict'
import {execFileSync} from 'node:child_process'
import {mkdir,mkdtemp,readFile,rm,writeFile} from 'node:fs/promises'
import {tmpdir} from 'node:os'
import {delimiter,join,resolve} from 'node:path'
import {pathToFileURL} from 'node:url'
import {waitForProduction} from '../../scripts/release-queue.mjs'

test('plan a second building against advancing main, retaining the first and rejecting conflicts',async t=>{
  const dir=await mkdtemp(join(tmpdir(),'queue-race-'))
  t.after(()=>rm(dir,{recursive:true,force:true}))
  const git=(...args)=>execFileSync('git',args,{cwd:dir,encoding:'utf8'}).trim()
  git('init','-q','-b','main')
  git('config','user.name','Test')
  git('config','user.email','test@example.org')
  git('config','commit.gpgsign','false')
  git('remote','add','origin',dir)
  git('commit','-qm','start','--allow-empty')
  const start=git('rev-parse','HEAD')
  const building=async(id,body)=>{
    const folder='examples/'+id+'/cities/'+id+'/landmarks/'+id
    await mkdir(join(dir,folder),{recursive:true})
    await writeFile(join(dir,folder,'model.py'),body)
    git('add',folder)
    git('commit','-qm',id)
    return git('rev-parse','HEAD')
  }
  git('switch','-qc','proposal')
  const head=await building('landmark-81','approved')
  git('update-ref','refs/pull/206/head',head)
  git('switch','-q','main')
  const tip=await building('berlin-tv-tower','published')
  git('switch','-q','--detach',start)
  await writeFile(join(dir,'gh'),`#!/usr/bin/env node
const {TIP,APPROVED}=process.env
console.log(JSON.stringify(process.argv[3].endsWith('/main')?{object:{sha:TIP}}:
  {head:{sha:APPROVED},base:{ref:'main'},state:'open'}))`,{mode:0o755})
  const output=join(dir,'output')
  const plan=(extra={})=>execFileSync(process.execPath,[resolve('scripts/release-queue.mjs'),'plan'],{
    cwd:dir,stdio:'pipe',env:{...process.env,PATH:dir+delimiter+process.env.PATH,BASE:'',PULL:'206',
      HEAD:head,APPROVED:head,TIP:tip,GITHUB_OUTPUT:output,...extra}})
  plan()
  const tree=git('merge-tree','--write-tree',tip,head)
  assert.equal(await readFile(output,'utf8'),'kind=model\ntree='+tree+'\nbase='+tip+'\n')
  assert.equal(git('rev-parse','HEAD'),start)
  assert.throws(()=>plan({APPROVED:tip}),/PR changed/)
  git('switch','-q','main')
  const conflict=await building('landmark-81','different')
  git('switch','-q','--detach',start)
  assert.throws(()=>plan({TIP:conflict}),/merge-tree/)
  assert.equal(git('rev-parse','main'),conflict)
})

test('wait only for the exact live revision and fail closed on persistent lag',async()=>{
  const delays=[],wait=async ms=>delays.push(ms)
  const read=async()=>({revision:delays.length===2?'new':'old',id:'parent'})
  assert.deepEqual(await waitForProduction('new',read,wait),{revision:'new',id:'parent'})
  assert.deepEqual(delays,[1000,2000])
  delays.length=0
  await assert.rejects(waitForProduction('missing',read,wait),/did not catch up/)
  assert.deepEqual(delays,[1000,2000,4000,8000,16000])
})

test('code publication keeps the approval pinned and stops after five redispatches',async t=>{
  const dir=await mkdtemp(join(tmpdir(),'code-requeue-'))
  t.after(()=>rm(dir,{recursive:true,force:true}))
  const output=join(dir,'output'),dispatch=join(dir,'args'),mock=join(dir,'fetch.mjs')
  const head='a'.repeat(40),base='b'.repeat(40),tip='c'.repeat(40)
  await writeFile(mock,'globalThis.fetch=async()=>Response.json({revision:process.env.TIP})')
  await writeFile(join(dir,'gh'),`#!/usr/bin/env node
const args=process.argv.slice(2)
if(args[0]==='workflow')require('node:fs').appendFileSync(process.env.DISPATCH,JSON.stringify(args))
else if(args[0]==='api')console.log(JSON.stringify(args[1].endsWith('/main')?{object:{sha:process.env.TIP}}:
  {head:{sha:process.env.HEAD},base:{ref:"main"},state:"open"}))
else process.exit(2)`,{mode:0o755})
  const merge=count=>execFileSync(process.execPath,['--import',pathToFileURL(mock).href,resolve('scripts/release-queue.mjs'),'merge'],{
    cwd:dir,stdio:'pipe',env:{...process.env,PATH:dir+delimiter+process.env.PATH,BASE:base,HEAD:head,TIP:tip,
      PULL:'17',REPLAN_COUNT:count,GITHUB_OUTPUT:output,DISPATCH:dispatch}})
  merge('4')
  assert.throws(()=>merge('5'),/retry limit/)
  assert.throws(()=>merge('-1'),/retry limit/)
  assert.equal(await readFile(output,'utf8'),'restaged=true\n')
  assert.deepEqual(JSON.parse(await readFile(dispatch)),['workflow','run','release.yml','--repo','tiltshift-maps/tiltshift',
    '--ref','main','-f','pull_request=17','-f','head='+head,'-f','replan_count=5'])
})
