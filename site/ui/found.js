// Fly to an address, set a pin and keep the whole building in view.
const metres=([a,b],[c,d])=>Math.hypot((a-c)*Math.cos(b*Math.PI/180),b-d)*111195

/** Addresses mark a door or the middle of a lot. Look at a few heights above
 * it. A taller neighbor can be in the way, so only trust a building that is
 * right there. The usual view is better than framing the wrong building. */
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
const rad=Math.PI/180
const world=40075016.7
/** A view of a building between the bar and the bottom of the screen, with
 * room for a label or pin on its roof. A low one is seen from `zoom`. */
export function framing({center,height,bearing,zoom,size:[,tall],fov}){
  const pitch=50+Math.min(12,height/20),focal=tall/2/Math.tan(fov*rad/2),half=Math.max(8,height/2)
  const room=Math.max(tall*.2,tall/2-116)
  const across=world*Math.cos(center[1]*rad)/512
  const distance=Math.max(across*focal/2**zoom,half*(Math.cos(pitch*rad)+focal*Math.sin(pitch*rad)/room))
  // The camera looks at the middle of the building. Name the point on the
  // ground behind it, as the map does for landmarks.
  const beyond=half*Math.tan(pitch*rad),angle=bearing*rad
  return {pitch,bearing,altitude:0,
    zoom:Math.log2(across*focal/(distance+half/Math.cos(pitch*rad))),
    center:[center[0]+beyond*Math.sin(angle)/111195/Math.cos(center[1]*rad),center[1]+beyond*Math.cos(angle)/111195]}
}
export function addPin(map,{Marker},labeled){
  const layer=map.tiltshift
  const element=document.createElement('div')
  element.className='pin'
  element.innerHTML='<svg viewBox="0 0 30 40" aria-hidden="true"><path d="M15 39S28 24.5 28 14.5a13 13 0 1 0-26 0C2 24.5 15 39 15 39Z"/><circle cx="15" cy="14.5" r="4.7"/></svg>'
  element.setAttribute('role','img')
  const marker=new Marker({element,anchor:'bottom',subpixelPositioning:true})
  let unanchor,forget,turn=0
  function clear(){
    turn++
    forget?.();forget=undefined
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
    const size=[canvas.clientWidth,canvas.clientHeight],usual=(kind==='street'?16.3:17.3)-(Math.min(...size)<500?.5:0)
    const wide=reach!==undefined,exact=!wide&&kind!=='street'
    const frame=height=>framing({center,height,size,zoom:usual,bearing:from.bearing,fov:map.getVerticalFieldOfView()})
    const span=Math.max(...size)*world*Math.cos(center[1]*rad)/512/2**from.zoom
    const spans=metres(from.center,center)/span
    // A building that is already on the screen needs just one flight.
    const known=exact&&spans<.6?buildingNear(layer,center):undefined
    const view=wide?{center,zoom:reach-(Math.min(...size)<500?.5:0),pitch:reach<9?0:50,bearing:reach<9?0:from.bearing,altitude:0}:frame(known?.height??0)
    const {altitude,...camera}=view
    const duration=Math.min(2450,Math.max(600,560+290*Math.log2(1+spans)+95*Math.abs(view.zoom-from.zoom)))
    // On the roof, since the street in front can be out of sight.
    const raise=hit=>{
      unanchor?.();unanchor=undefined
      // A landmark's own label says where it is. Don't cover it.
      if(hit.id&&labeled){marker.remove();return}
      marker.setLngLat(hit.center)
      unanchor=layer.anchor(marker,{occlude:false,altitude:hit.height})
    }
    if(known)raise(known)
    map.flyTo({...camera,elevation:altitude,duration,curve:1.2},{tiltshiftDestination:view})
    if(!exact||known)return
    const settle=async()=>{
      // Somebody who moves the map has the last word.
      let moved=false
      const leave=()=>{moved=true}
      map.on('movestart',leave)
      forget=()=>map.off('movestart',leave)
      await layer.whenIdle()
      // A city that has just come in fades up, and can't be asked before that.
      let hit
      for(let tries=0;tries<7&&mine===turn&&!moved;tries++){
        hit=buildingNear(layer,center)
        if(hit)break
        await new Promise(done=>setTimeout(done,220))
      }
      if(mine!==turn)return
      forget();forget=undefined
      if(!hit)return
      raise(hit)
      // Tall ones only show their height once the map has them.
      if(moved||hit.height<30)return
      const {altitude,...camera}=frame(hit.height)
      map.easeTo({...camera,elevation:altitude,duration:900})
    }
    if(map.isMoving())map.once('moveend',()=>{if(mine===turn)settle().catch(()=>{})})
    else settle().catch(()=>{})
  }
  map.once('remove',clear)
  return {fly,clear}
}
