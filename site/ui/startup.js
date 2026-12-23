// Fetch while the map modules load. Some browsers download a fetch
// preload again, even for an identical same-origin request.
let files,ready
// With a preview, the overview can wait until the visible city is complete.
export function startFiles(city,{view,place,preview}={}){
  // The page may collect these before the catalog has named a city.
  const early=files=new Map()
  const start=path=>{
    const controller=new AbortController()
    const pending=fetch(path,{signal:controller.signal}).catch(()=>undefined)
    early.set(path,signal=>{
      if(signal?.aborted)controller.abort()
      else signal?.addEventListener('abort',()=>controller.abort(),{once:true})
      return pending
    })
    return pending
  }
  const region=id=>{
    for(const file of ['city.json','terrain.bkh',...preview?[]:['overview.bka']])start('/tiles/'+id+'/'+file)
  }
  const catalog=start('/tiles/catalog.json')
  if(city){
    if(/^[a-z0-9-]+$/.test(city))region(city)
  }else if(view||place){
    // The small catalog says which city, if any, a shared link opens on.
    ready=catalog.then(async response=>{
      if(!response?.ok)return
      const {cities}=await response.clone().json()
      const found=cities.find(c=>view?covers(c,view):c.places.some(p=>p.id===place))
      if(found&&/^[a-z0-9-]+$/.test(found.id))region(found.id)
    }).catch(()=>undefined)
  }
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
  return loadCatalog(undefined,undefined,pending)
}
