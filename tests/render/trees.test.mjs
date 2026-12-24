import test from 'node:test'
import assert from 'node:assert/strict'
import {source} from '../modules.mjs'

const {objectMesh}=await source('src/objects.ts')
const {drawOrder,shapes}=await source('src/gl/instances.ts')
const {leaves,mipmaps,side,levels}=await source('src/gl/foliage.ts')
const {profiles,prepareTrees}=await source('src/gl/species.ts')
const conifer=id=>[34,35,42,45].includes(id)||id>=55&&id<=63

function rows(form,h){
  const records=new Float32Array(7*256)
  for(let seed=0;seed<256;seed++)
    records.set([seed*2,3,h,form*256+seed,Math.cos(seed),Math.sin(seed),-1.75],7*seed)
  return records
}

test('profile selection keeps the seven-float layout and all 50 urban species reachable',()=>{
  assert.equal(new Set(profiles).size,profiles.length)
  const seen=new Set()
  for(const city of ['new-york','boston','washington-dc','austin','san-francisco']){
    for(const height of [6,14])for(let form=0;form<=6;form++){
      const original=[rows(form,height),rows(0,height),rows(0,height),rows(1,height)]
      const prepare=()=>{
        const next=original.map(a=>a.slice())
        prepareTrees(next,city)
        return next
      }
      const lists=prepare()
      assert.deepEqual(lists,prepare())
      assert.deepEqual(lists[3],original[3])
      for(let kind=0;kind<3;kind++){
        const a=lists[kind]
        for(let i=3;i<a.length;i+=7){
          const rank=profiles.indexOf(a[i])
          assert.ok(rank>0&&Number.isInteger(a[i])&&Math.abs(a[i])<2**24)
          assert.equal(a[i]<0,kind===1)
          assert.equal([12,29,49].includes(rank),kind===2)
          assert.equal(conifer(rank),kind===1)
          if(!kind&&form===5)assert.equal(rank,18)
          if(!kind&&form===6)assert.equal(rank,52)
          seen.add(rank)
          a[i]=original[kind][i]
        }
        assert.deepEqual(a,original[kind])
      }
    }
  }
  for(let rank=1;rank<=50;rank++)assert.ok(seen.has(rank),'missing rank '+rank)
})

test('shared crowns stay green even for flowering families and unclassified trees',()=>{
  // Bits 16–19 select pigment. The sign only distinguishes conifers.
  for(let rank=1;rank<profiles.length;rank++){
    const hue=(Math.abs(profiles[rank])>>>16)&15
    assert.ok(hue>=3&&hue<=7,'unexpected foliage pigment for profile '+rank)
  }
})

test('New Jersey illustrations preserve survey positions, heights, rotations and ground on both detailed levels',()=>{
  const records=rows(0,14)
  for(let i=0;i<records.length;i+=7){
    records[i]-=3980 // Hoboken
    records[i+1]=410
    records[i+2]=5+i%15
  }
  const run=level=>{
    const batch=[records.slice(),new Float32Array(),new Float32Array()]
    prepareTrees(batch,'new-york',undefined,level)
    return batch
  }
  const mixed=run(3)
  assert.deepEqual(run(2),mixed)
  assert.equal(mixed[0].length+mixed[1].length,records.length)
  assert.equal(mixed[1].length,records.length/8)
  assert.equal(mixed[1].buffer,mixed[0].buffer)
  const seen=new Set(),positions=new Set()
  for(const [kind,data] of mixed.entries()){
    for(let i=0;i<data.length;i+=7){
      const id=profiles.indexOf(data[i+3])
      const seed=(data[i]+3980)/2
      assert.equal(conifer(id),kind===1)
      assert.equal(kind,seed%8===0?1:0)
      for(const j of [0,1,2,4,5,6])assert.equal(data[i+j],records[7*seed+j])
      seen.add(id)
      positions.add(seed)
    }
  }
  assert.equal(positions.size,256)
  for(let id=55;id<=67;id++)assert.ok(seen.has(id),'missing New Jersey profile '+id)
})

test('the regional mix skips overview, known families, landmarks and trees outside New Jersey',()=>{
  for(const [x,y,form,city,level,landmark] of [
    [-4700,-1300,0,'new-york',1],[-4700,-1300,1,'new-york',3],
    [-4700,-1300,0,'new-york',3,'park'],[-4700,-1300,0,'boston',3],
    [-1600,-3700,0,'new-york',3],[-4200,-5500,0,'new-york',3],
    [-8500,-15500,0,'new-york',3]
  ]){
    const data=[rows(form,12),new Float32Array(),new Float32Array()]
    for(let i=0;i<data[0].length;i+=7){data[0][i]+=x;data[0][i+1]=y}
    prepareTrees(data,city,landmark,level)
    assert.equal(data[1].length,0)
  }
})

test('known plantings stay uniform despite different seeds',()=>{
  for(const [city,id,form,rank] of [['new-york','bryant-park',1,1],['washington-dc','national-mall',2,20]]){
    const list=rows(form,13)
    prepareTrees([list,new Float32Array(),new Float32Array()],city,id)
    for(let i=3;i<list.length;i+=7)assert.equal(list[i],profiles[rank])
  }
})

