import {BoroughMap} from '/boroughkit.js'
import {aim,createPlanet,locate} from '/home/planet.js'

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
    if(night)url.searchParams.set('theme','night')
    else url.searchParams.delete('theme')
    a.href=url.href
  })
  document.querySelector('[data-drive]').href='/navigation.html'+(night?'?theme=night':'')
  if(night)for(const day of document.querySelectorAll('.gallery img:only-of-type')){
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
  lightPlanet()
  redraw()
}
paintTheme()
$('theme').onpointerenter=()=>planet?.load(theme()==='night'?'day':'night').catch(()=>{})
$('theme').onclick=()=>setTheme(theme()==='night'?'day':'night')

const scrolled=()=>root.classList.toggle('scrolled',scrollY>12)
addEventListener('scroll',scrolled,{passive:true})
scrolled()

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
function embed(node,options,hint){
  node.addEventListener('wheel',e=>{
    if(e.ctrlKey||e.metaKey)return
    e.stopPropagation()
    if(!hint||Math.abs(e.deltaY)<2)return
    hint.textContent='Hold '+(mac?'⌘':'Ctrl')+' and scroll to zoom'
    hint.classList.add('on')
    clearTimeout(hintTimer)
    hintTimer=setTimeout(()=>hint.classList.remove('on'),900)
  },{capture:true,passive:true})
  const map=new BoroughMap({container:node,theme:theme(),...options})
  map.on('error',e=>console.error(e))
  maps.push(map)
  return map
}

const cities={
  'new-york':{name:'New York',at:[-73.99,40.74]},
  boston:{name:'Boston',at:[-71.1,42.35]},
  'san-francisco':{name:'San Francisco',at:[-122.4,37.79]}
}
const tour=[
  ['new-york','flatiron','Flatiron Building'],
  ['new-york','chrysler','Chrysler Building'],
  ['new-york','oculus','The Oculus'],
  ['boston','fenway-park','Fenway Park'],
  ['san-francisco',null,'Financial District'],
  ['new-york','empire-state','Empire State Building']
]
// San Francisco has streets and buildings, without an authored landmark yet.
const downtown={center:[-122.4009,37.7937],zoom:16.05,pitch:58,bearing:-32,altitude:20}
const still=matchMedia('(prefers-reduced-motion:reduce)').matches
const heroNode=$('hero'),stage=$('stage')
let stop=0,turn=0
const hero=embed($('hero-map'),{city:'new-york',place:'flatiron',labels:true,
  ...still?{}:{zoom:14.7,pitch:24,bearing:-70}},$('hint'))

const spot=city=>{
  const [lon,lat]=cities[city].at
  $('spot').textContent=`${Math.abs(lat).toFixed(2)}° N\u2002${Math.abs(lon).toFixed(2)}° W`
}
spot('new-york')

async function visit(step){
  stop=(stop+step+tour.length)%tour.length
  const [city,place,name]=tour[stop],mine=++turn
  land()
  $('place').textContent=name
  $('city').textContent=cities[city].name
  spot(city)
  face(city)
  document.querySelector('[data-map]').href='/?'+new URLSearchParams({city,...place?{place}:{},...theme()==='night'?{theme:'night'}:{}})
  try{
    await hero.ready
    if(mine!==turn)return
    if(hero.city!==city)await hero.setCity(city,place?{place}:downtown)
    else if(place)hero.show(place,{duration:2200})
    else hero.flyTo(downtown,{duration:2200})
  }catch(error){if(mine===turn)console.error(error)}
}
$('next').onclick=()=>visit(1)
$('prev').onclick=()=>visit(-1)

