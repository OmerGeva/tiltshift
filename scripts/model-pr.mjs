// Share a review without putting screenshots on the model branch, or giving
// the render process a token. The same publisher runs before a release merges.
import {spawnSync} from 'node:child_process'
import {writeFileSync} from 'node:fs'
import {relative} from 'node:path'
import {parseArgs} from 'node:util'
import {description,measurements,screenshots,validatePair,views} from './model-review.mjs'

function run(command,args,options={}){
  const {status,error,stdout,stderr}=spawnSync(command,args,{encoding:'utf8',maxBuffer:8*1024*1024,...options})
  if(error||status)throw error??Error(stderr?.trim()||command+' '+args[0]+' failed')
  return stdout?.trimEnd()
}
const git=(...args)=>run('git',args)
function github(path,method='GET',data){
  const args=['api','--method',method,path]
  if(data)args.push('--input','-')
  return JSON.parse(run('gh',args,{input:JSON.stringify(data)}))
}

// Use the Git data API so a small sandbox never has to fetch preview history.
// Each commit contains only the pair. Its parent keeps older PR links alive.
export function uploadPair(repo,images,label,api=github){
  validatePair(images)
  const base='repos/'+repo+'/git/',ref='refs/heads/previews'
  const tree=views.map(theme=>{
    const {sha}=api(base+'blobs','POST',{content:images[theme].toString('base64'),encoding:'base64'})
    return {path:theme+'.jpg',type:'blob',mode:'100644',sha}
  })
  const {sha}=api(base+'trees','POST',{tree})
  const tip=()=>api(base+'matching-refs/heads/previews').find(r=>r.ref===ref)?.object.sha
  let parent=tip()
  for(let attempt=0;;attempt++){
    if(parent){
      const previous=api(base+'commits/'+parent)
      if(!previous.message.startsWith('Day and night · '))throw Error('The previews branch belongs to another project')
      if(previous.tree.sha===sha)return parent
    }
    const commit=api(base+'commits','POST',{tree:sha,message:'Day and night · '+label,parents:parent?[parent]:[]})
    try{
      if(parent)api(base+ref,'PATCH',{sha:commit.sha,force:false})
      else api(base+'refs','POST',{ref,sha:commit.sha})
      return commit.sha
    }catch(error){
      // Another release can win the race. Never force-push over its pair.
      const next=tip()
      if(next===parent||!next||attempt>=3)throw error
      parent=next
    }
  }
}

// The publish runner already has the preview history. Send both JPEGs, the
// tree and the commit in one fast-forward push instead of seven API calls.
export function pushPair(repo,images,label,api=github){
  validatePair(images)
  const ref='refs/remotes/origin/previews'
  const tip=git('for-each-ref','--format=%(objectname) %(tree) %(subject)',ref)
  if(!tip)return uploadPair(repo,images,label,api)
  const match=/^([a-f0-9]{40}) ([a-f0-9]{40}) Day and night · /.exec(tip)
  if(!match)throw Error('The previews branch belongs to another project')
  const entries=views.map(theme=>{
    const blob=run('git',['hash-object','-w','--stdin'],{input:images[theme]})
    return '100644 blob '+blob+'\t'+theme+'.jpg\n'
  })
  const tree=run('git',['mktree'],{input:entries.join('')})
  if(tree===match[2])return match[1]
  const commit=git('commit-tree',tree,'-p',match[1],'-m','Day and night · '+label)
  try{git('push','--quiet','origin',commit+':refs/heads/previews')}
  catch{
    // Another contributor may have advanced the branch. The API re-reads
    // ownership and appends to the new parent without forcing the ref.
    return uploadPair(repo,images,label,api)
  }
  return commit
}

export function reviewText(rows){
  const [summary,visual,overhead]=git('log','-1','--no-merges',
    '--format=%s%n%(trailers:key=Visual-review,valueonly,separator=%x20)%n%(trailers:key=Overhead,valueonly,separator=%x20)',
    '--',rows[0].folder).split('\n')
  return {rows,summary:summary||'Update '+rows[0].name,visual,overhead}
}

