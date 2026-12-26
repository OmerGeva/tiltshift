// Combine only approved single-model additions. Untrusted PR descriptions,
// labels, comments, artifact names and elapsed time never grant approval.
import {execFileSync} from 'node:child_process'
import {readFileSync} from 'node:fs'
import {join} from 'node:path'
import {checkPull} from './release-queue.mjs'
import {forkModel} from './release-comment.mjs'
import {needsRebuild} from './model-artifact.mjs'

const repo='tiltshift-maps/tiltshift'
const run=(command,...args)=>execFileSync(command,args,{encoding:'utf8',maxBuffer:32*1024*1024}).trim()
const git=(...args)=>run('git',...args)
const api=path=>JSON.parse(run('gh','api','repos/'+repo+'/'+path))
const jobs=id=>api('actions/runs/'+id+'/jobs').jobs

// The trusted planning job records the immutable artifact run only on a
// release dispatch. A stage, dry run, stopped run or prepared site cannot join.
export function approval(candidate,steps,workflow,sha){
  if(candidate.workflow_id!==workflow||candidate.event!=='workflow_dispatch'||
      candidate.head_repository?.full_name!==repo||candidate.head_branch!=='main'||
      candidate.head_sha!==sha||candidate.run_attempt!==1||
      !['queued','pending','waiting','in_progress'].includes(candidate.status))return
  const match=/^Release pull request ([1-9]\d*) at ([a-f0-9]{40})$/.exec(candidate.display_title)
  const plan=steps.find(j=>j.name==='plan'&&j.conclusion==='success')
  const build=steps.find(j=>j.name==='build')
  if(!match||!plan||!['success','skipped'].includes(build?.conclusion))return
  const marker=plan.steps.find(s=>s.conclusion==='success'&&/^Batchable model artifact [1-9]\d*$/.test(s.name))
  if(!marker||steps.some(j=>j.name==='stage'&&j.status==='completed'))return
  const [,number,head]=match,artifact=marker.name.split(' ').at(-1)
  if(build.conclusion==='skipped'&&String(candidate.id)===artifact)return
  return {number,head,artifact,run:candidate.id}
}

// Re-read the approval in the publication lock. Cancellation, a changed PR,
// or a different run attempt invalidates the candidate.
export function confirmMember(member,workflow,sha){
  const fresh=approval(api('actions/runs/'+member.run),jobs(member.run),workflow,sha)
  if(!fresh||['number','head','artifact'].some(k=>fresh[k]!==member[k]))
    throw Error('Release approval expired for #'+member.number)
  const pr=api('pulls/'+member.number)
  checkPull(pr,member.head)
  return pr
}