test('both renderers keep all shape indices and group tree draws by cull state',()=>{
  assert.deepEqual(drawOrder.slice().sort((a,b)=>a-b),shapes.map((_,i)=>i))
  const passes=drawOrder.map(i=>{
    const [kind]=shapes[i]
    return kind>=3?'solid':kind===1?'two sided':'front'
  })
  assert.deepEqual(passes.filter((v,i)=>v!==passes[i-1]),['front','two sided','solid'])
  assert.deepEqual(shapes[12],[0,3])
  assert.deepEqual(shapes[13],[0,4])
})

test('all detail levels stay within the previous vertex and triangle budgets',()=>{
  const budgets=[
    [[319,370],[94,88],[20,20],[11,10],[4,2]],
    [[184,204],[30,36]],
    [[78,30],[78,30]]
  ]
  budgets.forEach((lods,kind)=>lods.forEach(([points,triangles],lod)=>{
    const {vertices,indices}=objectMesh(kind,lod)
    const n=vertices.byteLength/32
    assert.ok(n<=points&&indices.length>0&&indices.length<=3*triangles)
    assert.ok(indices.every(i=>i<n))
    const f=new Float32Array(vertices),data=new Uint8Array(vertices)
    for(let i=0;i<n;i++){
      for(const j of [0,1,2,5,6])assert.ok(Number.isFinite(f[8*i+j]))
      const material=data[i*32+16]
      if(material===52||lod>=3)continue
      for(const j of [5,6])assert.ok(Math.abs(f[8*i+j])<=1)
      if(material===51)continue
      // The conifer has folded radial boughs and one upright shoot.
      if(material===55&&data[i*32+19]===2){
        assert.ok(new Uint32Array(vertices)[i*8+7]&65535)
        continue
      }
      if(material===55&&lod===1){
        const radius=Math.hypot(f[8*i+5],f[8*i+6])
        assert.ok(radius===0||Math.abs(radius-.91)<1e-6)
        continue
      }
      if(material===55&&data[i*32+19]===1){
        for(const j of [5,6])assert.equal(Math.abs(f[8*i+j]),1)
        continue
      }
      const radius=Math.hypot(f[8*i+5],f[8*i+6])
      assert.ok(radius===0||Math.abs(radius-1)<1e-6)
      assert.equal(data[i*32+14],radius===0?127:0)
    }
  }))
})

test('near pine tiers branch out from distinct points on the trunk',()=>{
  const {vertices}=objectMesh(1,0)
  const points=new Float32Array(vertices),bytes=new Uint8Array(vertices),roots=new Set()
  for(let j=0;j<points.length;j+=8){
    if(bytes[j*4+16]!==55||bytes[j*4+19]!==2)continue
    if(points[j]===0&&points[j+1]===0){
      assert.ok(points[j+2]>0&&points[j+2]<1)
      roots.add(points[j+2])
    }
  }
  assert.equal(roots.size,26)
})

test('broadleaf levels of detail keep the same canopy centres, spans and winding',()=>{
  function caps(lod){
    const {vertices,indices}=objectMesh(0,lod)
    const v=new Float32Array(vertices),u=new Uint32Array(vertices),centres=new Map()
    for(let i=0;i<indices.length;i+=3){
      const a=indices[i]*8,b=indices[i+1]*8,c=indices[i+2]*8
      if((u[a+4]&255)===52)continue
      const key=[...v.slice(a,a+3),u[a+7]]
      assert.ok(key[3]>>>16&&key[3]&65535)
      for(const other of [b,c])assert.deepEqual([...v.slice(other,other+3),u[other+7]],key)
      assert.ok(v[b+5]*v[c+6]-v[b+6]*v[c+5]>0,'back-facing cap')
      centres.set(a,key)
    }
    return Array.from(centres.values())
  }
  const near=caps(0)
  assert.equal(near.length,7)
  assert.deepEqual(caps(1),near)
})

test('the atlas quadrants stay distinct down to the last mip level',()=>{
  const data=mipmaps()
  assert.equal(data.length,levels)
  assert.equal(data[0],leaves())
  assert.equal(data[0],mipmaps()[0])
  for(const [level,pixels] of data.entries()){
    const w=side>>level,r=w/2
    assert.equal(pixels.length,w*w)
    const areas=[]
    for(const offset of [0,r,r*w,r*w+r]){
      let area=0
      for(let y=0;y<r;y++)for(let x=0;x<r;x++){
        const n=pixels[offset+y*w+x]
        area+=n
        if(!level&&(x===0||x===r-1||y===0||y===r-1))assert.equal(n,0)
      }
      areas.push(area)
      assert.ok(area>20*r*r&&area<180*r*r)
    }
    assert.equal(new Set(areas).size,4)
  }
})

test('the miniature pine and the cropped palm occupy separate parts of the same quadrant',()=>{
  const pixels=leaves()
  for(let y=64;y<128;y++){
    const row=pixels.subarray(y*side,(y+1)*side)
    assert.ok(row.slice(80,89).every(v=>v===0))
    if(y<80||y>=112)assert.ok(row.slice(64,80).every(v=>v===0))
  }
  const width=y=>pixels.subarray(y*side+64,y*side+80).filter(v=>v>0).length
  assert.ok(width(81)<width(89)&&width(89)<width(104))
  assert.ok(width(104)>width(107))
})
