// Cities shown on the world map without a detailed pack. A new one is an entry
// in site/cities.json and nothing else. See docs/integration/land-cover.md.
import list from '../cities.json' with {type:'json'}

/** Reject a mistake at build time and in tests, not in front of a visitor. */
export function checkCities(cities,taken=[]){
  const seen=new Set(taken)
  for(const {id,name,view,...rest} of cities){
    const problem=!/^[a-z0-9]+(-[a-z0-9]+)*$/.test(id??'')?'needs a lowercase id':
      seen.has(id)?'uses an id twice':
      typeof name!=='string'||!name.trim()?'needs a name':
      !Array.isArray(view)||view.length!==6||!view.every(Number.isFinite)?'needs a view of longitude, latitude, zoom, pitch, bearing and altitude':
      Math.abs(view[0])>180||Math.abs(view[1])>85||view[2]<4||view[2]>21?'has a view off the map':
      Object.keys(rest).length?'has an unknown field '+Object.keys(rest)[0]:''
    if(problem)throw Error('City '+(id??JSON.stringify(name))+' '+problem)
    seen.add(id)
  }
  return cities
}
export const worldCities=list

export function cityView(id){
  const found=worldCities.find(c=>c.id===id)
  if(!found)return
  const [lon,lat,zoom,pitch,bearing,altitude]=found.view
  return {center:[lon,lat],zoom,pitch,bearing,altitude}
}
/** The city still in view, so a long pan does not keep its name. */
export function cityNear([lon,lat],zoom){
  if(zoom<9)return
  return worldCities.find(({view:[x,y]})=>
    Math.hypot((((lon-x)%360+540)%360-180)*Math.cos(y*Math.PI/180),lat-y)<.25)
}