export function addition(base,head){
  const diff=git('diff','--raw','--no-renames','-z',base+'...'+head).split('\0')
  const files=[]
  for(let i=0;i<diff.length-1;i+=2){
    if(!/^:000000 100644 [a-f0-9]+ [a-f0-9]+ A$/.test(diff[i]))return
    files.push(diff[i+1])
  }
  if(!forkModel(files))return
  const model=files.find(f=>/\/model\.(py|json)$/.test(f))
  if(!model)return
  const [,project,city,id]=model.match(/^(?:examples\/([^/]+)\/)?cities\/([^/]+)\/landmarks\/([^/]+)\//)
  const folder=project?'examples/'+project:'cities/'+city+'/landmarks/'+id
  if(files.some(f=>!f.startsWith(folder+'/'))||git('ls-tree',base,'--',folder))return
  const object=model.slice(0,model.lastIndexOf('/'))
  const allowed=[model,object+'/source.json']
  if(project)allowed.push(object+'/lot.json',folder+'/cities/'+city+'/city.json',folder+'/cities/'+city+'/source.json')
  if(!allowed.every(f=>files.includes(f))||files.some(f=>!allowed.includes(f)&&f!==folder+'/README.md'))return
  return {project,city,id,folder}
}

export async function collect({base,head,pull}){
  const {GITHUB_SHA:sha,GITHUB_RUN_ID:current,RUNNER_TEMP:tmp}=process.env
  const own=addition(base,head)
  if(!own)return []
  const workflow=api('actions/workflows/release.yml').id
  const runs=api('actions/workflows/'+workflow+'/runs?branch=main&event=workflow_dispatch&head_sha='+sha+'&per_page=100').workflow_runs
  const result=[],seen=new Set([own.folder,own.city+'/'+own.id,pull])
  if(own.project)seen.add('lot/'+own.city)
  for(const candidate of runs.sort((a,b)=>a.id-b.id)){
    if(result.length===7)break
    if(String(candidate.id)===current||candidate.status==='completed'||!candidate.display_title.startsWith('Release pull request '))continue
    try{
      const member=approval(candidate,jobs(candidate.id),workflow,sha)
      if(!member||seen.has(member.number))continue
      const {number,head:other,artifact}=member
      const pr=api('pulls/'+number)
      checkPull(pr,other)
      git('fetch','--quiet','origin','+refs/pull/'+number+'/head:refs/pull/'+number)
      if(git('rev-parse','refs/pull/'+number)!==other)continue
      const item=addition(base,other)
      if(!item)continue
      const keys=[item.folder,item.city+'/'+item.id,number]
      if(item.project)keys.push('lot/'+item.city)
      if(keys.some(k=>seen.has(k)))continue
      const dir=join(tmp,'member-'+number)
      run('gh','run','download',artifact,'--repo',repo,'--name','model-'+number+'-'+other,'--dir',dir)
      const built=JSON.parse(readFileSync(join(dir,'release.json'),'utf8'))
      if(!built.base||await needsRebuild(built.base,base,other))continue
      const tree=git('merge-tree','--write-tree',base,other)
      if(git('diff','--name-only','--no-renames','-z',base,tree).split('\0').filter(Boolean)
        .some(file=>!file.startsWith(item.folder+'/')))continue
      for(const key of keys)seen.add(key)
      result.push({...member,item,tree,dir,built})
    }catch(error){
      // Each sibling has its own workflow and can still publish independently.
      console.warn('Leaving run '+candidate.id+' in its own release: '+error.message.split('\n')[0])
    }
  }
  return result
}

// Stage jobs in the model queue run one at a time. The next one can begin
// while the preceding catalog is still inside the separate publish lock.
export async function alreadyPublished(pull,head){
  const {GITHUB_SHA:sha,GITHUB_RUN_ID:id}=process.env
  const current=api('actions/runs/'+id)
  const runs=api('actions/workflows/release.yml/runs?branch=main&event=workflow_dispatch&head_sha='+sha+'&per_page=100').workflow_runs
  for(const run of runs){
    if(run.updated_at<current.created_at||String(run.id)===id||run.head_sha!==sha||run.head_branch!=='main'||run.event!=='workflow_dispatch'||
      !run.display_title.startsWith('Release pull request '))continue
    let list=jobs(run.id)
    const stage=list.find(j=>j.name==='stage'&&j.conclusion==='success')
    if(!stage?.steps.some(s=>s.conclusion==='success'&&s.name.startsWith('Combined releases ')&&
      s.name.slice('Combined releases '.length).split(',').includes(id)))continue
    for(let i=0;i<60;i++){
      const publish=list.find(j=>j.name==='publish')
      if(publish?.status==='completed'){
        if(publish.conclusion!=='success')return false
        const pr=api('pulls/'+pull)
        if(!pr.merged||pr.head.sha!==head)return false
        const {previousHead}=await import('./authorship.mjs')
        const live=await previousHead()
        if(!/^[a-f0-9]{40}$/.test(live.revision))throw Error('Missing production revision')
        git('fetch','--quiet','origin','main')
        git('merge-base','--is-ancestor',head,live.revision)
        git('merge-base','--is-ancestor',live.revision,'origin/main')
        console.log('Confirmed publication in release '+run.id)
        return true
      }
      await new Promise(done=>setTimeout(done,4000))
      list=jobs(run.id)
    }
    throw Error('Check the combined publication in release '+run.id)
  }
  return false
}

// Each member keeps its own first-parent merge for authorship. The last
// merge adds the leader and the shared generated files in one protected push.
export function mergeMembers(base,members){
  let parent=base
  for(const member of members){
    const tree=git('merge-tree','--write-tree',parent,member.head)
    if(git('rev-parse',tree+':'+member.item.folder)!==git('rev-parse',member.tree+':'+member.item.folder))
      throw Error('Batch would alter a reviewed model')
    parent=member.commit=git('commit-tree',tree,'-p',parent,'-p',member.head,'-m','Merge pull request #'+member.number)
  }
  return parent
}
