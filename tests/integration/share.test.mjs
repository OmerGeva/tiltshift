import test from 'node:test'
import assert from 'node:assert/strict'
import {createHash} from 'node:crypto'
import {readFileSync} from 'node:fs'
import {frame,snapshot} from '../../hosting/snapshot.js'
import {card,sharePage,describe} from '../../hosting/share.js'
import {worldCities} from '../../site/ui/world-cities.js'

const cities=[{id:'new-york',name:'New York',origin:[0,0],scale:[1,1],bounds:[0,0,10,10],
  coverage:{width:1,height:1,values:'/w=='},places:[
    {id:'first',name:'First',center:[1,1],portrait:true,still:true},
    {id:'second',name:'A & B',center:[8,8],portrait:true,still:true},
    {id:'third',name:'Third',center:[9,9]}
  ]}]
const link=query=>new URL('https://preview.example/map?'+query)
const tags=query=>card(link(query),cities)

test('named places prefer catalog portraits, with light overriding legacy night',()=>{
  const html=tags('city=new-york&place=second')
  assert.match(html,/<title>A &amp; B 3D model · New York · Tiltshift<\/title>/)
  assert.ok(html.includes('<meta property="og:title" content="A &amp; B · New York">'))
  assert.ok(tags('view=7,7,15,30,0,0').includes('<meta property="og:title" content="New York">'))
  assert.match(html,/https:\/\/preview.example\/home\/license\/portraits\/new-york\/second-night.webp/)
  assert.match(tags('place=second&theme=night&light'),/second-day.webp/)
  assert.match(tags('place=second&theme=day'),/second-day.webp/)
  assert.match(tags('place=second&light='),/second-day.webp/)
})

test('city and absent portrait use static images; custom cameras preserve framing',()=>{
  assert.match(tags('city=new-york'),/share\/new-york\/first-night.jpg/)
  assert.match(tags('place=third'),/share\/new-york\/second-night.jpg/)
  assert.match(tags('view=7,7,15,30,0,0&light'),/snapshot\?view=.*light=/)
  assert.match(tags('view=90,0,15,30,0,0'),/snapshot\?view=/)
  assert.doesNotMatch(tags('place=%22%3E%3Cscript%3E'),/<script>/)
})

test('legacy cards replace existing tags early, preserve scripts and avoid cross-query validators',async()=>{
  const assets={fetch:()=>new Response('<meta charset="utf-8"><script>init()</script><title>Old</title><meta property="og:image" content="old">',{headers:{etag:'old','content-length':'2'}})}
  for(const method of ['GET','HEAD']){
    const r=await sharePage(new Request('https://preview.example/?place=second',{method}),assets,cities)
    assert.equal(r.headers.get('etag'),null)
    assert.equal(r.headers.get('content-length'),null)
    const html=await r.text()
    if(method==='HEAD')assert.equal(html,'')
    else{
      assert.equal(html.match(/property="og:image"/g).length,1)
      assert.ok(html.indexOf('second-night.webp')<html.indexOf('init()'))
      assert.doesNotMatch(html,/Old/)
    }
  }
})

