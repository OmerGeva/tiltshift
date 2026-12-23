// Hand out the Brotli copies that scripts/site.mjs makes. Cloudflare would
// otherwise compress at a quick setting, about a fifth larger. Only the paths
// under run_worker_first in wrangler.jsonc come through here. Everything else
// is a plain static file, and so is the answer to anything unusual.
const types={js:'text/javascript; charset=utf-8',mjs:'text/javascript; charset=utf-8',
  css:'text/css; charset=utf-8',json:'application/json'}

export default {
  async fetch(request,env){
    return await packed(request,env).catch(()=>undefined)??env.ASSETS.fetch(request)
  }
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
