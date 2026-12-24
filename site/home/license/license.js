// A gallery built for a long list. Cards arrive in batches while scrolling,
// pictures load as they come near and each record loads when it is opened.
const $=id=>document.getElementById(id)
const root=document.documentElement,theme=()=>root.classList.contains('night')?'night':'day'
const esc=s=>String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/"/g,'&quot;')
const places={us:'United States','new-york':'New York',boston:'Boston','san-francisco':'San Francisco','washington-dc':'Washington, DC'}
const name=city=>places[city]||city.replace(/(^|-)(.)/g,(_,a,b)=>(a&&' ')+b.toUpperCase())
const plain=s=>s.normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase()
const portrait=b=>`/home/license/portraits/${b.city}/${b.id}-${theme()}.webp`

const paint=()=>{
  $('theme').setAttribute('aria-checked',theme()==='night')
  document.querySelector('meta[name=theme-color]').content=theme()==='night'?'#20283c':'#f4f1ed'
  for(const image of document.querySelectorAll('.shot img'))image.src=image.getAttribute('src').replace(/-(day|night)\.webp$/,`-${theme()}.webp`)
}
$('theme').onclick=()=>{
  root.classList.toggle('night')
  try{localStorage.setItem('bk-theme',theme())}catch{}
  paint()
}
paint()
const scrolled=()=>root.classList.toggle('scrolled',scrollY>12)
addEventListener('scroll',scrolled,{passive:true});scrolled()

const load=path=>fetch(path).then(r=>{if(!r.ok)throw Error(path+' returned '+r.status);return r.json()})
const [buildings,datasets]=await Promise.all([load('/home/license/buildings.json'),load('/home/license/datasets.json')])
for(const b of buildings)b.text=plain(b.name+' '+b.find)
for(const d of datasets)d.text=plain([d.name,d.by,d.use,d.license,name(d.city)].join(' '))

const query=new URLSearchParams(location.search)
const views=['buildings','data','software']
// The growing gallery would push a direct link to the credit off screen.
const credit=hash=>hash==='#land-cover'||hash==='#globe'
const initialView=credit(location.hash)?'software':'buildings'
let view=views.includes(query.get('view'))?query.get('view'):initialView,city=query.get('city')||'',found=[],drawn=0
$('search').value=query.get('q')||''

const card=b=>`<a class="card" href="/map?city=${esc(b.city)}&amp;place=${esc(b.id)}" data-key="${esc(b.city+'/'+b.id)}"><span class="shot"><img src="${esc(portrait(b))}" alt="" width="800" height="960" loading="lazy" decoding="async"></span><b>${esc(b.name)}</b><small>${esc(name(b.city))}</small></a>`
const row=d=>`<tr><th scope="row"><a href="${esc(d.url)}">${esc(d.name)}</a></th><td>${esc(d.by)}</td><td>${esc(d.use)}</td><td><a href="${esc(d.terms)}">${esc(d.license)}</a><small>${esc(d.allows)}</small></td></tr>`
function more(){
  if(view==='software'||drawn>=found.length)return
  const next=found.slice(drawn,drawn+60)
  const target=view==='buildings'?$('buildings'):$('data').querySelector('tbody')
  target.insertAdjacentHTML('beforeend',next.map(view==='buildings'?card:row).join(''))
  drawn+=next.length
}
function update(){
  const words=plain($('search').value).split(/\s+/).filter(Boolean)
  const all=view==='buildings'?buildings:view==='data'?datasets:[]
  const matched=all.filter(x=>words.every(w=>x.text.includes(w)))
  const tally={}
  for(const x of matched)tally[x.city]=(tally[x.city]||0)+1
  const known=[...new Set(all.map(x=>x.city))]
  if(city&&!known.includes(city))city=''
  $('cities').innerHTML=view==='software'?'':['',...known].map(c=>`<button type="button" data-city="${esc(c)}" aria-pressed="${c===city}">${c?esc(name(c)):'All cities'}</button>`).join('')
  found=city?matched.filter(x=>x.city===city||x.city==='us'&&city!=='world'):matched
  // An exact start of the name belongs at the top.
  if(words.length)found.sort((a,b)=>plain(b.name).startsWith(words[0])-plain(a.name).startsWith(words[0]))
  drawn=0
  $('buildings').innerHTML=$('data').querySelector('tbody').innerHTML=''
  for(const v of views)$(v).hidden=v!==view
  for(const b of document.querySelectorAll('[data-view]'))b.setAttribute('aria-pressed',b.dataset.view===view)
  const unit=view==='data'?'dataset':'building',n=found.length
  $('count').textContent=view==='software'?'':`${n.toLocaleString('en-US')} ${unit}${n===1?'':'s'}`
  $('data').hidden=view!=='data'||!n
  $('none').hidden=view==='software'||n>0
  $('none').firstElementChild.textContent=`No ${unit}s match “${$('search').value.trim()}”`
  $('search').placeholder=view==='data'?'Search map data':'Search buildings'
  more()
  const url=new URL(location)
  for(const [key,value] of [['q',$('search').value.trim()],['city',city],['view',view==='buildings'?'':view]])value?url.searchParams.set(key,value):url.searchParams.delete(key)
  history.replaceState(null,'',url)
}
const show=next=>{view=next;update()}
$('search').oninput=()=>{if(view==='software')view='buildings';update()}
$('cities').onclick=e=>{const b=e.target.closest('button');if(b){city=b.dataset.city;update();$('cities').querySelector('[aria-pressed=true]').focus()}}
for(const b of document.querySelectorAll('[data-view]'))b.onclick=()=>show(b.dataset.view)
document.querySelector('[data-go]').onclick=()=>{show('data');$('desk').scrollIntoView()}
$('clear').onclick=()=>{$('search').value='';city='';update();$('search').focus()}
addEventListener('keydown',e=>{if(e.key==='/'&&!e.metaKey&&!e.ctrlKey&&!/INPUT|TEXTAREA/.test(document.activeElement.tagName)&&!$('sheet').open){e.preventDefault();$('search').focus()}})
new IntersectionObserver(([e])=>{if(e.isIntersecting)more()},{rootMargin:'900px'}).observe($('more'))

