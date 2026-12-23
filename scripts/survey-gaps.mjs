// The regional catalog includes open water and, in some places, an
// unsurveyed opposite bank. Keep the world's streets there. Build this
// small correction from the site's tiles without changing the release.
import {readFile} from 'node:fs/promises'
import {gunzipSync} from 'node:zlib'
import {build} from 'esbuild'

export async function surveyGaps(root=process.env.TILTSHIFT_OUT||'tiles'){
  const input=file=>readFile(root+'/'+file).catch(e=>{if(e.code!=='ENOENT')throw e})
  const catalog=await input('catalog.json')
  if(!catalog)return {}
  const {outputFiles}=await build({entryPoints:['src/decode.ts'],bundle:true,format:'esm',platform:'node',write:false})
  const {decodeTile,SIZES}=await import('data:text/javascript;base64,'+Buffer.from(outputFiles[0].contents).toString('base64'))
  const gaps={}
  for(const city of JSON.parse(catalog).cities){
    if(!/^[a-z0-9-]+$/.test(city.id))continue
    const [w,s,e,n]=city.bounds,{width,height,values}=city.coverage
    const occupied=new Set(),size=(e-w)/width
    const mark=(x,y)=>{
      const i=Math.floor((x-w)/size),j=Math.floor((y-s)/size)
      if(i>=0&&j>=0&&i<width&&j<height)occupied.add(i+j*width)
    }
    // A source-only or partial build must never infer a missing district.
    let complete=true
    for(let x=Math.floor(w/SIZES[0]);x*SIZES[0]<e;x++)for(let y=Math.floor(s/SIZES[0]);y*SIZES[0]<n;y++){
      const file=await input(city.id+'/0/'+x+'_'+y+'.bkt')
      if(!file){complete=false;continue}
      const raw=gunzipSync(file)
      const {vertices}=decodeTile(raw.buffer.slice(raw.byteOffset,raw.byteOffset+raw.byteLength))
      const points=new Float32Array(vertices),tags=new Uint32Array(vertices)
      for(let i=0;i<points.length;i+=4){
        const kind=tags[i+3]&127
        if(kind>=32&&kind<40)mark(points[i],points[i+1])
      }
    }
    if(!complete||!occupied.size)continue
    for(const {center} of city.places)
      mark((center[0]-city.origin[0])*city.scale[0],(center[1]-city.origin[1])*city.scale[1])
    // Preserve the normal 1.7 km shoreline buffer (compiler/world.py).
    const radius=1700/size,near=new Uint8Array(width*height)
    for(const k of occupied){
      const x=k%width,y=Math.floor(k/width)
      for(let j=Math.max(0,Math.ceil(y-radius));j<height&&j<=y+radius;j++)
        for(let i=Math.max(0,Math.ceil(x-radius));i<width&&i<=x+radius;i++)
          if((x-i)**2+(y-j)**2<=radius**2)near[i+j*width]=1
    }
    // Trim only from the outside. Enclosed parks and lakes stay intact.
    const mask=Buffer.from(values,'base64'),todo=[]
    for(let i=0;i<mask.length;i++)if(!mask[i]||i<width||i>=mask.length-width||i%width===0||i%width===width-1)todo.push(i)
    const cuts=[]
    while(todo.length){
      const i=todo.pop()
      if(near[i])continue
      near[i]=1
      if(mask[i])cuts.push(i)
      if(i>=width)todo.push(i-width)
      if(i<mask.length-width)todo.push(i+width)
      if(i%width)todo.push(i-1)
      if(i%width!==width-1)todo.push(i+1)
    }
    if(!cuts.length)continue
    const runs=[]
    for(const i of cuts.sort((a,b)=>a-b)){
      if(runs.at(-1)?.[1]===i)runs.at(-1)[1]++
      else runs.push([i,i+1])
    }
    gaps[city.id]={width,height,runs}
  }
  return gaps
}
