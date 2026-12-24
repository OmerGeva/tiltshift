// Land color for the whole world, one tile at a time. A tile is drawn from
// ESA's public files on its first visit and kept in R2 from then on, so there
// is no world build to run or upload. No place needs its own setup.
import {Source,png,MIN,MAX,SIZE} from './tile.js'
import {hasCover} from '../../src/cover-index.ts'
import grid from './grid.json' with {type:'json'}
import credits from './credits.txt'

// Change the last part whenever the drawing changes. Tiles are immutable.
const PREFIX='cover/world-2021-v200/1/'
const forever='public, max-age=31536000, immutable'
const index={version:2,tileSize:SIZE,minzoom:MIN,maxzoom:MAX,grid,
  attribution:'© ESA WorldCover project 2021 / Contains modified Copernicus Sentinel data (2021) processed by ESA WorldCover consortium',
  license:'https://creativecommons.org/licenses/by/4.0/',changes:'credits.txt',source:'https://doi.org/10.5281/zenodo.7254221'}
const source=new Source(grid)
let us

const answer=(body,type,cache,status=200)=>new Response(body,{status,headers:{
  'content-type':type,'cache-control':cache,'access-control-allow-origin':'*','x-content-type-options':'nosniff'}})
const refuse=(status,text)=>answer(text,'text/plain; charset=utf-8','no-store',status)

export function parse(path){
  const found=/^\/(\d{1,2})\/(\d{1,4})\/(\d{1,4})\.png$/.exec(path)
  if(!found)return
  const [z,x,y]=found.slice(1).map(Number)
  if(z>=MIN&&z<=MAX&&x<2**z&&y<2**z&&path===`/${z}/${x}/${y}.png`)return {z,x,y}
}

/** US tiles are cut at the national border. Reuse one only when all of its
 * neighbors exist too. Draw the others whole, with both sides of the border. */
export function inside(rows,{z,x,y}){
  if(!rows)return false
  for(let j=-1;j<2;j++)for(let i=-1;i<2;i++)
    if(!hasCover(rows,{z,x:(x+i+2**z)%2**z,y:y+j}))return false
  return true
}
async function fromUS(env,tile){
  if(!env.US_ROOT)return
  try{
    // Only the finished index is shared. See Source.header.
    if(!us){
      const index=await fetch(env.US_ROOT+'index.json')
      if(!index.ok)throw Error('No US index')
      us=await index.json()
    }
    if(!inside(us,tile))return
    const response=await fetch(env.US_ROOT+`${tile.z}/${tile.x}/${tile.y}.png`)
    if(response.ok)return response
    await response.body?.cancel()
  }catch(error){console.warn('US tile unavailable',error)}
}

async function draw(tile,key,request,env,ctx){
  const ready=await fromUS(env,tile)
  if(ready)return answer(ready.body,'image/png',forever)
  const saved=await env.TILES.get(key)
  if(saved)return answer(saved.body,'image/png',forever)
  // Only new tiles count. Looking around places others have seen is free.
  const {success}=await env.LIMIT.limit({key:request.headers.get('cf-connecting-ip')??'local'})
  if(!success){
    const busy=refuse(429,'Too many new tiles')
    busy.headers.set('retry-after','60')
    return busy
  }
  const image=await png(await source.tile(tile.z,tile.x,tile.y))
  ctx.waitUntil(env.TILES.put(key,image,{httpMetadata:{contentType:'image/png',cacheControl:forever}}))
  return answer(image,'image/png',forever)
}

export default {
  async fetch(request,env,ctx){
    if(request.method!=='GET')return refuse(405,'Use GET')
    const {pathname}=new URL(request.url)
    if(pathname==='/index.json')return answer(JSON.stringify(index),'application/json','public, max-age=300')
    if(pathname==='/credits.txt')return answer(credits,'text/plain; charset=utf-8','public, max-age=300')
    // The ground texture of a detailed city still comes from the compiler.
    if(env.US_ROOT&&/^\/cities(\/[a-z0-9-]+\.png|\.json)$/.test(pathname)){
      const {status,body,headers}=await fetch(env.US_ROOT+pathname.slice(1))
      return answer(body,headers.get('content-type'),status===200?headers.get('cache-control')??'no-cache':'no-store',status)
    }
    const tile=parse(pathname)
    if(!tile||!hasCover(index,tile))return refuse(404,'Not found')
    const cache=caches.default,id=new Request(new URL(pathname,request.url))
    const hit=await cache.match(id)
    if(hit)return hit
    try{
      const response=await draw(tile,PREFIX+pathname.slice(1),request,env,ctx)
      if(response.status===200)ctx.waitUntil(cache.put(id,response.clone()))
      return response
    }catch(error){
      // Never keep a tile with a missing piece. The next request tries again.
      console.error(error)
      return refuse(502,'Land cover source unavailable')
    }
  }
}
