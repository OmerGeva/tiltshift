import test from 'node:test'
import assert from 'node:assert/strict'
import {execFileSync} from 'node:child_process'
import {mkdirSync,mkdtempSync,writeFileSync,rmSync} from 'node:fs'
import {join,resolve} from 'node:path'
import {tmpdir} from 'node:os'
import {approval,addition,mergeMembers} from '../../scripts/release-batch.mjs'
import {verifyChain} from '../../scripts/release-queue.mjs'
import {contributions} from '../../scripts/authorship.mjs'

const sha='a'.repeat(40),head='b'.repeat(40)
const active={workflow_id:7,event:'workflow_dispatch',id:32,run_attempt:1,
  head_repository:{full_name:'tiltshift-maps/tiltshift'},head_branch:'main',head_sha:sha,
  status:'pending',display_title:'Release pull request 18 at '+head}
const marker={name:'Batchable model artifact 26',conclusion:'success'}
const jobs=[{name:'plan',conclusion:'success',steps:[marker]},{name:'build',conclusion:'skipped'},{name:'stage',status:'pending'}]

test('only an active approved workflow with a completed trusted plan and build may join',()=>{
  assert.deepEqual(approval(active,jobs,7,sha),{number:'18',head,artifact:'26',run:32})
  for(const delta of [{workflow_id:8},{run_attempt:2},{status:'completed'},{event:'pull_request_target'},{head_branch:'pr'},
    {head_repository:{full_name:'fork/tiles'}},{head_sha:head},{display_title:'Stage pull request 18 at '+head}])
    assert.equal(approval({...active,...delta},jobs,7,sha),undefined)
  for(const changes of [{conclusion:'failure'},{steps:[]},{steps:[{...marker,conclusion:'skipped'}]},
      {steps:[{...marker,name:'Batchable model artifact 32'}]}])
    assert.equal(approval(active,[{...jobs[0],...changes},...jobs.slice(1)],7,sha),undefined)
  assert.equal(approval(active,[jobs[0],{name:'build',conclusion:'failure'}],7,sha),undefined)
  assert.equal(approval(active,[...jobs,{name:'stage',status:'completed'}],7,sha),undefined)
})

test('three independently approved additions become one fast-forward with separate author history',t=>{
  const original=process.cwd(),dir=mkdtempSync(join(tmpdir(),'batch-release-'))
  t.after(()=>{process.chdir(original);rmSync(dir,{recursive:true,force:true})})
  process.chdir(dir)
  const git=(...args)=>execFileSync('git',args,{encoding:'utf8'}).trim()
  git('init','-qb','main')
  git('config','user.name','Test')
  git('config','user.email','test@example.org')
  git('config','commit.gpgsign','false')
  git('commit','-qm','first','--allow-empty')
  const base=git('rev-parse','HEAD')
  const additions=[]
  for(const [number,id] of ['one','two','three'].entries()){
    git('switch','-qc',id,base)
    const folder=(number===1?'examples/two/':'')+'cities/city/landmarks/'+id
    mkdirSync(folder,{recursive:true})
    writeFileSync(folder+'/model.py',id)
    writeFileSync(folder+'/source.json','{}')
    if(number===1){
      writeFileSync(folder+'/lot.json','{}')
      for(const file of ['source','city'])writeFileSync('examples/two/cities/city/'+file+'.json','{}')
    }
    git('add','.')
    git('commit','-qm',id)
    const head=git('rev-parse','HEAD'),item=addition(base,head)
    assert.equal(item.folder,number===1?'examples/two':folder)
    additions.push({head,item,folder,number:String(number+1),tree:git('merge-tree','--write-tree',base,head)})
  }
  writeFileSync('extra','outside the approved model')
  git('add','.')
  git('commit','-qm','mixed')
  assert.equal(addition(base,git('rev-parse','HEAD')),undefined)
  const [leader,...others]=additions
  const parent=mergeMembers(base,others)
  leader.commit=git('commit-tree',git('merge-tree','--write-tree',parent,leader.head),'-p',parent,'-p',leader.head,'-m','combined')
  verifyChain(base,leader.head,leader.commit,others)
  for(const altered of [[],others.slice().reverse(),[{...others[0],head:leader.head},others[1]]])
    assert.throws(()=>verifyChain(base,leader.head,leader.commit,altered),/Expected a queued merge/)
  const mapping=new Map(additions.map(m=>[m.commit,{pr:m.number,identity:'user'+m.number}]))
  const credits=contributions({},leader.commit,mapping)
  for(const a of additions){
    const id=a.item.city+'/'+a.item.id
    assert.equal(credits.get(id).get(a.commit).identity,'user'+a.number)
    assert.equal(credits.get(id).size,1)
    assert.equal(git('show',leader.commit+':'+a.folder+'/model.py'),a.item.id)
  }
  // Mimic the publishing job's sparse checkout and fetch missing PR heads.
  git('update-ref','refs/heads/staged',leader.commit)
  git('bundle','create','catalog.bundle','refs/heads/staged','^'+base,...additions.map(a=>'^'+a.head))
  git('init','-q','--bare','publish.git')
  git('push','-q','publish.git',base+':refs/heads/main',...additions.map(a=>a.head+':refs/pull/'+a.number))
  git('--git-dir=publish.git','bundle','unbundle',resolve('catalog.bundle'))
  git('--git-dir=publish.git','merge-base','--is-ancestor',base,leader.commit)
  assert.equal(git('--git-dir=publish.git','rev-list','--first-parent','--count',base+'..'+leader.commit),'3')
})
