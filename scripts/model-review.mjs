// The model command reads a private overlay. Release reads the compiled tiles.
// Both describe the meshes that will actually ship, including single-mesh models.
import {createHash} from 'node:crypto'
import {existsSync} from 'node:fs'
import {readFile,writeFile} from 'node:fs/promises'
import {gunzipSync} from 'node:zlib'

const json=async path=>JSON.parse(await readFile(path,'utf8'))
const overlay=(city,id)=>`.cache/models/${city}/${id}`
export const views=['day','night']

function mesh(bytes){
  const data=gunzipSync(bytes,{maxOutputLength:16*1024*1024})
  if(!/^BM0[235]$/.test(data.toString('ascii',0,4)))throw Error('Unknown landmark mesh')
  return {triangles:data.readUInt32LE(10),bytes:bytes.length}
}

export async function measurements(models,{local=false,project='',tiles='tiles'}={}){
  const rows=[],cities=new Map()
  for(const [city,id] of models){
    const root=(local?overlay(city,id):tiles)+'/'+city
    if(local||!cities.has(root)){
      const {name,landmarks}=await json(root+'/city.json')
      if(local)cities.clear()
      cities.set(root,{name,entries:new Map(landmarks.map(entry=>[entry.id,entry]))})
    }
    const entry=cities.get(root).entries.get(id)
    if(!entry)throw Error(`Missing compiled model ${city}/${id}`)
    const folder=`${project}cities/${city}/landmarks/${id}`
    const source=await json(folder+'/source.json')
    const near=await readFile(`${root}/landmarks/${id}.bkm`)
    const far=entry.overview&&await readFile(`${root}/landmarks/${id}-small.bkm`)
    const lot=existsSync(folder+'/lot.json')
    const hash=createHash('sha256').update(JSON.stringify(entry)).update(near)
    if(far)hash.update(far)
    if(lot)hash.update(await readFile(folder+'/lot.json'))
    rows.push({city,id,folder,name:entry.name,cityName:cities.get(root).name||city,source,lot,
      near:mesh(near),far:far&&mesh(far),fingerprint:hash.digest('hex')})
  }
  return rows
}

// A failed render, a later "check" or a changed camera must never leave a
// plausible but stale pair. Bind both images to the scene when shots completes.
export function validatePair(images){
  for(const theme of views){
    const data=images[theme]
    // Browser canvas exports 8-bit JPEG with a baseline or progressive frame.
    const frame=Buffer.isBuffer(data)?Math.max(data.indexOf(Buffer.from([255,192])),data.indexOf(Buffer.from([255,194]))):-1
    if(frame<2||frame+9>=data.length||data.length>2_000_000||data.readUInt16BE(0)!==0xffd8||
       data.readUInt16BE(data.length-2)!==0xffd9||data.readUInt16BE(frame+5)!==640||data.readUInt16BE(frame+7)!==960)
      throw Error('Expected a 960 × 640 '+theme+' screenshot')
  }
  if(images.day.equals(images.night))throw Error('The light and dark screenshots are identical')
  return images
}
async function capture(row,page){
  const path=overlay(row.city,row.id)+'/shots/',prefix=row.lot?'lot-':''
  const images={}
  for(const theme of views){
    const dest=path+theme+'.jpg'
    if(page){
      // Encode the exact inspected frame, without a second render or a new dependency.
      const png=await readFile(path+prefix+theme+'.png')
      const data=await page.evaluate(async src=>{
        const image=new Image()
        image.src='data:image/png;base64,'+src
        await image.decode()
        const canvas=document.createElement('canvas')
        canvas.width=image.width
        canvas.height=image.height
        canvas.getContext('2d').drawImage(image,0,0)
        return canvas.toDataURL('image/jpeg',.9).split(',')[1]
      },png.toString('base64'))
      await writeFile(dest,Buffer.from(data,'base64'))
    }
    images[theme]=await readFile(dest)
  }
  const signature=createHash('sha256').update(row.fingerprint).update(await readFile('tiles.json'))
    .update(images.day).update(images.night).digest('hex')
  return {images:validatePair(images),signature,file:path+'pair.sha256'}
}
export async function recordShots(city,id,page){
  const project=process.env.TILTSHIFT_PROJECT
  const [row]=await measurements([[city,id]],{local:true,project:project?project+'/':''})
  const {signature,file}=await capture(row,page)
  await writeFile(file,signature)
}
export async function screenshots(row,render){
  const current=async()=>{
    const {images,file,signature}=await capture(row)
    if(await readFile(file,'utf8')!==signature)throw Error('Screenshots do not match the compiled model')
    return images
  }
  try{return await current()}catch{
    await render('scripts/model.mjs','shots',row.city,row.id)
    return current()
  }
}

const end='<!-- end tiltshift model review -->'
const number=n=>n.toLocaleString('en-US')
// A workflow can be publishing a fork. Keep contributor text out of Markdown
// structure, mentions and issue-closing directives.
const plain=(value,max=1000)=>String(value).replace(/\s+/g,' ').trim().slice(0,max)
  .replace(/[\\`*_{}[\]()<>|~]/g,'\\$&').replace(/[@#]/g,c=>c+'\u200b')

export function description({rows,summary,visual,overhead},imageRoot,sourceRoot,existing=''){
  const first=rows[0],name=plain(first.name,100),city=plain(first.cityName,80)
  const link=row=>sourceRoot+'/'+row.folder+'/source.json'
  const image=(theme,mode)=>`![${name} in ${mode} mode](${imageRoot}/${theme}.jpg)`
  const lines=[
    '| Light mode | Dark mode |','| :---: | :---: |',
    `| ${image('day','light')} | ${image('night','dark')} |`,'',
    `**${name} · ${city}**`+(rows.length>1?` · 1 of ${number(rows.length)} models`:''),'',
    plain(summary,350),'','### Model statistics','',
    '| Model | Near triangles | Far triangles | Compressed bytes (near / far) |',
    '| --- | ---: | ---: | ---: |']
  for(const row of rows.slice(0,100)){
    const {near,far}=row
    lines.push(`| [${plain(row.name,80)}](${link(row)}) | ${number(near.triangles)} | ${far?number(far.triangles):'Same mesh'} | ${number(near.bytes)}${far?' / '+number(far.bytes):''} |`)
  }
  if(rows.length>100)lines.push('',`Showing the first 100 of ${number(rows.length)} models.`)
  const datasets=[...new Set(first.source.sources.map(s=>s.dataset).filter(Boolean))]
  lines.push('','### Sources & accuracy','',
    `[Source record](${link(first)})`+(datasets.length?' · '+plain(datasets.join(', '),350):''),'',
    plain(first.source.description,1800),'','### Validation','',
    '- [x] Source records checked and models compiled',
    '- [x] Light and dark views rendered from the same camera')
  if(visual)lines.push('- Visual review — '+plain(visual))
  if(overhead)lines.push('- Overhead comparison — '+plain(overhead))
  lines.push('',end)
  // Own only the generated prefix. Keep existing descriptions and later notes.
  const notes=existing.includes(end)?existing.slice(existing.indexOf(end)+end.length):existing
  if(notes.trim())lines.push('',notes.trim())
  const body=lines.join('\n')
  if(body.length>65000)throw Error('PR description is too long. Shorten the notes and retry')
  return body
}
