// Use only the reviewed model rows when a second release finishes first.
import {buildingNumbers} from '../tests/website/nyc.mjs'
const ordered=(a,b)=>a.order-b.order||(a.id<b.id?-1:1)
export function withModels(current,built,ids){
  const landmarks=[...current.landmarks.filter(m=>!ids.has(m.id)),...built.landmarks.filter(m=>ids.has(m.id))].sort(ordered)
  const home=Object.fromEntries(Object.keys(current.home).map(k=>[k,landmarks[0][k]]))
  return {...current,landmarks,home}
}
export function placeLinks(landmarks){
  const keys=['id','name','center','zoom','pitch','bearing','altitude','group','frame','order']
  return [...landmarks].sort((a,b)=>(a.group==='detail')-(b.group==='detail'))
    .map(m=>Object.fromEntries(keys.map(key=>[key,m[key]])))
}
export function withAudit(current,built,ids){
  const models=[...current.models.filter(m=>!ids.has(m.id)),...built.models.filter(m=>ids.has(m.id))].sort((a,b)=>a.id<b.id?-1:1)
  const all={...built.live.buildings,...current.live.buildings}
  const bins=new Set(models.flatMap(m=>m.sources.filter(s=>s.dataset==='nyc-footprints').flatMap(s=>buildingNumbers(s.record))))
  const buildings=Object.fromEntries([...bins].filter(id=>all[id]).map(id=>[id,all[id]]))
  return {...current,models,live:{...current.live,cited:bins.size,buildings}}
}
