const root=document.documentElement
const theme=document.querySelector('#theme')
theme.setAttribute('aria-checked',root.classList.contains('night'))
theme.onclick=()=>{
  const night=root.classList.toggle('night')
  theme.setAttribute('aria-checked',night)
  try{localStorage.setItem('bk-theme',night?'night':'day')}catch{}
}
const scroll=()=>root.classList.toggle('scrolled',scrollY>12)
addEventListener('scroll',scroll,{passive:true})
scroll()

const films=document.querySelectorAll('video')
for(const film of films){
  // Keep the poster clear of native loading controls until playback begins.
  film.controls=false
  const play=document.createElement('button')
  play.className='play-film'
  play.setAttribute('aria-label','Play video: '+film.closest('article').querySelector('h2').textContent)
  play.innerHTML='<span>1:00</span>'
  film.after(play)
  play.onclick=()=>{
    film.controls=true
    play.remove()
    film.focus()
    film.play().catch(()=>{ /* Native controls remain available for retry. */ })
  }
  film.onplay=()=>{
    for(const other of films)if(other!==film)other.pause()
  }
}
