// Production only. Run in the trusted checkout, never in the model build.
import {execFileSync} from 'node:child_process'
import {gunzipSync} from 'node:zlib'
import {createHash,randomUUID} from 'node:crypto'
import {appendFile,readFile,writeFile} from 'node:fs/promises'
import {liveRelease} from './release-check.mjs'

const origin='https://tiltshiftmaps.com'
const repo='repos/tiltshift-maps/tiltshift'
const run=(cmd,...args)=>execFileSync(cmd,args,{encoding:'utf8',maxBuffer:32*1024*1024}).trim()
const git=(...args)=>run('git',...args)
const json=async path=>JSON.parse(await readFile(path,'utf8'))
const sha=data=>createHash('sha256').update(data).digest('hex')
const download=async url=>{
  const r=await fetch(url,{cache:'no-store',redirect:'error',signal:AbortSignal.timeout(20000)})
  if(!r.ok)throw Error(url+' returned '+r.status)
  return r
}

// Use GitHub's merged commit IDs. Old imported pull numbers have been reused.
// The release workflow may wrap the real GitHub merge in a second merge.
export function pullIndex(){
  const lines=run('gh','api','--paginate',repo+'/pulls?state=closed&per_page=100','--jq',
    '.[]|select(.merged_at!=null)|[.merge_commit_sha,.number,.user.id]')
  return new Map(lines.split('\n').filter(Boolean).map(line=>{
    const [commit,pr,user]=JSON.parse(line)
    return [commit,{pr,identity:user?'github:'+user:null,evidence:'pull'}]
  }))
}

export function contributions(since,until,pulls){
  const result=new Map()
  const order=new Map(git('rev-list','--first-parent',until).split('\n').map((id,i)=>[id,i]))
  for(const id of Object.values(since))if(!order.has(id))throw Error('Missing deployment ancestor. Use a full main checkout.')
  const log=git('log','--first-parent','--diff-merges=first-parent','--reverse',
    '--format=@%H %P','--name-only','--no-renames',until,'--','cities/*/landmarks/*','examples/*/cities/*/landmarks/*')
  let commit,parents,credits
  for(const line of log.split('\n')){
    if(line.startsWith('@')){
      ;[commit,...parents]=line.slice(1).trim().split(' ')
      credits=null
      continue
    }
    const match=/^(?:examples\/[^/]+\/)?cities\/([^/]+\/landmarks\/[^/]+)\/(.+)$/.exec(line)
    if(!match||/^(sources?\.json|lot\.json|README\.md)$/.test(match[2]))continue
    const key=match[1].replace('/landmarks/','/')
    if(since[key]&&order.get(commit)>=order.get(since[key]))continue
    if(!credits){
      let hits=pulls.has(commit)?[commit]:[]
      if(!hits.length&&parents.length===2)
        hits=git('rev-list',parents[1],'^'+parents[0]).split('\n').filter(c=>pulls.has(c))
      credits=hits.map(c=>({...pulls.get(c),commit:c}))
      if(!credits.length){
        const user=run('gh','api',repo+'/commits/'+commit,'--jq','.author.id // empty')
        credits=[{identity:user?'github:'+user:null,pr:null,commit,evidence:'commit'}]
      }
    }
    if(!result.has(key))result.set(key,new Map())
    for(const credit of credits)result.get(key).set(credit.commit,credit)
  }
  return result
}

// Hash what ships. Ignore changes to credits, camera, tile paths and gzip.
export function fingerprint(entry,hashes,lot){
  const {position,masks,motion,detail,angle}=entry
  return sha(JSON.stringify({position,masks,motion,detail,angle,hashes,
    ground:lot?.ground,replace:lot?.replace,driveway:lot?.driveway,origin:lot?.origin}))
}

// Keep one request in flight per worker and preserve the registry order.
export async function inventory(credits,{load=json,request=download}={}){
  const models=[]
  async function entries(city,read,lot){
    const result=[]
    for(const entry of city.landmarks){
      const model=city.id+'/'+entry.id
      const hashes=[]
      for(const path of [entry.file,entry.overview].filter(Boolean)){
        if(!/^landmarks\/[a-z0-9-]+\.bkm$/.test(path))throw Error('Unexpected mesh path '+path)
        hashes.push(sha(gunzipSync(await read(path))))
      }
      result.push({model,fingerprint:fingerprint(entry,hashes,lot),authors:[...credits.get(model)?.values()??[]]})
    }
    return result
  }
  for(const {id} of (await load('tiles/catalog.json')).cities){
    const root='tiles/'+id+'/'
    models.push(...await entries(await load(root+'city.json'),p=>readFile(root+p)))
  }
  const lots=await load('site/ui/lots.json')
  const results=new Array(lots.length),pending=lots.entries()
  let failure
  async function worker(){
    for(const [index,{tiles,lot}] of pending){
      if(failure)return
      try{
        if(!/^https:\/\/tiles\.tiltshiftmaps\.com\/examples\/[a-f0-9]+\/$/.test(tiles))throw Error('Unexpected lot URL')
        const root=tiles+lot.id+'/'
        const city=await (await request(root+'city.json')).json()
        if(city.id!==lot.id||city.landmarks.length!==1||city.landmarks[0].id!==lot.place.id)throw Error('Lot mismatch')
        const [entry]=await entries(city,async p=>Buffer.from(await (await request(root+p)).arrayBuffer()),lot)
        results[index]=entry
      }catch(error){failure??=error;return}
    }
  }
  await Promise.all(Array.from({length:Math.min(12,lots.length)},worker))
  if(failure)throw failure
  models.push(...results)
  if(!models.length||new Set(models.map(m=>m.model)).size!==models.length)throw Error('Check model inventory')
  return {models,lots:lots.map(l=>l.tiles)}
}