test('world cities show their own name and picture',()=>{
  // A building on its own lot in Paris, without a picture yet.
  const lot={id:'paris-tower',name:'Paris',origin:[2.2945,48.8584],scale:[1,1],bounds:[-.001,-.001,.001,.001],
    coverage:{width:1,height:1,values:'/w=='},places:[{id:'tower',name:'Tower',center:[2.2945,48.8584]}]}
  const read=(query,dynamic=false,extra=[])=>card(link(query),[...cities,...extra],dynamic)
  for(const extra of [[],[lot]])for(const query of ['city=paris&light','view=2.3,48.86,14,50,0,0&light','city=tokyo&view=2.3,48.86,14,50,0,0&light']){
    const html=read(query,false,extra)
    assert.match(html,/og:title" content="Paris"/)
    assert.match(html,/<title>Paris 3D map · Tiltshift<\/title>/)
    assert.match(html,/share\/paris\/view-day.jpg\?v=[0-9a-f]{16}"/)
    assert.match(html,/og:image:type" content="image\/jpeg"/)
    assert.match(html,/og:image:width" content="1200"/)
    assert.match(html,/og:image:alt" content="Paris in 3D"/)
  }
  assert.match(read('city=paris'),/view-night.jpg/)
  const tower=read('city=paris&place=tower',false,[lot])
  assert.match(tower,/og:title" content="Tower · Paris"/)
  assert.match(tower,/share\/paris\/view-night.jpg/)
  assert.match(read('place=tower',false,[lot]),/share\/paris\/view-night.jpg/)
  // The name still shows before a new city has a picture.
  const bare=describe(link('city=tokyo'),cities,false,{})
  assert.equal(bare.title,'Tokyo')
  assert.equal(bare.path,'/home/earth-night-small.webp')
  // A captured image wins, and the wide world stays the world.
  assert.match(read('view=2.3,48.86,14,50,0,0&shot='+'a'.repeat(32),true),/snapshot\?/)
  assert.match(read('view=2.3,48.86,5,0,0,0'),/og:title" content="World"/)
  assert.match(read('city=new-york'),/share\/new-york\/first-night.jpg/)
  assert.match(read('city=unknown'),/share\/new-york\/first-night.jpg/)
})

test('every listed picture exists and its address follows its contents',()=>{
  const stills=JSON.parse(readFileSync('hosting/world-stills.json'))
  for(const [id,version] of Object.entries(stills)){
    assert.ok(worldCities.some(c=>c.id===id),id)
    const both=createHash('sha256')
    for(const theme of ['day','night'])both.update(readFileSync('hosting/shares/'+id+'/view-'+theme+'.jpg'))
    assert.equal(both.digest('hex').slice(0,16),version,id)
  }
})

test('moving away from a preset takes priority even with a selected place',()=>{
  const q='view=7,7,15,30,0,0&size=390x844&place=second&labels=0&light'
  const html=tags(q)
  assert.match(html,/og:image:width" content="390"/)
  assert.match(html,/og:image:height" content="844"/)
  assert.doesNotMatch(html,/og:image" content="[^"]*portraits/)
  const spec=frame(link(q+'&shot='+'a'.repeat(32)).searchParams)
  assert.equal(spec.camera,'view=7%2C7%2C15%2C30%2C0%2C0&size=390x844&light=&labels=0&place=second')
  assert.equal(spec.id,'a'.repeat(32))
  for(const invalid of ['view=0,0,30,30,0,0','view=0,0,1,30,0,0&size=5000x4000','view=1,2,3,4,5,NaN'])
    assert.equal(frame(link(invalid).searchParams),undefined)
})

test('capture IDs cannot overwrite address-bar renders or leak across camera settings',async()=>{
  const q='view=7,7,15,30,0,0&size=390x844',id='a'.repeat(32)
  const spec=frame(link(q).searchParams),stored=new Map([['capture/'+id,{body:new Response('saved').body,customMetadata:{camera:spec.camera}}]])
  const env={SHOTS:{get:key=>stored.get(key)},SHARE_LIMIT:{limit:()=>({success:false})}}
  const read=s=>snapshot(new Request(link(q+'&shot='+id+s)),env)
  assert.equal(await (await read('')).text(),'saved')
  stored.get('capture/'+id).body=new Response('saved').body
  assert.equal((await read('&light')).status,429)
  assert.equal((await snapshot(new Request(link(q),{method:'POST'}),env)).status,403)
})

test('missing or expired captures fall back without starting a browser',async()=>{
  const q='view=7,7,15,30,0,0&size=390x844&shot='+'b'.repeat(32)
  const env={SHOTS:{get:async()=>null}}
  const response=await snapshot(new Request(link(q)),env,()=>new Response('static'))
  assert.equal(await response.text(),'static')
  assert.match(card(link(q),cities,false),/second-night.jpg/)
  assert.equal(frame(link('view=7,7,15,30,0,0&size=oops').searchParams),undefined)
})

test('only a stale fallback switches to current catalog art, preserving captured URLs',()=>{
  const catalog=structuredClone(cities)
  const place=catalog[0].places[1]
  const url=link('view=7,7,15,30,0,0&size=390x844')
  const other=link('view=1,1,15,30,0,0')
  const original=card(other,catalog,false)
  const capture=link(url.search.slice(1)+'&shot='+'a'.repeat(32))
  const saved=card(capture,catalog)
  Object.assign(place,{stale:true,revision:'rev2'})
  assert.match(card(url,catalog,false),/portraits\/new-york\/second-night.webp\?v=rev2/)
  assert.match(card(url,catalog,false),/og:image:width" content="720"/)
  assert.match(card(url,catalog),/snapshot\?.*&amp;v=rev2/)
  assert.equal(card(capture,catalog),saved)
  assert.equal(card(other,catalog,false),original)
  url.searchParams.set('light','')
  assert.match(card(url,catalog,false),/second-day.webp\?v=rev2/)
})

test('only an image GET renders a changed revision and subsequent GETs reuse it',async()=>{
  const req=link('view=7,7,15,30,0,0&v=untrusted')
  let renders=0
  const cache=new Map()
  const env={
    SHOTS:{get:async k=>cache.has(k)?{body:cache.get(k)}:null,put:async(k,v)=>cache.set(k,v)},
    SHARE_LIMIT:{limit:()=>({success:true})},RENDER_ORIGIN:req.origin,
    BROWSER:{script:async()=>new Response('render '+(++renders),{headers:{'content-type':'image/jpeg'}})}
  }
  const get=(revision,method='GET')=>snapshot(new Request(req,{method}),env,undefined,revision)
  await get('old','HEAD')
  assert.equal(renders,0)
  assert.equal(await (await get('old')).text(),'render 1')
  await get('new','HEAD')
  assert.equal(renders,1)
  assert.equal(await (await get('new')).text(),'render 2')
  req.searchParams.set('v','change')
  assert.equal(await (await get('new')).text(),'render 2')
  assert.equal(cache.size,2)
})
