import {isNight} from '../site/ui/theme.js'

// Only numeric camera fields and known settings may reach the renderer.
// Old camera links did not record the sender's CSS viewport.
export function frame(q){
  const raw=q.get('view')||''
  if(!/^[0-9.,+-]{11,150}$/.test(raw))return
  const view=raw.split(',').map(n=>n?Number(n):NaN)
  const [lon,lat,z,pitch,bearing,alt]=view
  if(view.length!==6||!view.every(Number.isFinite)||Math.abs(lon)>540||Math.abs(lat)>90||
    z<0||z>25||pitch<0||pitch>90||Math.abs(bearing)>720||Math.abs(alt)>20000)return
  const size=/^(\d{2,4})x(\d{2,4})$/.exec(q.get('size'))
  if(q.has('size')&&!size)return
  const width=size?+size[1]:1200,height=size?+size[2]:630
  if(Math.min(width,height)<64||Math.max(width,height)>5120||width*height>10000000)return
  const query=new URLSearchParams({view:view.join(','),size:width+'x'+height})
  if(!isNight(q))query.set('light','')
  if(q.get('labels')==='0')query.set('labels','0')
  if(q.has('local'))query.set('local','')
  for(const key of ['city','place'])if(/^[a-z0-9-]{1,90}$/.test(q.get(key)||''))query.set(key,q.get(key))
  const id=q.get('shot')
  const camera=query.toString()
  if(/^[a-f0-9]{32}$/.test(id||''))query.set('shot',id)
  return {width,height,camera,id:query.get('shot'),path:'/snapshot?'+query}
}

const image=(body,mode)=>new Response(body,{headers:{
  'content-type':'image/jpeg','cache-control':'public, max-age=86400',
  'x-content-type-options':'nosniff','x-map-source':mode,
  // People upload these. They are for link previews, not image search.
  'x-robots-tag':'noindex',
  'content-security-policy':"default-src 'none'; sandbox"
}})

async function render(env,f){
  const url=new URL('/map?'+f.camera,env.RENDER_ORIGIN)
  url.searchParams.set('still','1')
  url.searchParams.set('renderer','webgl')
  // Browser Run requires the experimental WebGL pool. Preview only.
  const response=await env.BROWSER.script(`async ({page})=>{
    await page.setViewportSize({width:${f.width},height:${f.height}})
    await page.goto(${JSON.stringify(url.href)},{waitUntil:'domcontentloaded'})
    await page.waitForSelector('body[data-ready=yes]',{state:'attached',timeout:13500})
    return await page.screenshot({type:'jpeg',quality:87})
  }`,{library:'playwright',lab:true,timeout:18000,keepAlive:10000})
  if(!response.ok||response.headers.get('content-type')?.includes('json')){
    console.warn('Map snapshot unavailable',response.status)
    return
  }
  return response.arrayBuffer()
}

// Reject oversized frames and mismatched aspect ratios before storage.
// Canvas encoders may write either baseline or progressive JPEG.
function fits(bytes,{width,height}){
  if(bytes[0]!==255||bytes[1]!==216||bytes.at(-2)!==255||bytes.at(-1)!==217)return false
  const u16=i=>bytes[i]*256+bytes[i+1]
  for(let i=2;i+9<bytes.length&&bytes[i]===255;){
    const tag=bytes[i+1],length=u16(i+2)
    if(length<2||i+2+length>bytes.length||tag===218)return false
    if(tag===192||tag===194){
      const h=u16(i+5),w=u16(i+7)
      return w>0&&h>0&&Math.max(w,h)<=2048&&Math.abs(w*height-h*width)<=2*(width+height)
    }
    i+=2+length
  }
  return false
}

export async function snapshot(request,env,fallback,revision){
  const url=new URL(request.url),f=frame(url.searchParams)
  if(!f||!env.SHOTS)return new Response(null,{status:404})
  const limit=()=>env.SHARE_LIMIT.limit({key:request.headers.get('cf-connecting-ip')||'unknown'})
  if(request.method==='POST'){
    if(request.headers.get('origin')!==url.origin||request.headers.get('content-type')!=='image/jpeg')
      return new Response(null,{status:403})
    const length=Number(request.headers.get('content-length'))
    if(!length||length>1600000)return new Response(null,{status:413})
    if(!(await limit()).success)return new Response(null,{status:429})
    const bytes=new Uint8Array(await request.arrayBuffer())
    if(!fits(bytes,f))
      return new Response(null,{status:400})
    // Never allow a client to overwrite a camera's shared render.
    const id=crypto.randomUUID().replaceAll('-','')
    await env.SHOTS.put('capture/'+id,bytes,{customMetadata:{camera:f.camera}})
    return Response.json({id})
  }
  if(!['GET','HEAD'].includes(request.method))return new Response(null,{status:405})
  if(request.method==='HEAD')return image(null,'metadata')
  if(f.id){
    const shot=await env.SHOTS.get('capture/'+f.id)
    if(shot?.customMetadata?.camera===f.camera)return image(shot.body,'capture')
    await shot?.body.cancel()
  }
  if(!env.BROWSER&&fallback)return fallback()
  // Never accept a caller-supplied revision as a new render cache key.
  const key='render/v2/'+(revision?revision+'/':'')+f.camera
  const hit=await env.SHOTS.get(key)
  if(hit)return image(hit.body,'cache')
  if(!(await limit()).success)return new Response(null,{status:429})
  const bytes=await render(env,f).catch(()=>undefined)
  if(!bytes)return fallback?fallback():new Response(null,{status:503,headers:{'retry-after':'5'}})
  await env.SHOTS.put(key,bytes)
  return image(bytes,'render')
}
