import test from 'node:test'
import assert from 'node:assert/strict'
import {source} from '../modules.mjs'
const {Camera}=await source('src/camera.ts')
const {reflection,mirrorPlanes}=await source('src/gl/reflection.ts')
const {eachPool}=await source('src/gl/pools.ts')

const city={origin:[-73.98,40.75],bounds:[-8192,-8192,8192,8192],landmarks:[],
  scale:[111320*Math.cos(40.75*Math.PI/180),111320]}
let seed=11
const random=()=>(seed=seed*16807%2147483647)/2147483647
const clamp=(x,a,b)=>Math.max(a,Math.min(b,x))

function lake(n,levels) {
  const w=new Float32Array(n*5),x=random()*3000-1500,y=random()*3000-1500
  for(let i=0;i<w.length;i+=5)w.set([x+random()*900,y+random()*900,levels[Math.floor(random()*levels.length)],2+random()*60,10+random()*900],i)
  return w
}
// Every record in turn, as the reflection was chosen before.
function plain(c,visible) {
  const limit=1.78,levels=new Map()
  if(c.mpp>=limit||c.view.pitch<12)return
  let area=0,best=0,level=0
  for(const {water:w,landmark} of visible)for(let i=0;i<w.length;i+=5){
    const z=w[i+2],depth=c.depth(w[i],w[i+1],z)
    if(depth<=c.near||!c.intersects(w[i],w[i+1],w[i+3],z+.32))continue
    const size=w[i+4]*Math.pow(c.focal/depth,2)*Math.min(1,Math.abs(c.eye[2]-z)/depth)
    area+=size
    const h=landmark?Math.round(z*10)*.1:Math.round(z*2)*.5,score=(levels.get(h)??0)+size*(landmark?3:1)
    levels.set(h,score)
    if(score>best){best=score;level=h}
  }
  const strength=clamp((area/(c.width*c.height)-.003)*45,0,1)*clamp((limit-c.mpp)*1.4,0,1)*clamp((c.view.pitch-12)/18,0,1)
  return strength<.025?undefined:{strength,level}
}
const cameras=function*(n){
  for(let i=0;i<n;i++)yield new Camera(city,{center:[city.origin[0]+random()*.02-.01,city.origin[1]+random()*.02-.01],
    zoom:15.6+random()*2.4,bearing:random()*360,pitch:15+random()*55,altitude:0},900,600)
}

test('runs of water choose the same reflection as one record at a time',()=>{
  let found=0
  for(const c of cameras(300)){
    const visible=[{water:lake(700,[0,0,1.5])},{water:lake(200,[0,17])},{water:lake(40,[2.3]),landmark:'basin'}]
    const want=plain(c,visible),got=reflection(c,visible)
    assert.equal(!!got,!!want)
    if(!want)continue
    found++
    assert.ok(Math.abs(got.strength-want.strength)<1e-9)
    assert.equal(got.plane[2],want.level)
  }
  assert.ok(found>60,'views with a reflection: '+found)
})
test('the window and its planes hold all the water that reflects',()=>{
  let partial=0
  for(const c of cameras(400)){
    const visible=[{water:lake(90,[0,17])},{water:lake(20,[0])}],mirror=reflection(c,visible)
    if(!mirror?.window)continue
    const [x0,y0,x1,y1]=mirror.window,planes=mirrorPlanes(mirror),m=c.matrix
    if(x0>-1||y0>-1||x1<1||y1<1)partial++
    for(const {water:w} of visible)for(let i=0;i<w.length;i+=5){
      if(Math.abs(w[i+2]-mirror.plane[2])>4)continue
      for(let k=0;k<4;k++){
        const x=w[i]+(random()*2-1)*w[i+3],y=w[i+1]+(random()*2-1)*w[i+3],z=w[i+2]
        const d=m[3]*x+m[7]*y+m[11]*z+m[15],u=(m[0]*x+m[4]*y+m[8]*z+m[12])/d,v=(m[1]*x+m[5]*y+m[9]*z+m[13])/d
        if(d<c.near||Math.abs(u)>1||Math.abs(v)>1)continue
        assert.ok(u>=x0&&u<=x1&&v>=y0&&v<=y1,'outside the window')
      }
    }
    // The planes agree with the window: a point is inside both or neither.
    const q=mirror.camera
    for(let k=0;k<50;k++){
      const x=c.target[0]+random()*2000-1000,y=c.target[1]+random()*2000-1000,z=mirror.plane[2]+1+random()*90
      const depth=q.depth(x,y,z)
      if(depth<q.near||depth>q.far)continue
      const n=q.matrix,d=n[3]*x+n[7]*y+n[11]*z+n[15],u=(n[0]*x+n[4]*y+n[8]*z+n[12])/d,v=(n[1]*x+n[5]*y+n[9]*z+n[13])/d
      const edge=Math.min(Math.abs(u-x0),Math.abs(u-x1),Math.abs(v-y0),Math.abs(v-y1))
      if(edge<1e-4)continue
      assert.equal(planes.every(p=>p[0]*x+p[1]*y+p[2]*z+p[3]>=0),u>x0&&u<x1&&v>y0&&v<y1)
    }
  }
  assert.ok(partial>20,'partial windows: '+partial)
})
test('each visible record is visited once',()=>{
  for(const c of cameras(60)){
    const w=lake(500,[0,3]),want=[],got=[]
    for(let i=0;i<w.length;i+=5)if(c.intersects(w[i],w[i+1],w[i+3],w[i+2]+.32))want.push(w.slice(i,i+5).join())
    eachPool(c,w,(d,i)=>got.push(d.slice(i,i+5).join()))
    assert.deepEqual(got.sort(),want.sort())
  }
})
