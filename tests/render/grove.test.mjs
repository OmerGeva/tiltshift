import test from 'node:test'
import assert from 'node:assert/strict'
import {source} from '../modules.mjs'
const {grove,Picker}=await source('src/gl/grove.ts')
const {Camera}=await source('src/camera.ts')

const city={origin:[-73.98,40.75],bounds:[-8192,-8192,8192,8192],landmarks:[],
  scale:[111320*Math.cos(40.75*Math.PI/180),111320]}
let seed=7
const random=()=>(seed=seed*16807%2147483647)/2147483647
const limits={threshold:25,tiny:13.3,shadow:16}

// The rule for one instance on its own. Runs must select exactly the same.
function group(c,kind,v,cover) {
  const glow=kind===7,h=Math.abs(v[glow?3:2]),z=v[glow?2:6]+(glow?0:h*.53)
  const d=[v[0]-c.eye[0],v[1]-c.eye[1],z-c.eye[2]],dot=a=>a[0]*d[0]+a[1]*d[1]+a[2]*d[2]
  const depth=dot(c.forward),pad=h*(glow?1.25:kind===4?2.1:.92)
  if(depth+pad<c.near||depth-pad>c.far||cover?.replaced(v[0],v[1]))return -1
  if(Math.abs(dot(c.right))>c.width/(2*c.focal)*depth+pad||Math.abs(dot(c.up))>c.height/(2*c.focal)*depth+pad)return -1
  const px=h*c.focal/Math.max(depth,c.near)
  if(px<1.4||kind===3&&px<4)return -1
  if(kind>=3||px>=limits.threshold)return kind
  if(kind===2)return 10
  if(kind===1)return px<Math.max(11,limits.tiny)?13:9
  return px<limits.tiny?13:px<11?11:8
}
const forest=(kind,n)=>{
  const a=new Float32Array(n*7),x=random()*2000-1000,y=random()*2000-1000
  for(let i=0;i<a.length;i+=7){
    a.set([x+random()*900,y+random()*900,0,0,random(),random(),0],i)
    if(kind===7)a.set([20+random()*9,random()<.5?-9:14],i+2)
    else {a[i+2]=3+random()*14;a[i+6]=random()*40;}
  }
  return a
}
const list=(a,from=0,to=a.length)=>{
  const out=[]
  for(let i=from;i<to;i+=7)out.push([...a.subarray(i,i+7)].join())
  return out
}
const pages={replaced:(x,y)=>(Math.floor(x/512)+Math.floor(y/512))%3===0}

test('grouping keeps every instance and its values',()=>{
  for(const kind of [0,4,7]){
    const a=forest(kind,1000),b=grove(a,kind)
    assert.deepEqual(list(b.data).sort(),list(a).sort())
    if(kind)assert.deepEqual(b.data,a)
  }
})
test('runs select the same instances and detail as one at a time',()=>{
  const picker=new Picker(limits),seen=new Set()
  for(let i=0;i<240;i++){
    const kind=i%8,data=forest(kind,1+Math.floor(random()*1500)),cover=i%3?undefined:pages
    const view={center:[city.origin[0]+random()*.01,city.origin[1]+random()*.01],zoom:13+random()*6,bearing:random()*360,pitch:random()*70,altitude:0}
    const c=new Camera(city,view,900,600,i%5?undefined:4)
    const want=new Map(),got=new Map()
    for(let k=0;k<data.length;k+=7){
      const g=group(c,kind,data.subarray(k,k+7),cover)
      if(g>=0)want.set(g,[...want.get(g)??[],...list(data,k,k+7)])
    }
    picker.aim(c)
    picker.view(c,grove(data,kind),kind,cover,undefined,(g,a,from,to)=>got.set(g,[...got.get(g)??[],...list(a,from,to)]))
    assert.deepEqual([...got.keys()].sort(),[...want.keys()].sort())
    for(const [g,items] of want){seen.add(g);assert.deepEqual(got.get(g).sort(),items.sort());}
  }
  assert.ok(seen.size>=12,'levels of detail covered: '+[...seen])
})
test('the sun gets the same casters as one at a time',()=>{
  const picker=new Picker(limits)
  for(let i=0;i<80;i++){
    const kind=i%7,data=forest(kind,900),radius=60+random()*900,pivot=[random()*900-450,random()*900-450,0]
    const want=[],got=[]
    for(let k=0;k<data.length;k+=7){
      const [x,y,h]=data.subarray(k)
      if(Math.abs(x-pivot[0])<=radius+h&&Math.abs(y-pivot[1])<=radius+h&&!pages.replaced(x,y))
        want.push((kind>=3||h*16>radius?kind:kind===2?10:12)+':'+list(data,k,k+7))
    }
    picker.shade(grove(data,kind),kind,pages,{pivot,radius},(g,a,from,to)=>got.push(...list(a,from,to).map(s=>g+':'+s)))
    assert.deepEqual(got.sort(),want.sort())
  }
})

test('distant conifers fit the same tiny and shadow draws as the unclassified crowns they replace',()=>{
  const camera=new Camera(city,{center:city.origin,zoom:15,bearing:0,pitch:0,altitude:0},390,844)
  for(const tiny of [6.2,13.3]){
    const picker=new Picker({...limits,tiny})
    picker.aim(camera)
    for(const kind of [0,1,2]){
      const groups=[]
      const emit=g=>groups.push(g)
      for(const px of [4,9,16,40]){
        // Set the ground so every crown centre is at camera target height.
        const h=camera.mpp*px
        const trees=grove(new Float32Array([0,0,h,0,1,0,-.53*h]),kind)
        picker.view(camera,trees,kind,undefined,undefined,emit)
        if(px===4)picker.shade(trees,kind,undefined,{pivot:[0,0,0],radius:400},emit)
      }
      assert.deepEqual(groups,[
        [13,12,tiny===6.2?11:13,8,0],
        [13,12,13,9,1],
        [10,10,10,10,2]
      ][kind])
    }
  }
})
