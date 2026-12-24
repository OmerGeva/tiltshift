// After npm run build, run node scripts/share-images.mjs city/place.
// Only the standalone Somerset example uses remote tiles.
import {chromium} from 'playwright'
import {hash} from 'node:crypto'
import {mkdir,readFile,writeFile} from 'node:fs/promises'
import {server} from './serve.mjs'
import {homes} from './homes.mjs'

// The first eight presets span each city. Named places already have catalog art.
const {cities}=JSON.parse(await readFile('tiles/catalog.json'))
for(const home of homes())if(!cities.some(c=>c.id===home.id))cities.push(home)
const wanted=new Set(process.argv.slice(2))
const records='hosting/still-models.json'
const models=JSON.parse(await readFile(records))
const jobs=cities.map(({id,places})=>({id,places:places.filter(p=>wanted.has(id+'/'+p.id))}))
  .filter(c=>c.places.length)
if(!jobs.length||jobs.flatMap(j=>j.places).length!==wanted.size)throw Error('Specify known city/place pairs')
const browser=await chromium.launch({channel:process.env.CHANNEL,args:['--enable-gpu','--ignore-gpu-blocklist']})
const host=server().listen(0,'127.0.0.1')
async function capture(){
  const page=await browser.newPage({viewport:{width:1200,height:630}})
  while(jobs.length){
    const {id,places}=jobs.pop(),dir='hosting/shares/'+id
    await mkdir(dir,{recursive:true})
    const home=homes().find(h=>h.id===id)
    if(home)await page.route('**/tiles/'+id+'/**',async route=>{
      const url=route.request().url().replace(/^.*\/tiles\//,home.tiles)
      await route.fulfill({response:await route.fetch({url})})
    })
    await page.goto('http://127.0.0.1:'+host.address().port+'/render?locked&city='+id)
    await page.evaluate(()=>window.map.ready.then(()=>true))
    for(const theme of ['day','night']){
      await page.evaluate(theme=>{window.map.setTheme(theme,{duration:0})},theme)
      for(const place of places){
        await page.evaluate(async id=>{
          window.map.show(id,{duration:0})
          await window.map.whenIdle()
        },place.id)
        await page.screenshot({path:dir+'/'+place.id+'-'+theme+'.jpg',quality:86})
        console.log(id,place.id,theme)
      }
    }
  }
  await page.close()
}
try{
  await new Promise(resolve=>host.once('listening',resolve))
  await Promise.all(Array.from({length:Math.min(3,jobs.length)},capture))
  for(const key of wanted){
    const [city,id]=key.split('/')
    if(!homes().some(h=>h.id===city))models[key]=hash('sha256',await readFile('tiles/'+city+'/landmarks/'+id+'.bkm')).slice(0,16)
  }
  await writeFile(records,JSON.stringify(models,null,2)+'\n')
}finally{await browser.close();host.close()}
