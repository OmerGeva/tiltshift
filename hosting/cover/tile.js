// Draw one land cover tile from ESA's public WorldCover files. Everything here
// is plain web APIs, so it runs the same in a Worker and in Node.
// The sampling and colors match compiler/us_cover.py.
export const SIZE=1024,MIN=4,MAX=12
const STEP=3,CELLS=12000,NORTH=84
const BUCKET='https://esa-worldcover.s3.eu-central-1.amazonaws.com/v200/2021/map/'

// Class zero is transparent, as are buildings, water and missing data.
export const COLORS={0:'000000',10:'89c180',20:'b2cc81',30:'b6d393',40:'d3d998',
  60:'e1cea9',70:'deedf4',90:'9ac4a5',95:'7ebc96',100:'bcd997'}
const LUT=new Uint8Array(256)
Object.keys(COLORS).forEach((key,i)=>{LUT[key]=i})

export const sourceName=(col,row)=>{
  const lon=col*STEP-180,lat=NORTH-(row+1)*STEP
  return (lat<0?'S':'N')+String(Math.abs(lat)).padStart(2,'0')+(lon<0?'W':'E')+String(Math.abs(lon)).padStart(3,'0')
}
const sourceURL=(col,row)=>BUCKET+'ESA_WorldCover_10m_2021_v200_'+sourceName(col,row)+'_Map.tif'

/** Try a dropped connection or a busy server once more. */
async function range(...args){
  try{return await fetchRange(...args)}catch{return fetchRange(...args)}
}
async function fetchRange(get,url,start,length){
  const response=await get(url,{headers:{range:`bytes=${start}-${start+length-1}`}})
  if(response.status!==206){
    await response.body?.cancel()
    throw Error('Land cover source returned HTTP '+response.status)
  }
  return new Uint8Array(await response.arrayBuffer())
}

/** The directory of every overview sits in the first 28 KB of each file. */
export function parseHeader(bytes){
  const v=new DataView(bytes.buffer,bytes.byteOffset,bytes.byteLength)
  if(v.getUint32(0)!==0x49492a00)throw Error('Unexpected land cover source')
  const levels=[]
  for(let at=v.getUint32(4,true);at;){
    const count=v.getUint16(at,true),tags={}
    for(let i=0;i<count;i++){
      const p=at+2+12*i,type=v.getUint16(p+2,true),n=v.getUint32(p+4,true)
      if(type!==3&&type!==4)continue
      const size=type===3?2:4,from=n*size<=4?p+8:v.getUint32(p+8,true)
      const list=new Uint32Array(n)
      for(let k=0;k<n;k++)list[k]=size===2?v.getUint16(from+2*k,true):v.getUint32(from+4*k,true)
      tags[v.getUint16(p,true)]=list
    }
    const one=(key,fallback)=>tags[key]?.[0]??fallback
    // One byte per cell, zlib, no predictor. Refuse anything else.
    if(one(258)!==8||one(259)!==8||one(277,1)!==1||one(317,1)!==1||one(322)!==one(323)||!tags[324]||!tags[325])
      throw Error('Unexpected land cover encoding')
    levels.push({width:one(256),height:one(257),block:one(322),offsets:tags[324],lengths:tags[325]})
    at=v.getUint32(at+2+12*count,true)
  }
  return levels
}

async function pour(bytes,stream){
  return new Uint8Array(await new Response(new Blob([bytes]).stream().pipeThrough(stream)).arrayBuffer())
}

/** Adjacent samples that fall in the same source file and block. */
function runs(positions,limit){
  const list=[]
  let last
  positions.forEach((position,i)=>{
    const file=Math.floor(position/STEP)
    if(file<0||file>=limit){last=undefined;return}
    if(!last||last.file!==file){last={file,start:i,cells:[]};list.push(last)}
    last.cells.push(position-file*STEP)
  })
  return list
}

/** Longitude and latitude at each pixel center, as distance from the
 * northwest corner of the source grid. */
export function axes(z,x,y,size=SIZE){
  const n=size*2**z,lon=[],south=[]
  for(let i=0;i<size;i++){
    lon.push((x*size+i+.5)*(360/n))
    const lat=Math.atan(Math.sinh(Math.PI*(1-2*(y*size+i+.5)/n)))*180/Math.PI
    south.push(NORTH-lat)
  }
  return {lon,south}
}

