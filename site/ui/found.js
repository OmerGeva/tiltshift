// Fly to an address, set a pin and color its building.
const metres=([a,b],[c,d])=>Math.hypot((a-c)*Math.cos(b*Math.PI/180),b-d)*111195

/** Addresses mark a door or the middle of a lot. Look at a few heights above
 * it. A taller neighbor can be in the way, so only trust a building that is
 * right there. The pin alone is better than the wrong building in color. */
export function buildingNear(layer,center){
  let best,least=Infinity
  for(const height of [1,6,14,28,55,100]){
    const hit=layer.buildingAt(layer.project(center,height))
    if(!hit)continue
    const away=metres(hit.center,center)
    // Landmarks are larger, and their addresses further from the middle.
    if(away<least&&away<(hit.id?36:20)){best=hit;least=away}
  }
  return best
}
export function addPin(map,{Marker}){
  const layer=map.tiltshift
  const element=document.createElement('div')
  element.className='pin'
  element.innerHTML='<svg viewBox="0 0 30 40" aria-hidden="true"><path d="M15 39S28 24.5 28 14.5a13 13 0 1 0-26 0C2 24.5 15 39 15 39Z"/><circle cx="15" cy="14.5" r="4.7"/></svg>'
  element.setAttribute('role','img')
  const marker=new Marker({element,anchor:'bottom',subpixelPositioning:true})
  let paint,unanchor,turn=0
  function clear(){
    turn++
    paint?.remove();paint=undefined
    unanchor?.();unanchor=undefined
    marker.remove()
  }
  function fly({center,title,kind,zoom:reach}){
    clear()
    const mine=turn,canvas=map.getCanvas(),from=layer.getView()
    element.setAttribute('aria-label',title)
    marker.setLngLat(center).addTo(map)
    // A pin that hides behind towers is no help.
    unanchor=layer.anchor(marker,{occlude:false})
    const zoom=(reach??(kind==='street'?16.3:17.3))-(Math.min(canvas.clientWidth,canvas.clientHeight)<500?.5:0)
    const view={center,zoom,pitch:zoom<9?0:50,bearing:zoom<9?0:from.bearing,altitude:reach?0:8}
    const span=Math.max(canvas.clientWidth,canvas.clientHeight)*40075016.7*Math.cos(center[1]*Math.PI/180)/512/2**from.zoom
    const spans=metres(from.center,center)/span
    const duration=Math.min(2450,Math.max(600,560+290*Math.log2(1+spans)+95*Math.abs(zoom-from.zoom)))
    const {altitude,...camera}=view
    map.flyTo({...camera,elevation:altitude,duration,curve:1.2},{tiltshiftDestination:view})
    if(kind==='street'||reach)return
    const color=async()=>{
      await layer.whenIdle()
      // Somebody may have moved on, or searched again.
      if(mine!==turn||map.isMoving())return
      const hit=buildingNear(layer,center)
      if(!hit)return
      paint=layer.highlightBuilding(hit,{opacity:.72})
      // On the roof, since the street in front can be out of sight.
      unanchor()
      marker.setLngLat(hit.center)
      unanchor=layer.anchor(marker,{occlude:false,altitude:hit.height})
    }
    if(map.isMoving())map.once('moveend',()=>{if(mine===turn)color().catch(()=>{})})
    else color().catch(()=>{})
  }
  map.once('remove',clear)
  return {fly,clear}
}
