import './host/tracking.mjs'
import test from 'node:test'
import assert from 'node:assert/strict'
import {source} from './modules.mjs'

const {Camera,rad,spin}=await source('src/camera.ts')
const {profile,Perspective,placeFlight}=await source('src/camera/perspective.ts')
const {scenePivot,landmarkAnchor,northing,shifted}=await source('src/camera/anchor.ts')
const {twoFingers}=await source('src/gestures.ts')
const {RouteCamera,routeTransition,routeProjector}=await source('src/camera/route.ts')

const phone={width:390,height:844},desktop={width:1410,height:872}
const city={origin:[-74,40.75],scale:[84300,111040],bounds:[-25000,-25000,25000,25000]}
const start={center:city.origin,zoom:17.8,pitch:54,bearing:176,altitude:42}
function near(a,b,epsilon=1e-6){assert.ok(Math.abs(a-b)<epsilon,a+' differs from '+b)}

test('regional orientation, skyline, then a clearer view of the pavement',()=>{
  for(const device of [phone,desktop,{width:812,height:375}]){
    const angle=profile(device,40.75)
    assert.equal(angle(4),0)
    assert.ok(angle(12)>angle(10)+9)
    assert.ok(angle(16)>angle(12)+20)
    assert.ok(angle(17.5)>50)
    assert.ok(angle(21.5)<angle(17.5)-20)
    for(let z=1;z<21.5;z+=.005)assert.ok(Math.abs(angle(z)-angle(z+.005))<.055)
  }
  assert.ok(profile(phone,40.75)(17.5)<profile(desktop,40.75)(17.5))
})

test('wheel reversals retrace one curve, manual tilt establishes a new preference',()=>{
  const guide=new Perspective()
  const path=guide.start(phone,start)
  near(path(start.zoom),54)
  for(const zoom of [17.3,15.7,12.4,7,2,10,14,17.8,19,17.8]){
    const next=guide.start(phone,{...start,zoom,pitch:path(zoom)})
    assert.equal(next,path)
    near(next(start.zoom),start.pitch)
  }
  const manual=guide.start(phone,{...start,pitch:19})
  near(manual(start.zoom),19)
  assert.ok(manual(16)<=19)
  near(manual(3),0)
  assert.notEqual(guide.start(desktop,{...start,pitch:19}),manual)
})

test('a landmark flight pulls back further on long trips and takes the short turn',()=>{
  const end={...start,center:[-73.95,40.79],bearing:-169,zoom:17,pitch:61}
  const flight=placeFlight(phone,start,end,6700,.3)
  const small=placeFlight(phone,start,end,50,.3)
  assert.deepEqual(flight(0),start)
  assert.deepEqual(flight(1),end)
  assert.ok(flight(.5).zoom<14&&flight(.5).pitch<42)
  assert.ok(small(.5).zoom>=17&&small(.5).pitch>=54)
  let last=start
  for(let k=1;k<=120;k++){
    const v=flight(k/120)
    assert.ok(v.center[0]>=last.center[0]&&v.center[0]<=end.center[0])
    assert.ok(Math.abs(spin(v.bearing-last.bearing))<2)
    assert.ok(Math.abs(v.pitch-last.pitch)<3)
    last=v
  }
})

test('a zoom under moving fingers holds the target even when the view rotates',()=>{
  const c=new Camera(city,start,390,844)
  const from=[116,292],to=[184,354],p=c.ground(from,start.altitude)
  const v=scenePivot(c,from)({...start,pitch:24,zoom:14,bearing:21},to)
  const xy=new Camera(city,v,390,844).project(...p,start.altitude)
  near(xy[0],to[0]);near(xy[1],to[1])
  const zoom=(cam,point)=>(z,q,bearing)=>scenePivot(cam,point)({...cam.view,zoom:z,bearing},q)
  const paired=twoFingers(c,[[66,292],[166,292]],zoom)
  assert.equal(paired([[65,292],[167,292]]),undefined)
  const pinch=paired([[60,291],[188,315]])
  assert.ok(pinch.zoom>start.zoom&&pinch.bearing<start.bearing)
  const tilt=twoFingers(c,[[66,292],[166,292]],zoom)([[66,273],[166,273]])
  assert.ok(tilt.pitch>start.pitch)
  near(tilt.zoom,start.zoom)
})

