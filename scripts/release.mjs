#!/usr/bin/env node
// Take the finished models on this branch live. One command compiles them,
// uploads the changed tiles, adds them to the license page, merges the pull
// request, deploys tiltshiftmaps.com and checks the result.
//   npm run release                 needs the keys in scripts/r2.mjs
//   npm run release -- --dry-run    stop before anything leaves this computer
// The Release workflow on GitHub splits this in two, so that a recipe never
// runs on a machine that has a key.
//   npm run release -- --build FOLDER --pull NUMBER      build, without a key
//   npm run release -- --publish FOLDER --pull NUMBER    take that build live
import {spawn,spawnSync} from 'node:child_process'
import {createHash} from 'node:crypto'
import {existsSync} from 'node:fs'
import {readFile,readdir,rm} from 'node:fs/promises'
import {isDeepStrictEqual,parseArgs} from 'node:util'
import {accept,save} from './handoff.mjs'
import {checkInstalled} from './installed.mjs'

const {values:{'dry-run':dry=false,build:made,publish:take,pull}}=parseArgs({options:{
  'dry-run':{type:'boolean'},build:{type:'string'},publish:{type:'string'},pull:{type:'string'}}})
if([dry,made,take].filter(Boolean).length>1||!!pull!==!!(made||take)||pull&&!/^[1-9]\d*$/.test(pull)){
  console.error('Use npm run release [-- --dry-run | --build FOLDER --pull NUMBER | --publish FOLDER --pull NUMBER]')
  process.exit(1)
}
const started=Date.now()
const say=text=>console.log(`\n${String(Math.round((Date.now()-started)/1000)).padStart(3)} s · ${text}`)
// A recipe is code. It never runs with a key in its environment.
const bare=Object.fromEntries(Object.entries(process.env).filter(([k])=>!/^(AWS_|CLOUDFLARE_|GH_|GITHUB_)/.test(k)))
const run=(env,command,...args)=>new Promise((done,fail)=>{
  spawn(command,args,{stdio:'inherit',env}).on('error',fail)
    .on('close',code=>code?fail(Error(`${command} ${args.slice(0,2).join(' ')} failed`)):done())
})
const node=(...args)=>run(bare,process.execPath,...args)
const read=(command,...args)=>{
  const {status,stdout,stderr,error}=spawnSync(command,args,{encoding:'utf8'})
  if(error||status)throw error??Error(`${command} ${args.slice(0,2).join(' ')} failed\n${stderr.trim()}`)
  return stdout.trim()
}
const git=(...args)=>read('git',...args)
const list=path=>readdir(path).catch(()=>[])
// What a release changes besides the model folders.
const shared=['tiles.json','site/home/license','tests/website/audit.json']

/** Published models stay byte for byte as they are. Another computer can round
 * a few coordinates differently, and that is no reason to replace them. */
async function pending(){
  const found=[]
  for(const city of await list('cities')){
    if(!existsSync(`cities/${city}/city.json`))continue
    const listed=new Set(JSON.parse(await readFile(`tiles/${city}/city.json`,'utf8')).landmarks.map(m=>m.id))
    for(const id of await list(`cities/${city}/landmarks`)){
      const folder=`cities/${city}/landmarks/${id}/`,recipe=['model.py','model.json'].find(f=>existsSync(folder+f))
      if(/^[_.]/.test(id)||!recipe)continue
      const receipt=await readFile(`tiles/${city}/landmarks/${id}/source.json`,'utf8').then(JSON.parse,()=>undefined)
      const {build,...record}=receipt??{}
      const same=listed.has(id)&&build?.recipeSha256===createHash('sha256').update(await readFile(folder+recipe)).digest('hex')&&
        isDeepStrictEqual(record,JSON.parse(await readFile(folder+'source.json','utf8')))
      if(!same)found.push([city,id])
    }
  }
  return found
}
/** Compiled files of a model from another branch would count as part of this
 * release. They can always be compiled again. */
