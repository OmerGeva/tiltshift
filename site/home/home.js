import {aim,createPlanet,locate,openingView} from '/home/planet.js'

const $=id=>document.getElementById(id)
const root=document.documentElement
const theme=()=>root.classList.contains('night')?'night':'day'
const maps=[]
let redraw=()=>{}

// One switch lights the page, the stills and every live scene together.
function paintTheme(){
  const night=theme()==='night'
  $('theme').setAttribute('aria-checked',night)
  document.querySelector('meta[name=theme-color]').content=night?'#050917':'#99c9f2'
  document.querySelectorAll('[data-map],.gallery a').forEach(a=>{
    const url=new URL(a.href)
    if(night){url.searchParams.delete('light');url.searchParams.set('theme','night')}
    else{url.searchParams.delete('theme');url.searchParams.set('light','')}
    a.href=url.href
  })
  if(night&&!root.classList.contains('early'))for(const day of document.querySelectorAll('.gallery img:only-of-type')){
    const dark=day.cloneNode()
    dark.className='dark'
    dark.src=day.getAttribute('src').replace('-day','-night')
    day.after(dark)
  }
}
function setTheme(next){
  root.classList.toggle('night',next==='night')
  try{localStorage.setItem('bk-theme',next)}catch{}
  paintTheme()
  for(const map of maps)map.setTheme(next)
  if(poster)showPoster()
  else if(requested)loadOpening()
  lightPlanet()
  redraw()
}
paintTheme()
$('theme').onpointerenter=()=>planet?.load(theme()==='night'?'day':'night').catch(()=>{})
$('theme').onclick=()=>setTheme(theme()==='night'?'day':'night')

// Lazy images within several screens still compete with the first city.
// Wake them on the first scroll, or at once on a tall display.
function showStills(){
  if(!root.classList.contains('early'))return
  root.classList.remove('early')
  paintTheme()
}
const scrolled=()=>{if(root.classList.toggle('scrolled',scrollY>12))showStills()}
addEventListener('scroll',scrolled,{passive:true})
scrolled()
nearby('gallery',showStills,'160px')

$('copy-prompt').onclick=async()=>{
  const prompt=$('model-prompt'),label=$('copy-prompt').querySelector('span')
  try{
    await navigator.clipboard.writeText(prompt.textContent)
    label.textContent='Copied!'
    setTimeout(()=>{label.textContent='Copy prompt'},1800)
  }catch{
    prompt.closest('details').open=true
    getSelection().selectAllChildren(prompt)
  }
}

for(const button of document.querySelectorAll('[data-copy]'))button.onclick=async()=>{
  const code=button.previousElementSibling
  try{
    await navigator.clipboard.writeText(code.textContent)
    $('said').textContent='Copied'
    const icon=button.innerHTML
    button.innerHTML='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="m5 12.5 4.5 4.5L19 7.5"/></svg>'
    button.disabled=true
    setTimeout(()=>{button.innerHTML=icon;button.disabled=false;$('said').textContent=''},1600)
  }catch{getSelection().selectAllChildren(code)}
}

// Let a plain wheel scroll the page. The renderer still gets a pinch or a
// modified wheel, and touch leaves vertical swipes to the page in CSS.
const mac=/Mac|iPhone|iPad/.test(navigator.platform)
let hintTimer
function embed(TiltshiftMap,node,options,hint){
  node.addEventListener('wheel',e=>{
    if(e.ctrlKey||e.metaKey)return
    e.stopPropagation()
    if(!hint||Math.abs(e.deltaY)<2)return
    hint.textContent='Hold '+(mac?'⌘':'Ctrl')+' and scroll to zoom'
    hint.classList.add('on')
    clearTimeout(hintTimer)
    hintTimer=setTimeout(()=>hint.classList.remove('on'),900)
  },{capture:true,passive:true})
  const map=new TiltshiftMap({container:node,theme:theme(),...options})
  map.on('error',e=>console.error(e))
  maps.push(map)
  return map
}

