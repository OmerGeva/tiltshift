import {frame} from './snapshot.js'
import {isNight} from '../site/ui/theme.js'
import {regionAt} from '../site/ui/startup.js'
import {mapHeading,mapTitle} from '../site/ui/title.js'
import {description,escape,facts,mapLink,pageLink,script,site} from './search.js'

// Use the same city selection for metadata and for expired captures.
export function describe(url,cities,dynamic=true){
  const q=url.searchParams,id=q.get('place'),view=(q.get('view')||'').split(',').map(Number)
  const camera=view.length===6&&view.every(Number.isFinite)
  const city=camera?regionAt(cities,view):cities.find(c=>c.id===q.get('city'))||
    cities.find(c=>c.places.some(p=>p.id===id))||cities.find(c=>c.id==='new-york')
  const selected=city?.places.find(p=>p.id===id)
  const shot=dynamic&&frame(q)
  let portrait=!shot&&selected?.portrait
  const theme=isNight(q)?'night':'day'
  const shots=city?.places.filter(p=>p.still)||[]
  let place=portrait?selected:shots[0]
  const target=camera?view:selected?.center
  if(!portrait&&target&&city&&shots.length){
    const distance=({center:[x,y]})=>Math.hypot((x-target[0])*city.scale[0],(y-target[1])*city.scale[1])
    place=shots.reduce((a,b)=>distance(a)<=distance(b)?a:b)
  }
  // An older still must never stand in for the updated model. The release
  // already contains both catalog portraits, so production needs no render.
  if(!shot&&place?.stale&&place.portrait)portrait=true
  const revision=place?.revision
  const version=revision?'?v='+revision:''
  const snapshot=shot&&shot.path+(!shot.id&&revision?'&v='+revision:'')
  const title=[selected?.name,city?.name||'World'].filter(Boolean).join(' · ')
  const alt=shot?title+' map view':place?place.name+', '+city.name+' in 3D':'World map'
  const path=shot?snapshot:!place?'/home/earth-'+theme+'-small.webp':portrait?
    '/home/license/portraits/'+city.id+'/'+place.id+'-'+theme+'.webp'+version:
    '/share/'+city.id+'/'+place.id+'-'+theme+'.jpg'+version
  const [width,height]=shot?[shot.width,shot.height]:!place?[1344,1032]:portrait?[720,864]:[1200,630]
  // A city without a pack shows its own view, but has no tags of its own yet.
  const known=!!city&&(camera||!!selected||!q.has('city')||q.get('city')===city.id)
  return {title,alt,path,width,height,revision,city,selected,listed:known&&city.listed!==false,type:!shot&&(portrait||!place)?'image/webp':'image/jpeg'}
}

export function card(url,cities,dynamic=true){
  const {title,alt,path,width,height,type,city,selected,listed}=describe(url,cities,dynamic)
  const q=url.searchParams,link=new URL('/map',url)
  for(const key of ['city','place','view','size','shot','theme','light','labels','local'])
    if(q.has(key))link.searchParams.set(key,q.get(key))
  const tags={type:'website',site_name:'Tiltshift',title,url:link.href,
    image:new URL(path,url).href,'image:type':type,
    'image:width':String(width),'image:height':String(height),'image:alt':alt}
  // Every camera, theme and size of a place counts as one page.
  const search=listed?['<link rel="canonical" href="'+escape(pageLink(city,selected))+'">',
    '<meta name="description" content="'+escape(description(city,selected))+'">',
    script(facts(city,selected,new URL(describe(new URL(mapLink(city,selected)+'&light'),cities,false).path,site).href))]:
    ['<meta name="robots" content="noindex">']
  return ['<title>'+escape(mapTitle(city?.name||'World',selected?.name))+'</title>',...search,...Object.entries(tags).map(([key,value])=>
    '<meta property="og:'+key+'" content="'+escape(value)+'">'),
    '<meta name="twitter:card" content="summary_large_image">'].join('\n')
}

export async function sharePage(request,assets,cities,dynamic=true){
  const url=new URL(request.url)
  // The static page's validator is shared by every query. Never return a
  // 304 for a different place or forward its original content length.
  const page=await assets.fetch(new Request(new URL(url.pathname,url)))
  if(page.status!==200)return page
  const {city,selected}=describe(url,cities,dynamic),headers=new Headers(page.headers)
  for(const key of ['etag','last-modified','content-length','content-encoding','accept-ranges'])headers.delete(key)
  headers.set('cache-control','no-store')
  const html=(await page.text()).replace(/<title>.*?<\/title>|<meta property="og:[^>]*>|<meta name="twitter:card"[^>]*>|<link rel="canonical"[^>]*>|<meta name="description"[^>]*>|<script type="application\/ld\+json">[^]*?<\/script>/g,'')
    .replace(/(<h1 id="heading"[^>]*>).*?(?=<\/h1>)/,(_,tag)=>tag+escape(mapHeading(city?.name||'World',selected?.name)))
  return new Response(request.method==='HEAD'?null:html.replace('<meta charset="utf-8">',tag=>tag+'\n'+card(url,cities,dynamic)),{headers})
}
