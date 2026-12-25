// /buildings/CITY/ID, a readable page for every building. One template, filled
// from the record that the gallery opens. See docs/integration/search.md.
import {download,esc,evidence,grant,notes,rights,zip} from '../site/home/license/record.js'
import {mapTitle} from '../site/ui/title.js'
import {description,escape,facts,mapLink,pageLink,pagePath,script,site} from './search.js'

const path=/^\/buildings\/([a-z0-9-]+)\/([a-z0-9-]+)(\/?)$/
const portrait=(city,p)=>`/home/license/portraits/${city.id}/${p.id}-day.webp`

/** Take the frame from the gallery, so the two always share a header, a footer
 * and styles. Runs once, when the site is built. */
export function shell(html){
  const start=html.indexOf('<main'),end=html.indexOf('</main>')+7,dialog=/<dialog id="sheet"[^]*?<\/dialog>/
  const own=/<title>.*?<\/title>\n?|<meta name="(?:description|twitter:card)"[^>]*>\n?|<meta property="og:[^>]*>\n?|<link rel="canonical"[^>]*>\n?|<link rel="preload" href="[^"]*buildings\.json"[^>]*>\n?/g
  const head=html.slice(0,start).replace(own,'').replace(' aria-current="page"',''),foot=html.slice(end).replace(dialog,'').replace('/home/license/license.js','/home/license/building.js')
  if(start<0||end<start||!dialog.test(html)||!head.includes('<meta charset="utf-8">')||!foot.includes('building.js'))throw Error('The building gallery changed. Update shell in hosting/building.js')
  return {head,foot}
}

export function nearby(city,place,count=8){
  const away=p=>Math.hypot((p.center[0]-place.center[0])*city.scale[0],(p.center[1]-place.center[1])*city.scale[1])
  return city.places.filter(p=>p!==place&&p.record&&p.portrait).map(p=>[away(p),p]).sort((a,b)=>a[0]-b[0]).slice(0,count).map(([,p])=>p)
}

export function render(city,place,r,{head,foot}){
  const url=pageLink(city,place),image=site+portrait(city,place),title=mapTitle(city.name,place.name),name=esc(place.name)
  const file=new URL((r.bundle||r).file,site).href,about=description(city,place)
  const tags={type:'website',site_name:'Tiltshift',title:place.name+' 3D model',description:about,url,image,'image:type':'image/webp',
    'image:width':'720','image:height':'864','image:alt':'3D model of '+place.name}
  const meta=['<title>'+escape(title)+'</title>',`<meta name="description" content="${escape(about)}">`,`<link rel="canonical" href="${url}">`,
    ...Object.entries(tags).map(([key,value])=>`<meta property="og:${key}" content="${escape(value)}">`),
    '<meta name="twitter:card" content="summary_large_image">',script(facts(city,place,image,file))].join('\n')
  const map=escape(mapLink(city,place).slice(site.length)),near=nearby(city,place)
  const shot=(p,alt,lazy)=>`<span class="shot"><img src="${portrait(city,p)}" alt="${alt}" width="720" height="864"${lazy?' loading="lazy" decoding="async"':' fetchpriority="high"'}></span>`
  return head.replace('<meta charset="utf-8">',tag=>tag+'\n'+meta)+`<main id="content">
<article class="building">
  <a class="shot" href="${map}"><img src="${portrait(city,place)}" alt="3D model of ${name}" width="720" height="864" fetchpriority="high"></a>
  <div class="facts">
    <nav class="trail" aria-label="Breadcrumb"><a href="/home/license/">Buildings</a> <span aria-hidden="true">/</span> <a href="/home/license/?city=${city.id}">${esc(city.name)}</a></nav>
    <h1>${name} 3D model</h1>
    <p>A free, open-source 3D model of ${name} under the MIT license, from Tiltshift’s ${esc(city.name)} map.</p>
    <div class="actions"><a class="button" href="${map}">Open in the map</a>${download(r)}</div>
    ${notes(r)}
    <h2>License</h2>
    ${grant(r)}
    ${rights(r,city.id+'/'+place.id)}
    ${zip(r)}
    <h2>Use it on your site</h2>
    <p>The <a class="text" href="/home/sdk/">Web SDK</a> opens a MapLibre map at this building.${r.bundle?'':' The download is a .bkm file, the compact format the SDK reads.'} The <a class="text" href="${esc(r.recipe)}">Python source</a> builds the model.</p>
    <pre tabindex="0" aria-label="JavaScript"><code>import { createMap } from '@tiltshift-maps/sdk'
import release from '@tiltshift-maps/sdk/tiles.json'
import 'maplibre-gl/dist/maplibre-gl.css'

const map = await createMap({
  container: 'map',
  city: '${city.id}',
  place: '${place.id}',
  tiles: \`\${release.url}p/\${release.id}/\`
})</code></pre>
    <h2>Sources</h2>
    ${evidence(r)}
  </div>
</article>
${near.length?`<section class="near" aria-labelledby="near-title">
  <h2 id="near-title">Nearby 3D models</h2>
  <div class="grid">${near.map(p=>`<a class="card" href="${pagePath(city,p)}">${shot(p,'',true)}<b>${esc(p.name)}</b><small>${esc(city.name)}</small></a>`).join('')}</div>
</section>
`:''}</main>`+foot
}

export async function buildingPage(request,assets,cities,frame){
  const url=new URL(request.url),[,cityId,id,slash]=path.exec(url.pathname)||[]
  const city=cities.find(c=>c.id===cityId),place=city?.places.find(p=>p.id===id)
  const missing=()=>new Response('Not found',{status:404,headers:{'x-robots-tag':'noindex'}})
  if(!place?.record||city.listed===false)return missing()
  if(slash)return Response.redirect(new URL(pagePath(city,place),url).href,301)
  const record=await assets.fetch(new Request(new URL(`/home/license/records/${city.id}/${place.id}.json`,url)))
  if(!record.ok)return missing()
  // Keep the rules from _headers, such as noindex on a workers.dev address.
  const headers=new Headers(record.headers)
  for(const key of ['etag','last-modified','content-length','content-encoding','accept-ranges'])headers.delete(key)
  headers.set('content-type','text/html; charset=utf-8')
  headers.set('cache-control','public, max-age=300')
  const html=render(city,place,await record.json(),frame)
  return new Response(request.method==='HEAD'?null:html,{headers})
}