test('the optical pivot preserves a tower at a moving screen point, including host padding',()=>{
  const frame={focal:1300,offset:[24,-62],scale:[1.002,1.001]}
  const view={...start,altitude:0,pitch:61,zoom:16}
  const c=new Camera(city,view,390,844,undefined,undefined,frame)
  const p=[155,490],q=[110,407]
  const focus=landmarkAnchor(c,p,292)
  const [x,y]=c.ground(p,292)
  for(const [z,pitch] of [[-5,13],[-2,46],[.66,59],[1,56]]){
    const pose={pitch,bearing:194}
    const next=focus.at(q,pose,focus.opticalZoom+z,0)
    const scale=[frame.scale[0],frame.scale[1]*Math.cos(city.origin[1]*rad)/Math.cos(next.center[1]*rad)]
    const u=new Camera(city,{...view,...next,...pose},390,844,undefined,undefined,{...frame,scale})
    const xy=u.project(x,y,292)
    near(xy[0],q[0],.01);near(xy[1],q[1],.01)
  }
})

const points=[[-74,40.74],[-74,40.744],[-74,40.744],[-73.997,40.744]]
const route=new RouteCamera(points)
const turn=route.distanceAt(1)
const padding={left:24,right:24,top:110,bottom:116}

// Forward Mercator projection independent of the camera's inverse ray.
function screen(point,view,frame){
  const a=view.pitch*rad,b=view.bearing*rad
  const px=512*2**view.zoom/(2*Math.PI)
  const x=spin(point[0]-view.center[0])*rad*px
  const y=(northing(point[1])-northing(view.center[1]))*px
  const right=Math.cos(b)*x-Math.sin(b)*y,along=Math.sin(b)*x+Math.cos(b)*y
  const f=frame.focal??Math.max(1.58*frame.height,.82*frame.width)
  const s=f/(f+Math.sin(a)*along)
  const origin=frame.origin??[frame.width/2,frame.height/2]
  return [origin[0]+s*right,origin[1]-s*Math.cos(a)*along]
}

test('heading follows distance, ignores duplicate fixes and does not jump when crossing north',()=>{
  near(route.distanceAt(2),turn)
  near(route.bearingAt(0),0);near(route.bearingAt(turn),45);near(route.bearingAt(route.length),90)
  const dense=new RouteCamera([...points.slice(0,3),[-73.99999,40.744],points.at(-1)])
  near(dense.bearingAt(turn-1),route.bearingAt(turn-1))
  const north=new RouteCamera([[1,50],[.9998,50.001],[1,50.002]])
  near(north.bearingAt(north.distanceAt(1)),0,.001)
  const south=new RouteCamera([[1,50],[.9998,49.999],[1,49.998]])
  near(Math.abs(south.bearingAt(south.distanceAt(1))),180,.001)
})

