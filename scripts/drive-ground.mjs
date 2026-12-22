// A small flat sketch for the Fifth Avenue example. Reuse the same public
// tiles and the same decoder as the worker. No separate survey or SDK asset.
import {build} from 'esbuild'
import {readFile} from 'node:fs/promises'
import {gunzipSync} from 'node:zlib'

export async function driveGround(){
  const root='tiles/new-york/'
  const city=await readFile(root+'city.json','utf8').catch(e=>{
    if(e.code!=='ENOENT')throw e
  })
  if(!city)return null
  const {origin,scale}=JSON.parse(city)
  const bundle=await build({stdin:{contents:`export {decodeTile} from './src/decode'
    export {STRIDE} from './src/mesh'`,resolveDir:process.cwd()},
    bundle:true,write:false,platform:'node',format:'esm'})
  const {decodeTile,STRIDE}=await import('data:text/javascript;base64,'+
    Buffer.from(bundle.outputFiles[0].contents).toString('base64'))
  const layers=[[],[],[]],stride=STRIDE/4
  for(const x of [-1,0])for(const y of [-1,0]){
    const data=gunzipSync(await readFile(root+'2/'+x+'_'+y+'.bkt'))
    const {indices,vertices}=decodeTile(data.buffer.slice(data.byteOffset,data.byteOffset+data.byteLength))
    const f=new Float32Array(vertices),tags=new Uint32Array(vertices)
    for(let k=0;k<indices.length;k+=3){
      const kind=tags[indices[k]*stride+4]&255
      // Parks, public squares and road surfaces only, in whole metres.
      const layer=kind>=3&&kind<=5?0:kind===7?1:kind===19?2:-1
      if(layer<0)continue
      const pt=i=>[Math.round(f[i*stride]),Math.round(f[i*stride+1])]
      const a=pt(indices[k]),b=pt(indices[k+1]),c=pt(indices[k+2])
      if([a,b,c].every(([u,v])=>u< -400||v< -375))continue
      if(Math.abs((b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0]))<3)continue
      layers[layer].push(...a,...b,...c)
    }
  }
  return {origin,scale,layers}
}
