import {routeLayers,cursor,camera,junction,length,at,drawPlan,guidance} from './navigation.js'
import {labelAreas} from './ui/label-areas.js'

const p=new URLSearchParams(location.search)
const $=id=>document.getElementById(id)
const film=p.has('film'),speed=11
// ?fixes=1 models an external provider with one observation per second.
const sparse=p.get('fixes')==='1'
const number=(name,fallback)=>p.has(name)&&Number.isFinite(+p.get(name))?+p.get(name):fallback
let position=Math.min(length,Math.max(0,junction-number('from',124)))
let night=p.get('theme')==='night'
const turn=$('turn'),slider=$('position'),card=document.querySelector('section'),bar=document.querySelector('nav')
const leftArrow=turn.getAttribute('d'),moon=$('light').getAttribute('d')
document.body.classList.toggle('film',film)
function colors(){
  document.documentElement.classList.toggle('dusk',night)
  document.body.classList.toggle('night',night)
  $('light').setAttribute('d',night?'M17 12a5 5 0 1 1-10 0 5 5 0 1 1 10 0M12 1v2m0 18v2M1 12h2m18 0h2M4 4l1.4 1.4m13.2 13.2L20 20M4 20l1.4-1.4M18.6 5.4 20 4':moon)
  const back=new URLSearchParams(p.get('back')||'city=new-york&place=flatiron')
  back.delete('theme')
  if(night)back.delete('light')
  else back.set('light','')
  document.querySelector('.back').href='/map?'+back
}
colors()

// Measure only at layout changes. Keep street geometry clear of the HUD,
// including when landscape Safari moves the safe area to the side.
function insets(){
  const w=innerWidth,h=innerHeight
  document.body.style.setProperty('--scale',String(w/1430))
  if(film)return {padding:{top:0,left:20,right:20,bottom:0}}
  const controls=bar.getBoundingClientRect(),banner=card.getBoundingClientRect()
  if(controls.right<w*.58){
    // In landscape the centre is unobstructed all the way to the horizon.
    // Keep the route between the control groups when fitting it north-up.
    const left=Math.max(controls.right,banner.right)+14
    const right=w-document.querySelector('.back').getBoundingClientRect().left
    const bottom=Math.max(30,h-controls.bottom+14)
    // Centring the fix on the optical axis keeps a row of towers from
    // leaning over it. Only the flatter overview needs asymmetric insets.
    const padding={left:right,right,top:12,bottom}
    const overviewPadding={left,right:Math.max(0,Math.min(w-left-110,right+80)),top:17,bottom}
    return {padding,overviewPadding}
  }
  const top=Math.min(.25*h,Math.max(banner.bottom+14,110))
  const bottom=Math.min(.26*h,Math.max(h-controls.top+16,116))
  const side=Math.min(.1*w,Math.max(24,banner.left))
  const follow={top,bottom,left:side,right:side}
  const extra=innerHeight>490?64:12
  const overviewPadding={...follow,bottom:Math.min(.36*innerHeight,follow.bottom+extra)}
  return {padding:follow,overviewPadding}
}
const options={...insets(),speed,pitch:number('pitch',59),
  zoomBias:number('zoom',18.08)-18.08,bearingOffset:number('offset',0)}
const plan=$('plan')
function clearPlan(){
  window.removeEventListener('resize',sketch)
  // Release the canvas backing store even while the module is still loaded.
  const canvas=plan.querySelector('canvas')
  if(canvas)canvas.width=canvas.height=1
  plan.remove()
}
function offline(){
  const status=plan.querySelector('span')
  const retry=document.createElement('button')
  retry.textContent='Retry 3D'
  retry.onclick=()=>{
    const url=new URL(location.href)
    url.searchParams.set('retry3d','1')
    location.replace(url)
  }
  status.replaceChildren('2D map · ',retry)
}
function instruction(){
  const distance=junction-position
  const before=distance>1,arrived=position===length
  const feet=Math.max(0,Math.round(distance/.3048/10)*10)
  const message=before?(feet>10?feet+' ft':'Now'):arrived?'Arrived':'Continue'
  if($('distance').textContent!==message){
    $('distance').textContent=message
    turn.setAttribute('d',before?leftArrow:arrived?'M7 25L19 37 41 11':'M24 42V6 M11 19L24 6 37 19')
  }
}
function sketch(){
  Object.assign(options,insets())
  const frame={...options,width:innerWidth,height:innerHeight}
  if(!frame.width||!frame.height)return
  const overview=p.has('overview')
  const view=overview?camera.overview({...frame,padding:frame.overviewPadding??frame.padding}):camera.viewAt(position,frame)
  instruction()
  drawPlan(plan.querySelector('canvas'),position,frame,view,night,overview)
  document.body.classList.add('planned')
}
if(!film){
  sketch()
  window.addEventListener('resize',sketch)
}
async function start(){
  const [{createMap,RouteFollower},{Marker}]=await Promise.all([import('@tiltshift-maps/sdk'),import('maplibre-gl')])
  const before=junction-position>1
  const map=window.map=await createMap({container:'map',renderer:p.get('renderer')||undefined,tiles:'/tiles/',quality:film?'high':'auto',
    theme:night?'night':'day',labels:!film,labelOptions:film?undefined:guidance(before),world:film||p.has('local')?false:undefined,interactive:!film,
    ...camera.viewAt(position,{...options,width:innerWidth,height:innerHeight}),
    attributionControl:{customAttribution:'<a href="https://data.cityofnewyork.us/">NYC Open Data</a>'}})
  routeLayers(map)
  const driver=new RouteFollower(map,camera,options).update(position)
  cursor(map,driver,Marker)
  return {map,driver,before}
}
await start().then(replay,error=>{
  if(film)throw error
  offline()
  console.warn('Could not start the 3D map',error)
})