const cities={
  'new-york':{name:'New York',at:[-73.99,40.74]},
  boston:{name:'Boston',at:[-71.1,42.35]},
  'san-francisco':{name:'San Francisco',at:[-122.4,37.79]},
  austin:{name:'Austin',at:[-97.74035,30.27467]},
  'washington-dc':{name:'Washington, DC',at:[-77.01,38.89]}
}
let tour=[
  ['new-york','flatiron','Flatiron Building'],
  ['new-york','chrysler','Chrysler Building'],
  ['new-york','oculus','The Oculus'],
  ['boston','fenway-park','Fenway Park'],
  ['san-francisco',null,'Financial District'],
  ['austin','texas-state-capitol','Texas State Capitol'],
  ['washington-dc','us-capitol','United States Capitol'],
  ['new-york','empire-state','Empire State Building']
]
// The Financial District stop is a neighborhood view.
const downtown={center:[-122.4009,37.7937],zoom:16.05,pitch:58,bearing:-32,altitude:20}
const still=matchMedia('(prefers-reduced-motion:reduce)').matches
const heroNode=$('hero'),stage=$('stage')
let stop=0,turn=0
// The release pairs the city and menu at the same immutable URL used on
// /map. Start the manifest and elevation alongside the renderer.
// Let the SDK request the road overview after the shared manifest, so
// the first frame and an immediate tap into /map get the connection first.
// A missing copy falls back to that file's original URL on the tile host.
function openingFiles(){
  if(!planet||typeof __SCENE__==='undefined')return
  const {root,files}=__SCENE__,request=new AbortController()
  const cancel=()=>request.abort()
  const load=async(name,url)=>{
    const response=await fetch(url,{signal:request.signal})
    if(!response.ok)return
    if(name!=='city.json')return response
    const {city}=await response.json()
    if(city?.id==='new-york'&&city.version===1)return Response.json(city)
  }
  return new Map(Object.entries(files).filter(([name])=>name!=='overview.bka').map(([name,url])=>{
    const response=load(name,url).catch(()=>undefined)
    return [root+name,signal=>{
      if(signal.aborted)cancel()
      else signal.addEventListener('abort',cancel,{once:true})
      return response
    }]
  }))
}
let hero,poster,cityReady=false
let requested,picture,watchMove
const openingPose=()=>openingView(stage.clientWidth,stage.clientHeight)
// Download a single crop in the active theme. Decode offscreen so a
// slow response or a theme change cannot replace a good frame with a blank.
function loadOpening(){
  if(still||!planet||poster)return
  const width=stage.clientWidth*410<=stage.clientHeight*440?440:790
  const src='/home/opening-'+theme()+'-'+width+'.webp'
  if(requested?.getAttribute('src')===src)return
  const image=requested=new Image()
  image.id='opening'
  image.alt=''
  image.fetchPriority='high'
  image.src=src
  image.decode().then(()=>{
    if(requested!==image||poster||opened&&!picture)return
    if(picture)picture.replaceWith(image)
    else stage.prepend(image)
    picture=image
    if(landing)land()
  },()=>{}) // A missing still leaves the normal live entrance intact.
}

