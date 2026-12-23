// Compile the public entry as an app would, with library checks enabled.
import {Marker} from 'maplibre-gl'
import {RouteCamera, routeProjector, type Point} from 'tiltshift/route'
import {createMap, RouteFollower, type LabelOptions, type PositionBinding, type FollowMode, type RouteFix} from 'tiltshift'

export async function guide(container:HTMLElement, coordinates:number[][]) {
  const route=new RouteCamera(coordinates)
  const frame={width:390,height:765,padding:{bottom:120}}
  const first=route.viewAt(0,frame)
  const points:Point[]=coordinates.map(routeProjector(frame,first))
  if(!points.length)throw Error('Empty preview')
  const labels:LabelOptions={priorities:{park:1.5,landmark:.25},preferredLandmarks:['flatiron'],
    safeAreas:[{x:0,y:0,width:120,height:60}],destination:{name:'Finish',center:route.pointAt(route.length)},
    navigation:{coordinates,current:{name:'Main Street',from:0,to:coordinates.length-1}}}
  const map=await createMap({container, adaptivePitch:true, world:false,labelOptions:labels,...first})
  map.tiltshift.setLabelOptions().setLabelOptions(labels).setLabels(true)
  const follower=new RouteFollower(map,route,{padding:{bottom:120}})
  const marker=new Marker({anchor:'center'}).setLngLat(route.pointAt(0)).addTo(map)
  const shape:PositionBinding=map.tiltshift.positionMarker(marker,{follow:follower})
  shape.update({maxWidth:4.1})
  const mode:FollowMode=follower.update(80).overview({duration:0}).follow().mode
  const fix:RouteFix={speed:8,timestamp:1200}
  follower.setPadding({top:80}).track(90,fix).track(98,{...fix,timestamp:2200})
  marker.setLngLat(route.pointAt(follower.position))
  follower.destroy()
  shape.remove()
  marker.remove()
  map.remove()
  return mode
}
