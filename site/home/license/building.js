// The page works without this. It only switches the light.
const root=document.documentElement,theme=()=>root.classList.contains('night')?'night':'day'
const paint=()=>{
  document.getElementById('theme').setAttribute('aria-checked',theme()==='night')
  document.querySelector('meta[name=theme-color]').content=theme()==='night'?'#20283c':'#f4f1ed'
  for(const image of document.querySelectorAll('.shot img')){
    const next=image.getAttribute('src').replace(/-(day|night)\.webp/,`-${theme()}.webp`)
    if(next!==image.getAttribute('src'))image.src=next
  }
}
document.getElementById('theme').onclick=()=>{
  root.classList.toggle('night')
  try{localStorage.setItem('bk-theme',theme())}catch{}
  paint()
}
paint()
const scrolled=()=>root.classList.toggle('scrolled',scrollY>12)
addEventListener('scroll',scrolled,{passive:true});scrolled()
