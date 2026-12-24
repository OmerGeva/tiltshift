import {snapshot} from './snapshot.js'
// The same pinned catalog as the browser, bundled once with the Worker.
import cities from '../.cache/share-index.json' with {type:'json'}
import {sharePage} from './share.js'
import worker from './worker.js'

export default {
  fetch(request,env){
    const url=new URL(request.url)
    if(url.pathname==='/snapshot')return snapshot(request,env)
    const legacy=url.pathname==='/'&&['city','place','view','local'].some(k=>url.searchParams.has(k))
    if((url.pathname==='/map'||legacy)&&['GET','HEAD'].includes(request.method))
      return sharePage(request,env.ASSETS,cities,!!env.SHOTS)
    return worker.fetch(request,env)
  }
}
