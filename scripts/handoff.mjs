// Carry a build from the job that ran the recipes to the job with the keys.
// A recipe is code, so the second job trusts nothing here. It takes only the
// files these models can have, and makes the license page and downloads itself.
import {withModels,placeLinks,withAudit} from './catalog-update.mjs'
import {createHash} from 'node:crypto'
import {cp,lstat,mkdir,readFile,readdir,rm,writeFile} from 'node:fs/promises'
import {dirname,join} from 'node:path'
import {lotFiles,lotFolder} from './lots.mjs'
import {lotProof,previewFolder} from './share-previews.mjs'
import {validatePair,views} from './model-review.mjs'
import {isDeepStrictEqual} from 'node:util'

const json=async path=>JSON.parse(await readFile(path,'utf8'))
const audit='tests/website/audit.json'

/** Every file a release of these models may change, and if it must exist. */
function expected(models){
  const files=new Map(models.length?[[audit,true],['tiles/catalog.json',true]]:[])
  for(const [city,id] of models){
    const at=`tiles/${city}/landmarks/${id}`
    files.set(`tiles/${city}/city.json`,true).set(at+'.bkm',true).set(at+'/source.json',true).set(at+'-small.bkm',false)
    for(const theme of ['day','night'])files.set(`site/home/license/portraits/${city}/${id}-${theme}.webp`,true)
  }
  return files
}
async function walk(root,at=''){
  const found=[]
  for(const name of await readdir(join(root,at))){
    const path=at?at+'/'+name:name,info=await lstat(join(root,path))
    if(info.isDirectory())found.push(...await walk(root,path))
    else if(info.isFile())found.push(path)
    else throw Error('Not a plain file: '+path)
  }
  return found
}
const exists=path=>lstat(path).then(()=>true,()=>false)

/** Where the files of a lot are in the build, and on this computer. */
const parts=lot=>[...lotFiles(lot)].map(([file,needed])=>[`lots/${lot.project}/${file}`,`${lotFolder(lot.project)}/${file}`,needed])
  .concat(views.map(t=>[`previews/${lot.project}/${t}.jpg`,previewFolder(lot.project)+'/'+t+'.jpg',true]))

async function proofs(models,lots,root){
  const result=[]
  for(const lot of lots)result.push(await lotProof(lot,root))
  for(const [city,id] of models){
    const hash=createHash('sha256')
    for(const file of [`tiles/${city}/landmarks/${id}.bkm`,...views.map(t=>`site/home/license/portraits/${city}/${id}-${t}.webp`)])
      hash.update(createHash('sha256').update(await readFile(join(root||'.',file))).digest())
    result.push(hash.digest('hex'))
  }
  return result
}

export async function save(folder,models,inputs,images,lots=[],base){
  validatePair(images)
  await rm(folder,{recursive:true,force:true})
  for(const [file,needed] of expected(models)){
    if(!needed&&!await exists(file))continue
    await mkdir(dirname(join(folder,file)),{recursive:true})
    await cp(file,join(folder,file))
  }
  for(const lot of lots)for(const [to,from,needed] of parts(lot)){
    if(!needed&&!await exists(from))continue
    await mkdir(dirname(join(folder,to)),{recursive:true})
    await cp(from,join(folder,to))
  }
  for(const theme of views)await writeFile(join(folder,theme+'.jpg'),images[theme])
  await writeFile(join(folder,'release.json'),JSON.stringify({base,inputs,models,lots,proofs:await proofs(models,lots)},null,2)+'\n')
}

/** The same list and inputs must come out of this checkout, or the pull
 * request or main changed since the build. */
