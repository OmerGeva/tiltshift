// What the public pages send, on a stand-in for tiltshiftmaps.com. Run after
// npm run build. Events are answered here and never leave.
import assert from 'node:assert/strict'
import http from 'node:http'
import {cp,mkdtemp,rm} from 'node:fs/promises'
import {tmpdir} from 'node:os'
import {join} from 'node:path'
import {gunzipSync} from 'node:zlib'
import {chromium} from 'playwright'
import {analytics} from '../../scripts/site.mjs'
import {server} from '../../scripts/serve.mjs'

const out=await mkdtemp(join(tmpdir(),'tiltshift-analytics-'))
await cp('dist',out,{recursive:true})
assert.equal(await analytics(out,{token:''}),0)
assert.ok(await analytics(out,{token:'phc_test'})>4)
const site=server({site:out}),live='http://tiltshiftmaps.com'
// Read events from the socket. Playwright cannot see what a closing page sends.
let events=[],ask=false
const wrong=[]
const front=http.createServer((req,res)=>{
  if(!req.url.startsWith('/hello/'))return void site.emit('request',req,res)
  if(req.url==='/hello/region'){res.setHeader('content-type','application/json');return void res.end(JSON.stringify({ask}))}
  const parts=[]
  req.on('data',part=>parts.push(part)).on('end',()=>{
    let body=Buffer.concat(parts)
    if(body[0]===31&&body[1]===139)body=gunzipSync(body)
    let text=body.toString()
    if(text.startsWith('data='))text=Buffer.from(decodeURIComponent(text.slice(5)),'base64').toString()
    const data=JSON.parse(text||'{}')
    if(!/^\/hello\/(e|i\/v0\/e)\/?(\?|$)/.test(req.url))wrong.push(req.url)
    events.push(...Array.isArray(data)?data:data.batch??[data])
    res.setHeader('content-type','application/json')
    res.end('{"status":1}')
  })
})
await new Promise(done=>front.listen(0,'127.0.0.1',done))
const {port}=front.address(),local='http://127.0.0.1:'+port
// PostHog leaves out automated browsers. Set the name for the whole browser,
// since Chrome drops one set on a page as soon as that page starts to close.
const agent='Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36'
const browser=await chromium.launch({channel:process.env.CHANNEL,args:['--user-agent='+agent,'--enable-gpu','--ignore-gpu-blocklist',
  '--host-resolver-rules=MAP tiltshiftmaps.com:80 127.0.0.1:'+port,'--unsafely-treat-insecure-origin-as-secure='+live,
  ...process.platform==='darwin'?['--use-angle=metal']:[]]})

async function visit(path,use,home=live,leaves=home===live){
  const context=await browser.newContext()
  events=[]
  await context.addInitScript(()=>{
    Object.defineProperty(navigator,'webdriver',{get:()=>false})
    Object.defineProperty(navigator,'userAgentData',{get:()=>undefined})
  })
  const page=await context.newPage()
  page.on('request',r=>{if(/posthog/.test(new URL(r.url()).hostname))wrong.push(r.url())})
  const sent=async(name,match=()=>true)=>{
    for(let i=0;i<150;i++){
      const found=events.find(e=>e.event===name&&match(e.properties))
      if(found)return found
      await new Promise(done=>setTimeout(done,200))
    }
    throw Error('Never sent '+name+', only '+events.map(e=>e.event))
  }
  try{
    await page.goto(home+path)
    await use(page,sent)
    // Leave, so that the last events go out too.
    await page.goto('about:blank')
    if(leaves)await sent('$pageleave')
    return events
  }finally{await context.close()}
}
try{
  // One at a time, since all events arrive in one list.
  await visit('/?utm_source=hn',async(page,sent)=>{
    const view=await sent('$pageview')
    assert.equal(view.properties.$current_url,live+'/?utm_source=hn')
    assert.equal(view.properties.utm_source,'hn')
    await page.click('#theme')
    await sent('$autocapture')
  })
  await visit('/map?city=new-york&place=chrysler&view=-73.975311,40.751622,16,60,20,0',async(page,sent)=>{
    await sent('map_loaded')
    await page.waitForFunction(()=>window.map)
    await page.selectOption('#place','flatiron')
    await sent('place_viewed',p=>p.place==='flatiron')
    await page.evaluate(()=>{
      const link=document.getElementById('drive')
      link.addEventListener('click',e=>e.preventDefault())
      link.click()
    })
    await sent('$autocapture',p=>/navigation\.html/.test(p.$elements_chain))
  }).then(events=>{
    const places=events.filter(e=>e.event==='place_viewed').map(e=>e.properties.place)
    assert.deepEqual(places,['chrysler','flatiron'])
    assert.equal(events.filter(e=>e.event==='$pageview').length,1)
    assert.ok(!events.some(e=>e.event==='map_failed'))
    assert.doesNotMatch(JSON.stringify(events),/view=|view%3D|73\.975|40\.751/,'No event has the camera position')
  })
  await visit('/',async page=>{await page.waitForTimeout(4000)},local).then(events=>assert.deepEqual(events,[],'Another host sends nothing'))
  // Europe. Nothing happens before a yes, and a later no ends it.
  ask=true
  const traces=page=>page.evaluate(()=>[document.cookie,...Object.keys(localStorage),...Object.keys(sessionStorage)].filter(t=>/ph_/.test(t)))
  await visit('/',async(page,sent)=>{
    const no=page.locator('#cookie-question #no'),yes=page.locator('#cookie-question #yes')
    await no.waitFor()
    await page.click('#theme')
    await page.waitForTimeout(3500)
    assert.deepEqual([events,await traces(page)],[[],[]],'Nothing before an answer')
    await no.click()
    await page.reload()
    const settings=page.getByText('Cookie settings')
    await settings.waitFor()
    await page.waitForTimeout(3500)
    assert.equal(await no.count(),0,'A no is remembered')
    assert.deepEqual([events,await traces(page)],[[],[]],'Nothing after a no')
    await settings.click()
    await yes.click()
    await sent('$pageview')
    assert.notDeepEqual(await traces(page),[])
    await page.reload()
    await settings.waitFor()
    assert.equal(await yes.count(),0,'A yes is remembered')
    await settings.click()
    await Promise.all([page.waitForEvent('load'),no.click()])
    await settings.waitFor()
    await page.waitForTimeout(500)
    events=[]
    await page.click('#theme')
    await page.waitForTimeout(3500)
    assert.deepEqual([events,await traces(page)],[[],[]],'Nothing after a change of mind')
  },live,false)
  for(const path of ['/map?city=new-york&place=chrysler','/navigation.html'])await visit(path,async page=>{
    await page.setViewportSize({width:390,height:780})
    await page.locator('#cookie-question #no').waitFor()
    await page.waitForFunction(()=>document.querySelector('body>nav').getBoundingClientRect().height)
    await page.waitForTimeout(500)
    const gap=await page.evaluate(()=>document.querySelector('body>nav').getBoundingClientRect().top-
      document.querySelector('#cookie-question').getBoundingClientRect().bottom)
    assert.ok(gap>=8&&gap<40,path+' keeps its bar clear, gap '+gap)
  },live,false)
  assert.deepEqual(wrong,[],'Only events are sent, and only to our own address')
  console.log('visits, clicks, places, map result, private addresses, other hosts and consent')
}finally{
  await browser.close()
  front.close()
  front.closeAllConnections()
  await rm(out,{recursive:true,force:true})
}
