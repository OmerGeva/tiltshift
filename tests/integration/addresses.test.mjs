import test from 'node:test'
import assert from 'node:assert/strict'
import {blend,results,search,streetOnly,where} from '../../hosting/addresses.js'
import {drawsStrip,stripWidth} from '../../site/ui/strip.js'
import {fits,indexPlaces,matchPlaces,needsStreet,nextPace,pauseFor,settled,terms,tidy,worthAsking} from '../../site/ui/query.js'

const at=(id,name,lng,lat,places=[])=>({id,name,origin:[lng,lat],scale:[84000,111000],bounds:[-20000,-20000,20000,20000],places})
const place=(id,name,group='building')=>({id,name,group,center:[0,0]})
const cities=[at('boston','Boston',-71.067,42.355,[place('fenway-park','Fenway Park')]),
  at('new-york','New York',-73.99,40.739,[place('empire-state','Empire State Building'),place('moma','Museum of Modern Art'),
    place('grand-central','Grand Central Terminal'),place('hidden','Empire Detail','detail')]),
  at('san-francisco','San Francisco',-122.416,37.776,[place('ferry','Ferry Building'),place('coit','Coit Tower')]),
  at('austin','Austin',-97.743,30.267),at('washington-dc','Washington, DC',-77.03,38.89),
  {...at('somerset','Somerset',-74.49,40.51),bounds:[-512,-512,512,512]}]
const row=(housenumber,street,lon,lat,more={})=>({housenumber,street,lon,lat,city:'New York',state_code:'NY',postcode:'10118',suburb:'Manhattan',result_type:'building',...more})

test('asks only once there is enough to go on',()=>{
  for(const text of ['','ab','350','350 ','37-11','37-11 3','5'])assert.equal(worthAsking(text),false,text)
  for(const text of ['moma','350 5t','37-11 35th','1 dr','12b main','5th ave','90210','東京'])assert.equal(worthAsking(text),true,text)
  assert.equal(needsStreet('350'),true);assert.equal(needsStreet('ab'),false)
})
test('waits by the pace of the typist and not for long',()=>{
  assert.equal(pauseFor('350 5t',{pace:40}),140)
  assert.equal(pauseFor('350 5t',{pace:900}),320)
  assert.ok(pauseFor('350 5th ')<pauseFor('350 5th'))
  assert.equal(pauseFor('empire',{answered:true}),600)
  assert.ok(pauseFor('350 empire',{answered:true})<600)
  assert.equal(nextPace(180,5000),180);assert.ok(nextPace(180,60)<180)
})
test('words match across abbreviations and halfway through',()=>{
  assert.deepEqual(terms('Fifth Avenue'),terms('5th Ave.'))
  const item={title:'350 East 5th Street',detail:'Manhattan, New York'}
  for(const text of ['350','350 e','350 eas','350 east','350 e 5th st','350 east fifth str','350 e 5th st manh'])assert.ok(fits(text,item),text)
  assert.ok(!fits('351 e',item));assert.ok(!fits('350 w',item))
  assert.ok(fits('37-11 35',{title:'3711 35th Avenue',detail:''}))
})
test('landmarks match by word, initials and with one typo',()=>{
  const index=indexPlaces(cities),ids=(text,city='new-york')=>matchPlaces(index,text,city).map(p=>p.id)
  assert.deepEqual(ids('empire s'),['empire-state'])
  assert.equal(ids('modern')[0],'moma')
  assert.deepEqual(ids('gct'),['grand-central'])
  assert.deepEqual(ids('empre sta'),['empire-state']);assert.deepEqual(ids('fewnay'),['fenway-park'])
  assert.deepEqual(ids('zzz'),[]);assert.deepEqual(ids('350 5th'),[])
  assert.equal(ids('building','san-francisco')[0],'ferry')
  assert.ok(settled(matchPlaces(index,'empire','new-york'),'empire'));assert.ok(!settled([],'empire'))
})
test('a city at the end of the text wins over the one on the map',()=>{
  const id=(text,near='new-york')=>cities.find(c=>c.origin===where(text,near,cities))?.id
  assert.equal(id('600 montgomery st, san francisco'),'san-francisco');assert.equal(id('600 montgomery sf'),'san-francisco')
  assert.equal(id('700 boylston boston ma 02116'),'boston');assert.equal(id('901 g st nw washington dc'),'washington-dc');assert.equal(id('901 g st nw dc'),'washington-dc')
  assert.equal(id('350 5th ave brooklyn','boston'),'new-york')
  for(const text of ['austin st','71 austin st','15 queens blvd','200 boston','boston'])assert.equal(id(text),'new-york',text)
  assert.equal(id('350 5th','somerset'),undefined);assert.equal(id('350 5th',''),undefined)
  assert.deepEqual(where('10 downing st','-0.13,51.5',cities),[-.13,51.5])
  for(const near of ['-0.12345,51.5','200,10','10,95','-0.123,51.5','1,2,3','a,b',null])assert.equal(where('10 downing st',near,cities),undefined,near)
})
test('suggestions are addresses, once each and from anywhere',()=>{
  const list=results([row('352','5th Avenue',-73.985,40.748),row('350','5th Avenue',-73.98569,40.74818,{name:'Starbucks',result_type:'amenity'}),
    row('350','5th Avenue',-73.9857,40.7482,{name:'Another shop'}),row('350','5th Avenue',-73.984,40.672,{suburb:'Brooklyn',postcode:'11215'}),
    row('350','5th Avenue',-87.6,41.8,{suburb:undefined,city:'Chicago',state_code:'IL',postcode:'60601'}),{lon:'x'}],'350 5th ave',cities)
  assert.deepEqual(list.map(r=>r.title+' '+r.detail),['350 5th Avenue Manhattan, New York · NY 10118','350 5th Avenue Brooklyn, New York · NY 11215','350 5th Avenue Chicago · IL 60601','352 5th Avenue Manhattan, New York · NY 10118'])
  assert.equal(list[2].city,undefined)
  assert.equal(list[0].city,'new-york');assert.equal(list[0].kind,'address')
  assert.equal(results([row('11','W 53rd',-73.977,40.761,{name:'MoMA Store'})],'moma',cities)[0].title,'MoMA Store')
})

