// A small flat sketch for the Fifth Avenue example. Reuse the same public
// tiles and the same decoder as the worker. No separate survey or SDK asset.
import {build} from 'esbuild'
import {readFile} from 'node:fs/promises'
import {gunzipSync} from 'node:zlib'

export async function driveGround(){
  const root='tiles/new-york/'
  // A library build can run with just the source or a partial tile pack.
  const input=async name=>readFile(root+name).catch(e=>{
    if(e.code!=='ENOENT')throw e
  })
  const city=await input('city.json')
  if(!city)return null
  const {origin,scale}=JSON.parse(city.toString('utf8'))
  const bundle=await build({stdin:{contents:`export {decodeTile} from './src/decode'
    export {street} from './src/labels/type'
    export {STRIDE} from './src/mesh'`,resolveDir:process.cwd()},
    bundle:true,write:false,platform:'node',format:'esm'})
  const {decodeTile,STRIDE,street}=await import('data:text/javascript;base64,'+
    Buffer.from(bundle.outputFiles[0].contents).toString('base64'))
  const layers=[[],[],[],[]],names=[]
  for(const tile of ['0/0_0','2/-1_-1','2/0_-1','2/-1_0','2/0_0']){
    const bytes=await input(tile+'.bkt')
    if(!bytes)return null
    const data=gunzipSync(bytes)
    const {indices,vertices,compact,labels}=decodeTile(data.buffer.slice(data.byteOffset,data.byteOffset+data.byteLength))
    const stride=compact?4:STRIDE/4
    if(!compact)for(const {x,y,text,angle,role} of labels){
      if(!role&&x>=-100&&x<=760&&y>=-200&&y<=800)names.push([Math.round(x),Math.round(y),Math.round(angle*100),street(text,'new-york')])
    }
    const f=new Float32Array(vertices),tags=new Uint32Array(vertices)
    const pt=i=>[Math.round(f[i*stride]),Math.round(f[i*stride+1])]
    for(let k=0;k<indices.length;k+=3){
      // Coarse roof outlines beneath detailed parks, squares and streets.
      const kind=tags[indices[k]*stride+(compact?3:4)]&127
      const layer=compact?(kind>=32&&kind<=39?0:-1):kind>=3&&kind<=5?1:kind===7?2:kind===19?3:-1
      if(layer<0)continue
      const a=pt(indices[k]),b=pt(indices[k+1]),c=pt(indices[k+2])
      if([a,b,c].every(([u,v])=>compact?u>650||v>690:u< -400||v< -375))continue
      if(Math.abs((b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0]))<3)continue
      layers[layer].push(...a,...b,...c)
    }
  }
  return {origin,scale,layers,names}
}
