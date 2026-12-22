import {createMap} from './map.js'
import {routeLayers,cursor,junction,length,at,direction} from './navigation.js'

const p=new URLSearchParams(location.search)
const $=id=>document.getElementById(id)
const film=p.has('film')
const start=junction-242,end=length-88
let position=junction-Number(p.get('from')||124),night=p.get('theme')==='night'
document.body.classList.toggle('night',night)
document.body.classList.toggle('film',film)
document.body.style.setProperty('--scale',String(innerWidth/1430))
function pose(metres) {
  const h=innerHeight,w=innerWidth
  const ease=n=>{const t=Math.max(0,Math.min(1,n));return t*t*(3-2*t)}
  // Level out before turning across the street wall so the camera keeps
  // the receiver visible while the surrounding roofs rotate underneath.
  const remaining=junction-metres
  const approach=ease((127-Math.abs(remaining))/83)
  const zoom=Number(p.get('zoom')||18.08)+Math.log2(Math.min(h/620,w/530))-.48*approach
  const pitch=Number(p.get('pitch')||60)*(1-.937*approach)
  const heading=-151.2-89.85*ease((54-remaining)/108)
  const a=heading*Math.PI/180
  const tilt=pitch*Math.PI/180
  const focal=Math.max(h*1.58,w*.82)
  const offset=h*.157
  const lead=offset*focal*59300/2**zoom/(Math.cos(tilt)*focal+Math.sin(tilt)*offset)
  const [x,y]=at(metres)
  return {center:[x+Math.sin(a)*lead/84466,y+Math.cos(a)*lead/111049],
    zoom,bearing:heading+Number(p.get('offset')||0),pitch}
}
const map=window.map=await createMap({container:'map',renderer:new URLSearchParams(location.search).get('renderer')||undefined,tiles:'/tiles/',quality:film?'high':'auto',
  theme:night?'night':'day',labels:false,world:film?false:undefined,interactive:!film,
  ...pose(position),attributionControl:{customAttribution:'<a href="https://data.cityofnewyork.us/">NYC Open Data</a>'}})
routeLayers(map)
const arrow=cursor(map,at(position))
let frame,lastTime,progress=-1
function seek(metres) {
  position=Math.max(0,Math.min(length,metres))
  const fraction=position/length
  const distance=junction-position
  const before=distance>1
  const feet=Math.max(0,Math.round(distance/.3048/10)*10)
  $('position').value=String((position-start)/(end-start))
  $('distance').textContent=before?(feet>10?feet+' ft':'Now'):'Continue'
  $('turn').setAttribute('d',before?'M35 42V21Q35 14 28 14H6M16 4L6 14L16 24':'M24 42V6 M11 19L24 6 37 19')
  arrow.setLngLat(at(position)).setRotation(direction(position))
  map.jumpTo(pose(position))
  if(Math.abs(progress-fraction)>.0018){
    progress=fraction
    map.setPaintProperty('path','line-gradient',['step',['line-progress'],'#94aeda',progress,'#087bff'])
  }
}
function stop(){
  cancelAnimationFrame(frame);frame=lastTime=undefined
  $('symbol').setAttribute('d','M6 3L21 12 6 21Z')
  $('play').setAttribute('aria-label','Play route')
}
function tick(t){
  const dt=lastTime?Math.min(.12,(t-lastTime)/1000):0
  lastTime=t
  seek(Math.min(end,position+dt*11))
  if(position>=end)stop();else frame=requestAnimationFrame(tick)
}
function play(){
  if(position>=end)seek(start)
  $('symbol').setAttribute('d','M5 3H10V21H5ZM14 3H19V21H14Z')
  $('play').setAttribute('aria-label','Pause route')
  frame=requestAnimationFrame(tick)
}
$('position').oninput=e=>{stop();seek(start+(end-start)*Number(e.target.value))}
$('play').onclick=()=>frame?stop():play()
$('recenter').onclick=()=>{stop();map.easeTo({...pose(position),duration:600})}
$('theme').onclick=()=>{
  night=!night;document.body.classList.toggle('night',night)
  map.borough.setTheme(night?'night':'day')
}
map.on('movestart',event=>{if(event.originalEvent)stop()})
seek(position)
window.trip={seek,at,junction,play,stop,get position(){return position}}
await map.borough.whenIdle()
document.body.classList.add('ready')
if(p.has('play')&&!matchMedia('(prefers-reduced-motion:reduce)').matches)play()
