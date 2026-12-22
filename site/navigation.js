import {LngLat,Marker} from 'maplibre-gl';

// Sample trace along the municipal centerlines. Replace with the geometry
// from any routing provider and supply its live location and instructions.
const road=[
  [-73.98774813,40.74407377],[-73.98819491,40.74345898],[-73.98864575,40.74282236],
  [-73.98896564,40.74238662],[-73.98909758,40.74221194],[-73.98931973,40.74192219],
  [-73.98957695,40.74155633],[-73.99007136,40.74088849],[-73.98939026,40.74060003],
  [-73.98690225,40.73955088]
]
const delta=(a,b)=>[(b[0]-a[0])*84466,(b[1]-a[1])*111049]
const mix=(a,b,t)=>[a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t]
const turn=road[7]
const entry=mix(turn,road[6],9/Math.hypot(...delta(turn,road[6])))
const exit=mix(turn,road[8],9/Math.hypot(...delta(turn,road[8])))
const coordinates=[...road.slice(0,7)]
for(let i=0;i<=16;i++){
  const t=i/16
  coordinates.push(mix(mix(entry,turn,t),mix(turn,exit,t),t))
}
coordinates.push(...road.slice(8))
const distance=[0]
for(let i=1;i<coordinates.length;i++)
  distance.push(distance[i-1]+LngLat.convert(coordinates[i-1]).distanceTo(LngLat.convert(coordinates[i])))
export const junction=distance[15]
export const length=distance.at(-1)
export const route={type:'Feature',properties:{name:'Fifth Avenue'},geometry:{type:'LineString',coordinates}}
export function at(metres) {
  if(metres>=length)return coordinates.at(-1)
  if(metres<=0)return coordinates[0]
  const i=distance.findIndex(d=>d>metres)
  return mix(coordinates[i-1],coordinates[i],(metres-distance[i-1])/(distance[i]-distance[i-1]))
}
export function direction(metres,span=6) {
  const [x,y]=delta(at(metres-span),at(metres+span))
  return Math.atan2(x,y)*180/Math.PI
}

export function routeLayers(map) {
  map.addSource('trip',{type:'geojson',data:route,lineMetrics:true,tolerance:0})
  const ids=[]
  for(const [id,color,width] of [['rim','#103485',1.46],['edge','#f6ffff',1.31],['path','#177eff',1]]){
    ids.push(id)
    map.addLayer({id,type:'line',source:'trip',layout:{'line-join':'round','line-cap':'round'},
      paint:{'line-color':color,'line-width':['interpolate',['exponential',1.55],['zoom'],
        10,3*width,15,5*width,17,10*width,19,21*width,21,42*width]}})
  }
  map.borough.drape(ids)
}

// Use a real marker. Position, bearing, accessibility and interactions stay
// with the standard library. The additional call accounts for local terrain.
export function cursor(map,point) {
  const el=document.createElement('div')
  el.className='vehicle'
  el.role='img'
  el.setAttribute('aria-label','Simulated position')
  el.innerHTML=`<svg width="52" height="56" viewBox="0 0 52 56">
  <path d="M24 7 Q26 2 28 7 L46 47 Q47 51 43 49 L26 41 L9 49 Q5 51 6 47Z" fill="#143887" stroke="#143887" stroke-width="6" stroke-linejoin="round"/>
  <path d="M24 4 Q26 0 28 4 L46 44 Q47 48 43 46 L26 38 L9 46 Q5 48 6 44Z" fill="#207aff" stroke="white" stroke-width="5" stroke-linejoin="round"/>
  <path d="M26 5 L26 35 10 42Z" fill="#67bcff"/>
  </svg>`
  const marker=new Marker({element:el,anchor:'center',subpixelPositioning:true,
    pitchAlignment:'viewport',rotationAlignment:'map'}).setLngLat(point).addTo(map)
  map.borough.anchor(marker)
  return marker
}
