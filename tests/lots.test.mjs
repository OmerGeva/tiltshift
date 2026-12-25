import test from 'node:test'
import assert from 'node:assert/strict'
import {createHash} from 'node:crypto'
import {cp,mkdir,mkdtemp,readFile,rm,writeFile} from 'node:fs/promises'
import {tmpdir} from 'node:os'
import {dirname,join} from 'node:path'
import {previewFolder,previewIndex,publishPreviews,lotRevisions,verifyCards} from '../scripts/share-previews.mjs'
import {accept,save} from '../scripts/handoff.mjs'
import {listLots,lotFiles,lotFolder,pendingLots,registry} from '../scripts/lots.mjs'

const jpg=value=>Buffer.from([255,216,255,192,0,17,8,2,128,3,192,value,255,217])
const images={day:jpg(1),night:jpg(2)},lot={project:'tower',city:'town',id:'clock',source:'new'}
const base='examples/tower/cities/town',record={description:'Clock',sources:[]}
const json=async file=>JSON.parse(await readFile(file,'utf8'))
async function setup(t){
  const back=process.cwd(),dir=await mkdtemp(join(tmpdir(),'tiltshift-lots-')),folder=join(dir,'build')
  t.after(async()=>{process.chdir(back);await rm(dir,{recursive:true})})
  process.chdir(dir)
  const put=async(file,data)=>{
    await mkdir(dirname(file),{recursive:true})
    await writeFile(file,typeof data==='string'?data:JSON.stringify(data))
  }
  await put(base+'/landmarks/clock/model.py','recipe')
  await put(base+'/landmarks/clock/source.json',record)
  await put(base+'/source.json',{datasets:{}})
  await put(base+'/landmarks/clock/lot.json',{id:'town',place:{id:'clock'},attribution:[{name:'Survey',href:'https://example.test/'}]})
  await put(registry,[{project:'home',source:'old',tiles:'https://t/1/',lot:{id:'village'}}])
  await put('tiles/catalog.json',{cities:[{id:'boston'}]})
  await put('site/cities.json',[{id:'paris'}])
  const out=lotFolder('tower')
  for(const [file,needed] of lotFiles(lot))if(needed)await put(join(out,file),file)
  await put(join(out,'town/city.json'),{id:'town',landmarks:[{id:'clock'}]})
  await put(join(out,'town/source.json'),{datasets:{}})
  await put(join(out,'town/landmarks/clock/source.json'),{...record,build:{recipeSha256:createHash('sha256').update('recipe').digest('hex')}})
  await mkdir(previewFolder('tower'),{recursive:true})
  for(const [theme,value] of [['day',1],['night',2]])
    await writeFile(previewFolder('tower')+'/'+theme+'.jpg',Buffer.from([255,216,255,192,0,17,8,2,118,4,176,value,255,217]))
  await save(folder,[],'same',images,[lot])
  await rm(previewFolder('tower'),{recursive:true})
  await rm(out,{recursive:true})
  return {folder,put,out}
}

test('a lot is pending until the list has its current files',async t=>{
  await setup(t)
  assert.deepEqual(await pendingLots(()=>'new'),[lot])
  await listLots([{...lot,tiles:'https://t/2/'}])
  assert.deepEqual(await pendingLots(()=>'new'),[])
  assert.equal((await pendingLots(()=>'newer')).length,1,'an edited recipe')
  await listLots([{...lot,source:'newer',tiles:'https://t/3/'}])
  assert.deepEqual((await json(registry)).map(l=>l.tiles),['https://t/1/','https://t/3/'],'an update keeps its place')
})