async function leftovers(){
  for(const city of await list('cities'))for(const id of await list(`tiles/${city}/landmarks`)){
    const at=`tiles/${city}/landmarks/${id}`
    if(existsSync(at+'/source.json')&&!existsSync(`cities/${city}/landmarks/${id}`))
      for(const file of [at,at+'.bkm',at+'-small.bkm'])await rm(file,{recursive:true,force:true})
  }
}
/** Bring the branch up to date and make sure it holds model folders only. */
async function prepare(){
  if(git('status','--porcelain'))throw Error('Commit or remove local changes first')
  let branch=git('branch','--show-current')
  if(!made)await (await import('./r2.mjs')).ready()
  if(pull){
    // This also works for a fork. Nothing from the pull request runs before
    // the check below, and the scripts then are the ones on main.
    branch='release-'+pull
    git('fetch','--quiet','origin','main',`+refs/pull/${pull}/head:refs/pull/${pull}`)
    git('checkout','--quiet','-B',branch,'refs/pull/'+pull)
  }else{
    if(!branch||branch==='main')throw Error('Commit the model on its own branch first')
    read('gh','auth','status')
    git('fetch','--quiet','origin','main')
  }
  // An earlier try may have left its release here. This one starts over.
  const base=git('merge-base','HEAD','origin/main')
  git('restore','--source',base,'--staged','--worktree','--',...shared)
  if(git('status','--porcelain'))git('commit','--quiet','-m','Start the release again')
  git('merge','--quiet','--no-edit','origin/main')
  const other=git('diff','--name-only','origin/main','HEAD').split('\n').filter(f=>f&&!/^cities\/[^/]+\/landmarks\/[^/]+\//.test(f))
  if(other.length)throw Error('A release holds model folders only. Move these to another pull request:\n'+other.join('\n'))
  // A link could lead the publishing job to a file outside the checkout.
  const links=git('ls-tree','-r','HEAD','--','cities').split('\n').filter(l=>!/^100(644|755) blob /.test(l))
  if(links.length)throw Error('A release holds plain files only:\n'+links.join('\n'))
  return branch
}
/** What a build depends on. Other work can reach main in the meantime. */
const inputs=()=>git('rev-parse',...['tiles.json','cities','compiler','tests/website','site/home/license'].map(f=>'HEAD:'+f)).replaceAll('\n',' ')
const venv=process.platform==='win32'?'.venv/Scripts/python.exe':'.venv/bin/python'
const python=process.env.PYTHON||(existsSync(venv)?venv:'python3')
async function page(models){
  await run(bare,'npm','run','--silent','build')
  await Promise.all([
    run(bare,python,'tests/website/audit.py','--live','--changed'),
    node('tests/website/portraits.mjs',...models.map(m=>m[1]))
  ])
  await node('tests/website/license.mjs')
  await node('tests/website/proof.mjs')
}
async function merge(branch,names){
  git('add','--',...shared)
  if(git('diff','--cached','--name-only'))git('commit','--quiet','-m','Release '+names)
  const head=git('rev-parse','HEAD')
  if(pull){
    // One push puts the merge on main, or fails if main moved. GitHub then
    // marks the pull request as merged. A fork's own branch stays as it is.
    const commit=git('commit-tree',head+'^{tree}','-p','origin/main','-p',head,'-m',`Merge pull request #${pull}`,'-m','Add '+names)
    try{git('push','--quiet','origin',commit+':refs/heads/main')}
    catch(error){throw Error(error.message+'\nIf main changed in the meantime, run this again')}
    return
  }
  git('push','--quiet','--set-upstream','origin','HEAD:refs/heads/'+branch)
  if(!Number(read('gh','pr','list','--head',branch,'--json','number','--jq','length')))
    read('gh','pr','create','--head',branch,'--base','main','--title','Add '+names,
      '--body',`Adds ${names}. The model, its sources and all checks were completed before this release.`)
  // GitHub needs a moment to see a new commit.
  for(let tries=1;;tries++){
    try{read('gh','pr','merge',branch,'--merge','--match-head-commit',head);break}
    catch(error){
      if(tries===6)throw Error(error.message+'\nIf someone else published first, run this again')
      await new Promise(done=>setTimeout(done,2000))
    }
  }
}
async function live(models){
  const site=(process.env.TILTSHIFT_SITE_URL||'https://tiltshiftmaps.com').replace(/\/$/,''),{id}=JSON.parse(await readFile('tiles.json','utf8'))
  // The built site has the full tile addresses, so compare with that.
  const text=path=>fetch(site+path,{cache:'no-store'}).then(r=>r.ok?r.text():'',()=>'')
  const code=await readFile('.cache/site/instant/chunk.js','utf8')
  for(let tries=1;;tries++){
    // A script comes through hosting/worker.js, unlike the pages.
    const [map,script,...records]=await Promise.all([text('/map'),text('/instant/chunk.js'),...models.map(m=>text(`/home/license/records/${m.join('/')}.json`))])
    const want=await Promise.all(models.map(m=>readFile(`.cache/site/home/license/records/${m.join('/')}.json`,'utf8')))
    if(map.includes(id)&&script===code&&records.every((r,i)=>r===want[i]))break
    if(tries===30)throw Error('The deploy finished, but the site does not show this release yet. Check it by hand')
    await new Promise(done=>setTimeout(done,2000))
  }
  for(const [city,model] of models)console.log(`${site}/map?city=${city}&place=${model}\n${site}/home/license/#${city}/${model}`)
}
async function deploy(models,back){
  say('Deploying')
  git('fetch','--quiet','origin','main')
  git('checkout','--quiet','--detach','origin/main')
  try{
    await run(process.env,process.execPath,'scripts/site.mjs','deploy')
    await live(models)
  }finally{git('checkout','--quiet',back)}
  say('Live')
}
const merged=()=>{
  git('fetch','--quiet','origin','main',`+refs/pull/${pull}/head:refs/pull/${pull}`)
  return !spawnSync('git',['merge-base','--is-ancestor','refs/pull/'+pull,'origin/main']).status
}
/** The deploy failed after the merge, and this run repeats it. */
async function again(){
  const {models}=JSON.parse(await readFile(take+'/release.json','utf8'))
  if(!models.every(m=>m.length===2&&m.every(s=>/^[a-z0-9-]+$/.test(s))))throw Error('Unexpected model name in the build')
  git('checkout','--quiet','--detach','origin/main')
  await node('scripts/tiles.mjs')
  await deploy(models,'HEAD')
}
let prepared=false
async function main(){
  if(pull&&merged()){
    if(made)throw Error(`Pull request ${pull} is already merged`)
    return again()
  }
  const branch=dry?undefined:await prepare()
  prepared=!dry
  // Main may have brought a new library. Find out before the long part.
  await checkInstalled()
  // Start from the pinned release. Everything else counts as a change.
  await node('scripts/tiles.mjs')
  await node('scripts/model.mjs','sources')
  await leftovers()
  const models=await pending(),names=models.map(m=>m[1]).join(', '),from=pull&&inputs()
  if(!models.length)throw Error('Every model here is already live')
  if(take){
    say('Checking the build of '+names)
    await accept(take,models,from)
    if((await pending()).length)throw Error('The build does not match its recipes')
    await run(bare,python,'tests/website/audit.py','--bundles')
    await node('tests/website/license.mjs')
    say('Uploading the tiles')
    await run(process.env,process.execPath,'scripts/tiles.mjs','publish')
  }else{
    say('Building '+names)
    for(const [city,id] of models)await node('scripts/model.mjs','add',city,id)
    const local=dry||made
    say(local?'Making the license page':'Uploading the tiles and making the license page')
    // The upload is not visible to anyone until tiles.json is on main.
    const work=await Promise.allSettled([page(models),run(local?bare:process.env,process.execPath,'scripts/tiles.mjs','publish',...local?['--dry-run']:[])])
    const failed=work.find(w=>w.status==='rejected')
    if(failed)throw failed.reason
    if(made)await save(made,models,from)
    if(local)return say('Ready. Nothing was published')
  }
  say('Merging')
  await merge(branch,names)
  await deploy(models,branch)
}
try{await main()}catch(error){
  // Keep what was made so far in a commit. The next try replaces it.
  if(prepared){
    git('add','--',...shared)
    if(git('diff','--cached','--name-only'))git('commit','--quiet','-m','Unfinished release')
  }
  console.error('\n'+error.message);process.exitCode=1
}
