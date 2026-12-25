// Choose the MapLibre build before any module loads. The build inlines this
// in each page. createMap makes the same choice, see src/backend.ts.
{
  const query=new URLSearchParams(location.search),asked=query.get('renderer')
  // The map goes blank in Safari 27.2 with WebGPU.
  const [,major=0,minor=0]=/Version\/(\d+)\.(\d+)/.exec(navigator.userAgent)??[]
  const steady=!/^Apple/.test(navigator.vendor)||+major>27||+major===27&&+minor>=3
  const terrain=document.documentElement.hasAttribute('data-terrain')&&!query.has('local')
  const gpu=asked&&asked!=='auto'?asked==='webgpu':!terrain&&!!navigator.gpu&&steady&&!/Firefox\//.test(navigator.userAgent)&&
    matchMedia('(hover:hover) and (pointer:fine)').matches
  // A retry needs a fresh module graph. WebKit may reuse the original
  // module even after its evaluation failed and the page was reloaded.
  const retry=query.has('retry3d'),version=retry?'?retry='+Date.now():''
  if(retry){
    const url=new URL(location.href)
    url.searchParams.delete('retry3d')
    history.replaceState(null,'',url)
  }
  const imports={'@tiltshift-maps/sdk':'./map.js'+version,'maplibre-gl':(gpu?'./maplibre-webgpu/':'./')+'maplibre-gl.mjs'+version}
  const map=document.createElement('script')
  map.type='importmap'
  map.textContent=JSON.stringify({imports})
  document.head.append(map)
  // The explorer shows a preview first and loads these after it.
  if(!retry&&!query.has('scene')&&document.currentScript.dataset.preload!==undefined)for(const href of Object.values(imports)){
    const link=document.createElement('link')
    link.rel='modulepreload'
    link.href=href
    link.fetchPriority='low'
    document.head.append(link)
  }
}