function setup(t,answer=()=>Response.json({results:[row('350','5th Avenue',-73.98569,40.74818)]})){
  const real=globalThis.fetch,calls=[],logs=[],warn=console.warn
  t.after(()=>{globalThis.fetch=real;console.warn=warn;delete globalThis.caches})
  console.warn=(...a)=>logs.push(a.join(' '))
  globalThis.fetch=async(url,init)=>{calls.push({url:new URL(url),...init});return answer(calls.length,new URL(url))}
  const env={GEOAPIFY_API_KEY:'secret-key'}
  const ask=(q,{near='new-york',headers={},method}={},over=env,ctx)=>search(new Request('https://t/search?'+new URLSearchParams({q,near}),{headers,method}),over,ctx,cities)
  return {calls,logs,env,ask}
}
test('the key goes to the service only, with nothing about the visitor',async t=>{
  const {calls,ask}=setup(t)
  const answer=await ask('  350   5th AVE',{headers:{cookie:'a=1','cf-connecting-ip':'203.0.113.7','user-agent':'Browser'}})
  const body=await answer.text()
  assert.equal(answer.status,200);assert.ok(!body.includes('secret-key'));assert.equal(JSON.parse(body).results.length,1)
  const [{url,headers}]=calls
  assert.equal(url.searchParams.get('apiKey'),'secret-key');assert.equal(url.searchParams.get('text'),'350 5th ave')
  assert.equal(url.searchParams.get('filter'),null);assert.equal(url.searchParams.get('bias'),'proximity:'+cities[1].origin.join())
  assert.deepEqual(headers,{origin:'https://tiltshiftmaps.com'})
})
test('the switch turns it off without a request',async t=>{
  const {calls,ask,env}=setup(t)
  for(const over of [{...env,SEARCH_OFF:'1'},{}]){
    const answer=await ask('350 5th ave',{},over)
    assert.equal(answer.status,503);assert.deepEqual(await answer.json(),{off:true});assert.equal(answer.headers.get('cache-control'),'no-store')
  }
  assert.equal(calls.length,0)
})
test('other sites, long texts and too many requests stop here',async t=>{
  const {calls,ask,env}=setup(t)
  assert.equal((await ask('350 5th',{headers:{'sec-fetch-site':'cross-site'}})).status,403)
  assert.equal((await ask('x'.repeat(81))).status,400)
  assert.equal((await ask('350 5th',{method:'POST'})).status,405)
  assert.deepEqual(await (await ask('350')).json(),{results:[]})
  const limited=await ask('350 5th',{},{...env,SEARCH_LIMIT:{limit:async()=>({success:false})}})
  assert.equal(limited.status,429);assert.ok(limited.headers.get('retry-after'))
  assert.equal(calls.length,0)
})
test('an address looks near the map, and a name also everywhere',async t=>{
  const {calls,ask}=setup(t),home='proximity:'+cities[1].origin.join()
  const biases=async(...q)=>{calls.length=0;await ask(...q);return calls.map(c=>c.url.searchParams.get('bias'))}
  assert.deepEqual(await biases('500 new brunswick rd somerset nj'),[home])
  assert.deepEqual(await biases('200 7th ave',{near:'-73.98,40.67'}),['proximity:-73.98,40.67'])
  assert.deepEqual(await biases('10001'),[home])
  assert.deepEqual(await biases('eiffel tower'),[home,'countrycode:none'])
  assert.deepEqual(await biases('starbucks boston'),['proximity:'+cities[0].origin.join(),'countrycode:none'])
  assert.deepEqual(await biases('eiffel tower',{near:''}),['countrycode:none'])
})
test('chains go by distance and famous names by fame',()=>{
  const here=[-73.98,40.67],at=(name,lon,lat,result_type='amenity')=>({name,lon,lat,result_type})
  const first=(text,close,wide)=>blend(text,here,close,wide).map(r=>[r.name,r.lon])
  const near=at('Starbucks',-73.98,40.675),far=at('Starbucks',-74.48,40.46)
  assert.deepEqual(first('starbucks',[near,at('Starbucks',-75,40)],[far])[0],['Starbucks',-73.98])
  assert.deepEqual(first('starbu',[near],[far])[0],['Starbucks',-73.98])
  const tower=at('Eiffel Tower',2.29,48.86)
  assert.deepEqual(first('eiffel tower',[at('Eiffel Tower Gifts',-73.99,40.7),at('Eiffel Tower',-77.4,37.8)],[tower])[0],['Eiffel Tower',2.29])
  assert.deepEqual(first('paris',[at('Paris',-73.98,40.68)],[at('Paris',2.35,48.85,'city')]),[['Paris',2.35],['Paris',-73.98]])
  const katz=at("Katz's Delicatessen",-73.987,40.722)
  assert.deepEqual(first('katz deli',[katz],[katz,at('Katz Deli',-84.3,35.4)])[0],["Katz's Delicatessen",-73.987])
  const museum=at('Brooklyn Museum',-73.963,40.671),stop=at('Eastern Parkway-Brooklyn Museum',-73.964,40.672)
  assert.deepEqual(first('brooklyn museum',[stop],[museum,stop]),[['Brooklyn Museum',-73.963],['Eastern Parkway-Brooklyn Museum',-73.964]])
})
test('half an answer is shown but not kept',async t=>{
  let puts=0
  const {ask,env}=setup(t,n=>n===1?new Response('no',{status:500}):Response.json({results:[{name:'Eiffel Tower',lon:2.29,lat:48.86,result_type:'amenity',country_code:'fr',country:'France'}]}))
  globalThis.caches={default:{match:async()=>undefined,put:async()=>{puts++}}}
  const answer=await ask('eiffel tower',{},env,{waitUntil(){}})
  assert.equal(answer.status,200);assert.equal((await answer.json()).results.length,1)
  assert.equal(puts,0);assert.equal(answer.headers.get('cache-control'),'no-store')
})
test('places abroad read like places abroad',()=>{
  const at=(more)=>({lon:2.35,lat:48.85,...more}),list=(found,text)=>results(found,text,cities).map(r=>[r.title,r.detail,r.kind,r.zoom>0])
  assert.deepEqual(list([at({name:'Paris',city:'Paris',country:'France',country_code:'fr',state_code:'IDF',result_type:'city'}),
    at({name:'Paris',city:'Paris',suburb:'Paris',country:'France',country_code:'fr',state_code:'IDF',result_type:'suburb'}),
    at({name:'Paris',city:'Paris',country:'United States',country_code:'us',state_code:'TX',result_type:'city'}),
    at({name:'France',country:'France',country_code:'fr',result_type:'country'})],'paris'),
    [['Paris','France','area',true],['Paris','TX','area',true],['France','Country','area',true]])
  assert.equal(list([at({name:'Asiamarkt',housenumber:'10',street:'Friedrichstraße',country:'Germany',country_code:'de'})],'friedrichstr 10 berlin')[0][0],'Friedrichstraße 10')
  assert.deepEqual(list([at({housenumber:'10',street:'Friedrichstraße',city:'Berlin',country:'Germany',country_code:'de',postcode:'10969',result_type:'building'})],'friedrichstr 10 berlin'),
    [['Friedrichstraße 10','10969 Berlin · Germany','address',false]])
})
test('a street without a number asks for streets, not random houses',async t=>{
  for(const text of ['park ave','w 23rd st','5th ave','broadway','park ave s','washington st boston'])assert.ok(streetOnly(text),text)
  for(const text of ['350 5th ave','37-11 35th ave','12b main st','st patricks','moma','empire state','ave','union sq'])assert.ok(!streetOnly(text),text)
  const {calls,ask}=setup(t,(n,url)=>Response.json({results:url.searchParams.get('type')&&url.searchParams.get('text')==='park ave'
    ?[10016,10178].map((postcode,i)=>row(undefined,'Park Avenue',-73.98+i/1000,40.747,{name:'Park Avenue',result_type:'street',postcode})):[]}))
  const {results:list}=await (await ask('park ave')).json()
  assert.deepEqual(list.map(r=>[r.title,r.kind]),[['Park Avenue','street']]);assert.equal(calls.length,1);assert.equal(calls[0].url.searchParams.get('type'),'street')
  await ask('deli on park ave')
  assert.equal(calls.length,4);assert.equal(calls[2].url.searchParams.get('type'),null)
  await ask('350 5th ave');assert.equal(calls[4].url.searchParams.get('type'),null)
})
test('a repeated search is free, and a failure is not kept or logged with its text',async t=>{
  const saved=new Map(),waits=[]
  const {calls,logs,ask,env}=setup(t,n=>n===1?new Response('no',{status:500}):Response.json({results:[row('350','5th Avenue',-73.98569,40.74818)]}))
  globalThis.caches={default:{match:async r=>saved.get(r.url)?.clone(),put:async(r,a)=>{saved.set(r.url,a)}}}
  const ctx={waitUntil:p=>waits.push(p)}
  assert.equal((await ask('350 5th ave',{},env,ctx)).status,502);assert.equal(saved.size,0)
  assert.ok(logs.length&&!logs.join().includes('5th')&&!logs.join().includes('secret'))
  await ask('350 5th ave',{},env,ctx);await Promise.all(waits)
  const again=await ask('350  5TH ave ',{},env,ctx)
  assert.equal(again.headers.get('x-search'),'cache');assert.equal((await again.json()).results.length,1);assert.equal(calls.length,2)
  assert.equal([...saved.values()][0].headers.get('cache-control'),'public, max-age=3600')
  // The switch also covers what was kept.
  assert.equal((await ask('350 5th ave',{},{...env,SEARCH_OFF:'1'},ctx)).status,503)
})
test('only the closed iPhone Duo has a side column to fill',()=>{
  const at=(width,screen,landscape=false,userAgent='Mozilla/5.0 (iPhone; CPU iPhone OS 27_1 like Mac OS X)')=>stripWidth({width,screen:{width:screen[0],height:screen[1]},landscape,userAgent})
  assert.equal(at(382,[466,678]),84);assert.equal(at(594,[466,678],true),84)
  // Open, two windows side by side, and other iPhones either way up.
  assert.equal(at(669,[669,951]),0);assert.equal(at(951,[669,951],true),0);assert.equal(at(385,[669,951]),0)
  assert.equal(at(390,[390,844]),0);assert.equal(at(844,[390,844],true),0)
  assert.equal(at(1200,[1280,800],true,'Mozilla/5.0 (Macintosh)'),0)
  // In X, closed and open. It has the column, but only Safari draws the page there.
  assert.equal(at(382,[466,678]),84);assert.equal(at(867,[669,951],true),84)
  const app='Mozilla/5.0 (iPhone; CPU iPhone OS 27_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148'
  const safari=app.replace('Mobile','Version/27.1 Mobile')+' Safari/604.1'
  assert.ok(drawsStrip({userAgent:safari,inset:0}))
  assert.ok(!drawsStrip({userAgent:app,inset:0}));assert.ok(!drawsStrip({userAgent:safari,inset:82}))
})
