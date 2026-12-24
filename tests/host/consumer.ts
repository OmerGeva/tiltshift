// Compile the public entry as an app would, with library checks enabled.
import {Marker} from 'maplibre-gl'
import {RouteCamera, routeProjector, type Point} from '@tiltshift-maps/sdk/route'
import {createMap, RouteFollower, type LabelOptions, type NavigationOBJ, type PositionBinding, type FollowMode, type RouteFix} from '@tiltshift-maps/sdk'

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
  const line=map.tiltshift.addPolyline(coordinates,{color:['#08f','#f4b']})
  const district=map.tiltshift.highlightArea([coordinates],{opacity:.2})
  line.update({color:'#58e',progress:.25})
  district.update({coordinates,outlineWidth:0})
  line.remove()
  district.update({buildingOpacity:.18})
  district.remove()
  const stop=map.tiltshift.inspectBuildings(b=>({title:b.name??'Building'}))
  map.on('click',({point})=>{
    const building=map.tiltshift.buildingAt(point)
    if(!building)return
    const selection=map.tiltshift.highlightBuilding(building,{color:'#ff453a'})
    const card=map.tiltshift.popover(building,{highlight:false})
    card.update({description:'New text',content:document.createElement('button')})
    selection.remove()
    card.remove()
  })
  stop()
  const follower=new RouteFollower(map,route,{padding:{bottom:120}})
  const marker=new Marker({anchor:'center'}).setLngLat(route.pointAt(0)).addTo(map)
  const shape:PositionBinding=map.tiltshift.positionMarker(marker,{follow:follower})
  shape.update({maxWidth:4.1,model:'taxi'})
  shape.update({model:{parts:[{color:'#ffc426',positions:Float32Array.of(0,1,1,-1,0,0,1,0,0)}]}})
  const model:NavigationOBJ={obj:'v 0 0 -1\nv -1 0 1\nv 1 0 1\nf 1 2 3',color:'#f80'}
  shape.update({model})
  shape.update({model:'arrow'})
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
