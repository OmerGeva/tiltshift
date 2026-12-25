// On the closed iPhone Duo, Safari keeps its controls in a glass column beside
// the page and shows whatever part of the document runs on below it. Nothing
// else reports a screen that is this little wider than the page.
// https://webkit.org/blog/18486/webkit-features-for-safari-27-1/
export function stripWidth({userAgent,width,screen:{width:a,height:b},landscape}){
  if(!/iPhone/.test(userAgent))return 0
  // The screen keeps its upright size when the phone turns.
  const gap=Math.round((landscape?Math.max(a,b):Math.min(a,b))-width)
  return gap>=40&&gap<=200?gap:0
}
// Apps such as X have a column too, but don't show the page there. They leave
// Safari's name out, or report a margin at the top that Safari doesn't.
export const drawsStrip=({userAgent,inset})=>/ Version\/\S+ .*Safari\//.test(userAgent)&&!inset
export function fillStrip(root=document.documentElement){
  const turned=matchMedia('(orientation:landscape)')
  const fit=()=>{
    const strip=stripWidth({userAgent:navigator.userAgent,width:root.clientWidth,screen,landscape:turned.matches})
    const inset=parseFloat(getComputedStyle(document.getElementById('strip')).paddingTop)
    const drawn=strip>0&&drawsStrip({userAgent:navigator.userAgent,inset})
    root.style.setProperty('--strip',(drawn?strip:0)+'px')
    root.classList.toggle('strip',strip>0)
    root.classList.toggle('column',drawn)
  }
  // The size of the screen can follow a moment after the page's, on unfolding.
  let later
  const settle=()=>{fit();clearTimeout(later);later=setTimeout(()=>{fit();later=setTimeout(fit,900)},300)}
  addEventListener('resize',settle)
  turned.addEventListener('change',settle)
  settle()
}