async function replay({map,driver,before}){
  // Rebuild the street anchors on a new instruction, never on a GPS tick.
  const policy=()=>map.tiltshift.setLabelOptions({...guidance(before),safeAreas:controls.areas})
  const controls=film?undefined:labelAreas($('map'),'section,.back,nav,#recenter,.maplibregl-ctrl-attrib',policy)
  if(controls){
    policy()
    map.once('remove',controls.remove)
  }
  let frame,timer,lastTime,progress=-1,restoring=false
  let autoplay=p.has('play')
  // Safari can discard the GL context while the page is in the background.
  // Keep the play/pause intent and resume from the last displayed distance.
  map.on('webglcontextlost',()=>{
    restoring=true;lastTime=undefined
    if(sparse)driver.update(position)
  })
  map.on('webglcontextrestored',()=>map.once('style.load',()=>{
    restoring=false;progress=-1;seek(position)
    if(timer)startFeed()
  }))
  function seek(metres) {
    driver.update(metres)
    if(progress<0)display()
  }
  function display(){
    position=driver.position
    const fraction=position/length,arrived=position===length
    slider.value=String(fraction)
    slider.style.setProperty('--progress',fraction*100+'%')
    slider.setAttribute('aria-valuetext',Math.round(position)+' of '+Math.round(length)+' metres')
    instruction()
    if(controls&&before!==(junction-position>1)){
      before=!before
      policy()
    }
    if(!restoring&&(Math.abs(progress-fraction)>.0018||arrived||!fraction)){
      progress=fraction
      map.setPaintProperty('path','line-gradient',['step',['line-progress'],
        night?'#456b95':'#8fa8ce',progress,night?'#2ea8ff':'#116cfa'])
    }
  }
  driver.addEventListener('progress',()=>{
    display()
    if(timer&&position>=length)stop()
  })
  function stop(){
    autoplay=false
    cancelAnimationFrame(frame);frame=lastTime=undefined
    if(timer){
      clearInterval(timer);timer=undefined
      if(position<length)driver.update(position)
    }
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
  function startFeed(){
    clearInterval(timer)
    let metres=position,timestamp=0
    driver.track(metres,{timestamp,speed})
    timer=setInterval(()=>{
      // Timers keep running in a background tab. Frames do not.
      if(restoring||document.hidden)return
      metres=Math.min(length,metres+speed)
      timestamp+=1000
      driver.track(metres,{timestamp,speed:metres===length?0:speed})
    },1000)
  }
  function play(){
    autoplay=false
    if(frame||timer)return
    if(position>=length)seek(0)
    $('symbol').setAttribute('d','M5 3H10V21H5ZM14 3H19V21H14Z')
    $('play').setAttribute('aria-label','Pause route')
    if(sparse)startFeed()
    else frame=requestAnimationFrame(tick)
  }
  slider.oninput=()=>{stop();seek(length*Number(slider.value))}
  $('play').onclick=()=>frame||timer?stop():play()
  $('overview').onclick=()=>driver.mode==='overview'?driver.follow():driver.overview()
  $('recenter').onclick=()=>driver.follow()
  $('theme').onclick=()=>{
    night=!night;colors()
    map.tiltshift.setTheme(night?'night':'day')
    progress=-1
    display()
  }
  driver.addEventListener('modechange',()=>{
    $('recenter').hidden=driver.mode==='follow'
    $('overview').setAttribute('aria-pressed',driver.mode==='overview')
    $('overview').setAttribute('aria-label',driver.mode==='overview'?'Return to follow mode':'Show whole route')
  })
  map.on('resize',()=>{
    const {padding,overviewPadding}=insets()
    driver.setPadding(padding,overviewPadding)
  })
  map.on('remove',()=>{
    clearPlan()
    cancelAnimationFrame(frame)
    clearInterval(timer)
  })
  if(p.has('overview'))driver.overview({duration:0})
  seek(position)
  window.trip={seek,at,junction,length,play,stop,get position(){return position},get mode(){return driver.mode},
    get transitioning(){return driver.transitioning}}
  // A usable first frame can precede detailed facades by seconds. Let
  // someone steer immediately, even if a single detail tile stalls.
  function showControls(){
    const {frames,errors}=map.tiltshift.getStats()
    if(!frames){
      if(errors&&!plan.querySelector('button'))offline()
      return
    }
    map.off('render',showControls)
    window.removeEventListener('resize',sketch)
    document.body.classList.add('interactive')
    const reduced=matchMedia('(prefers-reduced-motion: reduce)').matches
    if(film||reduced){
      clearPlan()
      if(autoplay&&!reduced)play()
    }else{
      // A drag or a manual seek takes priority over the introductory fade.
      map.once('movestart',clearPlan)
      setTimeout(()=>{
        map.off('movestart',clearPlan)
        if(!plan.isConnected)return
        clearPlan()
        if(autoplay)play()
      },260)
    }
  }
  map.on('render',showControls)
  await map.tiltshift.whenIdle()
  document.body.classList.add('ready')
}
