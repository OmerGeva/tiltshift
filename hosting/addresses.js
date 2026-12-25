// Address suggestions for the map. The key stays here, and one secret turns
// the feature off without a deploy. See docs/integration/address-search.md.
import {fits,terms,tidy,worthAsking} from '../site/ui/query.js'

const upstream='https://api.geoapify.com/v1/geocode/autocomplete'
const most=80,shown=5,patience=6000
// Of two lookups, the second gets this long after the first.
const grace=1500
// How far a place can be, in metres, and still count as around here.
const around=25000
// Shared by everybody near one Cloudflare location.
const kept=3600
// What people type for a city that is not the one on screen, always last.
const ends=(name,state)=>new RegExp('\\s(?:'+name+')(?:,? '+state+')?(?: \\d{5})?$')
const names={
  'new-york':ends('new york(?: city)?|nyc|manhattan|brooklyn|queens|bronx|staten island','ny'),
  boston:ends('boston','ma'),
  'san-francisco':ends('san francisco|sf','ca'),
  austin:ends('austin','(?:tx|texas)'),
  'washington-dc':ends('washington(?:,? d\\.?c\\.?)?|dc','dc')
}
// The service does not know these as cities.
const short=[[/ sf(?=,? ca|$)/,' san francisco'],[/ nyc$/,' new york'],[/ dc$/,' washington dc']]

const numbered=/^(\d[\d-]*[a-z]?)\s/
// Without a number the service picks random houses, often across the river.
const street=/^(?!\d[\d-]*[a-z]?\s)(?:broadway\b|\S.*\s(?:st|street|ave?|avenue|blvd|boulevard|rd|road|dr|drive|ln|lane|pl|place|pkwy|parkway)\b)/
/** Does this name a street, and no house on it? */
export const streetOnly=text=>street.test(text)

const say=(data,status=200,cache='no-store',more={})=>Response.json(data,{status,headers:{'cache-control':cache,...more}})
const off=()=>say({off:true},503)

export function area({origin:[lng,lat],scale:[x,y],bounds:[w,s,e,n]}){
  return [lng+w/x,lat+s/y,lng+e/x,lat+n/y].map(v=>+v.toFixed(4))
}
/** Where to look first: the city that the text ends with, or else the map.
 * `near` is one of our cities or a rounded "lng,lat". Boston and Austin are
 * also streets, so a name right after the number does not count. */
export function where(text,near,cities){
  const known=id=>cities.find(c=>c.id===id&&names[id])
  const tail=' '+text.replace(/^(\d[\d-]*\s+)?\S+/,'').trim()
  for(const id in names)if(names[id].test(tail)&&known(id))return known(id).origin
  if(known(near))return known(near).origin
  if(!/^-?\d{1,3}(\.\d{1,2})?,-?\d{1,2}(\.\d{1,2})?$/.test(near??''))return
  const [lng,lat]=near.split(',').map(Number)
  if(Math.abs(lng)<=180&&Math.abs(lat)<=90)return [lng,lat]
}
// How close to come for everything larger than a street.
const zooms={country:4.6,state:6.4,county:9,city:12.2,postcode:13.5,district:13.5,suburb:14.2}
// Most of the world writes the number after the street.
const numberFirst=new Set(['us','ca','gb','ie','au','nz','fr','lu','in','za','sg','hk','my','ph','il','th'])
// The service lists each business at an address. People asked for the address.
export function results(found,text,cities){
  const [,number]=numbered.exec(text)??[],seen=new Set(),out=[]
  const plain=s=>s?.toLowerCase().replaceAll('-','')
  for(const r of found){
    if(!Number.isFinite(r.lon)||!Number.isFinite(r.lat))continue
    const city=cities.find(c=>{
      const [w,s,e,n]=area(c)
      return names[c.id]&&r.lon>=w&&r.lon<=e&&r.lat>=s&&r.lat<=n
    })
    const us=!r.country_code||r.country_code==='us'
    const parts=[r.housenumber,r.street].filter(Boolean)
    const line=(us||numberFirst.has(r.country_code)?parts:parts.reverse()).join(' ')
    const exact=!!number&&plain(r.housenumber)===plain(number),zoom=zooms[r.result_type]
    // Abroad the number can come last, and it is still an address.
    const said=number||r.housenumber&&(' '+text+' ').includes(' '+plain(r.housenumber)+' ')
    const named=!said&&r.name&&r.name!==r.street
    const title=zoom?r.name||r.address_line1:named?r.name:line||r.name||r.address_line1
    if(!title)continue
    const town=[...new Set([r.suburb,r.city].filter(t=>t&&t!==title))].join(', ')
    const code=us?[r.state_code,r.postcode].filter(p=>p&&p!==title).join(' '):r.country===title?'Country':r.country
    const detail=[named&&!zoom&&line!==title&&line,!us&&r.housenumber?[r.postcode,town].filter(Boolean).join(' '):town,code].filter(Boolean).join(' · ')
    // A long street comes back once per block, and a tower once per tenant.
    const key=[title,...r.housenumber?[detail]:[zoom?'':town,r.state_code,r.country_code]].join('|').toLowerCase()
    if(seen.has(key))continue
    seen.add(key)
    out.push({title,detail,center:[+r.lon.toFixed(6),+r.lat.toFixed(6)],...city&&{city:city.id},...zoom&&{zoom},
      kind:zoom?'area':r.housenumber?'address':r.result_type==='street'?'street':'place',
      rank:exact?0:!number?1:r.housenumber?2:zoom?4:3})
  }
  return out.sort((a,b)=>a.rank-b.rank).slice(0,shown).map(({rank,...r})=>r)
}