export async function prepareLedger(previous,options={}){
  // A staged site uses the exact merge commit without checking out its code.
  const revision=options.revision??git('rev-parse','HEAD')
  if(previous.id&&!/^[a-f0-9]{40}$/.test(previous.revision))throw Error('Invalid ledger head')
  const pulls=pullIndex()
  if(options.pr)pulls.set(revision,{pr:options.pr.number,identity:'github:'+options.pr.user.id,evidence:'pull'})
  for(const {commit,pr} of options.members??[])
    pulls.set(commit,{pr:pr.number,identity:'github:'+pr.user.id,evidence:'pull'})
  const credits=contributions(previous.since??{},revision,pulls)
  const started=Date.now()
  const {models,lots}=await inventory(credits)
  console.log('Verified '+models.length+' models including '+lots.length+' standalone lots in '+(Date.now()-started)+' ms')
  const {id:tiles}=await json('tiles.json')
  const id=randomUUID(),bearer=options.bearer?options.bearer(id):'Bearer '+randomUUID()+randomUUID()
  const release={id,parent:previous.id??'',revision,tiles,models,proof:sha(bearer)}
  // Private Worker bundle. Never copy into the static site directory.
  await writeFile('.cache/authorship.json',JSON.stringify(release),{mode:0o600})
  return {release,bearer,lots}
}

export async function previousHead(){
  const r=await fetch(origin+'/api/authorship/head',{cache:'no-store',redirect:'error'})
  if(r.status===404)return {}
  if(!r.ok)throw Error('Cannot read production ledger head')
  return r.json()
}

// Include GitHub dispatch, queueing and retries. Edge checks and the ledger
// write finish later, so keep those out of the activation measurement.
export function approvalTiming(start,activated,verified,prepared){
  const click=Date.parse(start)
  if(!Number.isFinite(click)||click>activated||activated>verified)return ''
  const seconds=end=>Math.round((end-click)/1000)+'s'
  return 'Release from checkbox · '+(prepared?'staged':'regular')+'\n\n'+
    '- Cloudflare activation in '+seconds(activated)+'\n'+
    '- Live revision recorded in '+seconds(verified)+'\n'
}

export async function recordLive({release,bearer,lots},out='.cache/site'){
  const activated=Date.now()
  const code=await readFile(out+'/instant/chunk.js','utf8')
  const text=async path=>download(origin+path).then(r=>r.text()).catch(()=>'')
  // While the edge is still serving the previous deployment, poll only the
  // small marker. Check the entire public map before touching the ledger.
  const early=[250,500,750,1000,1500]
  for(let attempt=0;attempt<33;attempt++){
    if((await text('/authorship-deployment.txt'))===release.id&&
       await liveRelease([],{id:release.tiles,code,text,lots,local:path=>readFile(out+path,'utf8')})){
      console.log('Public map and release marker matched after '+(Date.now()-activated)+' ms')
      const result=await fetch(origin+'/api/authorship/commit',{method:'POST',
        headers:{Authorization:bearer},redirect:'error',signal:AbortSignal.timeout(30000)}).catch(()=>null)
      if(result?.ok&&(await result.json()).id===release.id){
        console.log('Recorded production model history '+release.id)
        const timing=approvalTiming(process.env.APPROVED_AT,activated,Date.now(),process.env.PREPARED_RUN)
        if(timing&&process.env.GITHUB_STEP_SUMMARY){
          console.log(timing)
          await appendFile(process.env.GITHUB_STEP_SUMMARY,timing).catch(()=>console.warn('Release timing summary unavailable'))
        }
        return
      }
      if(result?.status===409)throw Error('Ledger changed during deploy. Rebuild from current main.')
    }
    await new Promise(done=>setTimeout(done,early[attempt]??2000))
  }
  throw Error('Production could not be verified and recorded. Check the live site and retry.')
}
