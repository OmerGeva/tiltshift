// After npm run build, run node scripts/share-images.mjs city/place. A city
// from site/cities.json is just its id, such as paris. It needs the network.
// Only the standalone Somerset example uses remote tiles.
import {chromium} from 'playwright'
import {createHash,hash} from 'node:crypto'
import {mkdir,readFile,writeFile} from 'node:fs/promises'
import {server} from './serve.mjs'
import {homes} from './homes.mjs'
import {worldCities} from '../site/ui/world-cities.js'

// The first eight presets span each city. Named places already have catalog art.
const {cities}=JSON.parse(await readFile('tiles/catalog.json'))
for(const home of homes())if(!cities.some(c=>c.id===home.id))cities.push(home)
const asked=process.argv.slice(2),views=worldCities.filter(c=>asked.includes(c.id))
const wanted=new Set(asked.filter(a=>!views.some(c=>c.id===a)))
const records='hosting/still-models.json'
const models=JSON.parse(await readFile(records))
const jobs=cities.map(({id,places})=>({id,places:places.filter(p=>wanted.has(id+'/'+p.id))}))
  .filter(c=>c.places.length)
if(!jobs.length&&!views.length||jobs.flatMap(j=>j.places).length!==wanted.size)throw Error('Specify known city/place pairs')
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
// The world map draws these, so use the explorer without its controls and
// print every source it lists, the way the city pictures do.
const pictures='hosting/world-stills.json'
async function captureView({id,view}){
  const [lon,lat,zoom,pitch,bearing,altitude]=view,dir='hosting/shares/'+id
  await mkdir(dir,{recursive:true})
  for(const theme of ['day','night']){
    const page=await browser.newPage({viewport:{width:1200,height:630}}),failed=[]
    page.on('response',r=>{if(!r.ok()&&r.status()>=400)failed.push(r.status()+' '+r.url())})
    await page.goto('http://127.0.0.1:'+host.address().port+'/map?labels=0&theme='+theme+'&view='+[lon,lat,zoom,pitch,bearing,altitude])
    await page.waitForFunction(()=>window.map?.getLayer?.('bk-land-cover')&&map.areTilesLoaded(),undefined,{timeout:60000})
    await page.evaluate(()=>map.tiltshift.whenIdle())
    // Fades run after the last tile.
    await page.waitForTimeout(2500)
    await page.waitForFunction(()=>map.areTilesLoaded())
    await page.evaluate(()=>{
      document.querySelector('#sources').click()
      const text=[...document.querySelectorAll('#source-list li')].map(li=>li.textContent.trim())
      document.querySelector('#source-panel').close()
      const credit=document.createElement('div')
      credit.textContent=[...new Set(text)].join(' · ')
      credit.style.cssText='position:fixed;right:0;bottom:0;max-width:1180px;padding:2px 5px;font:11px/16px Inter,system-ui,sans-serif;color:#3b4452;background:#ffffffd9'
      for(const e of document.body.children)if(e.id!=='map')e.style.setProperty('display','none','important')
      document.body.append(credit)
    })
    if(failed.length)throw Error('Could not load '+failed[0])
    await page.screenshot({path:dir+'/view-'+theme+'.jpg',quality:86})
    console.log(id,theme)
    await page.close()
  }
  // The link previews read this, so a new picture also gets a new address.
  const both=createHash('sha256'),known=JSON.parse(await readFile(pictures))
  for(const theme of ['day','night'])both.update(await readFile(dir+'/view-'+theme+'.jpg'))
  known[id]=both.digest('hex').slice(0,16)
  await writeFile(pictures,JSON.stringify(Object.fromEntries(Object.entries(known).sort()),null,2)+'\n')
}
try{
  await new Promise(resolve=>host.once('listening',resolve))
  await Promise.all(Array.from({length:Math.min(3,jobs.length)},capture))
  for(const city of views)await captureView(city)
  for(const key of wanted){
    const [city,id]=key.split('/')
    if(!homes().some(h=>h.id===city))models[key]=hash('sha256',await readFile('tiles/'+city+'/landmarks/'+id+'.bkm')).slice(0,16)
  }
  if(wanted.size)await writeFile(records,JSON.stringify(models,null,2)+'\n')
}finally{await browser.close();host.close()}
