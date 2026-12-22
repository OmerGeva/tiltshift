// Exercise the actual curb polygons and the actual arrow. There is no
// pavement download or geometric search in the playback loop.
import test from 'node:test'
import assert from 'node:assert/strict'
import {source,bytes,json} from '../modules.mjs'
import {camera,direction,arrowWidth} from '../../dist/navigation.js'

const {decodeTile}=await source('src/decode.ts')
const {pointerMesh}=await source('src/gl/pointer/mesh.ts')
const {STRIDE}=await source('src/mesh.ts')
const root=(process.env.BOROUGH_OUT||'tiles')+'/new-york/'
const {origin,scale}=json(root+'city.json')

function sidewalks(name){
  const {vertices,indices}=decodeTile(bytes(root+'paint/'+name+'.bkt'))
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
  for(let i=0;i<=Math.ceil(camera.length*4);i++){
    const d=Math.min(camera.length,i/4)
    const [x,y]=camera.pointAt(d).map((p,j)=>(p-origin[j])*scale[j])
    const nearby=faces.filter(t=>x>t.left-6&&x<t.right+6&&y>t.bottom-6&&y<t.top+6)
    const theta=direction(d)*Math.PI/180,cs=Math.cos(theta),sn=Math.sin(theta)
    // Check the maximum longitudinal tilt compensation. Also reserve a
    // margin for the paint rim and the subpixel antialiasing footprint.
    const width=arrowWidth(d)+.35
    assert.ok(width>4&&width<7)
    for(const [u,v] of rim){
      const a=x+width*(cs*u+1.17*sn*v),b=y+width*(1.17*cs*v-sn*u)
      if(nearby.some(t=>t.contains(a,b)))assert.fail('Arrow reached a sidewalk at '+d+' m')
    }
  }
})
