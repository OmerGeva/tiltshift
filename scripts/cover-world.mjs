#!/usr/bin/env node
// Housekeeping for hosting/cover.
// node scripts/cover-world.mjs grid             list ESA's files again
// node scripts/cover-world.mjs warm URL         draw the wide views and every listed city
// node scripts/cover-world.mjs warm URL CITY    draw one city, after adding it
import {readFile,writeFile} from 'node:fs/promises'
import {build} from 'esbuild'
import {sourceName,MIN,MAX} from '../hosting/cover/tile.js'

const grid='hosting/cover/grid.json'
const [action,root,...ids]=process.argv.slice(2)
const range=(a,b)=>Array.from({length:Math.max(0,b-a+1)},(_,i)=>a+i)

async function list(){
  const bucket='https://esa-worldcover.s3.eu-central-1.amazonaws.com/?list-type=2&prefix=v200/2021/map/'
  const names=new Set
  let token=''
  do{
    const response=await fetch(bucket+(token&&'&continuation-token='+encodeURIComponent(token)))
    if(!response.ok)throw Error('ESA listing returned HTTP '+response.status)
    const text=await response.text()
    for(const [,name] of text.matchAll(/_v200_([NS]\d\d[EW]\d{3})_Map\.tif<\/Key>/g))names.add(name)
    token=/<NextContinuationToken>(.*?)</.exec(text)?.[1]??''
  }while(token)
  let placed=0
  const rows=range(0,47).map(row=>range(0,29).map(k=>range(0,3).reduce((bits,i)=>{
    const found=names.has(sourceName(k*4+i,row))
    placed+=found
    return bits*2+found
  },0).toString(16)).join(''))
  if(placed!==names.size)throw Error(names.size-placed+' files fall outside the grid')
  await writeFile(grid,JSON.stringify({rows},undefined,1)+'\n')
  console.log(placed+' source files')
}

/** Tiles within about 12 km, from one city across the screen to street level. */
export function around([lon,lat]){
  const reach=12/111.32,tiles=[]
  const column=(l,n)=>Math.floor((l/360+.5)*n)
  const row=(l,n)=>Math.floor((.5-Math.asinh(Math.tan(l*Math.PI/180))/(2*Math.PI))*n)
  const wide=reach/Math.cos(lat*Math.PI/180)
  for(let z=7;z<=MAX;z++){
    const n=2**z
    for(const x of range(column(lon-wide,n),column(lon+wide,n)))
      for(const y of range(row(lat+reach,n),row(lat-reach,n)))tiles.push({z,x:(x+n)%n,y})
  }
  return tiles
}

async function warm(){
  const {hasCover}=await module('src/cover-index.ts')
  const cities=JSON.parse(await readFile('site/cities.json','utf8'))
  const chosen=ids.length?ids.map(id=>cities.find(c=>c.id===id)??fail('Add '+id+' to site/cities.json first')):cities
  const all=[]
  // The widest views read up to a hundred files each. Take them first.
  if(!ids.length)for(const z of range(MIN,6))for(const y of range(0,2**z-1))for(const x of range(0,2**z-1))all.push({z,x,y})
  all.push(...chosen.flatMap(c=>around(c.view)))
  const index=JSON.parse(await readFile(grid,'utf8')),base=root.replace(/\/?$/,'/')
  const tiles=all.filter(t=>hasCover({grid:index},t))
  let next=0,bytes=0
  const failed=[]
  await Promise.all(range(1,3).map(async()=>{
    while(next<tiles.length){
      const {z,x,y}=tiles[next++],path=`${z}/${x}/${y}.png`
      for(let attempt=1;;attempt++){
        const response=await fetch(base+path).catch(()=>undefined)
        if(response?.ok){bytes+=(await response.arrayBuffer()).byteLength;break}
        await response?.body?.cancel()
        if(attempt===4){failed.push(path);break}
        await new Promise(done=>setTimeout(done,1000*(Number(response?.headers.get('retry-after'))||attempt)))
      }
    }
  }))
  console.log(`${tiles.length-failed.length} of ${tiles.length} tiles ready · ${(bytes/1e6).toFixed(1)} MB`)
  if(failed.length)fail('Missing '+failed.join(' '))
}
async function module(path){
  const {outputFiles}=await build({entryPoints:[path],bundle:true,format:'esm',write:false})
  return import('data:text/javascript;base64,'+Buffer.from(outputFiles[0].contents).toString('base64'))
}
function fail(text){throw Error(text)}

if(process.argv[1]===new URL(import.meta.url).pathname){
  if(action==='grid')await list()
  else if(action==='warm'&&/^https?:/.test(root??''))await warm()
  else fail('Use grid, or warm URL [CITY ...]')
}
