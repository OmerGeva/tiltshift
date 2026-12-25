// Run from the disposable integration checkout. A finished stage is bound to
// both Git revisions and can be checked again before any files are uploaded.
import {execFile,execFileSync} from 'node:child_process'
import {createHash,hash} from 'node:crypto'
import {lstat,mkdir,mkdtemp,readFile,readdir,rename,rm,writeFile} from 'node:fs/promises'
import {dirname,join,resolve} from 'node:path'
import {isDeepStrictEqual,parseArgs,promisify} from 'node:util'
import {validatePair} from './model-review.mjs'
import {lotFiles,uploadLot} from './lots.mjs'
import {placeLinks,withModels} from './catalog-update.mjs'

const {values}=parseArgs({options:{cache:{type:'string'},base:{type:'string'},'review-pin':{type:'string'},out:{type:'string'},upload:{type:'boolean'},verify:{type:'boolean'},workers:{type:'string',default:'8'}}})
const execute=promisify(execFile)
const workers=Number(values.workers)
if(!values.out||!Number.isInteger(workers)||workers<1||workers>32)throw Error('Supply --out and 1 to 32 workers')
const out=resolve(values.out),git=(...args)=>execFileSync('git',args,{encoding:'utf8',maxBuffer:32e6}).trim()
const json=async f=>JSON.parse(await readFile(f))
const write=async(f,data)=>{await mkdir(dirname(f),{recursive:true});await writeFile(f,JSON.stringify(data)+'\n')}
async function pool(rows,work){
  const todo=rows.values();let error
  await Promise.all(Array.from({length:workers},async()=>{for(const row of todo){if(error)return;try{await work(row)}catch(e){error=e}}}))
  if(error)throw error
}
async function plain(file){
  if(!(await lstat(file)).isFile())throw Error('Expected a regular file: '+file)
  return readFile(file)
}
async function copyFile(file,to){await mkdir(dirname(to),{recursive:true});await writeFile(to,await plain(file))}
const paths=async(root,prefix='')=>{
  const files=[]
  for(const ent of await readdir(join(root,prefix),{withFileTypes:true})){
    const name=join(prefix,ent.name)
    if(ent.isDirectory())files.push(...await paths(root,name))
    else if(ent.isFile())files.push(name)
    else throw Error('Unexpected link in stage: '+name)
  }
  return files.sort()
}
async function digest(root,names){const h=createHash('sha256');for(const n of names){h.update(n+'\0');h.update(hash('sha256',await plain(join(root,n))))}return h.digest('hex')}
async function build(stage){
  if(!values.base||!values.cache)throw Error('Supply --base <base commit> and --cache <completed batch directory>')
  const base=git('rev-parse',values.base+'^{commit}'),head=git('rev-parse','HEAD')
  git('merge-base','--is-ancestor',base,head)
  git('diff','--exit-code','HEAD','--','cities','examples','compiler','tiles.json')
  const wanted=new Map()
  for(const name of git('diff','--name-only','--diff-filter=AM',base,head).split('\n')){
    const match=name.match(/^(?:examples\/([a-z0-9-]+)\/)?cities\/([a-z0-9-]+)\/landmarks\/([a-z0-9-]+)\/model\.py$/)
    if(match){const [,project,city,id]=match,key=city+'/'+id;if(wanted.has(key))throw Error('Duplicate '+key);wanted.set(key,{city,id,project,recipe:name})}
  }
  if(!wanted.size)throw Error('No changed recipes')
  const pin=await readFile('tiles.json'),reviewPin=values['review-pin']?await plain(values['review-pin']):pin,cache=resolve(values.cache),seen=new Set(),jobs=[]
  for(const d of await readdir(cache,{withFileTypes:true})){
    if(!d.isDirectory()||!/^\d+$/.test(d.name))continue
    const root=join(cache,d.name);try{await plain(root+'/commit')}catch(e){if(e.code==='ENOENT')continue;throw e}
    const key=(await json(root+'/folder/source.json')).id,job=wanted.get(key)
    if(!job)continue
    if(seen.has(key))throw Error('Duplicate cached model '+key)
    seen.add(key);jobs.push({...job,root})
  }
  if(seen.size!==wanted.size)throw Error('Missing cached model: '+[...wanted.keys()].find(k=>!seen.has(k)))
  const lots=[],models=[]
  await pool(jobs,async({root,id,city,project,recipe})=>{
    const source=await json(dirname(recipe)+'/source.json'),item=await json(root+'/item.json')
    const recipeBytes=await plain(recipe)
    if(!recipeBytes.equals(await plain(root+'/folder/model.py'))||!isDeepStrictEqual(source,await json(root+'/folder/source.json'))||
      source.id!==city+'/'+id||item.id!==id||item.file!=='landmarks/'+id+'.bkm'||item.overview&&item.overview!=='landmarks/'+id+'-small.bkm')throw Error('Stale recipe or model record: '+recipe)
    const fingerprint=createHash('sha256').update(JSON.stringify(item)),hashes={}
    const dest=project?join(stage,'lots',project,city):join(stage,'tiles',city)
    for(const file of [item.file,item.overview].filter(Boolean)){
      const buf=await plain(join(root,file.split('/').at(-1)));fingerprint.update(buf);hashes[file]=hash('sha256',buf)
      await mkdir(join(dest,'landmarks'),{recursive:true});await writeFile(join(dest,file),buf)
    }
    if(project){
      const lot=await plain(dirname(recipe)+'/lot.json')
      if(!lot.equals(await plain(root+'/folder/lot.json')))throw Error('Stale lot: '+id)
      fingerprint.update(lot)
      let compiled=join(root,'overlay')
      const register=await json('examples/'+project+'/cities/'+city+'/source.json')
      const expected={...source,build:{recipe:'model.py',recipeSha256:hash('sha256',recipeBytes),sha256:hashes}}
      const matches=async folder=>isDeepStrictEqual((await json(join(folder,'city.json'))).landmarks,[item])&&
        isDeepStrictEqual(await json(join(folder,'landmarks',id,'source.json')),expected)&&
        isDeepStrictEqual(await json(join(folder,'source.json')),register)
      if(!await matches(compiled)){
        // Rebuild against the checked-out sources. Reuse a reviewed image
        // only when the resulting camera and mesh hashes still match it.
        const work=await mkdtemp(join(stage,'recompile-'))
        const env={PATH:process.env.PATH,LANG:'C',TILTSHIFT_PROJECT:resolve('examples',project),TILTSHIFT_OUT:work}
        await execute('.venv/bin/python',['compiler/lot.py',city],{env})
        compiled=join(work,city)
        if(!await matches(compiled))throw Error('Rebuild differs from reviewed model: '+city+'/'+id)
        if(!lot.equals(await plain(dirname(recipe)+'/lot.json')))throw Error('Rebuilt lot changed: '+id)
        for(const [path,required] of lotFiles({city,id})){
          const rel=path.slice(city.length+1)
          if(required||item.overview)await copyFile(join(compiled,rel),join(dest,rel))
        }
        await rm(work,{recursive:true})
      }else{
        for(const [path,required] of lotFiles({city,id})){
          const rel=path.slice(city.length+1)
          if(rel in hashes||!required&&!item.overview)continue
          await copyFile(join(compiled,rel),join(dest,rel))
        }
      }
      lots.push({city,id,project,source:git('rev-parse',head+':examples/'+project+'/cities')})
    }else{
      await write(join(dest,'landmarks',id,'source.json'),{...source,build:{recipe:'model.py',recipeSha256:hash('sha256',recipeBytes),sha256:hashes}})
      models.push({city,id,item})
    }
    const images=validatePair({day:await plain(root+'/shots/day.jpg'),night:await plain(root+'/shots/night.jpg')})
    const proof=createHash('sha256').update(fingerprint.digest('hex')).update(reviewPin).update(images.day).update(images.night).digest('hex')
    if(proof!==(await plain(root+'/shots/pair.sha256')).toString().trim())throw Error('Rebuild the stale review images for '+city+'/'+id)
    for(const [theme,data] of Object.entries(images)){
      const file=join(stage,'review',city,id,theme+'.jpg');await mkdir(dirname(file),{recursive:true});await writeFile(file,data)
    }
  })
  const catalog=await json('tiles/catalog.json')
  for(const city of new Set(models.map(m=>m.city))){
    const items=models.filter(m=>m.city===city).map(m=>m.item)
    const current=await json('tiles/'+city+'/city.json')
    const merged=withModels(current,{landmarks:items},new Set(items.map(m=>m.id)))
    const entry=catalog.cities.find(c=>c.id===city)
    entry.places=placeLinks(merged.landmarks);entry.home=merged.home
    await write(join(stage,'tiles',city,'city.json'),merged)
    await copyFile('cities/'+city+'/source.json',join(stage,'tiles',city,'source.json'))
  }
  await write(join(stage,'tiles/catalog.json'),catalog)
  const files=await paths(stage)
  await write(join(stage,'bulk.json'),{version:1,base,head,tilePin:hash('sha256',pin),reviewTilePin:JSON.parse(reviewPin).id,assets:await digest(stage,files),files:files.length,
    lots:lots.sort((a,b)=>a.project.localeCompare(b.project)),models:models.map(m=>m.city+'/'+m.id).sort()})
  console.log('Verified and staged',lots.length,'lots and',models.length,'city models')
}
if(values.upload||values.verify){
  const plan=await json(join(out,'bulk.json'))
  if(plan.head!==git('rev-parse','HEAD')||plan.base!==git('rev-parse','origin/main'))throw Error('Stage revisions have changed')
  const files=(await paths(out)).filter(f=>f!=='bulk.json')
  if(files.length!==plan.files||await digest(out,files)!==plan.assets)throw Error('Stage contents changed')
  const projects=await readdir(join(out,'lots'))
  const unique=new Set(plan.lots.map(l=>l.project))
  if(unique.size!==plan.lots.length||projects.length!==unique.size||projects.some(p=>!unique.has(p)))throw Error('Stage lot list differs from disk')
  for(const l of plan.lots){
    if(![l.project,l.city,l.id].every(s=>typeof s==='string'&&/^[a-z0-9-]+$/.test(s))||
      l.source!==git('rev-parse',plan.head+':examples/'+l.project+'/cities'))throw Error('Invalid staged source')
    const record=await json(join(out,'lots',l.project,l.city,'city.json'))
    if(record.landmarks.length!==1||record.landmarks[0].id!==l.id)throw Error('Staged lot identity differs from plan')
  }
  if(values.verify){console.log('Verified',files.length,'staged files');process.exit(0)}
  const result=[]
  await pool(plan.lots,async l=>{result.push({...l,tiles:await uploadLot(join(out,'lots',l.project))})})
  await write(out+'.uploaded.json',{head:plan.head,assets:plan.assets,lots:result.sort((a,b)=>a.project.localeCompare(b.project))})
}else{
  await mkdir(dirname(out),{recursive:true})
  const temp=await mkdtemp(out+'.tmp-')
  try{await build(temp);await rename(temp,out)}catch(e){await rm(temp,{recursive:true,force:true});throw e}
}
