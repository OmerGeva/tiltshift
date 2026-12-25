// Lot images travel with the compiled model, outside the folder uploaded as tiles.
import {hash} from 'node:crypto'
import {mkdir,readFile,writeFile} from 'node:fs/promises'
import {lotFolder} from './lots.mjs'

export const previewFolder=project=>'.cache/lot-shares/'+project
export const previewIndex='hosting/lot-previews.json'
const digest=data=>hash('sha256',data).slice(0,16)
const themes=['day','night']

async function pair(path){
  const images={}
  for(const theme of themes){
    const file=path(theme),bytes=await readFile(file)
    const frame=bytes.indexOf(Buffer.from([255,192]))
    if(bytes.length>2_000_000||frame<2||frame+9>bytes.length||bytes.readUInt16BE(0)!==0xffd8||
       bytes.readUInt16BE(bytes.length-2)!==0xffd9||bytes.readUInt16BE(frame+5)!==630||bytes.readUInt16BE(frame+7)!==1200)
      throw Error('Invalid 1200 × 630 preview: '+file)
    images[theme]=bytes
  }
  if(images.day.equals(images.night))throw Error('Identical preview themes: '+path('day'))
  return images
}
const fingerprint=({day,night})=>digest(Buffer.concat([day,night]))

// Bind the images before the build leaves the browser job.
export async function lotProof({project,city,id},root){
  const folder=root?root+'/previews/'+project:previewFolder(project)
  const tiles=root?root+'/lots/'+project:lotFolder(project)
  const mesh=await readFile(tiles+'/'+city+'/landmarks/'+id+'.bkm')
  const images=await pair(theme=>folder+'/'+theme+'.jpg')
  return digest(digest(mesh)+fingerprint(images))
}

export async function publishPreviews(lots){
  const index=JSON.parse(await readFile(previewIndex))
  for(const {project,city,id,tiles} of lots){
    const base=city+'/'+id
    const images=await pair(theme=>project?previewFolder(project)+'/'+theme+'.jpg':'hosting/shares/'+base+'-'+theme+'.jpg')
    if(project){
      await mkdir('hosting/shares/'+city,{recursive:true})
      for(const theme of themes)await writeFile('hosting/shares/'+base+'-'+theme+'.jpg',images[theme])
    }
    index[base]={tiles,images:fingerprint(images)}
  }
  await writeFile(previewIndex,JSON.stringify(index,null,2)+'\n')
}

export async function lotRevisions(out,homes){
  const index=JSON.parse(await readFile(previewIndex)),revisions=new Map()
  for(const {id,tiles,places} of homes)for(const place of places){
    const key=id+'/'+place.id,record=index[key]
    const images=await pair(theme=>out+'/share/'+key+'-'+theme+'.jpg')
    if(record?.tiles!==tiles||record.images!==fingerprint(images))throw Error('Missing or stale previews for '+key)
    revisions.set(key,digest(tiles+record.images))
  }
  return revisions
}

// Check only the named places in this release. Never follow URLs from page content.
export async function verifyCards(site,index,models,{request=fetch,out='.cache/site',attempts=5,complete=false}={}){
  const jobs=models.values()
  let failure
  const failed=error=>{if(!complete)throw error;failure??=error}
  async function check(){
    for(const [city,id] of jobs){
      const p=index.find(c=>c.id===city)?.places.find(p=>p.id===id)
      if(!p?.revision||!p.portrait&&!p.still){failed(Error('No preview for '+city+'/'+id));continue}
      for(const theme of themes){
        const key=city+'/'+id+'-'+theme
        const file=p.portrait?'/home/license/portraits/'+key+'.webp':'/share/'+key+'.jpg'
        const url=site+file+'?v='+p.revision
        const page=site+'/map?city='+city+'&place='+id+(theme==='day'?'&light':'')
        let bytes
        try{bytes=await readFile(out+file)}catch(error){failed(error);continue}
        const get=async link=>request(link,{cache:'no-store',redirect:'error',signal:AbortSignal.timeout(15000)})
        for(let attempt=1;;attempt++){
          try{
            const results=await Promise.allSettled([
              get(page).then(async r=>r.ok&&(await r.text()).includes('property="og:image" content="'+url+'"')),
              get(url).then(async r=>r.ok&&bytes.equals(Buffer.from(await r.arrayBuffer())))
            ])
            const network=results.find(r=>r.status==='rejected')
            if(network)throw network.reason
            if(!results[0].value)throw Error('Wrong og:image')
            if(!results[1].value)throw Error('Wrong image bytes')
            break
          }catch(error){
            if(attempt>=attempts){failed(Error('Live preview failed for '+page+': '+error.message));break}
            await new Promise(done=>setTimeout(done,2000))
          }
        }
      }
    }
  }
  await Promise.all(Array.from({length:Math.min(models.length,4)},check))
  if(failure)throw failure
}
