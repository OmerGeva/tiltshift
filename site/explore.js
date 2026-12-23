import {createMap,loadCatalog} from './instant/instant.js'
import {initialCatalog} from './ui/startup.js'

const $=id=>document.getElementById(id)
const city=$('city'),place=$('place'),status=$('status'),ride=$('ride'),drive=$('drive')
const query=new URLSearchParams(location.search)
const readView=()=>{
  const a=(query.get('view')||'').split(',').map(Number)
  if(a.length!==6||!a.every(Number.isFinite))return {}
  const [lon,lat,zoom,pitch,bearing,altitude]=a
  return {center:[lon,lat],zoom,pitch,bearing,altitude}
}
let viewpoint=readView()
let night=query.get('theme')==='night',labels=query.get('labels')!=='0'
let noticeTimer
function notify(text){
  const output=$('notice')
  clearTimeout(noticeTimer)
  output.textContent=text
  output.hidden=!text
  if(text)noticeTimer=setTimeout(()=>{output.hidden=true},4500)
}
function colors(){
  document.body.classList.toggle('night',night)
  $('light').title=night?'Day':'Night'
  $('light').setAttribute('aria-label',$('light').title)
}
colors()
function updateURL(){
  ride.hidden=place.value!=='roosevelt-tram'
  const search=new URLSearchParams({city:city.value,place:place.value})
  if(viewpoint.center){
    const {center,zoom,pitch,bearing,altitude}=viewpoint
    search.set('view',[...center.map(n=>n.toFixed(6)),zoom.toFixed(3),pitch.toFixed(2),bearing.toFixed(2),altitude.toFixed(1)].join(','))
  }
  if(night)search.set('theme','night')
  if(!labels)search.set('labels','0')
  if(query.has('local'))search.set('local','')
  history.replaceState(null,'','?'+search)
  drive.href='/navigation.html?'+new URLSearchParams({back:search.toString(),...(night?{theme:'night'}:{}),
    ...(query.has('local')?{local:''}:{})})
  document.title=(place.selectedOptions[0]?.text||city.selectedOptions[0].text)+' · BoroughKit'
}

// Reuse the attribution published with each city manifest.
function attribution(cities){
  const links=new Map()
  for(const region of cities)for(const item of region.attribution){
    const url=new URL(item.href)
    if(url.protocol!=='https:')continue
    const a=document.createElement('a')
    a.href=url.href;a.textContent=item.name;a.rel='noopener noreferrer';a.target='_blank'
    links.set(a.href,a.outerHTML)
  }
  return [...links.values()]
}

