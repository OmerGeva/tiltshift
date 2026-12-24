// Hand out the Brotli copies that scripts/site.mjs makes. Cloudflare would
// otherwise compress at a quick setting, about a fifth larger. Only the paths
// under run_worker_first in wrangler.jsonc come through here. Everything else
// is a plain static file, and so is the answer to anything unusual.
// It also passes visit counts on to PostHog, see docs/integration/analytics.md.
import counts from './analytics.json' with {type:'json'}

const types={js:'text/javascript; charset=utf-8',mjs:'text/javascript; charset=utf-8',
  css:'text/css; charset=utf-8',json:'application/json'}

const relay='/hello/',largest=1024*1024
// Ask for consent in the EU, which Cloudflare marks, the rest of the EEA, the
// UK, Switzerland, and EU regions with a country code of their own.
const asks=new Set(['IS','LI','NO','GB','CH','AX','GP','GF','MQ','RE','YT','MF'])

export default {
  async fetch(request,env){
    if(new URL(request.url).pathname.startsWith(relay))return forward(request)
    return await packed(request,env).catch(()=>undefined)??env.ASSETS.fetch(request)
  }
}
/** Send events on from our own address. Only events, and never our cookies. */
async function forward(request){
  const url=new URL(request.url),path=url.pathname.slice(relay.length-1)
  if(path==='/region'){
    const {country,isEUCountry}=request.cf??{}
    // Also ask when the country is unknown. T1 is Tor.
    const ask=!country||['XX','T1'].includes(country)||isEUCountry==='1'||asks.has(country)
    return Response.json({ask},{headers:{'cache-control':'no-store'}})
  }
  if(!/^\/(e|i\/v0\/e)\/?$/.test(path))return new Response('Not found',{status:404})
  if(request.method!=='POST')return new Response('Use POST',{status:405,headers:{allow:'POST'}})
  if(Number(request.headers.get('content-length'))>largest)return new Response('Too large',{status:413})
  const headers=new Headers
  for(const name of ['content-type','user-agent']){
    const value=request.headers.get(name)
    if(value)headers.set(name,value)
  }
  // Without the visitor's address, everybody would seem to be at Cloudflare.
  const ip=request.headers.get('cf-connecting-ip')
  if(ip)headers.set('x-forwarded-for',ip)
  try{
    const answer=await fetch(counts.host+path+url.search,{method:'POST',headers,body:await request.arrayBuffer()})
    return new Response(answer.body,{status:answer.status,headers:{
      'content-type':answer.headers.get('content-type')??'application/json','cache-control':'no-store'}})
  }catch{return new Response('Unavailable',{status:502,headers:{'cache-control':'no-store'}})}
}
async function packed(request,env){
  // Cloudflare replaces Accept-Encoding, and keeps what the browser sent here.
  const accept=request.cf?.clientAcceptEncoding??request.headers.get('accept-encoding')??''
  if(!['GET','HEAD'].includes(request.method)||request.headers.has('range')||!brotli(accept))return
  const url=new URL(request.url),type=types[url.pathname.split('.').pop()]
  if(!type)return
  url.pathname+='.br'
  const file=await env.ASSETS.fetch(new Request(url,request))
  if(file.status!==200&&file.status!==304)return
  const headers=new Headers(file.headers)
  headers.set('vary','Accept-Encoding')
  if(file.status===200){
    headers.set('content-type',type)
    headers.set('content-encoding','br')
  }
  return new Response(file.body,{status:file.status,headers,encodeBody:'manual'})
}
export const brotli=accept=>accept.toLowerCase().split(',').some(item=>{
  const [name,...rest]=item.split(';').map(s=>s.trim())
  return name==='br'&&!rest.some(r=>/^q\s*=\s*0(\.0*)?$/.test(r))
})
