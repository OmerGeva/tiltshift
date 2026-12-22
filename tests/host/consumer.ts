// Compile the public entry as an app would, with library checks enabled.
import {Marker} from 'maplibre-gl'
import {createMap, RouteCamera, RouteFollower, type PositionBinding, type FollowMode, type RouteFix} from 'boroughkit'

export async function guide(container:HTMLElement, coordinates:number[][]) {
  const map=await createMap({container, adaptivePitch:true, place:'flatiron', world:false})
  const route=new RouteCamera(coordinates)
  const follower=new RouteFollower(map,route,{padding:{bottom:120}})
  const marker=new Marker({anchor:'center'}).setLngLat(route.pointAt(0)).addTo(map)
  const shape:PositionBinding=map.borough.positionMarker(marker,{follow:follower})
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
