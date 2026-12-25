import test from 'node:test'
import assert from 'node:assert/strict'
import {execFileSync} from 'node:child_process'
import {mkdir,mkdtemp,readFile,rm,writeFile} from 'node:fs/promises'
import {tmpdir} from 'node:os'
import {delimiter,join} from 'node:path'
import {pathToFileURL} from 'node:url'

test('reuse only completed artifacts for the reviewed revision and live parent',async t=>{
  const dir=await mkdtemp(join(tmpdir(),'ready-release-'))
  t.after(()=>rm(dir,{recursive:true,force:true}))
  const base=execFileSync('git',['rev-parse','HEAD'],{encoding:'utf8'}).trim(),head='1'.repeat(40),repo='test/tiles',pull='17',tree='3'.repeat(40)
  const fix=join(dir,'fixture.json'),gate=join(dir,'fetch.mjs'),out=join(dir,'outputs')
  await writeFile(gate,'globalThis.fetch=async()=>Response.json(JSON.parse(process.env.LIVE))')
  const fake=join(dir,'gh')
  await writeFile(fake,"#!/usr/bin/env node\nconst fs=require('node:fs');const fixtures=JSON.parse(fs.readFileSync(process.env.FIX));const path=process.argv[3];console.log(JSON.stringify(fixtures[path]??{artifacts:[]}))\n",{mode:0o755})
  const root='repos/'+repo+'/actions',run={id:27,workflow_id:4,event:'workflow_dispatch',head_sha:base,head_repository:{full_name:repo},display_title:'Prepare pull request 17 at '+head}
  const artifact={expired:false,workflow_run:{id:27,head_branch:'main'}}
  async function lookup(kind,liveId,conclusion='success',event='workflow_dispatch',restage='false'){
    const staged=kind==='site'
    const name=kind==='code'?'code-'+pull+'-'+head+'-'+tree:'catalog-'+pull+'-'+head+'-'+base+'-original'
    const paths={[root+'/workflows/release.yml']:{id:4},[root+'/artifacts?per_page=100&name='+name]:{artifacts:[artifact]},
      [root+'/runs/27']:{...run,event},[root+'/runs/27/jobs']:{jobs:[{name:kind==='code'?'build':'stage',conclusion}]}}
    await writeFile(fix,JSON.stringify(paths))
    await writeFile(out,'')
    execFileSync(process.execPath,['--import',pathToFileURL(gate).href,'scripts/model-artifact.mjs'],{env:{...process.env,
      PATH:dir+delimiter+process.env.PATH,RESTAGE:restage,FIX:fix,LIVE:JSON.stringify({revision:base,id:liveId}),STAGE_SITE:String(staged),KIND:staged?'code':kind,OPERATION:'release',
      GITHUB_OUTPUT:out,GITHUB_RUN_ID:'28',GITHUB_REPOSITORY:repo,BASE:base,HEAD:head,TREE:tree,PULL:pull}})
    return readFile(out,'utf8')
  }
  assert.match(await lookup('code','original'),/^run=27$/m)
  assert.equal(await lookup('code','original','failure'),'')
  assert.equal(await lookup('code','original','success','pull_request'),'')
  assert.match(await lookup('site','original'),/^catalog_run=27$/m)
  assert.equal(await lookup('site','original','failure'),'')
  assert.equal(await lookup('site','redeployment'),'')
  assert.match(await lookup('model','original'),/^catalog_run=27$/m)
  assert.equal(await lookup('model','original','failure'),'')
  assert.equal(await lookup('model','redeployment'),'')
  assert.equal(await lookup('model','original','success','workflow_dispatch','true'),'')
})

test('a removed staged Worker requests a fresh stage before main moves',async t=>{
  const dir=await mkdtemp(join(tmpdir(),'staged-worker-')),base='a'.repeat(40),head='b'.repeat(40)
  t.after(()=>rm(dir,{recursive:true,force:true}))
  await mkdir(join(dir,'catalog'))
  await writeFile(join(dir,'catalog/catalog.json'),JSON.stringify({base,head,pull:17,version:'0'.repeat(36),parent:'live-parent'}))
  await writeFile(join(dir,'fetch.mjs'),`globalThis.fetch=async url=>url.includes("/versions/")?new Response("",{status:404}):Response.json({revision:${JSON.stringify(base)},id:"live-parent"})`)
  const gh=`#!/usr/bin/env node
const fs=require("node:fs"),args=process.argv.slice(2)
if(args[0]==="api")console.log(JSON.stringify({number:17,head:{sha:process.env.HEAD},base:{ref:"main"},state:"open",merged:false}))
else if(args[0]==="workflow")fs.writeFileSync(process.env.DISPATCH,JSON.stringify(args))
else process.exit(2)`
  const git=`#!/usr/bin/env node
const args=process.argv.slice(2)
if(args[0]==="rev-parse"&&args[1]==="origin/main")console.log(process.env.BASE)
else if(args[0]!=="fetch")process.exit(3)`
  await writeFile(join(dir,'gh'),gh,{mode:0o755})
  await writeFile(join(dir,'git'),git,{mode:0o755})
  const env={...process.env,CLOUDFLARE_API_TOKEN:'fixture',GITHUB_RUN_ID:'27',PREPARED_RUN:''}
  execFileSync(process.execPath,['--input-type=module','-e',
    "import {signCatalog} from './scripts/promote.mjs'; await signCatalog(process.argv[1])",join(dir,'catalog')],{env})
  const output=join(dir,'output'),dispatch=join(dir,'dispatch')
  execFileSync(process.execPath,['--import',pathToFileURL(join(dir,'fetch.mjs')).href,'scripts/catalog-publish.mjs',join(dir,'catalog')],
    {env:{...env,GITHUB_RUN_ID:'28',PATH:dir+delimiter+process.env.PATH,GITHUB_OUTPUT:output,DISPATCH:dispatch,BASE:base,HEAD:head,PULL:'17',REPLAN_COUNT:'0',CACHED_CATALOG:'27'}})
  assert.equal(await readFile(output,'utf8'),'restaged=true\n')
  assert.deepEqual(JSON.parse(await readFile(dispatch)),['workflow','run','release.yml','--repo','tiltshift-maps/tiltshift',
    '--ref','main','-f','pull_request=17','-f','head='+head,'-f','replan_count=1','-f','restage=true'])
})

test('a build completed between lookup and poll is reused without a duplicate job',async()=>{
  const {waitForArtifact}=await import('../../scripts/model-artifact.mjs')
  const events=[]
  const read=async()=>{events.push('lookup');return events.length===3?'ready':undefined}
  const pending=async()=>{events.push('completed');return false}
  assert.equal(await waitForArtifact(read,pending,Date.now()+60000),'ready')
  assert.deepEqual(events,['lookup','completed','lookup'])
  events.length=0
  assert.equal(await waitForArtifact(read,pending,0),undefined)
  assert.deepEqual(events,['lookup'])
})
