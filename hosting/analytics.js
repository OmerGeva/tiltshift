// Visit counts for tiltshiftmaps.com. scripts/site.mjs adds this file to the
// public pages, so the SDK, previews and copies hosted elsewhere never have it.
// The small build, with click tracking added. It never loads further scripts.
import posthog from 'posthog-js/dist/module.slim.no-external'
import {AnalyticsExtensions} from 'posthog-js/dist/extension-bundles'
import {clean} from './scrub.js'
import {consent} from './consent.js'

const slug=/^[a-z0-9-]{1,80}$/
const $=id=>document.getElementById(id)

function start(){
  posthog.init(__TOKEN__,{
    // hosting/worker.js passes these on, so blockers and DNS filters see our address.
    api_host:location.origin+'/hello',
    ui_host:'https://us.posthog.com',
    defaults:'2026-08-30',
    __extensionClasses:AnalyticsExtensions,
    before_send:clean,
    // Page views, page leaves and clicks are enough. The flags request would
    // also carry the page address without passing through before_send.
    advanced_disable_flags:true,
    disable_session_recording:true,
    disable_surveys:true,
    capture_heatmaps:false,
    capture_dead_clicks:false,
    capture_exceptions:false
  })
  if(/^\/map(\.html)?$/.test(location.pathname)){
    // A cached copy of this script can run before the page is complete.
    if(document.readyState==='loading')addEventListener('DOMContentLoaded',watchMap)
    else watchMap()
  }
}
/** Which places people open, and whether the map works for them. */
function watchMap(){
  let last
  const place=()=>{
    const q=new URLSearchParams(location.search),city=q.get('city'),id=q.get('place')
    const key=city+'/'+id
    if(key===last||!slug.test(city??'')||!slug.test(id??''))return
    last=key
    posthog.capture('place_viewed',{city,place:id})
  }
  // The explorer updates its title right after each change of address.
  new MutationObserver(place).observe(document.querySelector('title'),{childList:true})
  place()
  const status=$('status'),late=status.hidden
  const settled=()=>{
    const failed=!status.hidden&&!!status.querySelector('a')
    if(!status.hidden&&!failed)return
    watch.disconnect()
    posthog.capture(failed?'map_failed':'map_loaded',late?{}:{seconds:Math.round(performance.now()/100)/10})
  }
  const watch=new MutationObserver(settled)
  watch.observe(status,{attributes:true,childList:true})
  settled()
}
// A local copy of the site must not add to the numbers.
if(/^(www\.)?tiltshiftmaps\.com$/.test(location.hostname))consent(start,()=>posthog.opt_out_capturing())
