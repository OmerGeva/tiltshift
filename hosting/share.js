import {isNight} from '../site/ui/theme.js'
import {regionAt} from '../site/ui/startup.js'

const escape=value=>value.replaceAll('&','&amp;').replaceAll('"','&quot;').replaceAll('<','&lt;').replaceAll('>','&gt;')

// Follow the explorer's city selection. A free camera has no exact still.
// Use the closest landmark in the surveyed area without claiming it was selected.
export function card(url,cities){
  const q=url.searchParams,id=q.get('place'),view=(q.get('view')||'').split(',').map(Number)
  const camera=view.length===6&&view.every(Number.isFinite)
  const city=camera?regionAt(cities,view):cities.find(c=>c.id===q.get('city'))||
    cities.find(c=>c.places.some(p=>p.id===id))||cities.find(c=>c.id==='new-york')
  const selected=city?.places.find(p=>p.id===id)
  const portrait=selected?.portrait
  const theme=isNight(q)?'night':'day'
  const shots=city?.places.filter(p=>p.still)||[]
  let place=portrait?selected:shots[0]
  const target=camera?view:selected?.center
  if(!portrait&&target&&city&&shots.length){
    const distance=({center:[x,y]})=>Math.hypot((x-target[0])*city.scale[0],(y-target[1])*city.scale[1])
    place=shots.reduce((a,b)=>distance(a)<=distance(b)?a:b)
  }
  const title=[selected?.name,city?.name||'World','Tiltshift'].filter(Boolean).join(' · ')
  const alt=place?place.name+', '+city.name+' in 3D':'World map'
  const path=!place?'/home/earth-'+theme+'-small.webp':portrait?
    '/home/license/portraits/'+city.id+'/'+place.id+'-'+theme+'.webp':
    '/share/'+city.id+'/'+place.id+'-'+theme+'.jpg'
  const canonical=new URL('/map',url)
  for(const key of ['city','place','view','theme','light','labels','local'])
    if(q.has(key))canonical.searchParams.set(key,q.get(key))
  const tags={type:'website',site_name:'Tiltshift',title,url:canonical.href,
    image:new URL(path,url).href,'image:type':portrait||!place?'image/webp':'image/jpeg',
    'image:width':!place?'1344':portrait?'720':'1200','image:height':!place?'1032':portrait?'864':'630','image:alt':alt}
  return ['<title>'+escape(title)+'</title>',...Object.entries(tags).map(([key,value])=>
    '<meta property="og:'+key+'" content="'+escape(value)+'">'),
    '<meta name="twitter:card" content="summary_large_image">'].join('\n')
}

export async function sharePage(request,assets,cities){
  const url=new URL(request.url)
  // The static page's validator is shared by every query. Never return a
  // 304 for a different place or forward its original content length.
  const page=await assets.fetch(new Request(new URL(url.pathname,url)))
  if(page.status!==200)return page
  const headers=new Headers(page.headers)
  for(const key of ['etag','last-modified','content-length','content-encoding','accept-ranges'])headers.delete(key)
  headers.set('cache-control','no-store')
  const html=(await page.text()).replace(/<title>.*?<\/title>|<meta property="og:[^>]*>|<meta name="twitter:card"[^>]*>|<link rel="canonical"[^>]*>/g,'')
  return new Response(request.method==='HEAD'?null:html.replace('<meta charset="utf-8">',tag=>tag+'\n'+card(url,cities)),{headers})
}
