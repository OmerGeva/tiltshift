import test from 'node:test'
import assert from 'node:assert/strict'
import {readFile} from 'node:fs/promises'
import {card,sharePage} from '../../hosting/share.js'
import {buildingPage,nearby,shell} from '../../hosting/building.js'
import {directory,listedLot,mapLink,sitemap} from '../../hosting/search.js'

const region={origin:[0,0],scale:[1,1],bounds:[0,0,10,10],coverage:{width:1,height:1,values:'/w=='}}
const cities=[
  {...region,id:'new-york',name:'New York',places:[
    {id:'first',name:'First',center:[1,1],portrait:true,still:true,license:'MIT',source:'cities/new-york/landmarks/first',record:true},
    {id:'second',name:'A & B </script>',center:[8,8],portrait:true,still:true}]},
  {...region,id:'home',name:'Home',origin:[50,50],listed:false,places:[{id:'house',name:'House',center:[51,51],portrait:true}]}]
const tags=query=>card(new URL('https://preview.example/map?'+query),cities)
const canonical=html=>/<link rel="canonical" href="([^"]*)">/.exec(html)?.[1].replaceAll('&amp;','&')
const data=html=>JSON.parse(/<script type="application\/ld\+json">(.*?)<\/script>/.exec(html)[1])

test('every camera, theme and host of a place shares one address',()=>{
  const first='https://tiltshiftmaps.com/buildings/new-york/first'
  for(const q of ['place=first','city=new-york&place=first&theme=night','place=first&city=new-york&light=&labels=0',
    'city=new-york&place=first&view=1,1,15,30,0,0&size=390x844'])assert.equal(canonical(tags(q)),first,q)
  for(const q of ['','city=new-york','city=new-york&place=gone','view=7,7,15,30,0,0'])
    assert.equal(canonical(tags(q)),'https://tiltshiftmaps.com/map?city=new-york',q)
  // Without a record there is only the map.
  assert.equal(canonical(tags('place=second&light')),'https://tiltshiftmaps.com/map?city=new-york&place=second')
})
test('a place describes itself, and its name cannot leave the tags',()=>{
  const html=tags('place=second'),[place,model,trail]=data(html)['@graph']
  assert.equal(place.name,'A & B </script>')
  assert.deepEqual([place.geo.latitude,place.geo.longitude],[8,8])
  assert.equal(place.image,'https://tiltshiftmaps.com/home/license/portraits/new-york/second-day.webp')
  assert.deepEqual(trail.itemListElement.map(x=>x.name),['Tiltshift','New York','A & B </script>'])
  assert.match(html,/<meta name="description" content="3D model of A &amp; B &lt;\/script&gt;\. Turn/)
  assert.equal(model.name,'3D model of A & B </script>')
  assert.equal(html.match(/<\/script>/g).length,1)
})
test('a page says MIT only when the model does',()=>{
  const first=tags('place=first'),model=data(first)['@graph'][1]
  assert.match(first,/name="description" content="3D model of First, free and open source under the MIT license\./)
  assert.equal(model.license,'https://github.com/tiltshift-maps/tiltshift/blob/main/LICENSE')
  assert.equal(model.isBasedOn,'https://github.com/tiltshift-maps/tiltshift/tree/main/cities/new-york/landmarks/first')
  assert.doesNotMatch(tags('place=second'),/MIT|"license"|isBasedOn/)
})
test('unlisted lots, unknown cities and the open world stay out',()=>{
  for(const q of ['city=home','city=home&place=house','place=house','city=tokyo','view=90,0,15,30,0,0']){
    const html=tags(q)
    assert.match(html,/<meta name="robots" content="noindex">/,q)
    assert.doesNotMatch(html,/canonical|ld\+json|name="description"/,q)
  }
  assert.doesNotMatch(tags('place=first'),/noindex/)
  for(const list of [sitemap(cities),directory(cities)]){
    assert.doesNotMatch(list,/home&|place=house|buildings\/home|House/)
    assert.match(list,/buildings\/new-york\/first["<]/)
    assert.match(list,/city=new-york&amp;place=second/)
  }
  assert.equal(listedLot('somerset'),false)
})
test('the sitemap lists exactly the canonical addresses',()=>{
  const found=[...sitemap(cities).matchAll(/<loc>(.*?)<\/loc>/g)].map(m=>m[1].replaceAll('&amp;','&'))
  assert.equal(new Set(found).size,found.length)
  for(const link of found.filter(l=>l.includes('/map')))assert.equal(canonical(tags(new URL(link).search.slice(1))),link)
  assert.ok(found.includes(mapLink(cities[0],cities[0].places[1])))
})
test('the page keeps one title, heading and description',async()=>{
  const page=await readFile('site/map.html','utf8')
  const html=await (await sharePage(new Request('https://preview.example/map?place=first'),{fetch:()=>new Response(page)},cities)).text()
  assert.equal(html.match(/<title>/g).length,1)
  assert.match(html,/<h1 id="heading" class="sr">3D model of First, New York<\/h1>/)
})
test('public pages name their address, and the structured data parses',async()=>{
  for(const [file,path] of [['home/index','/'],['home/sdk/index','/home/sdk/'],['home/license/index','/home/license/'],['home/faq/index','/home/faq/'],['navigation','/navigation']]){
    const html=await readFile('site/'+file+'.html','utf8')
    assert.equal(canonical(html),'https://tiltshiftmaps.com'+path)
    assert.match(html,/<meta name="description" content="[^"]{50,170}">/,file)
    assert.ok(sitemap([]).includes('<loc>https://tiltshiftmaps.com'+path+'</loc>'))
    for(const [,text] of html.matchAll(/<script type="application\/ld\+json">([^]*?)<\/script>/g))JSON.parse(text)
  }
  // The films move to a new address with each edit.
  const faq=await readFile('site/home/faq/index.html','utf8')
  const films=JSON.parse(/ld\+json">([^]*?)<\/script>/.exec(faq)[1])['@graph'].map(v=>v.contentUrl)
  assert.deepEqual(films,[...faq.matchAll(/<video[^>]* src="([^"]+)"/g)].map(m=>m[1]))
})
test('the real address can be listed and other hosts cannot',async()=>{
  const headers=await readFile('hosting/_headers','utf8')
  const rules=headers.split(/\n(?=\S)/).filter(r=>/noindex/.test(r)).map(r=>r.split('\n')[0])
  assert.deepEqual(rules,['https://:worker.:account.workers.dev/*','/detail','/render','/speed','/world'])
  assert.doesNotMatch(await readFile('hosting/robots.txt','utf8'),/Disallow/)
})

const record={name:'First',city:'new-york',bytes:26915,file:'https://tiles.example/first.bkm',sha256:'abc',recipe:'https://example.com/model.py',checked:'2026-12-23',
  description:'A <b>stone</b> tower.',data:[{name:'Footprints',by:'City',url:'https://example.com/d',use:'Outline.',license:'Open',terms:'https://example.com/t',records:[]}],reading:[]}
const visit=async(path,options)=>buildingPage(new Request('https://preview.example'+path,options),
  {fetch:async r=>new URL(r.url).pathname==='/home/license/records/new-york/first.json'?
    Response.json(record,{headers:{etag:'x','x-robots-tag':'noindex'}}):new Response(null,{status:404})},cities,
  shell(await readFile('site/home/license/index.html','utf8')))

test('a building page says what the record says, once and escaped',async()=>{
  const response=await visit('/buildings/new-york/first'),html=await response.text()
  assert.equal(response.status,200)
  assert.equal(response.headers.get('content-type'),'text/html; charset=utf-8')
  assert.equal(response.headers.get('etag'),null)
  assert.equal(response.headers.get('x-robots-tag'),'noindex','Host rules carry over to the page')
  assert.equal(canonical(html),'https://tiltshiftmaps.com/buildings/new-york/first')
  for(const once of [/<title>/g,/<h1>/g,/<main /g,/name="description"/g,/rel="canonical"/g,/property="og:title"/g])assert.equal(html.match(once).length,1,once)
  assert.match(html,/<h1>First 3D model<\/h1>\s*<p>A free, open-source 3D model of First under the MIT license/)
  assert.match(html,/A &lt;b>stone&lt;\/b> tower\./)
  assert.match(html,/href="\/map\?city=new-york&amp;place=first">Open in the map/)
  assert.doesNotMatch(html,/license\.js|buildings\.json|<dialog|undefined/)
  assert.equal(data(html)['@graph'][1].contentUrl,record.file)
})
test('only listed buildings with a record have a page',async()=>{
  for(const path of ['new-york/second','new-york/gone','home/house','gone/first','new-york','new-york/first/more','new-york/%2e%2e'])
    assert.equal((await visit('/buildings/'+path)).status,404,path)
  const moved=await visit('/buildings/new-york/first/')
  assert.deepEqual([moved.status,moved.headers.get('location')],[301,'https://preview.example/buildings/new-york/first'])
  assert.equal(await (await visit('/buildings/new-york/first',{method:'HEAD'})).text(),'')
})
test('nearby buildings are the closest ones that have a page',()=>{
  const at=(id,x,more={record:true,portrait:true})=>({id,name:id,center:[x,0],...more}),here=at('here',0)
  const city={scale:[1,1],places:[at('far',9),here,at('bare',1,{}),at('near',2)]}
  assert.deepEqual(nearby(city,here).map(p=>p.id),['near','far'])
})
