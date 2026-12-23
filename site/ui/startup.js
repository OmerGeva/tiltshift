// Fetch while the map modules load. Some browsers download a fetch
// preload again, even for an identical same-origin request.
let files,ready
// The deployed site has copies of the opening files at its own address. They
// share the connection of the page instead of waiting for the tile host's.
const {files:near={},host}=typeof __NEAR__==='undefined'?{}:__NEAR__
// With a preview, the overview can wait until the visible city is complete.
export function startFiles(city,{view,place,preview,windows,first,world}={}){
  // The page may collect these before the catalog has named a city.
  ready=undefined
  const early=files=new Map(),requests=new Map()
  const start=path=>{
    const controller=new AbortController()
    requests.set(path,controller)
    const pending=fetch(near[path]??path,{signal:controller.signal}).then(r=>r.ok?r:undefined,()=>undefined)
    early.set(path,signal=>{
      if(signal?.aborted)controller.abort()
      else signal?.addEventListener('abort',()=>controller.abort(),{once:true})
      return pending
    })
    return pending
  }
  const region=id=>{
    const root='/tiles/'+id+'/'
    start(root+'city.json')
    if(!windows?.[id])start(root+'terrain.bkh')
    if(!preview)start(root+'overview.bka')
    const home=first?.[id]
    if(home&&!view&&(!place||home.id===place)&&innerWidth>=360&&innerHeight>=600){
      start(windows[id][0].core)
      for(const file of home.files)start(file)
    }
  }
  // The next tiles do come from there. Not every browser follows a
  // preconnect hint, and a request without a body costs about as little.
  if(host)fetch(host,{method:'HEAD'}).catch(()=>{})
  let redirected=false
  const directory='/tiles/catalog.json',catalog=start(directory)
  if(city){
    if(/^[a-z0-9-]+$/.test(city))region(city)
  }else if(view||place){
    // The small catalog says which city, if any, a shared link opens on.
    ready=catalog.then(async response=>{
      if(!response?.ok)return
      const {cities}=await response.clone().json()
      if(redirected)return
      const found=view?regionAt(cities,view):cities.find(c=>c.places.some(p=>p.id===place))
      if(found&&/^[a-z0-9-]+$/.test(found.id))region(found.id)
      else if(view)world?.()
    }).catch(()=>undefined)
  }
  // A different city chosen while the scripts load owns the connection.
  // Reuse the catalog, even if its request is still in progress.
  return id=>{
    redirected=true
    for(const [path,controller] of requests){
      if(path===directory)continue
      controller.abort()
      requests.delete(path)
      early.delete(path)
    }
    view=place=undefined
    if(/^[a-z0-9-]+$/.test(id))region(id)
  }
}

export function regionAt(cities,view){
  return cities.find(c=>covers(c,view))
}

function covers({origin,scale,bounds:[w,s,e,n],coverage},[lng,lat,zoom]){
  const x=(lng-origin[0])*scale[0],y=(lat-origin[1])*scale[1]
  if(!(zoom>11&&x>=w&&x<e&&y>=s&&y<n))return false
  const {width,height,values}=coverage
  return atob(values).charCodeAt(Math.floor((y-s)/(n-s)*height)*width+Math.floor((x-w)/(e-w)*width))>95
}

export async function initialCatalog(loadCatalog){
  const pending=files
  files=undefined
  await ready
  const catalog=await loadCatalog(undefined,undefined,pending)
  // Only the site has this tile-specific index. The SDK accepts any catalog.
  if(typeof __SURVEY_GAPS__!=='undefined'&&!new URLSearchParams(location.search).has('local')){
    for(const {id,coverage} of catalog.cities){
      const gaps=__SURVEY_GAPS__[id]
      if(!gaps||gaps.width!==coverage.width||gaps.height!==coverage.height)continue
      const data=atob(coverage.values).split('')
      for(const [start,end] of gaps.runs)data.fill('\0',start,end)
      coverage.values=btoa(data.join(''))
    }
  }
  return catalog
}
