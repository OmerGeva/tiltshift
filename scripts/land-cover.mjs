#!/usr/bin/env node
// Only the compiler's web assets go to this separate, versioned prefix.
// node scripts/land-cover.mjs .cache/cover
// node scripts/land-cover.mjs .cache/cover --publish cover/us-2021-v200/RELEASE
// node scripts/land-cover.mjs .cache/cover --verify cover/us-2021-v200/RELEASE listing.json
import {createHash} from 'node:crypto'
import {readFile,readdir} from 'node:fs/promises'
import {join} from 'node:path'
import {put,ready} from './r2.mjs'

const [path,action,prefix,listing,...extra]=process.argv.slice(2)
const publish=action==='--publish',verify=action==='--verify'
if(!path||extra.length||action&&(!publish&&!verify||!/^cover\/[a-z0-9-]+\/[a-z0-9-]+$/.test(prefix||'')||verify!==!!listing))
  throw Error('Pass a build directory, optionally --publish PREFIX or --verify PREFIX listing.json')
const hash=(data,algo='sha256')=>createHash(algo).update(data).digest('hex')
const load=key=>readFile(join(path,'tiles',key))
const index=JSON.parse(await load('index.json')),cities=JSON.parse(await load('cities.json'))
const credits=await load('credits.txt')
if(index.version!==1||index.minzoom!==4||index.maxzoom!==12||index.tileSize!==1024||
    !credits.includes(index.attribution)||!credits.includes(index.license)||!credits.includes(index.source))
  throw Error('Mismatched land cover index or attribution')
const inventory=new Map()
if(verify) {
  // S3 ListObjectsV2, projected to [Key,Size,ETag] triples. These PNGs
  // use single-part writes, so the object ETag is its MD5 checksum.
  for(const [key,size,etag] of JSON.parse(await readFile(listing,'utf8'))){
    if(!key.startsWith(prefix+'/')||inventory.has(key))throw Error('Unexpected object '+key)
    inventory.set(key,[size,etag.replaceAll('"','')])
  }
}
let count=0,bytes=0
async function asset(name,type,checksum,size){
  const data=await load(name),key=prefix+'/'+name
  if(checksum&&(data.length!==size||hash(data)!==checksum))throw Error('Invalid local file '+name)
  if(verify){
    const remote=inventory.get(key)
    if(!remote||remote[0]!==data.length||remote[1]!==hash(data,'md5'))throw Error('Missing or changed object '+key)
    inventory.delete(key)
  }
  if(publish)await put(key,data,type,'public, max-age=31536000, immutable')
  count++
  bytes+=data.length
}
const png='image/png'
if(publish)await ready()
await asset('credits.txt','text/plain; charset=utf-8')
for(const {full,small} of Object.values(cities)){
  for(const tile of [full,small]){
    if(!/^cities\/[a-z0-9-]+\.png$/.test(tile.file)||!tile.sha256)throw Error('Invalid city asset')
    await asset(tile.file,png,tile.sha256,tile.bytes)
  }
}
for(let z=index.maxzoom;z>=index.minzoom;z--){
  const needed=new Set(),before=bytes
  for(const [y,spans] of Object.entries(index.rows[z])){
    if(spans.length%2||!Number.isInteger(+y)||+y<0||+y>=2**z)throw Error('Invalid y at '+z)
    for(let i=0;i<spans.length;i+=2){
      const a=spans[i],b=spans[i+1]
      if(!Number.isInteger(a)||!Number.isInteger(b)||a<0||b<a||b>=2**z||i&&spans[i-1]>=a)
        throw Error('Invalid row at '+z+'/'+y)
      for(let x=a;x<=b;x++)needed.add(x+'/'+y)
    }
  }
  const dir=join(path,'done',String(z)),jobs=[]
  for(const name of await readdir(dir)){
    if(!name.endsWith('.json'))continue
    for(const [x,y,length,digest] of JSON.parse(await readFile(join(dir,name),'utf8'))){
      if(!needed.delete(x+'/'+y)||!digest)throw Error('Unexpected tile '+[z,x,y].join('/'))
      jobs.push([z+'/'+x+'/'+y+'.png',length,digest])
    }
  }
  const level=index.levels[z]
  if(needed.size||jobs.length!==level.count)throw Error('Incomplete level '+z)
  let next=0
  async function worker(){
    while(next<jobs.length){
      const [file,size,sha]=jobs[next++]
      await asset(file,png,sha,size)
    }
  }
  await Promise.all(Array.from({length:publish?48:16},worker))
  if(bytes-before!==level.bytes)throw Error('Size mismatch at '+z)
  console.log('z'+z,level.count,'tiles',level.bytes,'bytes')
}
// Only advertise a finished pyramid.
await asset('cities.json','application/json')
await asset('index.json','application/json')
if(inventory.size)throw Error('Extra objects in the release, including '+inventory.keys().next().value)
console.log(publish?'Published':verify?'Verified bucket':'Verified build',count,'web files',bytes,'bytes')