const sheet=$('sheet')
const size=n=>n<1e6?Math.round(n/1000)+' KB':(n/1e6).toFixed(1)+' MB'
async function open(key){
  const b=buildings.find(x=>x.city+'/'+x.id===key)
  if(!b)return
  const r=await load(`/home/license/records/${key}.json`)
  const map='/map?'+new URLSearchParams({city:b.city,place:b.id,...theme()==='night'?{theme:'night'}:{light:''}})
  const about=[name(b.city),r.built&&'Built '+r.built,r.height+' m tall'].filter(Boolean).join(' · ')
  const download=r.bundle||r
  const include=r.bundle?'MIT notice and survey credits':'MIT notice'
  $('record').innerHTML=`<div class="shot"><img src="${esc(portrait(b))}" alt="${esc(b.name)}" width="800" height="960"></div>
  <div class="facts">
    <button type="button" class="close" aria-label="Close"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="m6 6 12 12M18 6 6 18"/></svg></button>
    <h2 id="sheet-name">${esc(b.name)}</h2><p>${esc(about)}</p>
    <dl class="grant"><div><dt>Tiltshift’s work</dt><dd>MIT</dd></div><div><dt>Commercial use</dt><dd>Allowed under MIT</dd></div><div><dt>Include</dt><dd>${include}</dd></div></dl>
    <p>Data licenses apply separately. Tiltshift cannot grant rights in third-party designs, artwork or trademarks.</p>
    <div class="actions"><a class="button" href="${esc(map)}">Open in the map</a><a class="button quiet" href="${esc(download.file)}" download>Download${r.bundle?" ZIP":""}, ${size(download.bytes)}</a></div>
    ${r.bundle?`<p>The ZIP includes both levels of detail, the source record and credits for data adapted from <a class="text" href="https://opendata.dc.gov/">Open Data DC</a> under <a class="text" href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>. Keep the credits and indicate any changes.</p><h3>Model notes</h3><p>${esc(r.description)}</p>`:''}
    <h3>Public records behind it</h3>
    <ul>${r.data.map(d=>`<li><a href="${esc(d.url)}">${esc(d.name)}</a>, ${esc(d.by)}<small>${esc(d.use.replace(/\.$/,""))}. <a href="${esc(d.terms)}">${esc(d.license)}</a>.${d.records.map(([t,u])=>` <a href="${esc(u)}">${esc(t)}</a>`).join('')}</small></li>`).join('')}</ul>
    ${r.reading.length?`<h3>Research</h3><ul class="reading">${r.reading.map(([t,u])=>`<li><a href="${esc(u)}">${esc(t)}</a></li>`).join('')}</ul>`:''}
    <h3>Verified build</h3>
    <ul><li>Rebuilt from its <a href="${esc(r.recipe)}">source code</a> on ${new Date(r.checked+'T12:00Z').toLocaleDateString('en-US',{month:'long',day:'numeric',year:'numeric'})}. The result was identical to the published model.<code>SHA-256 ${esc(r.sha256)}</code>${r.bundle?`<code>ZIP SHA-256 ${esc(r.bundle.sha256)}</code>`:''}</li></ul>
  </div>`
  if(!sheet.open)sheet.showModal()
  history.replaceState(null,'','#'+key)
}
const attempt=key=>open(key).catch(error=>{console.error(error);$('said').textContent='That building could not be loaded. Try again.'})
$('buildings').onclick=e=>{const b=e.target.closest('.card');if(b&&!e.metaKey&&!e.ctrlKey&&!e.shiftKey&&!e.altKey){e.preventDefault();attempt(b.dataset.key)}}
sheet.onclick=e=>{if(e.target===sheet||e.target.closest('.close'))sheet.close()}
sheet.onclose=()=>history.replaceState(null,'',location.pathname+location.search)
addEventListener('hashchange',()=>attempt(location.hash.slice(1)))
const start=location.hash.slice(1)
update()
if(credit(location.hash)){
  // The web font can reflow the table after the browser follows the fragment.
  await new Promise(requestAnimationFrame)
  await document.fonts.ready
  if(location.hash==='#'+start)$(start).scrollIntoView({behavior:'instant'})
}else if(start)attempt(start)
