import {examples,initial,opening,paint,planeSource,snippet} from './examples.js'
const $=id=>document.getElementById(id)
const theme=()=>document.documentElement.classList.contains('night')?'night':'day'
const links=[...document.querySelectorAll('#topics a')]
const sections=links.map(link=>document.querySelector(link.hash))
const status=$('announcement'),toggle=$('contents'),filter=$('filter')
const compact=matchMedia('(max-width:840px)')
const expand=on=>toggle.setAttribute('aria-expanded',String(on))
toggle.onclick=()=>expand(toggle.getAttribute('aria-expanded')!=='true')
for(const a of links)a.addEventListener('click',()=>expand(false))
filter.oninput=()=>{
  const query=filter.value.trim().toLowerCase()
  for(const a of links)a.hidden=!(a.textContent+' '+a.dataset.find).toLowerCase().includes(query)
  for(const group of document.querySelectorAll('#topics div'))group.hidden=!group.querySelector('a:not([hidden])')
  $('none').hidden=links.some(a=>!a.hidden)
}
filter.onkeydown=e=>{
  if(e.key==='Enter')links.find(a=>!a.hidden)?.click()
  if(e.key==='Escape'){
    filter.value='';filter.oninput()
    if(compact.matches){expand(false);toggle.focus()}
  }
}
let current,frame
function sync(){
  frame=undefined
  const atEnd=document.documentElement.scrollHeight-scrollY-innerHeight<4
  const i=atEnd?links.length-1:Math.max(0,sections.findLastIndex(s=>s.getBoundingClientRect().top<=160))
  if(current===links[i])return
  current?.removeAttribute('aria-current')
  current=links[i];current.setAttribute('aria-current','location')
  toggle.firstChild.textContent=current.textContent+' '
}
addEventListener('scroll',()=>{frame??=requestAnimationFrame(sync)},{passive:true})
sync()

for(const pre of document.querySelectorAll('main pre')){
  const id=pre.dataset.recipe??pre.dataset.full
  const state=initial()
  const text=id?snippet(id,state,'day',undefined,pre.hasAttribute('data-full')?'js':'snippet'):
    pre.hasAttribute('data-mesh')?'const plane = '+planeSource()+'\n\nicon.update({model: plane})':
    pre.textContent
  const block=document.createElement('div'),bar=document.createElement('div'),label=document.createElement('span')
  const button=document.createElement('button'),code=pre.firstElementChild??document.createElement('code')
  block.className='block';bar.className='code-heading'
  block.dataset.lang=label.textContent=pre.dataset.lang??'JavaScript'
  bar.append(label)
  const topic=pre.closest('section').id
  if((id||topic==='popover')&&!pre.closest('section').querySelector('.code-heading a')){
    const link=document.createElement('a')
    link.textContent='Try it ↗';link.href='/?example='+(id??topic)+'#code';bar.append(link)
  }
  button.textContent='Copy'
  button.setAttribute('aria-label','Copy '+label.textContent+' in '+links.find(a=>a.hash==='#'+topic).textContent)
  button.onclick=async()=>{
    try{
      await navigator.clipboard.writeText(code.textContent)
      button.textContent='Copied';status.textContent='Copied '+label.textContent
      setTimeout(()=>{button.textContent='Copy'},1600)
    }catch{getSelection().selectAllChildren(code);status.textContent='Code selected. Use Copy to copy it.'}
  }
  bar.append(button)
  pre.before(block);block.append(bar,pre);pre.tabIndex=0
  if(!pre.dataset.lang)paint(code,text)
  pre.replaceChildren(code)
}

fetch('/home/sdk/release.json').then(r=>r.json()).then(release=>{
  document.querySelector('[data-tiles]').textContent=release.tiles
  for(const pre of document.querySelectorAll('pre[data-full]'))
    paint(pre.querySelector('code'),snippet(pre.dataset.full,initial(),'day',release.tiles,'js'))
  if(release.package)document.querySelector('[data-package]').textContent=release.package
}).catch(()=>{document.querySelector('[data-tiles]').textContent='Use the id from tiles.json in https://tiles.tiltshiftmaps.com/p/ID/'})

const save=$('download'),note=$('feedback'),defaultNote=note.textContent
save.onclick=async()=>{
  save.disabled=true;note.textContent='Preparing your HTML file…'
  try{
    const {download}=await import('./download.js')
    await download('popover',initial(),theme())
    note.textContent=defaultNote
  }catch{note.textContent='Download failed. Check your connection and try again.'}
  finally{save.disabled=false}
}

let map
const light=$('light')
light.setAttribute('aria-checked',String(theme()==='night'))
light.onclick=()=>{
  document.documentElement.classList.toggle('night')
  light.setAttribute('aria-checked',String(theme()==='night'))
  try{localStorage.setItem('bk-theme',theme())}catch{}
  map?.tiltshift.setTheme(theme())
}

async function show(){
  const {createMap}=await import('tiltshift')
  const init=opening('popover',theme())
  const frame=()=>{
    const {clientHeight:h,clientWidth:w}=$('preview')
    return {...examples.popover.view,elevation:w<450?77:60,zoom:init.zoom+Math.log2(Math.max(.52,Math.min(h/560,w/900)))}
  }
  map=await createMap({...init,...frame(),container:'preview',scrollZoom:false,cooperativeGestures:true})
  examples.popover.run(map)
  $('reset').onclick=()=>{
    map.jumpTo(frame())
    map.tiltshift.popover('flatiron')
  }
  await map.tiltshift.whenIdle()
  $('wait').hidden=true
}
new IntersectionObserver((entries,observer)=>{
  if(!entries.some(e=>e.isIntersecting))return
  observer.disconnect()
  show().catch(()=>{$('wait').textContent='Map unavailable. The examples below still work.'})
}).observe($('preview'))