export async function accept(folder,models,inputs,lots=[],baseline){
  const made=await json(join(folder,'release.json'))
  if(made.inputs!==inputs||!isDeepStrictEqual(made.models,models)||!isDeepStrictEqual(made.lots??[],lots))
    throw Error('The pull request or the models on main changed after the build. Start a new run')
  const files=expected(models),mine=lots.flatMap(parts)
  const listed=new Map([...files,...mine.map(([file,,needed])=>[file,needed])]),found=await walk(folder)
  const extras=['release.json',...views.map(theme=>theme+'.jpg')]
  const odd=found.filter(f=>!extras.includes(f)&&!listed.has(f)),gone=[...listed].filter(([f,needed])=>needed&&!found.includes(f))
  if(odd.length)throw Error('Unexpected file in the build: '+odd[0])
  if(gone.length)throw Error('Missing from the build: '+gone[0][0])

  if(!isDeepStrictEqual(made.proofs,await proofs(models,lots,folder)))throw Error('Model or share preview changed after the build')

  // These go to the preview branch only. Never overlay them on the checkout.
  const images={}
  for(const theme of views)images[theme]=await readFile(join(folder,theme+'.jpg'))
  validatePair(images)

  // A lot stands alone, so its own files have to agree with its recipe.
  for(const {project,city,id} of lots){
    const root=join(folder,'lots',project,city),from=`examples/${project}/cities/${city}`,recipe=`${from}/landmarks/${id}`
    const made=await json(join(root,'city.json')),{build,...record}=await json(join(root,'landmarks',id,'source.json'))
    if(made.id!==city||made.landmarks.length!==1||made.landmarks[0].id!==id)throw Error('The build of '+project+' holds something else')
    if(!isDeepStrictEqual(record,await json(recipe+'/source.json'))||!isDeepStrictEqual(await json(join(root,'source.json')),await json(from+'/source.json'))||
      build?.recipeSha256!==createHash('sha256').update(await readFile(recipe+'/model.py')).digest('hex'))
      throw Error('The build does not match the sources of '+project)
  }
  for(const {project} of lots)await rm(lotFolder(project),{recursive:true,force:true})
  const place=async()=>{for(const [from,to] of mine)if(found.includes(from)){
    await mkdir(dirname(to),{recursive:true})
    await cp(join(folder,from),to)
  }}
  if(!models.length){await place();return images}

  // Nothing else in the lists may differ from what is live.
  const cities=[...new Set(models.map(m=>m[0]))]
  const updated=new Map()
  for(const city of cities){
    const file=`tiles/${city}/city.json`,mine=new Set(models.filter(m=>m[0]===city).map(m=>m[1]))
    const rest=({landmarks,home,...other})=>({...other,landmarks:landmarks.filter(m=>!mine.has(m.id))})
    const next=await json(join(folder,file))
    const current=await json(file)
    if(baseline)updated.set(file,withModels(current,next,mine))
    if(!isDeepStrictEqual(rest(next),rest(baseline?await baseline(file):current)))throw Error('The build changed more of '+city+' than its new models')
    for(const id of mine)if(next.landmarks.filter(m=>m.id===id).length!==1)throw Error('The build does not list '+id+' once')
  }
  const plain=({cities:all,...other})=>({...other,cities:all.map(({home,places,...c})=>cities.includes(c.id)?c:{...c,home,places})})
  if(!isDeepStrictEqual(plain(await json(join(folder,'tiles/catalog.json'))),plain(await (baseline||json)('tiles/catalog.json'))))
    throw Error('The build changed more of the catalog than its new models')
  const checked=await json(join(folder,audit)),known=new Set()
  const modelIds=new Set(models.map(m=>m.join('/')))
  if(baseline){
    const catalog=await json('tiles/catalog.json')
    for(const city of catalog.cities){
      const next=updated.get('tiles/'+city.id+'/city.json')
      if(next){city.home=next.home;city.places=placeLinks(next.landmarks)}
    }
    updated.set('tiles/catalog.json',catalog)
    updated.set(audit,withAudit(await json(audit),checked,modelIds))
  }
  for(const m of checked.models){
    const [city,id]=m.id.split('/')
    if(!/^[a-z0-9-]+\/[a-z0-9-]+$/.test(m.id)||known.has(m.id))throw Error('Unexpected audit entry '+m.id)
    known.add(m.id)
    if(baseline&&!modelIds.has(m.id))continue
    const record=await json(`cities/${city}/landmarks/${id}/source.json`)
    for(const key of ['description','checked','license','sources'])
      if(!isDeepStrictEqual(m[key],record[key]))throw Error('The audit does not match the sources of '+m.id)
  }
  for(const id of modelIds)if(!known.has(id))throw Error('Missing model in the audit: '+id)
  for(const [city,sets] of Object.entries(checked.cities))
    if(!/^[a-z0-9-]+$/.test(city)||!isDeepStrictEqual(sets,(await json(`cities/${city}/source.json`)).datasets))
      throw Error('The audit does not match the data sources of '+city)

  for(const [city,id] of models)
    for(const old of ['','.bkm','-small.bkm'])await rm(`tiles/${city}/landmarks/${id}${old}`,{recursive:true,force:true})
  for(const file of found)if(files.has(file)){
    await mkdir(dirname(file),{recursive:true})
    if(updated.has(file))await writeFile(file,JSON.stringify(updated.get(file),null,file===audit?1:undefined)+'\n')
    else await cp(join(folder,file),file)
  }
  await place()
  for(const city of cities)await cp(`cities/${city}/source.json`,`tiles/${city}/source.json`)
  return images
}