test('look ahead on straight roads, see both exits on a turn, settle on arrival',()=>{
  const frame={...phone,padding}
  const cruise=route.viewAt(10,frame),bend=route.viewAt(turn,frame),finish=route.viewAt(route.length,frame)
  const [cx,cy]=screen(route.pointAt(10),cruise,frame)
  const [x,y]=screen(route.pointAt(turn),bend,frame)
  const [,ey]=screen(route.pointAt(route.length),finish,frame)
  near(cx,195)
  assert.ok(cy>y&&ey<y&&x<cx)
  assert.ok(cruise.pitch>finish.pitch&&finish.pitch>bend.pitch&&bend.pitch>=19)
  assert.ok(route.viewAt(turn-90,{...frame,speed:24}).pitch<route.viewAt(turn-90,{...frame,speed:4}).pitch)
  assert.ok(route.viewAt(0,{...frame,speed:24}).zoom<route.viewAt(0,{...frame,speed:3}).zoom)
  let last=route.viewAt(0,frame)
  for(let d=.25;d<route.length;d+=.25){
    const v=route.viewAt(d,frame)
    assert.ok(Math.abs(v.pitch-last.pitch)<.28&&Math.abs(spin(v.bearing-last.bearing))<.37)
    assert.ok(Math.abs(v.zoom-last.zoom)<.003)
    last=v
  }
})

test('flat route projection matches the follow camera and keeps distant rear points offscreen',()=>{
  for(const frame of [phone,{width:874,height:292},desktop]){
    const view=route.viewAt(0,frame),point=route.pointAt(0)
    const project=routeProjector(frame,view)
    const [x,y]=project(point),[a,b]=screen(point,view,frame)
    near(x,a);near(y,b)
    assert.ok(project([point[0],point[1]-.03])[1]>frame.height)
  }
})

test('route overview fits narrow, wide and asymmetric frames, including the date line',()=>{
  for(const line of [points,[[179.99,12],[-179.99,12.004],[-179.997,12.01]],
      [city.origin,shifted(city.origin,18,240,0)],[city.origin,shifted(city.origin,15,0,940)]]){
    const camera=new RouteCamera(line)
    for(const frame of [{...phone,padding},{...desktop,padding:{left:400,top:84,right:90,bottom:125},origin:[825,414],focal:1350},
        {width:812,height:375,padding:{top:80,bottom:84,left:60,right:60}}]){
      const v=camera.overview(frame)
      const {left,top,bottom,right}=frame.padding
      assert.equal(v.bearing,0)
      for(const p of line){
        const [x,y]=screen(p,v,frame)
        assert.ok(x>left&&x<frame.width-right&&y>top&&y<frame.height-bottom,JSON.stringify([p,x,y,frame]))
      }
    }
  }
})

test('a route switch keeps the fix on a direct screen path and takes the same path back',()=>{
  const lens={...phone,focal:1333,origin:[168,360]}
  const frame={...lens,padding}
  for(const d of [0,turn-21,turn,turn+89,route.length]){
    const point=route.pointAt(d),from=route.viewAt(d,frame),to=route.overview(frame)
    const a=screen(point,from,frame),b=screen(point,to,frame)
    const out=routeTransition(lens,from,to,point,true)
    const back=routeTransition(lens,to,from,point,false)
    assert.deepEqual(out(0,to,point),from)
    assert.deepEqual(out(1,to,point),to)
    for(let i=0;i<=100;i++){
      const t=i/100,u=t*t*(3-2*t)
      const v=out(t,to,point),w=back(1-t,from,point)
      const [x,y]=screen(point,v,frame)
      near(x,a[0]+u*(b[0]-a[0]),.001)
      near(y,a[1]+u*(b[1]-a[1]),.001)
      near(v.pitch,w.pitch);near(v.zoom,w.zoom);near(spin(v.bearing-w.bearing),0)
    }
  }
  const wide=route.overview(frame),point=route.pointAt(0)
  const before={...route.viewAt(0,frame),bearing:179}
  const path=routeTransition(lens,wide,before,point,false)
  const a=path(.45,before,point)
  const b=path(.46,{...before,bearing:-179},point)
  assert.ok(Math.abs(spin(b.bearing-a.bearing))<6)
  assert.equal(routeTransition(lens,wide,before,[11,48],false),undefined)
})