// Free the connection before a same-tab trip to the explorer. WebKit can
// otherwise cancel outgoing tiles as network failures before pagehide.
// Resume on Back, or if something prevents the navigation altogether.
window.addEventListener('click',event=>{
  if(event.defaultPrevented||event.button||event.metaKey||event.ctrlKey||event.shiftKey||event.altKey)return
  const link=event.target.closest?.('a')
  if(!link||link.origin!==location.origin||link.pathname!=='/map'||link.target||link.hasAttribute('download'))return
  const pause=new AbortController(),resume=()=>pause.abort()
  hero?.source?.pauseDownloads?.(pause.signal)
  window.addEventListener('pageshow',resume,{once:true,signal:pause.signal})
  setTimeout(resume,1500)
})
async function sceneRenderer(){
  if(typeof __SCENE__!=='undefined'){
    // Load the same two modules as /map in parallel. Neither starts
    // MapLibre. Keep the standalone entry for a mixed or older release.
    const link=document.createElement('link')
    link.rel='modulepreload'
    link.href='/instant/chunk.js'
    document.head.append(link)
    const preview=await import('/instant/instant.js').catch(()=>{})
    if(preview?.TiltshiftMap)return preview
  }
  return import('/tiltshift.js')
}
async function startHero(){
  const initialFiles=openingFiles()
  loadOpening()
  const {TiltshiftMap}=await sceneRenderer()
  hero=embed(TiltshiftMap,$('hero-map'),{city:'new-york',place:'flatiron',labels:true,initialFiles,
    ...still?{}:openingPose()},$('hint'))

  // The credit line wraps as the city or viewport changes.
  const credits=$('hero-map').querySelector(':scope > div > div:last-child')
  if(credits)new ResizeObserver(()=>{
    stage.style.setProperty('--credit-height',credits.offsetHeight+'px')
  }).observe(credits)
  await hero.ready
  // The overview has roads but no buildings. Keep it behind the still.
  if(!still)alignOpening()
  const stats=await hero.whenIdle()
  if(!stats.groundTiles||!stats.frames)throw Error('Could not draw the first city')
  cityReady=true
  if(landing)land()
}

// A resize can change the opening zoom. Only a real move cancels the tour.
function alignOpening(){
  watchMove?.()
  const pose=openingPose()
  if(hero.getView().zoom!==pose.zoom)hero.jumpTo(pose)
  watchMove=hero.on('move',()=>{
    watchMove()
    watchMove=undefined
    if(hero.getStats().groundTiles)clearOpening()
  })
}
function clearOpening(){
  requested=undefined
  picture?.remove()
  picture=undefined
}

const spot=city=>{
  const [lon,lat]=cities[city].at
  $('spot').textContent=`${Math.abs(lat).toFixed(2)}° N\u2002${Math.abs(lon).toFixed(2)}° W`
}
spot('new-york')

function showPoster(){
  const [,place,name]=tour[stop]
  poster.alt=name
  poster.src='/home/stills/'+place+'-'+theme()+'.webp'
}

async function visit(step){
  stop=(stop+step+tour.length)%tour.length
  const [city,place,name]=tour[stop],mine=++turn
  land()
  $('place').textContent=name
  $('city').textContent=cities[city].name
  spot(city)
  face(city)
  document.querySelector('[data-map]').href='/map?'+new URLSearchParams({city,...place?{place}:{},...theme()==='night'?{theme:'night'}:{light:''}})
  if(poster){showPoster();return}
  try{
    await scene
    if(poster||mine!==turn)return
    if(hero.city!==city)await hero.setCity(city,place?{place}:downtown)
    else if(place)hero.show(place,{duration:2200})
    else hero.flyTo(downtown,{duration:2200})
  }catch(error){if(mine===turn)console.error(error)}
}
$('next').onclick=()=>visit(1)
$('prev').onclick=()=>visit(-1)

// Opening shot. The globe approaches, a beacon lights New York and the box
// opens on the ground there. Later city changes turn the globe.
// Give the heading and links a chance to paint before WebGL starts.
// The theme switch can already change the page while the driver starts.
let planet
if(!performance.getEntriesByName('first-contentful-paint').length)
  await new Promise(resolve=>requestAnimationFrame(()=>requestAnimationFrame(resolve)))
planet=createPlanet($('planet'),{theme:theme()},()=>wake())
const ease=t=>t<.5?4*t*t*t:1-(2-2*t)**3/2
const settle=t=>1-(1-t)**4
const blend=(a,b,t)=>a+(b-a)*t
let layout,view,route,began=0,landed=still,landing=false,opened=false
let covered=false,placed=false
let shown=+(theme()==='night'),lighting,visible=true,frame=0,last=0

