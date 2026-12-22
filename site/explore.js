import {BoroughMap} from './boroughkit.js'

const $=id=>document.getElementById(id)
const city=$('city'), place=$('place'), status=$('status')
const query=new URL(location.href).searchParams
if(Array.from(city.options).some(o=>o.value===query.get('city')))city.value=query.get('city')
const readView=()=>{
  const a=(query.get('view')||'').split(',').map(Number)
  if (a.length!==6||!a.every(Number.isFinite))return {}
  const [lon,lat,zoom,pitch,bearing,altitude]=a
  return {center:[lon,lat],zoom,pitch,bearing,altitude}
}
let viewpoint=readView()
let night=query.get('theme')==='night', labels=query.get('labels')!=='0'
const colors=()=>{
  document.body.classList.toggle('night',night)
  $('light').title=night?'Day':'Night'
  $('light').setAttribute('aria-label',$('light').title)
}
colors()
const updateURL=()=>{
  $('ride').hidden=place.value!=='roosevelt-tram'
  const search=new URLSearchParams({city:city.value,place:place.value})
  if(viewpoint.center){
    const {center,zoom,pitch,bearing,altitude}=viewpoint
    search.set('view',[...center.map(n=>n.toFixed(6)),zoom.toFixed(3),pitch.toFixed(2),bearing.toFixed(2),altitude.toFixed(1)].join(','))
  }
  if(night)search.set('theme','night')
  if(!labels)search.set('labels','0')
  history.replaceState(null,'','?'+search)
  document.title=place.selectedOptions[0]?.text+' · BoroughKit'
}
async function start(){
  const map=window.map=new BoroughMap({container:'#map',quality:'auto',theme:night?'night':'day',labels,
    city:city.value,place:query.get('place')||undefined,...viewpoint})
  const compass=()=>{$('north').firstElementChild.style.transform='rotate('+(-map.getView().bearing)+'deg)'}
  const populate=selected=>{
    place.replaceChildren(...map.landmarks.filter(l=>l.group!=='detail'||l.id===selected).map(l=>new Option(l.name,l.id)))
    if(selected)place.value=selected
    if(!place.value)place.selectedIndex=0
    compass();updateURL()
  }
  const ride=$('ride')
  const rideText=()=>{ride.textContent=map.following?'Stop ride':'Ride the tram'}
  ride.onclick=()=>{
    if(map.following)map.stop()
    else map.follow(place.value,{from:0,to:14,orbit:51,essential:true})
    rideText()
  }
  const ready=()=>{status.hidden=true;rideText()}
  map.on('move',compass)
  map.on('idle',ready)
  await map.ready
  populate(query.get('place'))
  map.on('moveend',()=>{viewpoint=map.getView();updateURL()})
  $('labels').setAttribute('aria-pressed',labels)
  $('labels').onclick=()=>{
    labels=!labels
    map.setLabels(labels)
    $('labels').setAttribute('aria-pressed',labels)
    updateURL()
  }
  $('light').onclick=()=>{
    night=!night;map.setTheme(night?'night':'day')
    colors();updateURL()
  }
  $('north').onclick=()=>map.flyTo({bearing:0},{duration:580})
  $('plus').onclick=()=>map.flyTo({zoom:map.getView().zoom+.8},{duration:350})
  $('minus').onclick=()=>map.flyTo({zoom:map.getView().zoom-.8},{duration:350})
  city.onchange=async()=>{
    viewpoint={}
    ride.hidden=true
    status.hidden=false
    try{
      await map.setCity(city.value)
      if(map.city===city.value)populate()
    }catch(error){failed(error)}
  }
  const go=()=>{map.setTime(0).show(place.value);rideText();updateURL()}
  place.onchange=go
  const step=amount=>{place.selectedIndex=(place.selectedIndex+amount+place.length)%place.length;go()}
  $('next').onclick=()=>step(1)
  $('prev').onclick=()=>step(-1)
  map.on('click',({landmark})=>{
    if(!landmark||!Array.from(place.options).some(o=>o.value===landmark.id))return
    place.value=landmark.id;go()
  })
}
function failed(error){
  console.error(error)
  status.hidden=false
  status.replaceChildren('Unable to open this view. ')
  const link=document.createElement('a')
  link.href='/';link.textContent='Reset map'
  status.append(link)
}
start().catch(failed)
