// A list in the style of the map for a <select>. The select stays the source
// of truth, so the rest of the page reads and sets it as before.

/** Call sync() after a script changes the select. Browsers don't report that. */
export function addMenu(select,button){
  const label=button.querySelector('span'),list=document.createElement('ul')
  let rows=[],active=-1,typed='',typing
  list.id=select.id+'-menu'
  list.className='menu'
  list.tabIndex=-1
  list.hidden=true
  list.setAttribute('role','listbox')
  list.setAttribute('aria-label',select.getAttribute('aria-label'))
  button.setAttribute('aria-controls',list.id)
  // Not inside the search bar, which clips what grows out of it.
  button.closest('header,nav').append(list)

  function sync(){
    const text=select.selectedOptions[0]?.text??''
    if(label.textContent!==text)label.textContent=text
    button.setAttribute('aria-label',select.getAttribute('aria-label')+(text?': '+text:''))
    if(!list.hidden)fill()
  }
  // Scrollbars can be hidden, so an arrow at either edge says there is more.
  function edges(){
    list.classList.toggle('above',list.scrollTop>4)
    list.classList.toggle('below',list.scrollHeight-list.clientHeight-list.scrollTop>4)
  }
  function mark(i,scroll){
    rows[active]?.li.classList.remove('active')
    active=i
    const row=rows[i]?.li
    if(!row){list.removeAttribute('aria-activedescendant');return}
    row.classList.add('active')
    list.setAttribute('aria-activedescendant',row.id)
    if(scroll)row.scrollIntoView({block:scroll})
  }
  function fill(){
    rows=Array.from(select.options).filter(o=>!o.hidden).map((option,i)=>{
      const li=document.createElement('li')
      li.id=list.id+'-'+i
      li.setAttribute('role','option')
      li.setAttribute('aria-selected',option.selected)
      li.textContent=option.text
      li.onclick=()=>choose(i)
      return {li,option}
    })
    list.replaceChildren(...rows.map(r=>r.li))
    mark(rows.findIndex(r=>r.option.selected),'center')
    edges()
  }
  function open(){
    list.hidden=false
    button.setAttribute('aria-expanded','true')
    fill()
    list.focus({preventScroll:true})
  }
  function close(back){
    if(list.hidden)return
    list.hidden=true
    button.setAttribute('aria-expanded','false')
    list.replaceChildren()
    rows=[];active=-1;typed=''
    if(back)button.focus({preventScroll:true})
  }
  function choose(i){
    const option=rows[i]?.option
    if(!option)return
    const changed=!option.selected
    option.selected=true
    close(true)
    sync()
    if(changed)select.dispatchEvent(new Event('change',{bubbles:true}))
  }
  // As in a native menu, letters jump to a name. The same one again moves on.
  function find(key){
    clearTimeout(typing)
    typing=setTimeout(()=>{typed=''},700)
    typed+=key.toLowerCase()
    const again=[...typed].every(c=>c===typed[0]),text=again?typed[0]:typed
    const from=again?active+1:Math.max(0,active)
    for(let n=0;n<rows.length;n++){
      const i=(from+n)%rows.length
      if(rows[i].option.text.toLowerCase().startsWith(text)){mark(i,'nearest');return}
    }
  }
  list.addEventListener('scroll',edges,{passive:true})
  new ResizeObserver(edges).observe(list)
  // Only the arrows are the list itself. The rows cover the rest.
  list.addEventListener('click',e=>{
    if(e.target!==list)return
    const box=list.getBoundingClientRect(),down=e.clientY>box.top+box.height/2
    const still=matchMedia('(prefers-reduced-motion:reduce)').matches
    list.scrollBy({top:(down?1:-1)*(list.clientHeight-100),behavior:still?'instant':'smooth'})
  })
  button.addEventListener('click',()=>list.hidden?open():close(true))
  button.addEventListener('keydown',e=>{
    if(e.key!=='ArrowDown'&&e.key!=='ArrowUp')return
    e.preventDefault()
    open()
  })
  list.addEventListener('keydown',e=>{
    const last=rows.length-1,to={ArrowDown:Math.min(last,active+1),ArrowUp:Math.max(0,active-1),
      Home:0,End:last,PageDown:Math.min(last,active+7),PageUp:Math.max(0,active-7)}[e.key]
    if(to!==undefined)mark(to,'nearest')
    else if(e.key==='Enter'||e.key===' '&&!typed)choose(active)
    else if(e.key==='Escape')close(true)
    else if(e.key==='Tab'){close(true);return}
    else if(e.key.length===1&&!e.metaKey&&!e.ctrlKey&&!e.altKey)find(e.key)
    else return
    e.preventDefault()
    e.stopPropagation()
  })
  document.addEventListener('pointerdown',e=>{
    if(!list.contains(e.target)&&!button.contains(e.target))close()
  },true)
  list.addEventListener('focusout',e=>{if(e.relatedTarget&&!button.contains(e.relatedTarget))close()})
  // The select itself can still change, from a test or a browser extension.
  select.addEventListener('change',sync)
  sync()
  return {sync}
}
