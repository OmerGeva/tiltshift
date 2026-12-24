const anchors={'new-york':[]}
// Secondary anchors well inside the park. The survey's polygon centroids
// can all be offscreen when the camera is close to the ground.
for(const center of [[-73.97227,40.77266],[-73.9668,40.7812],[-73.96646,40.78539],[-73.96416,40.79335]])
  anchors['new-york'].push({name:'Central Park',center,kind:'park'})
let stations={}
export const stationCredit='<a href="https://doi.org/10.21949/1529049" target="_blank" rel="noopener">USDOT/BTS</a>'
/** Subway stops come after the first view. They are not part of the opening. */
export async function loadStations(){
  const response=await fetch('./ui/stations.json')
  if(!response.ok)throw Error('Subway stops returned HTTP '+response.status)
  stations=await response.json()
}
const found=new Map()
export function placesFor(city){
  if(!stations[city])return anchors[city]
  if(!found.has(city))found.set(city,[...anchors[city]??[],
    ...stations[city].map(([name,lon,lat,...lines])=>({name,center:[lon,lat],kind:'station',colors:lines.map(c=>'#'+c)}))])
  return found.get(city)
}