export function publishReview({repo,base=repo,branch,head,pull,review,images},api=github,pair=uploadPair){
  const endpoint='repos/'+base+'/pulls',owner=repo.split('/')[0]
  const current=pull?api(endpoint+'/'+pull):
    api(endpoint+'?state=open&base=main&head='+encodeURIComponent(owner+':'+branch))[0]
  if((pull&&!current)||(current&&(current.state!=='open'||current.base.ref!=='main'||current.head.sha!==head)))
    throw Error('The pull request changed. Check its branch and rerun before merging')
  const origin=current?.head.repo?.full_name||repo
  const first=review.rows[0]
  const sha=pair(repo,images,first.city+'/'+first.id,api)
  const body=description(review,`https://raw.githubusercontent.com/${repo}/${sha}`,
    `https://github.com/${origin}/blob/${head}`,current?.body||'')
  let result=current
  if(!current)result=api(endpoint,'POST',{title:review.summary.slice(0,220),head:base===repo?branch:owner+':'+branch,base:'main',body})
  else if(body!==current.body)result=api(endpoint+'/'+current.number,'PATCH',{body})
  if(result.head.sha!==head||result.body.replaceAll('\r\n','\n')!==body.replaceAll('\r\n','\n'))
    throw Error('The PR head or review changed. Inspect '+result.html_url+' before merging')
  console.log(result.html_url)
  return result.html_url
}

export function pushReview({branch,pull,review,images}){
  const remote=git('remote','get-url','origin').match(/github\.com[:/]([\w.-]+\/[\w.-]+?)(?:\.git)?\/?$/i)
  if(!remote)throw Error('Use a GitHub origin to publish the model PR')
  const repo=remote[1],head=git('rev-parse',pull?'refs/pull/'+pull:'HEAD')
  const base=pull?repo:github('repos/'+repo).parent?.full_name||repo
  if(!pull){
    if(!branch||['main','previews'].includes(branch))throw Error('Use a separate model branch')
    git('push','--quiet','--set-upstream','origin','HEAD:refs/heads/'+branch)
  }
  return publishReview({repo,base,branch,pull,head,review,images},github,pull&&process.env.GITHUB_ACTIONS?pushPair:uploadPair)
}

export function changedModels(files,project=''){
  const ids=new Set()
  for(const file of files){
    const match=file.startsWith(project)&&file.slice(project.length).match(/^cities\/([a-z0-9-]+)\/landmarks\/([a-z0-9-]+)\//)
    if(match)ids.add(match[1]+'/'+match[2])
    else if(!project||!/^cities\/[a-z0-9-]+\/(city|source)\.json$/.test(file.slice(project.length))||!file.startsWith(project))throw Error('Expected a model-only branch. Check '+file)
  }
  if(!ids.size)throw Error('No changed model folders on this branch')
  return [...ids].sort().map(id=>id.split('/'))
}

export async function openModelPR(args){
  const {values:{'dry-run':dry}}=parseArgs({args,options:{'dry-run':{type:'boolean'}}})
  const branch=git('branch','--show-current')
  if(!branch||['main','previews'].includes(branch)||git('status','--porcelain'))
    throw Error('Commit the model on a clean task branch first')
  const project=relative('.',process.env.TILTSHIFT_PROJECT||'.').replaceAll('\\','/')
  if(project&&!/^examples\/[a-z0-9-]+$/.test(project))throw Error('Use a project under examples/')
  const prefix=project?project+'/':''
  if(!dry)git('fetch','--quiet','origin','refs/heads/main:refs/remotes/origin/main')
  const files=git('diff','-z','--name-only','--no-renames','origin/main...HEAD').split('\0').filter(Boolean)
  const models=changedModels(files,prefix)
  const env=Object.fromEntries(Object.entries(process.env).filter(([k])=>!/^(AWS_|CLOUDFLARE_|GH_|GITHUB_)/.test(k)))
  const node=(...args)=>run(process.execPath,args,{stdio:'inherit',env})
  node('scripts/model.mjs','sources')
  for(const model of models)node('scripts/model.mjs','check',...model)
  const rows=await measurements(models,{local:true,project:prefix})
  const images=await screenshots(rows[0],node),review=reviewText(rows)
  if(git('status','--porcelain'))throw Error('The model check changed files. Inspect and commit before publishing')
  if(dry){
    for(const theme of views)writeFileSync('.cache/'+theme+'.jpg',images[theme])
    const body=description(review,'.','..')
    writeFileSync('.cache/model-pr.md',body+'\n')
    console.log(body+'\n\nPreview in .cache/model-pr.md. Nothing was published.')
    return
  }
  return pushReview({branch,review,images})
}
