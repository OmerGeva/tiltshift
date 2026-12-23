import {RouteCamera,ground,routeProjector} from './drive-route.js'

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
const corner=15
export const junction=camera.distanceAt(corner)
export const length=camera.length
export const route={type:'Feature',properties:{name:'Fifth Avenue'},geometry:{type:'LineString',coordinates}}
const fifth={name:'5th Avenue',from:0,to:corner}
const east={name:'East 22nd Street',from:corner,to:coordinates.length-1}
export function guidance(before){
  return {
    navigation:{coordinates,current:before?fifth:east,next:before?east:undefined},
    destination:{name:'Destination',center:coordinates.at(-1)}
  }
}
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
  map.tiltshift.drape(ids)
}

// The road width is an upper limit. Local sidewalk geometry can reduce
// it, with the follower preparing the change before the crossing arrives.
export function cursor(map,driver,Marker) {
  const el=document.createElement('div')
  el.className='vehicle'
  el.role='img'
  el.setAttribute('aria-label','Simulated position')
  const marker=new Marker({element:el,anchor:'center',subpixelPositioning:true,
    pitchAlignment:'viewport',rotationAlignment:'map'}).setLngLat(at(driver.position)).addTo(map)
  return map.tiltshift.positionMarker(marker,{follow:driver,maxWidth:6.1})
}

// Paint the same centreline and camera before the map library, workers and
// WebGL pipelines arrive. One draw per layout, with no animation loop.
export function drawPlan(canvas,position,frame,view,night,overview){
  const ratio=Math.min(2,devicePixelRatio),ctx=canvas.getContext('2d')
  const {width,height}=frame
  canvas.width=Math.round(width*ratio)
  canvas.height=Math.round(height*ratio)
  ctx.scale(ratio,ratio)
  const project=routeProjector(frame,view),pixels=coordinates.map(project)
  ctx.fillStyle=night?'#24334d':'#e2e3e2'
  ctx.fillRect(0,0,width,height)
  if(ground){
    const {origin,scale,layers,names}=ground
    const local=(x,y)=>project([origin[0]+x/scale[0],origin[1]+y/scale[1]])
    const palette=night?['#2d4162','#1c514c','#354156','#4a607e']:['#ccced2','#acd69d','#f2ebdc','#fff']
    for(const [i,layer] of layers.entries()){
      ctx.fillStyle=palette[i]
      ctx.beginPath()
      for(let k=0;k<layer.length;k+=2){
        const [x,y]=local(layer[k],layer[k+1])
        if(k%6===0)ctx.moveTo(x,y)
        else ctx.lineTo(x,y)
      }
      ctx.fill()
    }
    // Keep the route and text clear of one another, including near a bend.
    const occupied=[]
    ctx.font='600 12px -apple-system, system-ui, sans-serif'
    ctx.textAlign='center';ctx.textBaseline='middle';ctx.lineJoin='round'
    ctx.fillStyle=night?'#d8e7f8':'#545c6b'
    ctx.strokeStyle=night?'#2b3b56':'#ffffff'
    ctx.lineWidth=3
    for(const [e,n,angle,text] of names){
      const [x,y]=local(e,n)
      if(x<55||x>width-55||y<100||y>height-80)continue
      if(occupied.some(([u,v,name])=>name===text||Math.hypot(x-u,y-v)<90))continue
      const r=ctx.measureText(text).width/2+13
      if(pixels.some(([u,v],i)=>{
        const [a,b]=pixels[i+1]??[u,v],dx=a-u,dy=b-v
        const t=Math.max(0,Math.min(1,((x-u)*dx+(y-v)*dy)/(dx*dx+dy*dy||1)))
        return Math.hypot(x-u-t*dx,y-v-t*dy)<r
      }))continue
      const [a,b]=local(e+Math.cos(angle/100)*3,n+Math.sin(angle/100)*3)
      ctx.save()
      ctx.translate(x,y);ctx.rotate(Math.atan((b-y)/(a-x)))
      ctx.strokeText(text,0,0);ctx.fillText(text,0,0)
      ctx.restore()
      occupied.push([x,y,text])
    }
  }
  const point=project(at(position))
  const split=coordinates.findIndex((_,i)=>camera.distanceAt(i)>position)
  const along=split<0?pixels.length:split
  const widthPx=Math.max(3,Math.min(12,5.5*1.46**(view.zoom-17)))
  ctx.lineJoin=ctx.lineCap='round'
  const line=(path,color,w)=>{
    ctx.beginPath()
    for(const [x,y] of path)ctx.lineTo(x,y)
    ctx.strokeStyle=color;ctx.lineWidth=w;ctx.stroke()
  }
  const blue=night?'#2ea8ff':'#116cfa'
  line(pixels,night?'#081f43':'#194395',widthPx*1.6)
  line(pixels,night?'#c4ebff':'#f7fbff',widthPx*1.31)
  line(pixels,blue,widthPx)
  line([...pixels.slice(0,along),point],night?'#456b95':'#8fa8ce',widthPx)
  ctx.translate(...point)
  ctx.beginPath()
  if(overview)ctx.arc(0,0,7,0,Math.PI*2)
  else{
    ctx.rotate((direction(position)-view.bearing)*Math.PI/180)
    ctx.moveTo(-1.7,-8)
    ctx.quadraticCurveTo(0,-11,1.7,-8)
    ctx.lineTo(8,4)
    ctx.quadraticCurveTo(9,7,6,6)
    ctx.quadraticCurveTo(0,3,-6,6)
    ctx.quadraticCurveTo(-9,7,-8,4)
    ctx.closePath()
  }
  ctx.fillStyle=blue;ctx.strokeStyle='#fff';ctx.lineWidth=1.8
  ctx.fill();ctx.stroke()
}
