// Stage immutable files concurrently. Only promotion of a matching main
// revision and ledger parent runs under the production queue.
import {execFileSync} from 'node:child_process'
import {existsSync} from 'node:fs'
import {createHmac} from 'node:crypto'
import {cp,mkdir,readFile,writeFile} from 'node:fs/promises'
import {dirname,join,resolve} from 'node:path'
import {pathToFileURL} from 'node:url'
import {setTimeout as sleep} from 'node:timers/promises'
import {prepareLedger,previousHead,recordLive} from './authorship.mjs'
import {checkCatalog,signCatalog,workerVersion} from './promote.mjs'
import {canStageSite,checkPull,pushMain,requeue,waitForProduction} from './release-queue.mjs'
import {pushReview} from './model-pr.mjs'
import {liveRelease} from './release-check.mjs'
import {verifyCards} from './share-previews.mjs'

const run=(command,...args)=>execFileSync(command,args,{encoding:'utf8',maxBuffer:32*1024*1024}).trim()
const git=(...args)=>run('git',...args)
const json=async file=>JSON.parse(await readFile(file,'utf8'))
const repo='tiltshift-maps/tiltshift',site='https://tiltshiftmaps.com'
const pull=()=>JSON.parse(run('gh','api','repos/'+repo+'/pulls/'+process.env.PULL))
// Keep the ledger credential out of the transferable staging artifact.
const bearer=id=>'Bearer '+createHmac('sha256',process.env.CLOUDFLARE_API_TOKEN)
  .update('tiltshift staged authorship '+id).digest('hex')
const wrangler=(...args)=>execFileSync('npx',['wrangler@4.176.0','versions',...args,'--config','hosting/wrangler.jsonc'],{stdio:'inherit'})

export async function stageCatalog(folder,{shared,names,review,images,models,lots}){
  folder=resolve(folder)
  await mkdir(folder,{recursive:true})
  const pr=pull(),base=git('rev-parse','origin/main'),head=process.env.HEAD
  checkPull(pr,head)
  git('add','--',...shared)
  const commit=git('commit-tree',git('write-tree'),'-p',base,'-p',head,'-m','Merge pull request #'+pr.number,'-m','Add '+names)
  git('checkout','--quiet','--detach',commit)
  execFileSync(process.execPath,['scripts/site.mjs'],{stdio:'inherit',env:{...process.env,TILTSHIFT_MODEL_PUBLISH:'1'}})
  return stageVersion(folder,{pr,base,head,commit,review,images,models,lots})
}

// Only restore the tested static files. Worker code, config, dependencies and
// staging scripts all come from main, never the proposed PR.
export async function stageSite(folder){
  const {BASE:base,HEAD:head,TREE:tree}=process.env
  const pr=pull()
  checkPull(pr,head)
  if(git('rev-parse','HEAD')!==base||git('merge-tree','--write-tree',base,head)!==tree)
    throw Error('Site no longer matches the tested merge')
  const paths=git('diff','--no-renames','--name-only','-z',base,tree).split('\0').filter(Boolean)
  if(!canStageSite(paths))throw Error('Site requires the regular deployment workflow')
  const commit=git('commit-tree',tree,'-p',base,'-p',head,'-m','Merge pull request #'+pr.number)
  await mkdir(folder,{recursive:true})
  return stageVersion(resolve(folder),{pr,base,head,tree,commit,models:[],lots:[]})
}

async function stageVersion(folder,{pr,base,head,tree,commit,review,images,models,lots}){
  git('update-ref','refs/heads/staged-catalog',commit)
  git('bundle','create',join(folder,'catalog.bundle'),'refs/heads/staged-catalog','^'+base,'^'+head)
  const previous=await previousHead()
  const ledger=await prepareLedger(previous,{pr,bearer,revision:commit})
  await writeFile('.cache/site/authorship-deployment.txt',ledger.release.id)
  const output=resolve('.cache/worker-version.jsonl')
  await writeFile(output,'')
  const env={...process.env,WRANGLER_OUTPUT_FILE_PATH:output}
  execFileSync('npx',['wrangler@4.176.0','versions','upload','--message',(tree?'Site':'Model')+' PR #'+pr.number,
    '--config','hosting/wrangler.jsonc'],{stdio:'inherit',env})
  const reports=(await readFile(output,'utf8')).trim().split('\n').map(line=>JSON.parse(line))
  const version=reports.find(r=>r.type==='version-upload')?.version_id
  if(!/^[a-f0-9-]{36}$/.test(version||''))throw Error('Wrangler did not report an uploaded version')
  const index=tree?[]:await json('.cache/share-index.json')
  const places=[...models,...lots.map(l=>[l.city,l.id])]
  const files=['/instant/chunk.js',...models.map(m=>'/home/license/records/'+m.join('/')+'.json')]
  for(const [city,id] of places){
    const place=index.find(c=>c.id===city)?.places.find(p=>p.id===id)
    if(!place)throw Error('Missing share entry '+city+'/'+id)
    for(const theme of ['day','night'])files.push(place.portrait?
      '/home/license/portraits/'+city+'/'+id+'-'+theme+'.webp':'/share/'+city+'/'+id+'-'+theme+'.jpg')
  }
  for(const path of files){
    const dest=folder+'/site'+path
    await mkdir(dirname(dest),{recursive:true})
    await cp('.cache/site'+path,dest)
  }
  if(images)for(const theme of ['day','night'])await writeFile(join(folder,theme+'.jpg'),images[theme])
  const {id,tiles,parent}=ledger.release
  await writeFile(join(folder,'catalog.json'),JSON.stringify({base,head,tree,commit,version,id,tiles,parent,
    lots:ledger.lots,models,places,index,review,pull:pr.number}))
  await signCatalog(folder)
}

