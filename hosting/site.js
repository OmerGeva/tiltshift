import {frame,snapshot} from './snapshot.js'
// The same pinned catalog as the browser, bundled once with the Worker.
import cities from '../.cache/share-index.json' with {type:'json'}
import page from '../.cache/building-shell.json' with {type:'json'}
import {buildingPage} from './building.js'
import {describe,sharePage} from './share.js'
import worker from './worker.js'
import {search} from './addresses.js'
import {authorship} from './authorship/api.js'
import deployment from '../.cache/authorship.json' with {type:'json'}

export default {
  fetch(request,env,ctx){
    const url=new URL(request.url)
    if(url.pathname==='/search')return search(request,env,ctx,cities)
    if(url.pathname.startsWith('/api/authorship/')||url.pathname.startsWith('/api/models/'))
      return authorship(request,env.AUTHORSHIP,deployment)
    if(url.pathname==='/snapshot'){
      const current=describe(url,cities,false)
      const fallback=()=>env.ASSETS.fetch(new Request(new URL(current.path,url),{method:request.method}))
      return snapshot(request,env,fallback,current.revision)
    }
    const legacy=url.pathname==='/'&&['city','place','view','local'].some(k=>url.searchParams.has(k))
    if((url.pathname==='/map'||legacy)&&['GET','HEAD'].includes(request.method))
      return sharePage(request,env.ASSETS,cities,!!env.SHOTS&&!!(env.BROWSER||frame(url.searchParams)?.id))
    if(url.pathname.startsWith('/buildings/')&&['GET','HEAD'].includes(request.method))
      return buildingPage(request,env.ASSETS,cities,page)
    return worker.fetch(request,env)
  }
}
