// Fetch while the map modules load. Some browsers download a fetch
// preload again, even for an identical same-origin request.
let files
export function startFiles(city){
  files=new Map()
  function start(path){
    const controller=new AbortController()
    const pending=fetch(path,{signal:controller.signal}).catch(()=>undefined)
    files.set(path,signal=>{
      if(signal?.aborted)controller.abort()
      else signal?.addEventListener('abort',()=>controller.abort(),{once:true})
      return pending
    })
  }
  start('/tiles/catalog.json')
  if(city&&/^[a-z0-9-]+$/.test(city)){
    for(const file of ['city.json','overview.bka','terrain.bkh'])start('/tiles/'+city+'/'+file)
  }
}

export function initialCatalog(loadCatalog){
  const pending=files
  files=undefined
  return loadCatalog(undefined,undefined,pending)
}