// Opening shot. The globe approaches, a beacon lights New York and the box
// opens on the ground there. Later city changes turn the globe.
const planet=createPlanet($('planet'),{theme:theme()})
const ease=t=>t<.5?4*t*t*t:1-(2-2*t)**3/2
const settle=t=>1-(1-t)**4
const blend=(a,b,t)=>a+(b-a)*t
let layout,view,route,began=0,landed=still,opened=false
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
  planet?.resize()
}
const aimed=city=>aim(cities[city].at,layout.beacon,layout.near)
let current='new-york'
function face(city){
  if(city===current)return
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
function land(){
  if(opened)return
  opened=true
  root.classList.remove('wait')
  if(!still&&turn===0)hero.ready.then(()=>{if(turn===0)hero.show('flatiron',{duration:3600})}).catch(()=>{})
}
function render(now){
  frame=0
  if(!visible)return
  const moving=!landed||route||lighting
  // Slow clouds and stars need half the display rate at most.
  if(!moving&&now-last<32){wake();return}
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
  planet?.set(view);planet?.light(shown);planet?.draw(still?40:now/1000+40)
  // Follow the city itself. During a long turn the marker rides the planet.
  const [x,y,front]=locate(cities[current].at,view),beacon=$('beacon')
  beacon.style.transform=`translate(${x}px,${y}px)`
  const away=Math.hypot(x-layout.beacon[0],y-layout.beacon[1])
  beacon.classList.toggle('off',!began||front<.1||!landed&&!opened)
  $('beam').style.opacity=opened&&route&&away>140?0:''
  drawBeam([x,y])
  if(!still||moving)wake()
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
const begin=()=>{if(!began){began=performance.now();wake()}}
if(planet)planet.load(theme()).catch(()=>{}).then(begin)
else{landed=true;begin();land()}
// A slow image must never keep the map closed.
setTimeout(()=>{begin();if(!opened)setTimeout(land,2600)},3500)
if(still)land()
wake()

// One window is one kilobyte. Start with a measured desktop landing, then
// use the sizes this browser reports for its own.
const parts=[
  ['City outline',137,/overview\.bka$/],
  ['Streets and buildings',257,/\/\d+\/[-\d_]+\.bkt$|\/paint\//],
  ['Renderer',61,/\/boroughkit\.js$/],
  ['Terrain',137,/terrain\.bkh$/],
  ['Landmark models',18,/\.bkm$/],
  ['City index',15,/new-york\/city\.json$/],
  ['Planet',135,/\/earth-(day|night)\.webp$/]
]
function skyline(sizes){
  const wide=14,tall=Math.max(...sizes.map(n=>Math.ceil(n/wide)))
  $('total').textContent=sizes.reduce((a,b)=>a+b,0).toLocaleString('en-US')
  $('skyline').replaceChildren(...parts.map(([name],k)=>{
    const n=sizes[k],rows=Math.ceil(n/wide),rest=n%wide||wide
    const tower=document.createElement('div'),text=document.createElement('p'),value=document.createElement('b')
    let windows=''
    for(let i=0;i<n;i++){
      const lit=(Math.imul(i+7*k+3,2654435761)>>>0)%100<68
      windows+=`<rect class="w${lit?' l':''}" x="${i%wide*10+4}" y="${(rows-1-Math.floor(i/wide))*12+4}" width="6" height="7.5"/>`
    }
    const h=rows*12+4
    const shape=rows>1?`M0 ${h}V12H0V${rest<wide?12:0}H${rest<wide?0:wide*10+4}${rest<wide?`V0H${rest*10+4}V12H${wide*10+4}`:''}V${h}Z`:`M0 ${h}V0H${rest*10+4}V${h}Z`
    tower.className='tower'
    tower.innerHTML=`<svg viewBox="0 0 ${wide*10+4} ${h}" aria-hidden="true"><path class="wall" d="${shape}"/>${windows}</svg>`
    value.textContent=n+' KB'
    text.append(value,name)
    tower.append(text)
    return tower
  }))
}
skyline(parts.map(p=>p[1]))
const arrival=still?hero.ready:new Promise(done=>{const off=hero.on('moveend',()=>{if(opened){off();done()}})})
arrival.then(()=>hero.whenIdle()).then(()=>{
  if(turn)return
  const files=performance.getEntriesByType('resource')
  const sizes=parts.map(([,,match])=>Math.round(files.filter(f=>match.test(new URL(f.name).pathname))
    .reduce((sum,f)=>sum+f.encodedBodySize,0)/1000))
  // Some browsers hide sizes for cached files. Keep the measured example then.
  if(sizes.every(n=>n>0))skyline(sizes)
  $('skyline').dataset.measured=true
}).catch(error=>console.error(error))

// Every sample runs the call it shows.
const other=()=>theme()==='night'?'day':'night'
const samples={
  start:{
    code:()=>`<i>import</i> { BoroughMap } <i>from</i> <s>'boroughkit/scene'</s>\n\n<i>const</i> map = <i>new</i> <u>BoroughMap</u>({\n  container: <s>'#map'</s>,\n  city: <s>'new-york'</s>,\n  place: <s>'one-world-trade-center'</s>,\n  tiles: <s>'/tiles/'</s>\n})\n\n<i>await</i> map.ready`,
    note:'The city files are static. Any web server can send them.',
    run:async map=>{
      if(map.city!=='new-york')await map.setCity('new-york',{place:'one-world-trade-center'})
      else map.show('one-world-trade-center')
    }
  },
  fly:{
    code:()=>`map.<u>show</u>(<s>'edge'</s>, { duration: 3000 })`,
    note:'The camera frames a landmark to fit its container.',
    run:async map=>{
      if(map.city!=='new-york')await map.setCity('new-york')
      map.show('edge',{duration:3000})
    }
  },
  night:{
    code:next=>`map.<u>setTheme</u>(<s>'${next}'</s>)`,
    note:'Your interface can change with the map.',
    run:async(map,next)=>setTheme(next)
  },
  city:{
    code:()=>`<i>await</i> map.<u>setCity</u>(<s>'boston'</s>, {\n  place: <s>'fenway-park'</s>\n})`,
    note:'New York, Boston and San Francisco are included.',
    run:map=>map.setCity('boston',{place:'fenway-park'})
  },
  libre:{
    code:()=>`<i>import</i> { createMap } <i>from</i> <s>'boroughkit'</s>\n<i>import</i> <s>'maplibre-gl/dist/maplibre-gl.css'</s>\n\n<i>const</i> map = <i>await</i> <u>createMap</u>({\n  container: <s>'map'</s>,\n  place: <s>'flatiron'</s>,\n  tiles: <s>'/tiles/'</s>\n})\n\nmap.borough.<u>setTheme</u>(<s>'night'</s>)`,
    note:'Use this one for a world map, your own layers and markers. <a href="/world.html?place=flatiron">Open the world map</a>'
  }
}
let sample
const tabs=[...document.querySelectorAll('[role=tab]')]
function choose(tab,run=true){
  const {code,note,run:action}=samples[tab.dataset.run],next=other()
  for(const t of tabs){t.setAttribute('aria-selected',t===tab);t.tabIndex=t===tab?0:-1}
  $('snippet').setAttribute('aria-labelledby',tab.id)
  $('snippet').firstElementChild.innerHTML=code(next)
  $('note').innerHTML=note
  if(run&&action)startSample().ready.then(()=>action(sample,next)).catch(error=>console.error(error))
}
function startSample(){
  sample??=embed($('code-map'),{city:'new-york',place:'one-world-trade-center'})
  return sample
}
tabs.forEach((tab,i)=>{
  tab.onclick=()=>choose(tab)
  tab.onkeydown=e=>{
    const to=e.key==='ArrowRight'?i+1:e.key==='ArrowLeft'?i-1:e.key==='Home'?0:e.key==='End'?tabs.length-1:NaN
    if(Number.isNaN(to))return
    e.preventDefault()
    const next=tabs[(to+tabs.length)%tabs.length]
    next.focus();choose(next)
  }
})
choose(tabs[0],false)
// The second scene waits until someone is about to see it.
new IntersectionObserver((entries,watch)=>{
  if(!entries.some(e=>e.isIntersecting))return
  watch.disconnect();startSample()
},{rootMargin:'250px'}).observe($('code-map'))

// The recipe on the page is the file that made the pictures. Each step shows
// what the build tool drew with the lines up to that point.
const words=/(#.*)|("[^"]*")|\b(for|in|if|else|def)\b|\b(column|dome|light|range|ceramic|metal|masonry|lit)\b/g
const paint=text=>text.replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(words,(all,note,string,word,call)=>
  string?`<s>${string}</s>`:word?`<i>${word}</i>`:call?`<u>${call}</u>`:all)
fetch('/home/make/model.py').then(r=>r.ok?r.text():Promise.reject(Error('recipe'))).then(text=>{
  const [,...parts]=text.trimEnd().split(/\n(?=    # )/)
  const steps=$('steps'),build=$('build')
  const pick=n=>{
    ;[...steps.children].forEach((b,i)=>b.setAttribute('aria-pressed',i===n))
    const mode=theme(),key=`${n+1}-${mode}`
    let image=build.querySelector(`[data-key="${key}"]`)
    if(!image){
      image=new Image(1140,1140)
      image.dataset.key=key
      image.alt='The lighthouse after '+(n+1)+' of '+parts.length+' steps'
      image.src=`/home/make/${key}.webp`
      build.append(image)
    }
    image.decode().catch(()=>{}).then(()=>{
      if(key===`${chosen+1}-${theme()}`)for(const other of build.children)other.classList.toggle('on',other===image)
    })
  }
  let chosen=0,touched=false,timer
  parts.forEach((part,i)=>{
    const [title,...lines]=part.split('\n')
    const button=document.createElement('button')
    button.type='button'
    button.innerHTML=`<b>${title.replace('#','').trim()}</b><pre><code>${paint(lines.join('\n').replace(/^    /gm,'').trimEnd())}</code></pre>`
    button.onclick=()=>{touched=true;clearInterval(timer);pick(chosen=i)}
    steps.append(button)
  })
  redraw=()=>pick(chosen)
  // Build it once on arrival, then leave the finished lighthouse standing.
  if(still)pick(chosen=parts.length-1)
  else new IntersectionObserver(([entry],watch)=>{
    if(!entry.isIntersecting)return
    watch.disconnect();pick(0)
    timer=setInterval(()=>{
      if(touched||chosen===parts.length-1)return clearInterval(timer)
      pick(++chosen)
    },1300)
  },{threshold:.35}).observe(build)
}).catch(error=>console.error(error))
