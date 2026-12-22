// Compile the public entry as an app would, with library checks enabled.
import {Marker} from 'maplibre-gl'
import {createMap, RouteCamera, RouteFollower, type PositionBinding, type FollowMode} from 'boroughkit'

export async function guide(container:HTMLElement, coordinates:number[][]) {
  const map=await createMap({container, adaptivePitch:true, place:'flatiron', world:false})
  const route=new RouteCamera(coordinates)
  const follower=new RouteFollower(map,route,{padding:{bottom:120}})
  const marker=new Marker({anchor:'center'}).setLngLat(route.pointAt(0)).addTo(map)
  const shape:PositionBinding=map.borough.positionMarker(marker,{kind:'navigation'})
  shape.update({maxWidth:4.1})
  const mode:FollowMode=follower.update(80).overview({duration:0}).follow().mode
  follower.destroy()
  shape.remove()
  marker.remove()
  map.remove()
  return mode
}