const metres=([x,y],r)=>Math.hypot(((r.lon-x+540)%360-180)*Math.cos(y*Math.PI/180),r.lat-y)*111195
/** Put what is around here together with what is known everywhere. The nearest
 * Starbucks is the likely one, and the nearest Eiffel Tower is in Virginia. */
export function blend(text,origin,close,wide){
  const said=terms(text).join(' '),exact=r=>!!r.name&&terms(r.name).join(' ')===said
  const here=close.filter(r=>metres(origin,r)<around)
  const fit=here.filter(r=>fits(text,{title:r.name??r.address_line1??'',detail:[r.address_line1,r.address_line2].join(' ')}))
  // Only the best known one counts, not any shop that happens to match.
  const known=wide.slice(0,1).filter(exact)
  return [...new Set([
    // Paris is the city, even next to a bar of that name.
    ...known.filter(r=>zooms[r.result_type]),
    ...here.filter(exact),...known,...fit,...wide,...close])]
}

async function ask(text,{bias,type},env,signal){
  const url=new URL(upstream)
  // More than we show, to have enough left without the repeats.
  const q={text,format:'json',lang:'en',limit:'12',apiKey:env.GEOAPIFY_API_KEY,
    ...bias&&{bias},...type&&{type}}
  for(const name in q)url.searchParams.set(name,q[name])
  const answer=await fetch(url,{signal,headers:{origin:'https://tiltshiftmaps.com'}})
  if(!answer.ok){
    await answer.body?.cancel()
    throw Object.assign(Error('Search returned HTTP '+answer.status),{status:answer.status})
  }
  return (await answer.json()).results??[]
}

// Near the map and worldwide at once. A slow or failed half does not hold up
// the other, but then the answer is not worth keeping.
async function both(text,origin,env,signal){
  const lists=[],errors=[]
  const asks=[{bias:'proximity:'+origin.join()},{bias:'countrycode:none'}].map((how,i)=>
    ask(text,how,env,signal).then(found=>{lists[i]=found},error=>{errors.push(error)}))
  let timer
  await Promise.race(asks)
  await Promise.race([Promise.all(asks),new Promise(done=>{timer=setTimeout(done,grace)})])
  clearTimeout(timer)
  // Nothing usable yet, so wait for the other one after all.
  if(!lists.some(l=>l?.length))await Promise.all(asks)
  if(!lists[0]&&!lists[1])throw errors[0]
  return {found:blend(text,origin,lists[0]??[],lists[1]??[]),whole:!!lists[0]&&!!lists[1]}
}

export async function search(request,env,ctx,cities){
  if(request.method!=='GET')return new Response(null,{status:405,headers:{allow:'GET'}})
  if(env.SEARCH_OFF||!env.GEOAPIFY_API_KEY)return off()
  // Other sites can't read the answer, and should not spend our credits.
  const site=request.headers.get('sec-fetch-site')
  if(site&&site!=='same-origin')return say({error:'Not allowed'},403)
  const url=new URL(request.url),raw=url.searchParams.get('q')??''
  if(raw.length>most)return say({error:'Too long'},400)
  let text=tidy(raw)
  if(!worthAsking(text))return say({results:[]})
  for(const pair of short)text=text.replace(...pair).replace('washington washington','washington')

  // The nearest 350 5th Ave is the likely one. A name can be a shop around the
  // corner or a landmark abroad, so it takes a look at both.
  const only=streetOnly(text),local=only||numbered.test(text)||/^\d{5}$/.test(text)
  const origin=where(tidy(raw),url.searchParams.get('near'),cities)
  const copy=new Request(url.origin+'/search?'+new URLSearchParams({q:text,near:origin?.join()??''}))
  const store=globalThis.caches?.default
  const hit=await store?.match(copy).catch(()=>undefined)
  if(hit)return say(await hit.json(),200,'private, max-age=300',{'x-search':'cache'})

  // Count only what costs a credit.
  const ip=request.headers.get('cf-connecting-ip')||'unknown'
  const allowed=await Promise.all([env.SEARCH_LIMIT?.limit({key:ip}),env.SEARCH_TOTAL?.limit({key:'all'})])
  if(allowed.some(a=>a&&!a.success))return say({error:'Slow down'},429,'no-store',{'retry-after':'20'})
  try{
    const signal=AbortSignal.timeout(patience)
    // Without this, the service prefers the country that the Worker runs in.
    const bias=origin?'proximity:'+origin.join():'countrycode:none'
    let list=[],whole=true
    const names=async()=>{
      const answer=await both(text,origin,env,signal)
      whole=answer.whole
      return results(answer.found,text,cities)
    }
    if(local||!origin)list=results(await ask(text,{bias,type:only&&'street'},env,signal),text,cities)
    else list=await names()
    // Not a street after all.
    if(!list.length&&only)list=origin?await names():results(await ask(text,{bias},env,signal),text,cities)
    const data={results:list}
    if(!whole)return say(data)
    if(store)ctx?.waitUntil(store.put(copy,say(data,200,'public, max-age='+kept)).catch(()=>{}))
    return say(data,200,'private, max-age=300')
  }catch(error){
    // Never the address of the request, which has the key and what was typed.
    console.warn(error.status?'Search returned HTTP '+error.status:'Search did not answer')
    return say({error:'Unavailable'},error.status===429?429:502,'no-store',{'retry-after':error.status===429?'20':'3'})
  }
}