export class Source {
  headers=new Map()
  constructor(grid,get=(...args)=>fetch(...args)){this.grid=grid;this.get=get}
  /** Keep finished headers only. On Cloudflare a pending promise dies with the
   * request that made it, so sharing one would fail everyone else waiting. */
  async header(url){
    let found=this.headers.get(url)
    if(!found){
      found=parseHeader(await range(this.get,url,0,32768))
      if(this.headers.size>63)this.headers.delete(this.headers.keys().next().value)
      this.headers.set(url,found)
    }
    return found
  }
  /** Nearest cell for every pixel. `level` halves the source that many times. */
  async sample(lon,south,level){
    const width=lon.length,out=new Uint8Array(width*south.length)
    const jobs=[]
    for(const v of runs(south,this.grid.rows.length))for(const u of runs(lon,360/STEP))
      if(has(this.grid,u.file,v.file))jobs.push(()=>this.paint(out,width,u,v,level))
    await pool(jobs,4)
    return out
  }
  async paint(out,width,u,v,level){
    const url=sourceURL(u.file,v.file)
    const layer=(await this.header(url))[level]
    if(!layer)throw Error('Missing land cover overview')
    const cell=(size)=>p=>Math.min(size-1,Math.max(0,Math.floor(level?p*size/STEP:p*CELLS)))
    const columns=u.cells.map(cell(layer.width)),rows=v.cells.map(cell(layer.height))
    const across=Math.ceil(layer.width/layer.block),blocks=new Map()
    const part=list=>list.map(p=>Math.floor(p/layer.block))
    const bx=part(columns),by=part(rows)
    for(const y of new Set(by))for(const x of new Set(bx))blocks.set(y*across+x,[x,y])
    await pool([...blocks].map(([id,[x,y]])=>async()=>{
      const length=layer.lengths[id]
      if(!length)return
      const data=await pour(await range(this.get,url,layer.offsets[id],length),new DecompressionStream('deflate'))
      if(data.length!==layer.block**2)throw Error('Truncated land cover source')
      const i0=bx.indexOf(x),i1=bx.lastIndexOf(x)
      for(let j=by.indexOf(y);j<=by.lastIndexOf(y);j++){
        const from=(rows[j]-y*layer.block)*layer.block-x*layer.block,to=(v.start+j)*width+u.start
        for(let i=i0;i<=i1;i++)out[to+i]=LUT[data[from+columns[i]]]
      }
    }),3)
  }
  /** Palette indices for one map tile. */
  async tile(z,x,y){
    // The smallest overview serves z6. Wider views take the most common
    // class in each square, as the US tiles do.
    const extra=Math.max(0,6-z),size=SIZE<<extra
    const {lon,south}=axes(z,x,y,size)
    let pixels=await this.sample(lon,south,Math.min(6,MAX-z))
    for(let s=size;s>SIZE;s/=2)pixels=halve(pixels,s)
    return pixels
  }
}

async function pool(jobs,limit){
  let next=0
  await Promise.all(Array.from({length:Math.min(limit,jobs.length)},async()=>{
    while(next<jobs.length)await jobs[next++]()
  }))
}

/** A local mode with the same tie order as reduce_cells in the compiler. */
export function halve(a,size){
  const half=size/2,out=new Uint8Array(half*half)
  for(let y=0;y<half;y++)for(let x=0;x<half;x++){
    const k=2*y*size+2*x,nw=a[k],ne=a[k+1],sw=a[k+size],se=a[k+size+1]
    out[y*half+x]=nw===ne||nw===sw||nw===se?nw:ne===sw||ne===se?ne:sw===se?sw:nw
  }
  return out
}

/** Which source files exist, one hex digit for four columns. */
export const has=(grid,col,row)=>
  !!(parseInt(grid.rows[row]?.[col>>2]??'0',16)>>(3-(col&3))&1)

const CRC=Uint32Array.from({length:256},(_,n)=>{
  for(let k=0;k<8;k++)n=n&1?0xedb88320^n>>>1:n>>>1
  return n
})
function chunk(name,data){
  const out=new Uint8Array(12+data.length),v=new DataView(out.buffer)
  v.setUint32(0,data.length)
  for(let i=0;i<4;i++)out[4+i]=name.charCodeAt(i)
  out.set(data,8)
  let c=-1
  for(let i=4;i<8+data.length;i++)c=CRC[(c^out[i])&255]^c>>>8
  v.setUint32(8+data.length,~c>>>0)
  return out
}
export async function png(pixels,size=SIZE){
  const scan=new Uint8Array(size*(size+1))
  for(let y=0;y<size;y++)scan.set(pixels.subarray(y*size,(y+1)*size),y*(size+1)+1)
  const head=new Uint8Array(13),v=new DataView(head.buffer)
  v.setUint32(0,size);v.setUint32(4,size);head[8]=8;head[9]=3
  const colors=Uint8Array.from(Object.values(COLORS).join('').match(/../g),h=>parseInt(h,16))
  const parts=[Uint8Array.of(137,80,78,71,13,10,26,10),chunk('IHDR',head),chunk('PLTE',colors),
    chunk('tRNS',Uint8Array.of(0)),chunk('IDAT',await pour(scan,new CompressionStream('deflate'))),chunk('IEND',new Uint8Array)]
  return new Uint8Array(await new Blob(parts).arrayBuffer())
}
