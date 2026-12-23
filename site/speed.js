import {initialCatalog} from './ui/startup.js'

const get=id=>document.getElementById(id)
const [stats,progress,run,status,other]=['stats','progress','run','status','other'].map(get)
const q=new URLSearchParams(location.search),scene=q.has('scene')
const night=q.get('theme')==='night'
document.body.classList.toggle('night',night)
get('engine').textContent=scene?'Local':'MapLibre'
const next=new URL(location.href)
next.searchParams.delete('auto')
if(scene)next.searchParams.delete('scene')
else next.searchParams.set('scene','1')
other.href=next.href
other.textContent=scene?'Test with MapLibre':'Test the local renderer'
const path=[
  [-73.98966,40.74132,17.25,55,31,0],
  [-73.98365,40.75849,12.8,48,27,1200],
  [-73.97358,40.77155,14.25,48,21,1000],
  [-73.9662,40.7870,15.4,52,3,1000],
  [-73.9531,40.8006,14.7,52,-54,1000],
  [-73.9705,40.7788,13.4,36,-98,950],
  [-73.9771,40.7684,16.55,55,-152,1300]
]
const duration=path.reduce((n,p)=>n+p[5],0)
const view=([x,y,zoom,pitch,bearing])=>({center:[x,y],zoom,pitch,bearing})
const frame=()=>new Promise(r=>requestAnimationFrame(r))
const pct=(a,f)=>a.length?Math.round(a[Math.floor((a.length-1)*f)]*10)/10:0
let first,initial
function line(name,value,unit){
  const block=document.createElement('div'),title=document.createElement('dt')
  const data=document.createElement('dd'),suffix=document.createElement('b')
  title.textContent=name
  suffix.textContent=' '+unit
  data.append(value,suffix)
  block.append(title,data)
  return block
}
function display(rows){
  stats.replaceChildren(...rows.map(r=>line(...r)))
  stats.hidden=false
}
function failure(error){
  status.textContent=error.message||'Could not run this test.'
  document.body.classList.remove('running')
  progress.hidden=true
  run.disabled=true
}
async function start(){
  const opts={container:get('map'),city:'new-york',...view(path[0]),labels:!q.has('hide'),
    theme:night?'night':'day',quality:['low','high'].includes(q.get('quality'))?q.get('quality'):'auto',interactive:false}
  if(q.has('renderer'))opts.renderer=q.get('renderer')
  let map
  if(scene)map=new (await import('./tiltshift.js')).TiltshiftMap(opts)
  else {
    const {createMap,loadCatalog}=await import('./map.js')
    map=await createMap({...opts,catalog:await initialCatalog(loadCatalog)})
  }
  window.map=map
  const renderer=map.tiltshift||map
  await renderer.ready
  const waitStart=performance.now()
  for(;;){
    const data=renderer.getStats()
    if(data.overview||data.groundTiles){first=Math.round(performance.now());break}
    if(data.errors||performance.now()-waitStart>30000)throw Error('The map did not load. Check the connection and reload.')
    await frame()
  }
  initial=await renderer.whenIdle()
  display([['First map',first,'ms'],['Tiles',Math.round(initial.tileBytes/1000),'KB'],['Models',Math.round(initial.modelBytes/1000),'KB']])
  status.textContent='A seven-second flight from Fifth Avenue to the park. Keep this tab open and still.'
  run.disabled=false
  const perform=async()=>{
    document.body.classList.add('running')
    run.disabled=true
    progress.hidden=false
    progress.value=0
    map.jumpTo(view(path[0]))
    await renderer.whenIdle()
    const before=renderer.getStats()
    const start=performance.now(),intervals=[]
    let prev=start,lastFrame=before.frames,nextUpdate=0,peak=before.residentBytes
    let interrupted=false,overview=0,missing=0
    const signal=()=>{if(document.hidden)interrupted=true}
    document.addEventListener('visibilitychange',signal)
    const capture=()=>{
      const data=renderer.getStats()
      if(data.frames===lastFrame)return
      lastFrame=data.frames
      const t=performance.now()
      intervals.push(t-prev);prev=t
      if(data.overview)overview++
      if(!data.overview&&!data.groundTiles)missing++
      peak=Math.max(data.residentBytes,peak)
      if(t>=nextUpdate){
        progress.value=Math.min(1,(t-start)/duration)
        nextUpdate=t+200
        const recent=intervals.slice(-22)
        const fps=1000*recent.length/recent.reduce((a,b)=>a+b,0)
        display([['Frame rate',Math.round(fps),'fps'],['Scene',Math.round(data.residentBytes/1e6),'MB'],['Waiting',data.pending,'']])
      }
    }
    let raf
    const update=()=>{capture();raf=requestAnimationFrame(update)}
    if(scene)update()
    else map.on('render',capture)
    for(const p of path.slice(1)){
      await new Promise(resolve=>{
        if(scene){
          const off=map.on('moveend',()=>{off();resolve()})
          map.flyTo({...view(p),altitude:0},{duration:p[5],essential:true})
        }else{
          map.once('moveend',resolve)
          map.easeTo({...view(p),duration:p[5],essential:true})
        }
      })
    }
    const end=performance.now()
    if(scene)cancelAnimationFrame(raf)
    else map.off('render',capture)
    document.removeEventListener('visibilitychange',signal)
    const after=await renderer.whenIdle()
    const sorted=intervals.slice().sort((a,b)=>a-b)
    const result=window.report={engine:scene?'local':'MapLibre',first,initial,intervals,after,interrupted,
      viewport:[innerWidth,innerHeight,devicePixelRatio],fps:+(1000*intervals.length/(end-start)).toFixed(1),
      frames:intervals.length,ms:Math.round(end-start),p95:pct(sorted,.95),worst:pct(sorted,1),
      settle:Math.round(performance.now()-end),peakMB:+(peak/1e6).toFixed(1),overview,missing}
    display([['Frame rate',result.fps,'fps'],['95th pct.',result.p95,'ms'],['Slowest',result.worst,'ms'],
      ['First map',first,'ms'],['Peak scene',result.peakMB,'MB'],['Final detail',result.settle,'ms'],
      ['Tiles',Math.round(after.tileBytes/1000),'KB'],['Models',Math.round(after.modelBytes/1000),'KB'],
      ['Terrain',Math.round(after.terrainBytes/1000),'KB']])
    document.body.classList.remove('running')
    status.textContent=interrupted?'Interrupted. Keep this tab open for a valid result.':
      result.frames+' rendered frames over '+(result.ms/1000).toFixed(2)+' s. '+missing+' without a local base. '+after.errors+' load errors.'
    progress.hidden=true
    run.textContent='Run again'
    run.disabled=false
    window.dispatchEvent(new Event('measured'))
  }
  run.onclick=()=>perform().catch(failure)
  if(q.has('auto')&&!matchMedia('(prefers-reduced-motion: reduce)').matches)run.click()
}
start().catch(failure)