async function start(){
  const catalog=await initialCatalog(loadCatalog)
  const cities=catalog.cities.filter(c=>c.places.length)
  const selected=query.get('place')
  const region=cities.find(c=>c.id===query.get('city'))||
    cities.find(c=>c.places.some(l=>l.id===selected))||cities.find(c=>c.id==='new-york')||cities[0]
  city.replaceChildren(...cities.map(c=>new Option(c.name,c.id)))
  city.value=region.id
  function populate(id){
    const choices=cities.find(r=>r.id===city.value).places.filter(l=>l.group!=='detail'||l.id===id)
    place.replaceChildren(...choices.map(l=>new Option(l.name,l.id)))
    place.value=choices.find(l=>l.id===id)?.id||choices[0].id
  }
  populate(selected)
  const {altitude,...view}=viewpoint
  // The city can be dragged before the rest of the page is ready.
  let touched=false
  const drag=new AbortController()
  for(const type of ['pointerdown','wheel','keydown'])
    $('map').addEventListener(type,()=>{touched=true},{capture:true,passive:true,signal:drag.signal})
  // So can its buttons. Repeat what was pressed once they work.
  const early=[]
  for(const type of ['click','change'])document.addEventListener(type,({target})=>{
    const control=target.closest?.(type==='click'?'#light,#labels,#north,#plus,#minus,#prev,#next,#locate':'#city,#place')
    if(control)early.push([control,type])
  },{capture:true,signal:drag.signal})
  const map=await createMap({
    container:'map',catalog,quality:'auto',theme:night?'night':'day',labels,
    city:city.value,place:place.value,world:query.has('local')?false:undefined,...view,
    ...(view.center?{elevation:altitude}:{}),
    attributionControl:false,onFirstView(){status.hidden=true}
  })
  const [{AttributionControl},{addLocation}]=await Promise.all([import('maplibre-gl'),import('./ui/location.js')])
  window.map=map
  const layer=map.borough
  let credits,privateView=false
  function credit(region){
    if(credits)map.removeControl(credits)
    credits=new AttributionControl({compact:false,customAttribution:attribution(region?[region]:[])})
    map.addControl(credits)
  }
  credit(region)
  const locating=addLocation(map,$('locate'),notify)
  const compass=()=>{$('north').firstElementChild.style.transform='rotate('+(-map.getBearing())+'deg)'}
  let riding,clickTimer
  const stopRide=()=>{
    cancelAnimationFrame(riding)
    riding=undefined
    ride.textContent='Ride the tram'
  }
  ride.onclick=async()=>{
    if(riding){stopRide();return}
    await layer.whenIdle()
    if(!layer.landmarks.some(l=>l.id===place.value&&l.motion))return
    const start=performance.now()
    const step=t=>{
      const f=Math.max(0,Math.min(1,(t-start)/14000))
      const {altitude,...v}=layer.setTime(f*14).viewFor('roosevelt-tram',city.value)
      map.jumpTo({...v,bearing:v.bearing+51*f*f*(3-2*f),elevation:altitude})
      if(f<1)riding=requestAnimationFrame(step)
      else {stopRide();viewpoint=layer.getView();updateURL()}
    }
    ride.textContent='Stop ride'
    riding=requestAnimationFrame(step)
  }
  map.on('rotate',compass)
  map.on('movestart',event=>{
    clearTimeout(clickTimer)
    if(event.geolocateSource)privateView=true
    if(event.originalEvent||event.geolocateSource)stopRide()
  })
  map.on('moveend',event=>{
    // A location fix should never turn into a share link.
    if(riding||privateView||event.geolocateSource||locating())return
    viewpoint=layer.getView()
    updateURL()
  })
  if(touched)viewpoint=layer.getView()
  compass();updateURL()
  $('labels').setAttribute('aria-pressed',labels)
  $('labels').onclick=()=>{
    labels=!labels
    layer.setLabels(labels)
    $('labels').setAttribute('aria-pressed',labels)
    updateURL()
  }
  $('light').onclick=()=>{
    night=!night;layer.setTheme(night?'night':'day')
    colors();updateURL()
  }
  $('north').onclick=()=>map.resetNorth({duration:450})
  // Continue a burst of taps from its intended zoom. A finger, wheel or
  // named flight ends that movement and starts afresh at the visible view.
  let zoomTarget
  const stepZoom=(delta,event)=>{
    if(zoomTarget===undefined)map.stop()
    zoomTarget=Math.max(map.getMinZoom(),Math.min(map.getMaxZoom(),(zoomTarget??map.getZoom())+delta))
    map.zoomTo(zoomTarget,{duration:285,easeId:'steps'},{originalEvent:event})
  }
  map.on('moveend',()=>{zoomTarget=undefined})
  $('plus').onclick=e=>stepZoom(1,e)
  $('minus').onclick=e=>stepZoom(-1,e)
  function go(){
    stopRide()
    viewpoint={}
    privateView=false
    layer.setTime(0).show(place.value,{city:city.value})
    updateURL()
  }
  city.onchange=()=>{populate();go()}
  place.onchange=go
  const step=amount=>{place.selectedIndex=(place.selectedIndex+amount+place.length)%place.length;go()}
  $('next').onclick=()=>step(1)
  $('prev').onclick=()=>step(-1)
  map.on('click',e=>{
    clearTimeout(clickTimer)
    const landmark=layer.landmarkAt([e.point.x,e.point.y])
    if(!landmark||landmark.id===place.value&&!viewpoint.center)return
    // A double tap belongs to zoom. Don't launch two landmark flights first.
    if(!Array.from(place.options).some(o=>o.value===landmark.id))return
    clickTimer=setTimeout(()=>{place.value=landmark.id;go()},300)
  })
  map.on('dblclick',()=>clearTimeout(clickTimer))
  layer.addEventListener('region',()=>{
    credit(catalog.cities.find(r=>r.id===layer.city))
    if(layer.city&&city.value!==layer.city&&cities.some(r=>r.id===layer.city)&&!map.isMoving()){
      city.value=layer.city;populate();updateURL()
    }
  })
  layer.addEventListener('error',()=>notify('Some map detail could not load.'))
  drag.abort()
  // A new destination replaces the view that a camera button referred to.
  const leaving=early.some(([control])=>control.matches('#city,#place,#prev,#next'))
  for(const [control,type] of early)if(control.id!=='locate'&&(!leaving||!control.matches('#north,#plus,#minus')))
    control.dispatchEvent(new Event(type,{bubbles:true}))
  if(early.some(([control])=>control.id==='locate'))void (async()=>{
    // MapLibre enables this one after it has looked up the permission.
    const button=$('locate').querySelector('button')
    for(let i=0;i<50&&button.disabled;i++)await new Promise(done=>setTimeout(done,100))
    if(!button.disabled&&button.getAttribute('aria-pressed')!=='true')button.click()
  })()
  map.once('render',()=>{status.hidden=true})
  map.triggerRepaint()
}
function failed(error){
  console.error(error)
  status.hidden=false
  status.replaceChildren('Unable to open this view. ')
  const link=document.createElement('a')
  link.href='/map';link.textContent='Reset map'
  status.append(link)
}
start().catch(failed)
