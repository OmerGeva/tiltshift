import {createMap,RouteFollower} from './map.js'
import {routeLayers,cursor,camera,junction,length,at} from './navigation.js'

const p=new URLSearchParams(location.search)
const $=id=>document.getElementById(id)
const film=p.has('film'),speed=11
const number=(name,fallback)=>p.has(name)&&Number.isFinite(+p.get(name))?+p.get(name):fallback
let position=Math.min(length,Math.max(0,junction-number('from',124)))
let night=p.get('theme')==='night'
const turn=$('turn'),slider=$('position'),card=document.querySelector('section'),bar=document.querySelector('nav')
const leftArrow=turn.getAttribute('d'),moon=$('light').getAttribute('d')
document.body.classList.toggle('film',film)
function colors(){
  document.body.classList.toggle('night',night)
  $('light').setAttribute('d',night?'M17 12a5 5 0 1 1-10 0 5 5 0 1 1 10 0M12 1v2m0 18v2M1 12h2m18 0h2M4 4l1.4 1.4m13.2 13.2L20 20M4 20l1.4-1.4M18.6 5.4 20 4':moon)
  const back=new URLSearchParams(p.get('back')||'city=new-york&place=flatiron')
  if(night)back.set('theme','night')
  else back.delete('theme')
  document.querySelector('.back').href='/?'+back
}
colors()

// Measure only at layout changes. Keep street geometry clear of the HUD,
// including when landscape Safari moves the safe area to the side.
function padding(){
  const w=innerWidth,h=innerHeight
  document.body.style.setProperty('--scale',String(w/1430))
  if(film)return {top:0,left:20,right:20,bottom:0}
  const top=Math.min(.25*h,Math.max(card.getBoundingClientRect().bottom+14,110))
  const bottom=Math.min(.26*h,Math.max(h-bar.getBoundingClientRect().top+16,116))
  const side=Math.min(.1*w,Math.max(24,card.getBoundingClientRect().left))
  return {top,bottom,left:side,right:side}
}
function insets(){
  const follow=padding()
  const extra=innerHeight>490?64:12
  const overviewPadding={...follow,bottom:Math.min(.36*innerHeight,follow.bottom+extra)}
  return {padding:follow,overviewPadding}
}
const options={...insets(),speed,pitch:number('pitch',59),
  zoomBias:number('zoom',18.08)-18.08,bearingOffset:number('offset',0)}
const map=window.map=await createMap({container:'map',renderer:p.get('renderer')||undefined,tiles:'/tiles/',quality:film?'high':'auto',
  theme:night?'night':'day',labels:false,world:film||p.has('local')?false:undefined,interactive:!film,
  ...camera.viewAt(position,{...options,width:innerWidth,height:innerHeight}),
  attributionControl:{customAttribution:'<a href="https://data.cityofnewyork.us/">NYC Open Data</a>'}})
routeLayers(map)
const moveArrow=cursor(map,at(position))
const driver=new RouteFollower(map,camera,options)
let frame,lastTime,progress=-1,restoring=false
// Safari can discard the GL context while the page is in the background.
// Keep the play/pause intent and resume from the last displayed distance.
map.on('webglcontextlost',()=>{restoring=true;lastTime=undefined})
map.on('webglcontextrestored',()=>map.once('style.load',()=>{
  restoring=false;progress=-1;seek(position)
}))
function seek(metres) {
  position=Math.max(0,Math.min(length,metres))
  const fraction=position/length
  const distance=junction-position
  const before=distance>1,arrived=position===length
  const feet=Math.max(0,Math.round(distance/.3048/10)*10)
  slider.value=String(fraction)
  slider.style.setProperty('--progress',fraction*100+'%')
  slider.setAttribute('aria-valuetext',Math.round(position)+' of '+Math.round(length)+' metres')
  const message=before?(feet>10?feet+' ft':'Now'):arrived?'Arrived':'Continue'
  if($('distance').textContent!==message){
    $('distance').textContent=message
    turn.setAttribute('d',before?leftArrow:arrived?'M7 25L19 37 41 11':'M24 42V6 M11 19L24 6 37 19')
  }
  moveArrow(position)
  driver.update(position)
  if(!restoring&&(Math.abs(progress-fraction)>.0018||arrived||!fraction)){
    progress=fraction
    map.setPaintProperty('path','line-gradient',['step',['line-progress'],
      night?'#456b95':'#8fa8ce',progress,night?'#2ea8ff':'#116cfa'])
  }
}
function stop(){
  cancelAnimationFrame(frame);frame=lastTime=undefined
  $('symbol').setAttribute('d','M6 3L21 12 6 21Z')
  $('play').setAttribute('aria-label','Play route')
}
function tick(t){
  if(restoring){frame=requestAnimationFrame(tick);return}
  const dt=lastTime?Math.min(.12,(t-lastTime)/1000):0
  lastTime=t
  seek(position+dt*speed)
  if(position>=length)stop()
  else frame=requestAnimationFrame(tick)
}
function play(){
  if(frame)return
  if(position>=length)seek(0)
  $('symbol').setAttribute('d','M5 3H10V21H5ZM14 3H19V21H14Z')
  $('play').setAttribute('aria-label','Pause route')
  frame=requestAnimationFrame(tick)
}
slider.oninput=()=>{stop();seek(length*Number(slider.value))}
$('play').onclick=()=>frame?stop():play()
$('overview').onclick=()=>driver.mode==='overview'?driver.follow():driver.overview()
$('recenter').onclick=()=>driver.follow()
$('theme').onclick=()=>{
  night=!night;colors()
  map.borough.setTheme(night?'night':'day')
  progress=-1
  seek(position)
}
driver.addEventListener('modechange',()=>{
  $('recenter').hidden=driver.mode==='follow'
  $('overview').setAttribute('aria-pressed',driver.mode==='overview')
  $('overview').setAttribute('aria-label',driver.mode==='overview'?'Return to follow mode':'Show whole route')
})
map.on('resize',()=>driver.update(position,insets()))
if(p.has('overview'))driver.overview({duration:0})
seek(position)
window.trip={seek,at,junction,length,play,stop,get position(){return position},get mode(){return driver.mode},
  get transitioning(){return driver.transitioning}}
// A usable first frame can precede detailed facades by seconds. Let
// someone steer immediately, even if a single detail tile stalls.
function showControls(){
  const {frames,errors}=map.borough.getStats()
  if(!frames&&!errors)return
  map.off('render',showControls)
  document.body.classList.add('interactive')
  if(p.has('play')&&!matchMedia('(prefers-reduced-motion:reduce)').matches)play()
}
map.on('render',showControls)
await map.borough.whenIdle()
document.body.classList.add('ready')
