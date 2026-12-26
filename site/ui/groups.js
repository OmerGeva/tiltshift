// A building on its own lot is a region of its own, so a city can be many of
// them. The menus show those together, under the one name they share.
const apart=60 // km, so Lexington in Kentucky never joins the one in Massachusetts

const word=name=>name.split(',')[0].trim()
function away([a,b],[c,d]){
  return Math.hypot((((a-c)%360+540)%360-180)*Math.cos(b*Math.PI/180),b-d)*111
}
/** Regions by city, in the order given. Each has the shortest name in use. */
export function groupCities(regions){
  const groups=[],named=new Map()
  for(const region of regions){
    const key=word(region.name).toLowerCase(),same=named.get(key)??[]
    let group=same.find(g=>away(g.regions[0].origin,region.origin)<apart)
    if(group){
      group.regions.push(region)
      if(region.name.length<group.name.length)group.name=region.name
    }else{
      group={name:region.name,regions:[region]}
      groups.push(group)
      named.set(key,[...same,group])
    }
  }
  return groups
}
export const groupOf=(groups,id)=>groups.find(g=>g.regions.some(r=>r.id===id))

/** What the landmark menu lists. A pack keeps its own order. Separate lots
 * have none, so they go by name. */
export function placesOf({regions},chosen){
  const list=regions.flatMap(({id:city,places})=>
    places.filter(p=>p.group!=='detail'||p.id===chosen).map(({id,name})=>({city,id,name})))
  return regions.length>1?list.sort((a,b)=>a.name.localeCompare(b.name)):list
}