function measure(){
  // Offsets ignore the opening transform.
  const w=heroNode.clientWidth,phone=w<1100
  const box={x:stage.offsetLeft,y:stage.offsetTop,w:stage.offsetWidth,h:stage.offsetHeight}
  const radius=phone?Math.max(560,w*.95):Math.max(780,w*.71)
  const top=box.y-(phone?122:78)
  const beacon=phone?[box.x+box.w*.2,box.y-46]:[box.x*.56,box.y+box.h*.52]
  const text=document.querySelector('.copy')
  layout={w,phone,box,beacon,
    near:{x:w/2,y:top+radius,radius},
    far:{x:w/2,y:text.offsetTop+text.offsetHeight+Math.min(w*.36,290),radius:Math.min(w*.31,230)}}
  stage.style.setProperty('--from-x',beacon[0]-box.x-box.w/2+'px')
  stage.style.setProperty('--from-y',beacon[1]-box.y-box.h/2+'px')
  if(requested){
    loadOpening()
    if(watchMove&&!turn)alignOpening()
  }
  placed=false
  planet?.resize()
}
const aimed=city=>aim(cities[city].at,layout.beacon,layout.near)
let current='new-york'
function face(city){
  if(city===current)return
  placed=false
  route={from:{lat:view.lat,lon:view.lon},to:aimed(city),start:performance.now(),marker:cities[current].at}
  current=city
  if(still)route.start=-1e9
  wake()
}
function drawBeam([x,y]){
  const {box,phone}=layout
  // Meet the box where its rounded corners begin.
  const [a,b]=phone?[[box.x+25,box.y],[box.x+box.w-25,box.y]]:[[box.x,box.y+25],[box.x,box.y+box.h-25]]
  // Leave the dial clear so its ring reads as an instrument.
  const from=([px,py])=>{const d=Math.hypot(px-x,py-y)||1;return [x+(px-x)/d*19,y+(py-y)/d*19]}
  $('cone').setAttribute('d',`M${x} ${y}L${a}L${b}Z`)
  $('rays').setAttribute('d',`M${from(a)}L${a}M${from(b)}L${b}`)
  const [one,two]=$('pulse').children
  one.setAttribute('d',`M${from(a)}L${a}`);two.setAttribute('d',`M${from(b)}L${b}`)
  const end=phone?[x,box.y]:[box.x,y]
  for(const id of ['ray','line'])for(const [k,v] of [['x1',x],['y1',y],['x2',end[0]],['y2',end[1]]])$(id).setAttribute(k,v)
}
async function land(){
  if(opened)return
  landing=true
  if(!picture&&!cityReady)return
  opened=true
  placed=false
  root.classList.remove('wait')
  wake()
  // Only the visible entrance can cover the globe. Measuring the hidden
  // box can also change its transform before anything is on screen.
  await transitions(stage)
  covered=true
  await scene
  requested=undefined
  if(picture&&hero){
    picture.classList.add('ready')
    await transitions(hero.canvas)
  }
  clearOpening()
  if(watchMove){
    watchMove()
    watchMove=undefined
    if(!turn)hero.show('flatiron',{duration:2800})
  }
}
function transitions(node){
  return Promise.allSettled(node.getAnimations().map(animation=>animation.finished))
}
function render(now){
  frame=0
  if(!visible)return
  const moving=!landed||route||lighting
  // Slow clouds and stars need half the display rate at most.
  if(!still&&!moving&&now-last<32){wake();return}
  last=now
  const goal=aimed(current)
  if(!landed){
    const t=began?Math.min(1,(now-began)/3000):0,k=ease(t)
    view={x:blend(layout.far.x,layout.near.x,k),y:blend(layout.far.y,layout.near.y,k),
      radius:layout.far.radius*(layout.near.radius/layout.far.radius)**k,
      lat:blend(.32,goal.lat,k),lon:goal.lon-1.5*(1-settle(t))}
    planet?.reveal(Math.min(1,began?(now-began)/500:0))
    if(t>.72)land()
    if(t===1)landed=true
  }else{
    view={...layout.near,...goal}
    if(route){
      const t=Math.min(1,(now-route.start)/1700),k=ease(t)
      view.lat=blend(route.from.lat,route.to.lat,k);view.lon=blend(route.from.lon,route.to.lon,k)
      if(t===1)route=undefined
    }
    planet?.reveal(1)
  }
  if(lighting){
    const t=Math.min(1,(now-lighting.start)/850)
    shown=blend(lighting.from,lighting.to,ease(t))
    if(t===1)lighting=undefined
  }
  planet?.set(view);planet?.light(shown)
  planet?.draw(still?40:now/1000+40,opened&&covered?layout.box:undefined)
  if(!still||moving)wake()
  // Clouds and lighting keep changing after the beam has stopped moving.
  if(placed&&landed&&!route)return
  placed=landed&&!route&&!!began
  // Follow the city itself. During a long turn the marker rides the planet.
  const [x,y,front]=locate(cities[current].at,view),beacon=$('beacon')
  beacon.style.transform=`translate(${x}px,${y}px)`
  const away=Math.hypot(x-layout.beacon[0],y-layout.beacon[1])
  beacon.classList.toggle('off',!began||front<.1||!landed&&!opened)
  $('beam').style.opacity=opened&&route&&away>140?0:''
  drawBeam([x,y])
}
function wake(){if(!frame&&visible)frame=requestAnimationFrame(render)}
function lightPlanet(){
  if(!planet)return
  const next=theme()
  planet.load(next).catch(()=>{}).then(()=>{
    if(next!==theme())return
    lighting={from:shown,to:+(next==='night'),start:still?-1e9:performance.now()}
    wake()
  })
}
measure()
new ResizeObserver(()=>{measure();wake()}).observe(heroNode)
new IntersectionObserver(([entry])=>{visible=entry.isIntersecting;wake()}).observe(heroNode)
// Give the small globe the first turn on the connection. A stalled image
// must not hold up the city. Without a staged scene the renderer has to
// load before the downloads can start, so request it on the first frame.
wake()
let startCity
const scene=new Promise(resolve=>{
  startCity=resolve
  if(typeof __SCENE__==='undefined')requestAnimationFrame(resolve)
  else setTimeout(resolve,1200)
}).then(startHero).catch(unavailable)
function begin(){
  if(!began){began=performance.now();wake();startCity()}
}
if(planet)planet.load(theme(),scene).catch(()=>{}).then(begin)
else{landed=true;begin();land()}
// A slow image must never keep the map closed.
setTimeout(()=>{begin();if(!opened)setTimeout(land,2600)},3500)
if(still)land()
async function unavailable(error){
  console.warn('City preview unavailable',error)
  // Some in-app browsers lack WebGL 2 or block the decoder worker.
  // Keep the tour usable with the day and night views from the gallery.
  watchMove?.()
  watchMove=undefined
  if(hero){maps.splice(maps.indexOf(hero),1);hero.destroy();hero=undefined}
  tour=tour.filter(([,place])=>document.querySelector('.gallery img[src="/home/stills/'+place+'-day.webp"]'))
  poster=new Image()
  $('hero-map').replaceChildren(poster)
  visit(0)
  await poster.decode().catch(()=>{})
  cityReady=true
  land()
}

