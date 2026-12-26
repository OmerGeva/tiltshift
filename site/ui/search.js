// Landmarks answer every key press from memory. Addresses come from /search,
// once somebody pauses. The map draws beneath all of this, so a key press
// costs one small update per frame, the rows are reused and nothing blurs.
import {fits,indexPlaces,matchPlaces,needsStreet,nextPace,pauseFor,settled,tidy,worthAsking} from './query.js'

const rows=7,patience=8000,remembered=60
// Fast answers should not flash a placeholder.
const grace=110
const icons={
  landmark:'M4 21h16M6 21V9l6-5 6 5v12M10 21v-5h4v5M10 11h4',
  address:'M12 21s7-6.2 7-11.5a7 7 0 1 0-14 0C5 14.8 12 21 12 21ZM12 12a2.5 2.5 0 1 0 0-5 2.5 2.5 0 0 0 0 5Z',
  street:'M8 3 5 21M16 3l3 18M12 4v3M12 11v3M12 18v3'
}
icons.place=icons.area=icons.address

/** `near` is a city, or a rough position when the map is somewhere else. */
export function addSearch(root,{city,near}){
  const $=name=>root.querySelector(name)
  const field=$('form'),sheet=$('.found>div')
  const input=$('input'),panel=$('.found'),list=$('[role=listbox]'),bones=$('.bones'),note=$('.note'),credit=$('.credit'),clear=$('.clear')
  let index=[],open,queued
  let text='',local=[],remote=[],items=[],active=-1,failed=false,answered=''
  let timer,bonesTimer,request,off=false,resting=0,pace=180,last=0,frame=0,enter=false,waiting=false
  const cache=new Map()

  const pool=Array.from({length:rows},(_,i)=>{
    const li=document.createElement('li')
    li.id='found-'+i
    li.setAttribute('role','option')
    li.innerHTML='<svg viewBox="0 0 24 24" aria-hidden="true"><path/></svg><span><b></b><small></small></span>'
    li.hidden=true
    li.onclick=()=>choose(items[i])
    list.append(li)
    return {li,path:li.querySelector('path'),title:li.querySelector('b'),detail:li.querySelector('small')}
  })
  const show=(node,on)=>{if(node.hidden===on)node.hidden=!on}
  const write=(node,value)=>{if(node.textContent!==value)node.textContent=value}
  // Several answers and keys can land between two frames. Paint once.
  const paint=()=>{frame||=requestAnimationFrame(draw)}
  const gather=()=>text?[...local,...remote.filter(r=>!local.some(l=>same(l,r)))].slice(0,rows):local
  function draw(){
    frame=0
    const focused=field.contains(document.activeElement)||panel.contains(document.activeElement)
    items=gather()
    if(active>=items.length)active=-1
    pool.forEach(({li,path,title,detail},i)=>{
      const item=items[i]
      show(li,!!item)
      if(!item)return
      write(title,item.title);write(detail,item.detail)
      if(path.getAttribute('d')!==icons[item.kind])path.setAttribute('d',icons[item.kind])
      const on=String(i===active)
      if(li.getAttribute('aria-selected')!==on)li.setAttribute('aria-selected',on)
    })
    // An open list goes straight to placeholders, rather than away and back.
    const loading=waiting&&!remote.length&&(bones.dataset.due==='yes'||!items.length&&root.classList.contains('open'))
    show(bones,loading)
    const message=off&&text&&!items.length?'Address search is resting. Landmarks still work.':
      failed&&!remote.length&&!off?'Addresses are not answering. Try again in a moment.':
      needsStreet(text)?'Add a street name':
      text&&!items.length&&!waiting&&answered===text?'Nothing found':''
    write(note,message);show(note,!!message)
    show(credit,remote.length>0)
    show(clear,!!input.value)
    root.classList.toggle('filled',!!input.value)
    const visible=focused&&(items.length>0||loading||!!message)
    root.classList.toggle('typing',focused)
    root.classList.toggle('open',visible)
    input.setAttribute('aria-expanded',String(visible))
    if(active<0)input.removeAttribute('aria-activedescendant')
    else input.setAttribute('aria-activedescendant','found-'+active)
    list.setAttribute('aria-busy',String(waiting))
  }
  // A phone keyboard can shrink the visual viewport while leaving dvh unchanged.
  const viewport=window.visualViewport
  function fit(){
    if(!viewport||document.activeElement!==input)return
    root.style.setProperty('--visible',viewport.height+'px')
    if(active>=0)requestAnimationFrame(reveal)
  }
  viewport?.addEventListener('resize',fit)
  function reveal(){
    if(active<0||!root.classList.contains('open'))return
    const row=pool[active].li.getBoundingClientRect(),box=panel.getBoundingClientRect()
    if(row.bottom>box.bottom)panel.scrollTop+=Math.ceil(row.bottom-box.bottom)
    else if(row.top<box.top)panel.scrollTop-=Math.ceil(box.top-row.top)
  }
  panel.addEventListener('transitionend',reveal)
  // The bar opens to the height of its contents. The observer reports that
  // after layout, so this never forces one.
  new ResizeObserver(([{borderBoxSize:[box]}])=>{
    if(root.classList.contains('open'))root.style.setProperty('--found',Math.ceil(box.blockSize)+'px')
  }).observe(sheet)
  // The city gives its place to a long address on phones. Its name keeps its
  // own width, so the label can glide between the name and an icon.
  new ResizeObserver(([{borderBoxSize:[box]}])=>root.style.setProperty('--city',Math.ceil(box.inlineSize)+1+'px')).observe($('.pick button'))
  const same=(a,b)=>a.title.toLowerCase()===b.title.toLowerCase()&&a.city===b.city
  // Where the map was at the last key press. It may keep moving after that.
  let spot=''
  const key=()=>spot+'|'+text

  function keep(name,value){
    cache.delete(name);cache.set(name,value)
    if(cache.size>remembered)cache.delete(cache.keys().next().value)
  }
  function stop(){
    clearTimeout(timer);clearTimeout(bonesTimer)
    timer=undefined
    request?.abort();request=undefined
    waiting=false;bones.dataset.due=''
  }
  function change(){
    const now=performance.now(),before=text
    text=tidy(input.value)
    if(last)pace=nextPace(pace,now-last)
    last=now
    if(text===before&&!/\s$/.test(input.value)){paint();return}
    panel.scrollTop=0
    active=-1;enter=false;failed=false;spot=near()
    clearTimeout(timer);timer=undefined
    local=text?matchPlaces(index,text,city(),worthAsking(text)&&/^\d/.test(text)?2:4):suggestions()
    const known=cache.get(key())
    // After a failure, the next answer waits for the service to recover.
    const rest=resting-now,ready=!known&&worthAsking(text)&&!off
    if(!ready||rest>4000){
      stop()
      remote=known??[];failed=ready
      if(known){keep(key(),known);answered=text}
      paint();return
    }
    // What we have may still fit. Narrow it down now and check in a moment.
    remote=remote.filter(r=>fits(text,r))
    waiting=true
    if(!bones.dataset.due&&!remote.length){
      clearTimeout(bonesTimer)
      const quiet=settled(local,text)?700:grace
      bonesTimer=setTimeout(()=>{if(waiting){bones.dataset.due='yes';paint()}},quiet)
    }
    timer=setTimeout(ask,Math.max(rest,pauseFor(input.value.trimStart().toLowerCase(),{pace,answered:settled(local,text)})))
    paint()
  }
  async function ask(){
    clearTimeout(timer);timer=undefined
    const asked=text,name=key()
    // The previous request keeps going until here. It may still be useful.
    request?.abort()
    const mine=request=new AbortController()
    const late=setTimeout(()=>mine.abort(Error('Too slow')),patience)
    let found
    try{
      const answer=await fetch('/search?'+new URLSearchParams({q:asked,near:spot}),{signal:mine.signal})
      if(!answer.ok){
        const {off:closed}=await answer.json().catch(()=>({}))
        off=!!closed||answer.status===404
        // Give a busy service time to recover, without asking on every key.
        if(!off)resting=performance.now()+Math.min(60,Number(answer.headers.get('retry-after'))||10)*1000
        throw Error('Search returned HTTP '+answer.status)
      }
      found=(await answer.json()).results
      keep(name,found)
    }catch(error){
      if(mine!==request||mine.signal.aborted&&mine.signal.reason?.message!=='Too slow')return
      failed=true
    }finally{clearTimeout(late)}
    // An answer to a shorter text is only good for what still fits it.
    const current=name===key()
    if(!current){
      if(found&&text.startsWith(asked)){
        const some=found.filter(r=>fits(text,r))
        if(some.length&&waiting){remote=some;paint()}
      }
      return
    }
    request=undefined
    remote=found??[]
    if(found)answered=asked
    stop()
    if(enter){
      enter=false
      const first=local[0]&&settled(local,text)?local[0]:remote[0]??local[0]
      if(first){choose(first);return}
    }
    paint()
  }
  // Start with what is here. Small places have one or two landmarks, so fill up
  // with the best known one of each city.
  function suggestions(){
    const here=index.filter(p=>p.city===city()).slice(0,4)
    return [...here,...index.filter((p,i)=>p.city!==city()&&p.city!==index[i-1]?.city)].slice(0,4)
  }

  function choose(item){
    if(!item)return
    stop()
    input.value=item.title
    text=tidy(item.title);answered=text
    local=item.kind==='landmark'?[item]:[];remote=item.kind==='landmark'?[]:[item]
    active=-1
    input.blur()
    paint()
    if(open)open(item)
    else queued=item
  }
  function reset(){
    stop()
    input.value='';text='';remote=[];active=-1;failed=false;answered='';enter=false;queued=undefined
    local=suggestions()
    paint()
  }
  input.addEventListener('input',change,{passive:true})
  input.addEventListener('focus',()=>{
    fit()
    last=0
    if(!text)local=suggestions()
    input.select()
    paint()
  })
  root.addEventListener('focusout',()=>{
    // Focus lands on its next place after this event.
    setTimeout(()=>{if(document.activeElement!==input)enter=false;paint()},0)
  })
  // A tap on a row must not close the list before the click arrives.
  panel.addEventListener('pointerdown',e=>{if(!e.target.closest('a'))e.preventDefault()})
  panel.addEventListener('mousedown',e=>{if(!e.target.closest('a'))e.preventDefault()})
  clear.addEventListener('pointerdown',e=>e.preventDefault())
  clear.onclick=()=>{reset();input.focus();open?.()}
  field.addEventListener('submit',e=>{
    e.preventDefault()
    if(active>=0)return choose(items[active])
    if(!text)return
    // Don't guess while the better answer is on its way. Go once it is here.
    if(waiting&&!settled(local,text)){
      enter=true
      if(timer)void ask()
      return
    }
    // Enter can come before the frame that shows what the last key found.
    items=gather()
    if(items.length)choose(items[0])
    else if(failed&&!off&&performance.now()>=resting){
      failed=false;waiting=enter=true;bones.dataset.due='yes'
      paint();void ask()
    }
  })
  input.addEventListener('keydown',e=>{
    if(e.isComposing)return
    const step={ArrowDown:1,ArrowUp:-1}[e.key]
    if(step&&items.length){
      e.preventDefault()
      active=active<0?(step>0?0:items.length-1):active+step
      if(active<0||active>=items.length)active=-1
      reveal()
      paint()
    }else if(e.key==='Escape'){
      e.preventDefault()
      if(active>=0){active=-1;paint()}
      else input.blur()
    }
  })
  document.addEventListener('keydown',e=>{
    const typing=e.target.closest?.('input,textarea,select,[contenteditable]')
    if(e.key==='/'&&!typing&&!e.metaKey&&!e.ctrlKey&&!e.altKey||e.key.toLowerCase()==='k'&&(e.metaKey||e.ctrlKey)){
      e.preventDefault()
      input.focus()
    }
  })
  return {
    /** Landmarks, as soon as the catalog is here. */
    index(cities){
      index=indexPlaces(cities)
      if(document.activeElement===input||text){local=text?matchPlaces(index,text,city()):suggestions();paint()}
    },
    /** Where choices go. One made before the map was ready goes there now. */
    connect(handler){
      open=handler
      const item=queued
      queued=undefined
      if(item)handler(item)
    },
    get pending(){return !!queued},
    /** Another control moved the map elsewhere. */
    reset(){if(document.activeElement!==input&&input.value)reset()}
  }
}