export async function activateCatalog(folder){
  const ready=process.env.PREPARED_RUN
  if(ready){
    if(!/^[1-9]\d*$/.test(ready)||!/^[1-9]\d*$/.test(process.env.PULL))throw Error('Invalid preparation reference')
    if(process.env.DOWNLOAD!=='success'||!existsSync(join(folder,'receipt'))){
      checkPull(pull(),process.env.HEAD)
      requeue({restage:true})
      console.log('Preparation expired. Queued a full release of the same approved revision.')
      return
    }
    await checkCatalog(folder,ready)
  }
  const plan=await json(join(folder,'catalog.json')),pr=pull()
  const {base,commit,head,version,id,tiles,lots,parent}=plan
  if(plan.tree&&!ready)throw Error('Site promotion requires a signed preparation')
  if(head!==process.env.HEAD||plan.pull!==pr.number)throw Error('Prepared a different PR revision')
  git('fetch','--quiet','--filter=blob:none','--no-tags','origin','main','+refs/pull/'+pr.number+'/head:refs/pull/'+pr.number)
  const tip=git('rev-parse','origin/main')
  const alreadyMerged=pr.merged&&tip===commit&&pr.head.sha===head
  if(!alreadyMerged)checkPull(pr,head)
  const live=alreadyMerged?await previousHead():await waitForProduction(tip,previousHead)
  if(!alreadyMerged){
    if(tip!==base||live.id!==parent||ready&&base!==process.env.BASE){
      requeue()
      console.log('Main advanced. Queued preparation of the catalog against its new parent.')
      return
    }
    if(ready&&!await workerVersion(version)){
      requeue({restage:true})
      return
    }
    if(!ready&&process.env.CACHED_CATALOG){
      // Versions can expire or be removed after a PR was staged. Check
      // before moving main, and re-stage the reviewed meshes on a miss.
      let available
      try{
        const data=run('npx','wrangler@4.176.0','versions','view',version,'--json','--config','hosting/wrangler.jsonc')
        available=JSON.parse(data).id===version
      }catch{available=false}
      if(!available){
        requeue({restage:true})
        console.log('Queued a fresh version of the reviewed catalog before merging.')
        return
      }
    }
    git('bundle','unbundle',resolve(folder,'catalog.bundle'))
    if(git('rev-parse',commit+'^1')!==base||git('rev-parse',commit+'^2')!==head)throw Error('Unexpected staged merge parents')
    if(plan.tree){
      if(git('rev-parse',commit+'^{tree}')!==plan.tree)throw Error('Unexpected staged site tree')
    }else{
      const images={day:await readFile(join(folder,'day.jpg')),night:await readFile(join(folder,'night.jpg'))}
      pushReview({pull:pr.number,review:plan.review,images})
    }
    pushMain(commit)
  }
  if(live.id!==id){
    if(live.id!==parent)throw Error('The production ledger moved after staging')
    if(ready)await workerVersion(version,true)
    else wrangler('deploy',version+'@100%','--yes')
    await recordLive({release:{id,tiles},bearer:bearer(id),lots},folder+'/site')
  }
  await verifyCatalog(plan,folder+'/site')
}

// Different edge locations can briefly serve different revisions after
// activation. Only a single complete pass can certify the deployment.
export async function verifyCatalog({models,index,places,tiles,lots},out,{request=fetch,wait=sleep}={}){
  const local=path=>readFile(out+path,'utf8'),code=await local('/instant/chunk.js')
  const text=async path=>{
    try{
      const r=await request(site+path,{cache:'no-store',redirect:'error',signal:AbortSignal.timeout(20000)})
      return r.ok?await r.text():''
    }catch{return ''}
  }
  const delays=[1000,2000,4000,8000]
  for(let attempt=0;;attempt++){
    let stale
    const checks=await Promise.allSettled([
      liveRelease(models,{id:tiles,code,local,text,lots,complete:true,onMismatch:path=>{stale??=path}}),
      verifyCards(site,index,places,{out,request,attempts:1,complete:true})
    ])
    const errors=checks.filter(r=>r.status==='rejected').map(r=>r.reason.message)
    if(checks[0].status==='fulfilled'&&!checks[0].value)errors.unshift('Staged content differs at '+stale)
    if(!errors.length)return
    const reason=errors.join('. ')
    if(attempt===delays.length)throw Error('Live catalog verification failed after '+(attempt+1)+' attempts: '+reason)
    console.warn('Live catalog verification attempt '+(attempt+1)+': '+reason+'. Retrying the complete comparison.')
    await wait(delays[attempt])
  }
}
if(import.meta.url===pathToFileURL(process.argv[1]||'').href)
  await (process.argv[3]==='stage-site'?stageSite:activateCatalog)(process.argv[2])
