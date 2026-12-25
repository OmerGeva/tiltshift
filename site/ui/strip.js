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
export function fillStrip(root=document.documentElement){
  const turned=matchMedia('(orientation:landscape)')
  const fit=()=>{
    const strip=stripWidth({userAgent:navigator.userAgent,width:root.clientWidth,screen,landscape:turned.matches})
    root.style.setProperty('--strip',strip+'px')
    root.classList.toggle('strip',strip>0)
  }
  addEventListener('resize',fit)
  fit()
}
