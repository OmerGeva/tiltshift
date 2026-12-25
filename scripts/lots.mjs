// Buildings on their own lots, outside the city packs. Each has a project
// folder in examples/. site/ui/lots.json lists the ones on the site, with the
// address of their tiles. A release writes that file, so never edit it by hand.
import {createHash} from 'node:crypto'
import {existsSync} from 'node:fs'
import {glob,readFile,readdir,writeFile} from 'node:fs/promises'
import {extname} from 'node:path'

export const registry='site/ui/lots.json'
export const lotFolder=project=>'.cache/lots/'+project
const json=async path=>JSON.parse(await readFile(path,'utf8'))
const list=path=>readdir(path).catch(()=>[])
const name=/^[a-z0-9]+(?:-[a-z0-9]+)*$/
const at=({project,city,id})=>`examples/${project}/cities/${city}/landmarks/${id}`

/** Every project in examples/ with one model on its own lot. */
export async function projects(){
  const found=[]
  for(const project of await list('examples')){
    const models=[]
    for(const city of await list(`examples/${project}/cities`))
      for(const id of await list(`examples/${project}/cities/${city}/landmarks`))
        if(existsSync(`${at({project,city,id})}/model.py`))models.push({project,city,id})
    if(!models.length)continue
    if(models.length>1)throw Error(`examples/${project} needs exactly one model`)
    if(!Object.values(models[0]).every(v=>name.test(v)))throw Error('Use lowercase names with dashes in examples/'+project)
    found.push(models[0])
  }
  return found
}

/** The lots that are new or differ from the site. `tree` gives the Git hash
 * of a folder, which is the same on every computer. */
export async function pendingLots(tree){
  const live=await json(registry),found=[]
  for(const lot of await projects()){
    const source=tree(`examples/${lot.project}/cities`)
    if(live.find(l=>l.project===lot.project)?.source!==source)found.push({...lot,source})
  }
  return found
}

/** What compiler/lot.py writes for one model, and if it must exist. */
export function lotFiles({city,id}){
  const files=new Map([[city+'/city.json',true],[city+'/source.json',true],
    [`${city}/landmarks/${id}.bkm`,true],[`${city}/landmarks/${id}-small.bkm`,false],[`${city}/landmarks/${id}/source.json`,true]])
  for(const level of [0,1,2,3])for(const x of [-1,0])for(const y of [-1,0])files.set(`${city}/${level}/${x}_${y}.bkt`,true)
  return files
}

const types={'.json':'application/json','.bkt':'application/octet-stream','.bkm':'application/octet-stream'}
/** Upload one folder of tiles. The address comes from the contents, so an
 * upload never changes one that a site already uses. */
export async function uploadLot(folder){
  const {put}=await import('./r2.mjs')
  const paths=[],files=[],digest=createHash('sha256')
  for await(const file of glob('**/*.*',{cwd:folder}))paths.push(file.replaceAll('\\','/'))
  paths.sort()
  if(!paths.some(f=>/^[^/]+\/city\.json$/.test(f)))throw Error('No city.json in '+folder)
  for(const file of paths){
    const type=types[extname(file)]
    if(!type)throw Error('Unexpected file '+file)
    const body=await readFile(folder+'/'+file)
    digest.update(file+'\0'+body.length+'\0').update(body)
    files.push({file,body,type})
  }
  const base='examples/'+digest.digest('hex').slice(0,8)+'/'
  const address=(process.env.TILTSHIFT_TILES_URL||'https://tiles.tiltshiftmaps.com/').replace(/\/?$/,'/')+base
  for(const {file,body,type} of files)await put(base+file,body,type,'public,max-age=31536000,immutable')
  for(const {file,body} of files)for(let tries=1;;tries++){
    const same=await fetch(address+file).then(async r=>r.ok&&body.equals(Buffer.from(await r.arrayBuffer())),()=>false)
    if(same)break
    // Someone may have opened the address too early. The answer is kept for a while.
    if(tries===6)throw Error('Not served correctly yet: '+address+file+'\nThe upload is done. Run this again in a few minutes')
    await new Promise(done=>setTimeout(done,1000*tries))
  }
  return address
}

/** Put lots on the site's list. An update keeps its place in the list. */
export async function listLots(lots){
  const live=await json(registry)
  const taken=new Set([...(await json('tiles/catalog.json')).cities,...await json('site/cities.json')].map(c=>c.id))
  for(const {project,city,id,source,tiles} of lots){
    const lot=await json(at({project,city,id})+'/lot.json')
    if(lot.id!==city||lot.place?.id!==id)throw Error(`Run the model check for ${project} again`)
    if(taken.has(city)||live.some(l=>l.lot.id===city&&l.project!==project))throw Error(`Another place is already called ${city}. Rename the one in examples/${project}`)
    if(!lot.attribution?.every(a=>typeof a.name==='string'&&/^https:\/\//.test(a.href)))throw Error('Credits need a name and an https link in examples/'+project)
    const entry={project,source,tiles,lot},old=live.findIndex(l=>l.project===project)
    if(old<0)live.push(entry)
    else live[old]=entry
  }
  await writeFile(registry,JSON.stringify(live,null,1)+'\n')
}
