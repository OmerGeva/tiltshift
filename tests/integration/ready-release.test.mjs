import test from 'node:test'
import assert from 'node:assert/strict'
import {execFileSync} from 'node:child_process'
import {mkdtemp,readFile,rm,writeFile} from 'node:fs/promises'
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
  async function lookup(kind,liveId,conclusion='success',event='workflow_dispatch'){
    const name=kind==='code'?'code-'+pull+'-'+head+'-'+tree:'catalog-'+pull+'-'+head+'-'+base+'-original'
    const paths={[root+'/workflows/release.yml']:{id:4},[root+'/artifacts?per_page=100&name='+name]:{artifacts:[artifact]},
      [root+'/runs/27']:{...run,event},[root+'/runs/27/jobs']:{jobs:[{name:kind==='code'?'build':'stage',conclusion}]}}
    await writeFile(fix,JSON.stringify(paths))
    await writeFile(out,'')
    execFileSync(process.execPath,['--import',pathToFileURL(gate).href,'scripts/model-artifact.mjs'],{env:{...process.env,
      PATH:dir+delimiter+process.env.PATH,FIX:fix,LIVE:JSON.stringify({revision:base,id:liveId}),KIND:kind,OPERATION:'release',
      GITHUB_OUTPUT:out,GITHUB_RUN_ID:'28',GITHUB_REPOSITORY:repo,BASE:base,HEAD:head,TREE:tree,PULL:pull}})
    return readFile(out,'utf8')
  }
  assert.match(await lookup('code','original'),/^run=27$/m)
  assert.equal(await lookup('code','original','failure'),'')
  assert.equal(await lookup('code','original','success','pull_request'),'')
  assert.match(await lookup('model','original'),/^catalog_run=27$/m)
  assert.equal(await lookup('model','original','failure'),'')
  assert.equal(await lookup('model','redeployment'),'')
})