// Neither an example nor one of its imports should block the first frame.
function nearby(section,load,rootMargin='800px'){
  const observer=new IntersectionObserver(entries=>{
    if(!entries.some(e=>e.isIntersecting))return
    observer.disconnect()
    load()
  },{rootMargin})
  observer.observe($(section))
}
nearby('code',()=>import('/home/sdk/playground.js').then(({playground})=>{
  playground({theme,setTheme,onReady:layer=>maps.push(layer)})
}).catch(()=>{$('map-status').textContent='Map unavailable.'}))

// Each example is a recipe from the repository. The pictures show what the
// build tool drew with the parts up to that step. See tests/website/make.mjs.
const words=/(#.*)|("[^"]*")|\b(for|in|if|else|def|return)\b|\b([a-z_]\w*)(?=\()/g
const paint=text=>text.replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(words,(all,note,string,word,call)=>
  string?`<s>${string}</s>`:word?`<i>${word}</i>`:call?`<u>${call}</u>`:all)
nearby('extend',()=>fetch('/home/make/examples.json').then(r=>r.ok?r.json():Promise.reject(Error('examples'))).then(examples=>{
  const list=$('examples'),steps=$('steps'),build=$('build')
  let shown=examples[0],chosen=0,timer
  const key=()=>`${shown.id}/${chosen+1}-${theme()}`
  const picture=name=>{
    let image=build.querySelector(`[data-key="${name}"]`)
    if(!image){
      image=new Image(1140,1140)
      image.dataset.key=name
      image.alt=''
      image.src=`/home/make/${name}.webp`
      build.append(image)
    }
    return image
  }
  const pick=n=>{
    chosen=n
    ;[...steps.children].forEach((b,i)=>b.setAttribute('aria-pressed',i===n))
    const name=key(),image=picture(name)
    image.decode().catch(()=>{}).then(()=>{
      if(name!==key())return
      for(const other of build.children){
        const on=other===image
        other.classList.toggle('on',on)
        other.alt=on?`${shown.alt} after step ${n+1} of ${shown.steps.length}, ${shown.steps[n].title}`:''
      }
      // Have the next one ready, so the building never blinks.
      if(n+1<shown.steps.length)picture(`${shown.id}/${n+2}-${theme()}`)
    })
  }
  const play=()=>{
    clearInterval(timer)
    if(still)return pick(shown.steps.length-1)
    pick(0)
    timer=setInterval(()=>{
      if(chosen===shown.steps.length-1)return clearInterval(timer)
      if(document.hidden)return
      pick(chosen+1)
    },1300)
  }
  const open=example=>{
    clearInterval(timer)
    shown=example;chosen=0
    ;[...list.children].forEach((b,i)=>b.setAttribute('aria-pressed',examples[i]===example))
    steps.replaceChildren(...example.steps.map(({title,code},i)=>{
      const button=document.createElement('button')
      button.type='button'
      button.setAttribute('aria-pressed',i===0)
      button.innerHTML=`<b>${title}</b><pre><code>${paint(code)}</code></pre>`
      button.onclick=()=>{clearInterval(timer);pick(i)}
      return button
    }))
    $('source').innerHTML=example.sample?'That is the whole building.':
      `Key lines from a ${example.lines}-line recipe. <a href="https://github.com/tiltshift-maps/tiltshift/blob/main/cities/new-york/landmarks/${example.id}/model.py">Read it all</a>`
  }
  list.replaceChildren(...examples.map(example=>{
    const button=document.createElement('button')
    button.type='button'
    button.innerHTML='<span>'+['day','night'].map((mode,i)=>
      `<img${i?' class="dark"':''} src="/home/make/${example.id}/${mode}.webp" width="360" height="360" alt="" loading="lazy">`).join('')+'</span>'+example.name
    button.onclick=()=>{watch.disconnect();open(example);play()}
    return button
  }))
  open(shown)
  redraw=()=>pick(chosen)
  // Build the first one on arrival, then leave it standing.
  const watch=new IntersectionObserver(([entry])=>{
    if(!entry.isIntersecting)return
    watch.disconnect();play()
  },{threshold:.35})
  watch.observe(build)
}).catch(error=>console.error(error)))