test('invalid routes and empty safe areas reject before changing a host',()=>{
  for(const bad of [[],[[0,0]],[[0,0],[0,0]],[[0,0],[0,89]],[[0,0],[NaN,0]]])
    assert.throws(()=>new RouteCamera(bad),RangeError)
  const view=route.viewAt(0,phone),project=routeProjector(phone,view)
  const point=route.pointAt(0),before=project(point)
  view.center[0]+=1
  assert.deepEqual(project(point),before)
  for(const bad of [[],[NaN,0],[0,89]])assert.throws(()=>project(bad),RangeError)
  assert.throws(()=>route.pointAt(NaN),RangeError)
  assert.throws(()=>route.bearingAt(34,0),RangeError)
  assert.throws(()=>route.distanceAt(22),RangeError)
  assert.throws(()=>route.overview({...phone,padding:{left:390}}),RangeError)
  assert.throws(()=>route.viewAt(44,{...phone,speed:-1}),RangeError)
})

test('ambient clips loop independently of scripted scenes and sleep during stops',async()=>{
  const {wakeDelay}=await source('src/camera/ambient.ts')
  const {clipTime}=await source('src/gl/scene.ts')
  const keys=[[0,0,0,0],[4,20,0,0],[14,20,0,0],[18,0,0,0]]
  const frame={time:7,ambientTime:24},batch={landmark:'ambient-test'}
  assert.equal(clipTime(frame,batch,keys),6)
  assert.equal(clipTime(frame,{landmark:'tram'},keys),7)
  assert.equal(clipTime({time:3},batch,keys),3)
  assert.equal(wakeDelay(keys,24,33),8000)
  assert.equal(wakeDelay(keys,32,33),33)
  assert.equal(wakeDelay(keys,36,67),67)
})

test('ambient timer advances across pans and rotations, pauses for zoom and resumes without jumping',async t=>{
  const {Ambient}=await source('src/camera/ambient.ts')
  let pending,now=0
  const reduced=new EventTarget(),doc=new EventTarget()
  const win={setTimeout(fn,ms){pending={fn,ms};return 1},clearTimeout(){pending=undefined}}
  for(const [name,value] of Object.entries({window:win,document:doc,matchMedia:()=>reduced,performance:{now:()=>now}})){
    const prior=Object.getOwnPropertyDescriptor(globalThis,name)
    Object.defineProperty(globalThis,name,{configurable:true,value})
    t.after(()=>prior?Object.defineProperty(globalThis,name,prior):delete globalThis[name])
  }
  const clock=new Ambient(()=>{}),id='ambient-test'
  const c={view:{zoom:16.49},width:100,height:100,city:{landmarks:[{id,position:[1,2,3]}]},project:()=>[50,50]}
  const frames=[{landmark:id,motion:[[0,0,0,0],[10,10,0,0],[20,0,0,0]]}]
  clock.attach()
  const tick=(zooming=false)=>clock.sample(c,frames,zooming)
  tick()
  assert.equal(pending,undefined)
  c.view.zoom=16.5
  tick()
  assert.equal(pending.ms,1000/15)
  pending.fn()
  now=100
  c.view.zoom=17.5
  near(tick(),.1)
  assert.equal(pending.ms,1000/30)
  for(const view of [{center:[1,2]},{bearing:60}]){
    pending.fn()
    now+=100
    near(clock.sample({...c,view:{...c.view,...view}},frames,false),now/1000)
  }
  tick(true)
  assert.equal(pending,undefined)
  now=90000
  near(tick(),.3)
  doc.hidden=true
  doc.dispatchEvent(new Event('visibilitychange'))
  assert.equal(pending,undefined)
  doc.hidden=false
  reduced.matches=true
  tick()
  assert.equal(pending,undefined)
  reduced.matches=false
  tick()
  clock.sample({...c,project:()=>[-10,50]},frames,false)
  assert.equal(pending,undefined)
  clock.sample({...c,project:x=>[x-5,20]},frames,false)
  assert.ok(pending)
  clock.detach()
  assert.equal(pending,undefined)
})
