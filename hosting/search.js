// Address suggestions for the map. The key stays here, and one secret turns
// the feature off without a deploy. See docs/integration/search.md.
import {tidy,worthAsking} from '../site/ui/query.js'

const upstream='https://api.geoapify.com/v1/geocode/autocomplete'
const most=80,shown=5,patience=3500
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

// Without a number the service picks random houses, often across the river.
const street=/^(?!\d[\d-]*[a-z]?\s)(?:broadway\b|\S.*\s(?:st|street|ave?|avenue|blvd|boulevard|rd|road|dr|drive|ln|lane|pl|place|pkwy|parkway)\b)/
/** Does this name a street, and no house on it? */
export const streetOnly=text=>street.test(text)

const say=(data,status=200,cache='no-store',more={})=>Response.json(data,{status,headers:{'cache-control':cache,...more}})
const off=()=>say({off:true},503)

export function area({origin:[lng,lat],scale:[x,y],bounds:[w,s,e,n]}){
  return [lng+w/x,lat+s/y,lng+e/x,lat+n/y].map(v=>+v.toFixed(4))
}
/** The city that the text ends with, or else the one on the map. Boston and
 * Austin are also streets, so a name right after the number does not count. */
export function where(text,near,cities){
  const known=id=>cities.find(c=>c.id===id&&names[id])
  const tail=' '+text.replace(/^(\d[\d-]*\s+)?\S+/,'').trim()
  for(const id in names)if(names[id].test(tail)&&known(id))return known(id)
  return known(near)
}
// The service lists each business at an address. People asked for the address.
export function results(found,text,cities){
  const [,number]=/^(\d[\d-]*[a-z]?)\s/.exec(text)??[],seen=new Set(),out=[]
  const plain=s=>s?.toLowerCase().replaceAll('-','')
  for(const r of found){
    if(!Number.isFinite(r.lon)||!Number.isFinite(r.lat))continue
    const city=cities.find(c=>{
      const [w,s,e,n]=area(c)
      return names[c.id]&&r.lon>=w&&r.lon<=e&&r.lat>=s&&r.lat<=n
    })
    if(!city)continue
    const line=[r.housenumber,r.street].filter(Boolean).join(' ')
    const exact=!!number&&plain(r.housenumber)===plain(number)
    const named=!number&&r.name&&r.name!==r.street
    const title=named?r.name:line||r.name||r.address_line1
    if(!title)continue
    const town=[...new Set([r.suburb,r.city].filter(Boolean))].join(', ')
    const detail=[named&&line!==title&&line,town,[r.state_code,r.postcode].filter(Boolean).join(' ')].filter(Boolean).join(' · ')
    // A long street comes back once per block, and a tower once per tenant.
    const key=(title+'|'+(r.housenumber?r.postcode??town:town)).toLowerCase()
    if(seen.has(key))continue
    seen.add(key)
    out.push({title,detail,center:[+r.lon.toFixed(6),+r.lat.toFixed(6)],city:city.id,
      kind:r.housenumber?'address':r.result_type==='street'?'street':'place',rank:exact?0:number&&r.housenumber?2:1})
  }
  return out.sort((a,b)=>a.rank-b.rank).slice(0,shown).map(({rank,...r})=>r)
}

async function ask(text,city,env,signal,type){
  const url=new URL(upstream)
  // More than we show, to have enough left without the repeats.
  const q={text,format:'json',lang:'en',limit:'12',apiKey:env.GEOAPIFY_API_KEY,
    filter:city?'rect:'+area(city).join():'countrycode:us',...city&&{bias:'proximity:'+city.origin.join()},...type&&{type}}
  for(const name in q)url.searchParams.set(name,q[name])
  const answer=await fetch(url,{signal,headers:{origin:'https://tiltshiftmaps.com'}})
  if(!answer.ok){
    await answer.body?.cancel()
    throw Object.assign(Error('Search returned HTTP '+answer.status),{status:answer.status})
  }
  return (await answer.json()).results??[]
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
  const city=where(text,url.searchParams.get('near'),cities)
  for(const pair of short)text=text.replace(...pair).replace('washington washington','washington')

  const copy=new Request(url.origin+'/search?'+new URLSearchParams({q:text,near:city?.id??''}))
  const store=globalThis.caches?.default
  const hit=await store?.match(copy).catch(()=>undefined)
  if(hit)return say(await hit.json(),200,'private, max-age=300',{'x-search':'cache'})

  // Count only what costs a credit.
  const ip=request.headers.get('cf-connecting-ip')||'unknown'
  const allowed=await Promise.all([env.SEARCH_LIMIT?.limit({key:ip}),env.SEARCH_TOTAL?.limit({key:'all'})])
  if(allowed.some(a=>a&&!a.success))return say({error:'Slow down'},429,'no-store',{'retry-after':'20'})
  try{
    const signal=AbortSignal.timeout(patience)
    const only=streetOnly(text)
    let list=results(await ask(text,city,env,signal,only&&'street'),text,cities)
    // Not a street after all, or else in one of the other cities.
    if(!list.length&&city&&(only||text.length>7))list=results(await ask(text,only?city:undefined,env,signal),text,cities)
    const data={results:list}
    if(store)ctx?.waitUntil(store.put(copy,say(data,200,'public, max-age='+kept)).catch(()=>{}))
    return say(data,200,'private, max-age=300')
  }catch(error){
    // Never the address of the request, which has the key and what was typed.
    console.warn(error.status?'Search returned HTTP '+error.status:'Search did not answer')
    return say({error:'Unavailable'},error.status===429?429:502,'no-store',{'retry-after':'30'})
  }
}
