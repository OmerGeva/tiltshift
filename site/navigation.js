import {Marker} from 'maplibre-gl'
import {RouteCamera} from './map.js';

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
export const camera=new RouteCamera(coordinates)
export const junction=camera.distanceAt(15)
export const length=camera.length
export const route={type:'Feature',properties:{name:'Fifth Avenue'},geometry:{type:'LineString',coordinates}}
export const at=metres=>camera.pointAt(metres)
export const direction=metres=>camera.bearingAt(metres,8)

export function routeLayers(map) {
  map.addSource('trip',{type:'geojson',data:route,lineMetrics:true,tolerance:0})
  const ids=[]
  const tone=(day,night)=>['case',['global-state','bk-night'],night,day]
  const lines=[['rim',tone('#14388a','#081f43'),1.59],['edge',tone('#f7fbff','#c4ebff'),1.31],
    ['path',tone('#116cfa','#2ea8ff'),1]]
  for(const [id,color,width] of lines){
    ids.push(id)
    map.addLayer({id,type:'line',source:'trip',layout:{'line-join':'round','line-cap':'round'},
      paint:{'line-color':color,'line-width':['interpolate',['exponential',1.55],['zoom'],
        10,2*width,15,3.5*width,17,5.45*width,19,11.3*width,21,22*width]}})
  }
  map.borough.drape(ids)
}

// The block narrows at the crossing east of Fifth Avenue. Ease into its
// measured clearance before arrival, then relax after passing the curb.
// A routing provider can supply these limits along any polyline.
const ramp=t=>t<=0?0:t>=1?1:t*t*(3-2*t)
export function arrowWidth(metres) {
  const d=metres-junction
  return 6.1-1.6*ramp((d-24)/40)+1.15*ramp((d-83)/38)
}

// Use a real marker. Position, bearing, accessibility and interactions stay
// with the standard library. The additional call accounts for local terrain.
export function cursor(map,point) {
  const el=document.createElement('div')
  el.className='vehicle'
  el.role='img'
  el.setAttribute('aria-label','Simulated position')
  const marker=new Marker({element:el,anchor:'center',subpixelPositioning:true,
    pitchAlignment:'viewport',rotationAlignment:'map'}).setLngLat(point).addTo(map)
  const shape=map.borough.positionMarker(marker,{kind:'navigation'})
  return metres=>{
    marker.setLngLat(at(metres)).setRotation(direction(metres))
    shape.update({maxWidth:arrowWidth(metres)})
  }
}