test('a lot cannot take the name of another place',async t=>{
  const {put}=await setup(t),file=base+'/landmarks/clock/lot.json'
  for(const [where,data] of [['tiles/catalog.json',{cities:[{id:'town'}]}],['site/cities.json',[{id:'town'}]],[registry,[{project:'home',lot:{id:'town'}}]]]){
    const before=await readFile(where,'utf8')
    await put(where,data)
    await assert.rejects(listLots([{...lot,tiles:'x'}]),/already called town/)
    await put(where,before)
  }
  await put(file,{...await json(file),attribution:[{name:'x',href:'javascript:alert(1)'}]})
  await assert.rejects(listLots([{...lot,tiles:'x'}]),/https link/)
})

test('the publishing job takes the files of a lot',async t=>{
  const {folder,out}=await setup(t)
  assert.deepEqual(await accept(folder,[],'same',[lot]),images)
  assert.equal((await json(out+'/town/city.json')).id,'town')
})

for(const [name,problem,change] of [
  ['a missing preview',/Missing from the build/,({folder})=>rm(join(folder,'previews/tower/night.jpg'))],
  ['the wrong preview',/Invalid 1200/,({folder})=>writeFile(join(folder,'previews/tower/day.jpg'),images.day)],
  ['a stale model',/changed after the build/,({folder,put})=>put(join(folder,'lots/tower/town/landmarks/clock.bkm'),'other')],
  ['an extra file',/Unexpected file/,({folder,put})=>put(join(folder,'lots/tower/town/extra.json'),'')],
  ['a file of another project',/Unexpected file/,({folder,put})=>put(join(folder,'lots/home/village/city.json'),'')],
  ['a missing tile',/Missing from the build/,({folder})=>rm(join(folder,'lots/tower/town/0/0_0.bkt'))],
  ['a second model',/holds something else/,({folder,put})=>put(join(folder,'lots/tower/town/city.json'),{id:'town',landmarks:[{id:'clock'},{id:'x'}]})],
  ['other sources',/does not match the sources/,({folder,put})=>put(join(folder,'lots/tower/town/source.json'),{datasets:{x:1}})],
  ['another recipe',/does not match the sources/,({put})=>put(base+'/landmarks/clock/model.py','changed')]
])test('the publishing job refuses a lot with '+name,async t=>{
  const at=await setup(t)
  await change(at)
  await assert.rejects(accept(at.folder,[],'same',[lot]),problem)
  await assert.rejects(readFile(at.out+'/town/city.json'),{code:'ENOENT'})
})

test('lot releases version and verify both cards, rejecting stale assets before deployment',async t=>{
  const {folder,put}=await setup(t)
  await accept(folder,[],'same',[lot])
  await put(previewIndex,{})
  const home={id:'town',tiles:'https://t/1/',places:[{id:'clock',still:true}]}
  const versions=async()=> (await lotRevisions('site',[home])).get('town/clock')
  const publish=async()=>{
    await publishPreviews([{...lot,tiles:home.tiles}])
    await cp('hosting/shares','site/share',{recursive:true})
    return versions()
  }
  const previous=await publish()
  home.tiles='https://t/2/'
  await assert.rejects(versions(),/stale/)
  const revision=await publish()
  assert.notEqual(previous,revision)
  home.places[0].revision=revision
  const paths=[],site='https://example.test'
  const request=async url=>{
    const {pathname,searchParams}=new URL(url)
    if(pathname==='/map'){
      const theme=searchParams.has('light')?'day':'night'
      return new Response(`<meta property="og:image" content="${site}/share/town/clock-${theme}.jpg?v=${revision}">`)
    }
    paths.push(pathname)
    return new Response(await readFile('site'+pathname))
  }
  const check=request=>verifyCards(site,[home],[['town','clock']],{out:'site',attempts:1,request})
  await check(request)
  assert.deepEqual(paths,['/share/town/clock-day.jpg','/share/town/clock-night.jpg'])
  await assert.rejects(check(()=>new Response('World map')),/Wrong og:image/)
  await assert.rejects(check(url=>url.includes('/map?')?request(url):new Response('old')),/Wrong image bytes/)
  await rm('site/share/town/clock-night.jpg')
  await assert.rejects(versions(),{code:'ENOENT'})
})
