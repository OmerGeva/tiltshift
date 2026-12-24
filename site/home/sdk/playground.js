import {colors,examples,initial,modelFor,opening,paint,snippet} from './examples.js'

import {release} from './release.js'
const $=id=>document.getElementById(id)
const message=text=>{$('said').textContent=text}
const requested=()=>new URLSearchParams(location.search).get('example')
const copyLabel='Copy JavaScript'
export function playground({theme,setTheme,onReady}){
  const tabs=[...document.querySelectorAll('[data-run]')]
  const screen=$('code-map'),tools=$('sample-tools'),status=$('map-status'),source=$('snippet').querySelector('code')
  const state=initial()
  let active=tabs.some(tab=>tab.dataset.run===requested())?requested():'highlight'
  let map,library,pending,overlay,version=0

  const setup=$('show-setup')
  let full=false
  setup.onclick=()=>{full=!full;code()}
  function code(keepScroll=false){
    setup.hidden=active==='start'
    setup.setAttribute('aria-pressed',String(full))
    setup.textContent=full?'Show snippet':'Include setup'
    paint(source,snippet(active,state,theme(),release.tiles,full?'js':'snippet'))
    if(!keepScroll)$('snippet').querySelector('pre').scrollTo(0,0)
  }
  function control(text,select){
    const b=document.createElement('button')
    b.type='button';b.textContent=text;b.onclick=select
    tools.append(b)
    return b
  }
  function options(choices,selected,change){
    const buttons=choices.map(([value,label])=>{
      const button=control(label,()=>{
        for(const b of buttons)b.setAttribute('aria-pressed',String(b===button))
        change(value);code()
      })
      button.setAttribute('aria-pressed',String(value===selected))
      return button
    })
    return buttons
  }
  function slider(label,key,max){
    const input=document.createElement('input'),value=document.createElement('output')
    input.type='range';input.min='0';input.max=max;input.value=Math.round(state[key]*100)
    input.setAttribute('aria-label',label)
    input.oninput=()=>{
      value.textContent=input.value+'%'
      state[key]=+input.value/100
      if(active==='route'&&overlay){
        overlay.pause()
        overlay.driver.follow({duration:0}).update(state.progress*overlay.driver.route.length)
      }else overlay?.update({[key]:state[key]})
      code()
    }
    value.textContent=input.value+'%'
    tools.append(label,input,value)
  }
  const picker=$('model-file')
  picker.onchange=async()=>{
    const file=picker.files[0],icon=overlay?.icon
    picker.value=''
    if(!file||!icon)return
    try{
      if(file.size>2*1024*1024)throw RangeError('Choose an OBJ up to 2 MiB.')
      const obj=await file.text()
      if(icon!==overlay?.icon)return
      const model={obj,color:'#146eff'}
      icon.update({model})
      state.model=model;state.file=file.name
      controls();code()
      tools.querySelector('.open-model').focus({preventScroll:true})
      message('Opened '+file.name)
    }catch(error){
      if(icon!==overlay?.icon)return
      const note='Could not open this OBJ. '+error.message
      $('note').textContent=note;message(note)
    }
  }
  function controls(){
    tools.replaceChildren()
    if(active==='highlight'){
      const names=['Gold','Blue','Jade','Violet','Pink']
      const swatches=options(colors.map((v,i)=>[v,names[i]]),state.color,value=>{
        state.color=value;overlay?.update({color:value})
      })
      swatches.forEach((b,i)=>{
        b.className='swatch';b.setAttribute('aria-label',names[i]);b.title=names[i]
        b.style.setProperty('--swatch',colors[i]);b.textContent=''
      })
    }else if(active==='model'){
      options([['arrow','Arrow'],['taxi','Taxi'],['plane','Custom']],state.model,value=>{
        state.model=value;overlay?.icon.update({model:modelFor(value)})
        pick.setAttribute('aria-pressed','false')
        $('note').textContent=examples.model.note
      })
      const pick=control('Open OBJ',()=>picker.click())
      const custom=typeof state.model==='object'
      pick.className='open-model';pick.disabled=!overlay?.icon
      pick.setAttribute('aria-pressed',String(custom))
      if(custom)$('note').textContent=state.file+' is embedded in the HTML download. For the copied code, serve the file beside your page.'
    }else if(active==='route')slider('Trip','progress',100)
    else if(active==='area')slider('Buildings','buildingOpacity',80)
    else if(active==='fly')control('Replay flight',run)
    else if(active==='night')control('Switch to '+(theme()==='day'?'night':'day'),()=>choose('night'))

  }
  function choose(id,link=true){
    active=id
    if(id==='night'){
      state.theme=theme()==='day'?'night':'day'
      setTheme(state.theme)
    }
    for(const tab of tabs){
      const on=tab.dataset.run===id
      tab.setAttribute('aria-selected',String(on));tab.tabIndex=on?0:-1
    }
    $('snippet').setAttribute('aria-labelledby','tab-'+id)
    $('example-title').textContent=examples[id].title
    $('note').textContent=examples[id].note
    $('example-doc').href='/home/sdk/#'+id
    if(link){
      const url=new URL(location.href)
      url.searchParams.set('example',id);url.hash='code'
      history.replaceState(history.state,'',url)
    }
    controls();code()
    if(link||pending)run()
  }
  tabs.forEach((tab,i)=>{
    tab.onclick=()=>choose(tab.dataset.run)
    tab.onkeydown=e=>{
      const next={ArrowLeft:i-1,ArrowRight:i+1,Home:0,End:tabs.length-1}[e.key]
      if(next===undefined)return
      e.preventDefault()
      const t=tabs[(next+tabs.length)%tabs.length]
      t.focus();choose(t.dataset.run)
    }
  })
  const save=$('download-example'),help=$('save-help'),hint=help.textContent
  save.onclick=async()=>{
    const id=active,values={...state},light=theme()
    save.disabled=true;help.textContent='Preparing the map and both workers…'
    try{
      const {download}=await import('./download.js')
      await download(id,values,light)
      help.textContent=hint
    }catch{help.textContent='Download failed. Check your connection and try again.'}
    finally{save.disabled=false}
  }
  const copy=$('copy-sample')
  copy.onclick=async()=>{
    try{
      await navigator.clipboard.writeText(source.textContent)
      message('JavaScript copied')
      copy.title='Copied';copy.classList.add('copied')
      setTimeout(()=>{copy.title=copyLabel;copy.classList.remove('copied')},1700)
    }catch{getSelection().selectAllChildren(source);message('Code selected. Use Copy to copy it.')}
  }
  async function open(){
    const css=document.createElement('link')
    css.rel='stylesheet';css.href='/maplibre-gl.css'
    const ready=new Promise((resolve,reject)=>{
      css.onload=resolve;css.onerror=reject;document.head.append(css)
    })
    const [{createMap,RouteCamera,RouteFollower},lib]=await Promise.all([import('@tiltshift-maps/sdk'),import('maplibre-gl'),ready])
    library={Marker:lib.Marker,RouteCamera,RouteFollower}
    const next=await createMap({
      container:screen,...opening('start',theme()),scrollZoom:false,cooperativeGestures:true,
      attributionControl:{compact:true},onError:()=>{status.hidden=false;status.textContent='Some city details could not load.'}
    })
    onReady(next.tiltshift)
    return next
  }
  function reset(){
    if(!map)return
    if(active==='route'&&overlay?.driver){
      overlay.driver.follow({duration:0})
      return
    }
    map.stop()
    const view=examples[active].view
    if(view){
      const fit=Math.min(screen.clientWidth/900,screen.clientHeight/560)
      const zoom=active==='model'?view.zoom:view.zoom+Math.log2(active==='popover'?Math.max(.62,fit):fit)
      map.jumpTo({elevation:0,...view,zoom})
    }else map.tiltshift.show('flatiron',{duration:0})
  }
  function clear(){
    if(typeof overlay==='function')overlay()
    else if(overlay){
      overlay.driver?.destroy()
      overlay.button?.remove();overlay.line?.remove()
      overlay.remove?.()
      overlay.icon?.remove();overlay.marker?.remove()
      overlay.detach?.();overlay.pin?.remove()
    }
    map.tiltshift.closePopover()
    overlay=undefined
  }
  async function run(){
    const ticket=++version
    delete screen.dataset.ready
    try{
      map=await (pending??=open())
      if(ticket!==version)return
      clear();reset()
      overlay=examples[active].run?.(map,{...state,model:modelFor(state.model)},library)
      if(active==='route'){
        const {driver}=overlay
        const slider=tools.querySelector('input'),value=tools.querySelector('output')
        driver.addEventListener('progress',()=>{
          const percent=Math.round(100*driver.position/driver.route.length)
          if(percent===slider.valueAsNumber)return
          slider.value=percent
          value.textContent=percent+'%'
          state.progress=percent/100
          code(true)
        })
      }
      if(active==='model')tools.querySelector('.open-model').disabled=false
      await map.tiltshift.whenIdle()
      if(ticket!==version)return
      status.hidden=true;screen.dataset.ready=active
    }catch{
      if(ticket!==version)return
      if(!map)pending=undefined
      status.hidden=false;status.textContent='Map unavailable. '
      const retry=document.createElement('button')
      retry.textContent='Try again';retry.onclick=run;status.append(retry)
    }
  }
  $('reset-view').onclick=()=>{reset();if(active==='popover')map?.tiltshift.popover('flatiron')}
  choose(active,false)
  new IntersectionObserver((entries,observer)=>{
    if(!entries.some(e=>e.isIntersecting))return
    observer.disconnect()
    if(!pending)run()
  },{rootMargin:'250px'}).observe(screen)
  new ResizeObserver(()=>{if(examples[active].view)reset()}).observe(screen)
  new MutationObserver(()=>{
    if(active==='start'||active==='night'){
      state.theme=theme();controls();code()
    }
  }).observe($('theme'),{attributes:true,attributeFilter:['aria-checked']})
}
