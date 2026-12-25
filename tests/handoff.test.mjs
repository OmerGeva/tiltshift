import test from 'node:test'
import assert from 'node:assert/strict'
import {mkdir,mkdtemp,readFile,rm,symlink,writeFile} from 'node:fs/promises'
import {tmpdir} from 'node:os'
import {dirname,join} from 'node:path'
import {accept,save} from '../scripts/handoff.mjs'

const models=[['boston','citgo']],audit='tests/website/audit.json'
const jpg=value=>Buffer.from([255,216,255,192,0,17,8,2,128,3,192,value,255,217])
const images={day:jpg(1),night:jpg(2)}
const record={description:'Sign',checked:'2026-12-01',license:'MIT',sources:[]}
async function setup(t){
  const back=process.cwd(),dir=await mkdtemp(join(tmpdir(),'tiltshift-handoff-')),folder=join(dir,'build')
  t.after(async()=>{process.chdir(back);await rm(dir,{recursive:true})})
  process.chdir(dir)
  const put=async(file,data)=>{
    await mkdir(dirname(file),{recursive:true})
    await writeFile(file,typeof data==='string'?data:JSON.stringify(data))
  }
  const main=async()=>{
    await put('cities/boston/source.json',{datasets:{a:1}})
    for(const id of ['citgo','fenway'])await put(`cities/boston/landmarks/${id}/source.json`,record)
    await put('tiles/catalog.json',{version:1,cities:[{id:'boston',home:1,places:['fenway']},{id:'austin',home:2,places:[]}]})
    await put('tiles/boston/city.json',{id:'boston',home:1,landmarks:[{id:'fenway'}]})
    await put('tiles/boston/landmarks/fenway.bkm','ballpark')
    await rm('tiles/boston/landmarks/citgo.bkm',{force:true})
  }
  await main()
  await put('tiles/catalog.json',{version:1,cities:[{id:'boston',home:3,places:['citgo','fenway']},{id:'austin',home:2,places:[]}]})
  await put('tiles/boston/city.json',{id:'boston',home:3,landmarks:[{id:'citgo'},{id:'fenway'}]})
  await put('tiles/boston/landmarks/citgo.bkm','sign')
  await put('tiles/boston/landmarks/citgo/source.json',record)
  for(const theme of ['day','night'])await put(`site/home/license/portraits/boston/citgo-${theme}.webp`,theme)
  await put(audit,{models:['citgo','fenway'].map(id=>({id:'boston/'+id,...record})),cities:{boston:{a:1}}})
  await save(folder,models,'same',images)
  await main()
  const edit=async(file,change)=>{const data=JSON.parse(await readFile(join(folder,file)));change(data);await put(join(folder,file),data)}
  return {folder,put,edit}
}

test('the publishing job takes the files of the new model',async t=>{
  const {folder}=await setup(t)
  await writeFile('tiles/boston/landmarks/citgo-small.bkm','from an older version')
  assert.deepEqual(await accept(folder,models,'same'),images)
  await assert.rejects(readFile('day.jpg'),{code:'ENOENT'})
  assert.equal(await readFile('tiles/boston/landmarks/citgo.bkm','utf8'),'sign')
  assert.equal(await readFile('tiles/boston/landmarks/fenway.bkm','utf8'),'ballpark')
  assert.equal(await readFile('tiles/boston/source.json','utf8'),await readFile('cities/boston/source.json','utf8'))
  await assert.rejects(readFile('tiles/boston/landmarks/citgo-small.bkm'),{code:'ENOENT'})
})

for(const [name,problem,change] of [
  ['a script',/Unexpected file in the build: scripts\/site.mjs/,({folder,put})=>put(join(folder,'scripts/site.mjs'),'')],
  ['a page',/Unexpected file/,({folder,put})=>put(join(folder,'site/home/license/index.html'),'')],
  ['another model',/Unexpected file/,({folder,put})=>put(join(folder,'tiles/boston/landmarks/fenway.bkm'),'')],
  ['a link',/Not a plain file/,({folder})=>symlink('/etc/hosts',join(folder,'link'))],
  ['a missing screenshot',/night.jpg/,({folder})=>rm(join(folder,'night.jpg'))],
  ['an invalid screenshot',/960 × 640/,({folder,put})=>put(join(folder,'day.jpg'),'wrong image')],
  ['two identical screenshots',/identical/,({folder})=>writeFile(join(folder,'night.jpg'),images.day)],
  ['a stale portrait',/changed after the build/,({folder,put})=>put(join(folder,'site/home/license/portraits/boston/citgo-day.webp'),'old')],
  ['a missing portrait',/Missing from the build/,({folder})=>rm(join(folder,'site/home/license/portraits/boston/citgo-day.webp'))],
  ['a change to another model',/changed more of boston/,({edit})=>edit('tiles/boston/city.json',d=>{d.landmarks[1].name='x'})],
  ['a change to another city',/changed more of the catalog/,({edit})=>edit('tiles/catalog.json',d=>{d.cities[1].places=['x']})],
  ['other sources in the audit',/does not match the sources of boston\/fenway/,({edit})=>edit(audit,d=>{d.models[1].sources=['x']})],
  ['other terms in the audit',/does not match the data sources of boston/,({edit})=>edit(audit,d=>{d.cities.boston.a=2})],
  ['a build of something else',/changed after the build/,({edit})=>edit('release.json',d=>{d.inputs='other'})]
])test('the publishing job refuses '+name,async t=>{
  const at=await setup(t)
  await change(at)
  await assert.rejects(accept(at.folder,models,'same'),problem)
  assert.deepEqual(JSON.parse(await readFile('tiles/boston/city.json')).landmarks,[{id:'fenway'}],'nothing was copied')
})
