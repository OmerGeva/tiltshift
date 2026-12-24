// Carry a build from the job that ran the recipes to the job with the keys.
// A recipe is code, so the second job trusts nothing here. It takes only the
// files these models can have, and makes the license page and downloads itself.
import {cp,lstat,mkdir,readFile,readdir,rm,writeFile} from 'node:fs/promises'
import {dirname,join} from 'node:path'
import {validatePair,views} from './model-review.mjs'
import {isDeepStrictEqual} from 'node:util'

const json=async path=>JSON.parse(await readFile(path,'utf8'))
const audit='tests/website/audit.json'

/** Every file a release of these models may change, and if it must exist. */
function expected(models){
  const files=new Map([[audit,true],['tiles/catalog.json',true]])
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

export async function save(folder,models,inputs,images){
  validatePair(images)
  await rm(folder,{recursive:true,force:true})
  for(const [file,needed] of expected(models)){
    if(!needed&&!await exists(file))continue
    await mkdir(dirname(join(folder,file)),{recursive:true})
    await cp(file,join(folder,file))
  }
  for(const theme of views)await writeFile(join(folder,theme+'.jpg'),images[theme])
  await writeFile(join(folder,'release.json'),JSON.stringify({inputs,models},null,2)+'\n')
}

/** The same list and inputs must come out of this checkout, or the pull
 * request or main changed since the build. */
export async function accept(folder,models,inputs){
  const made=await json(join(folder,'release.json'))
  if(made.inputs!==inputs||!isDeepStrictEqual(made.models,models))
    throw Error('The pull request or the models on main changed after the build. Start a new run')
  const files=expected(models),found=await walk(folder)
  const extras=['release.json',...views.map(theme=>theme+'.jpg')]
  const odd=found.filter(f=>!extras.includes(f)&&!files.has(f)),gone=[...files].filter(([f,needed])=>needed&&!found.includes(f))
  if(odd.length)throw Error('Unexpected file in the build: '+odd[0])
  if(gone.length)throw Error('Missing from the build: '+gone[0][0])

  // These go to the preview branch only. Never overlay them on the checkout.
  const images={}
  for(const theme of views)images[theme]=await readFile(join(folder,theme+'.jpg'))
  validatePair(images)

  // Nothing else in the lists may differ from what is live.
  const cities=[...new Set(models.map(m=>m[0]))]
  for(const city of cities){
    const file=`tiles/${city}/city.json`,mine=new Set(models.filter(m=>m[0]===city).map(m=>m[1]))
    const rest=({landmarks,home,...other})=>({...other,landmarks:landmarks.filter(m=>!mine.has(m.id))})
    const next=await json(join(folder,file))
    if(!isDeepStrictEqual(rest(next),rest(await json(file))))throw Error('The build changed more of '+city+' than its new models')
    for(const id of mine)if(next.landmarks.filter(m=>m.id===id).length!==1)throw Error('The build does not list '+id+' once')
  }
  const plain=({cities:all,...other})=>({...other,cities:all.map(({home,places,...c})=>cities.includes(c.id)?c:{...c,home,places})})
  if(!isDeepStrictEqual(plain(await json(join(folder,'tiles/catalog.json'))),plain(await json('tiles/catalog.json'))))
    throw Error('The build changed more of the catalog than its new models')
  const checked=await json(join(folder,audit)),known=new Set()
  for(const m of checked.models){
    const [city,id]=m.id.split('/')
    if(!/^[a-z0-9-]+\/[a-z0-9-]+$/.test(m.id)||known.has(m.id))throw Error('Unexpected audit entry '+m.id)
    known.add(m.id)
    const record=await json(`cities/${city}/landmarks/${id}/source.json`)
    for(const key of ['description','checked','license','sources'])
      if(!isDeepStrictEqual(m[key],record[key]))throw Error('The audit does not match the sources of '+m.id)
  }
  for(const [city,sets] of Object.entries(checked.cities))
    if(!/^[a-z0-9-]+$/.test(city)||!isDeepStrictEqual(sets,(await json(`cities/${city}/source.json`)).datasets))
      throw Error('The audit does not match the data sources of '+city)

  for(const [city,id] of models)
    for(const old of ['','.bkm','-small.bkm'])await rm(`tiles/${city}/landmarks/${id}${old}`,{recursive:true,force:true})
  for(const file of found)if(files.has(file)){
    await mkdir(dirname(file),{recursive:true})
    await cp(join(folder,file),file)
  }
  for(const city of cities)await cp(`cities/${city}/source.json`,`tiles/${city}/source.json`)
  return images
}
