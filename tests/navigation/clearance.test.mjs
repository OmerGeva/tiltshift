// Check the fitted arrow against actual pavement triangles. This is an
// independent point-in-triangle test, separate from the SDK ellipse fit.
import test from 'node:test'
import assert from 'node:assert/strict'
import {source,bytes,json} from '../modules.mjs'
import {camera,direction,junction} from '../../dist/navigation.js'

const {decodeTile}=await source('src/decode.ts')
const {pointerMesh}=await source('src/gl/pointer/mesh.ts')
const {STRIDE}=await source('src/mesh.ts')
const root=(process.env.TILTSHIFT_OUT||'tiles')+'/new-york/'
const city=json(root+'city.json'),{origin,scale}=city
const {StreetClearance}=await source('src/camera/clearance.ts')
const street=new StreetClearance(),batches=[]

function sidewalks(name){
  const batch={},mesh=decodeTile(bytes(root+'paint/'+name+'.bkt'))
  street.capture(batch,mesh)
  batches.push(batch)
  const {vertices,indices}=mesh
  const points=new Float32Array(vertices),materials=new Uint32Array(vertices)
  const v=i=>indices[i]*STRIDE/4,faces=[]
  for(let k=0;k<indices.length;k+=3){
    const i=v(k),j=v(k+1),l=v(k+2)
    if(![26,27].includes(materials[i+4]&255))continue // sidewalk or island
    const x=points[i],y=points[i+1],a=points[j],b=points[j+1],c=points[l],d=points[l+1]
    const u=a-x,w=b-y,r=c-x,s=d-y,det=u*s-r*w
    if(!det)continue
    faces.push({
      left:Math.min(x,a,c),right:Math.max(x,a,c),bottom:Math.min(y,b,d),top:Math.max(y,b,d),
      contains(X,Y){
        const dx=X-x,dy=Y-y
        const m=(dx*s-dy*r)/det,n=(dy*u-dx*w)/det
        return m>=0&&n>=0&&m+n<=1
      }
    })
  }
  return faces
}

test('the driving pointer clears the surveyed sidewalks and traffic islands every 25 cm',()=>{
  const faces=[...sidewalks('0_0'),...sidewalks('0_1')]
  const {vertices:v}=pointerMesh(),rim=[]
  for(let i=0;i<v.length;i+=10){
    if(v[i+6]===1&&v[i+9]===1&&v[i+2]<.12)rim.push([v[i],v[i+1]])
  }
  assert.ok(faces.length>100&&rim.length>=30)
  let previous,min=Infinity,before=Infinity,after=0
  for(let i=0;i<=Math.ceil(camera.length*4);i++){
    const d=Math.min(camera.length,i/4)
    const [x,y]=camera.pointAt(d).map((p,j)=>(p-origin[j])*scale[j])
    const nearby=faces.filter(t=>x>t.left-6&&x<t.right+6&&y>t.bottom-6&&y<t.top+6)
    const theta=direction(d)*Math.PI/180,cs=Math.cos(theta),sn=Math.sin(theta)
    // Check the maximum longitudinal tilt compensation. Also reserve a
    // margin for the paint rim and the subpixel antialiasing footprint.
    const cap=Math.min(street.width(batches,x,y,direction(d),6.1),
      street.alongRoute(batches,city,camera,d,6.1))
    const width=cap+.35
    assert.ok(cap>4&&cap<=6.1)
    if(previous!==undefined)assert.ok(Math.abs(cap-previous)<.04,`Width jumped at ${d} m`)
    previous=cap
    min=Math.min(cap,min)
    if(cap<5.99){before=Math.min(before,d-junction);after=Math.max(after,d-junction)}
    for(const [u,v] of rim){
      const a=x+width*(cs*u+1.17*sn*v),b=y+width*(1.17*cs*v-sn*u)
      if(nearby.some(t=>t.contains(a,b)))assert.fail('Arrow reached a sidewalk at '+d+' m')
    }
  }
  assert.ok(min>4.4&&min<4.7)
  assert.ok(before<57&&before>25&&after>90&&after<120)
})

test('a route can cross a tile boundary and fit either side of an island',()=>{
  const index=new StreetClearance()
  const tile=(x0,x1,kind)=>{
    const batch={},vertices=new ArrayBuffer(4*STRIDE)
    const points=new Float32Array(vertices),m=new Uint32Array(vertices)
    for(const [i,[x,y]] of [[x0,-20],[x0,20],[x1,20],[x1,-20]].entries()){
      points[i*8]=x;points[i*8+1]=y;m[i*8+4]=kind
    }
    index.capture(batch,{vertices,indices:new Uint16Array([0,1,2,0,2,3])})
    return batch
  }
  const a=tile(-13,-4,26),b=tile(2,7,27),c=tile(-1,1,29)
  assert.equal(index.width([a,b,c],0,0,0,6),3.6)
  assert.equal(index.width([a,b,c],0,0,0,3),3)
  assert.equal(index.width([a,b,c],3,0,0,6),0)
  assert.equal(index.width([],0,0,0,6),4.4)

  // A change of visible tiles, even with the same count, invalidates
  // cached widths. Frame-rate changes and tiny motion should be cheap.
  let queries=0
  const route={length:90,pointAt(){queries++;return [3,0]},bearingAt:()=>0}
  const local={...city,origin:[0,0],scale:[1,1]}
  const windowAt=(tiles,d,cap=6)=>index.alongRoute(tiles,local,route,d,cap)
  assert.equal(windowAt([a],30),4.4)
  assert.equal(queries,28)
  for(let i=0;i<120;i++)windowAt([a],30+1.9*i/120)
  assert.equal(queries,29)
  assert.equal(windowAt([b],30),0)
  assert.equal(windowAt([],30),4.4)
  assert.equal(windowAt([],30,2),2)
  assert.equal(windowAt([a,b],30),0)
  assert.equal(index.alongRoute([a],{...local},route,30,6),4.4)
  const born=index.blocks.get(b).born
  assert.equal(index.arrival([b],3,0,6,born),4.4)
  assert.ok(Math.abs(index.arrival([b],3,0,6,born+120)-5.2)<1e-9)
  assert.equal(index.arrival([b],3,0,6,born+240),6)
  assert.equal(index.arrival([b],3,0,2,born),2)
})
