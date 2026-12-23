import {hash} from 'node:crypto';
import {readFile,writeFile,mkdir} from 'node:fs/promises';
import {gunzipSync,gzipSync} from 'node:zlib';
import {build} from 'esbuild';

// Divide a survey into two ordinary elevation files. Every sample and every
// fine cell belongs to exactly one of them, in the original coordinate frame.
export function partition(grid,bounds,header){
  const {values,width,height,x,y,step,detail}=grid;
  const [w,s,e,n]=bounds;
  const inside=(i,j)=>x+i*step>=w&&x+i*step<=e&&y+j*step>=s&&y+j*step<=n;
  const split=inner=>{
    const stride=detail?(detail.scale+1)**2:0;
    const out=Buffer.alloc(26+3*values.length+(detail?.offsets.size??0)*(4+2*stride));
    header.copy(out,0,0,18);
    let k=18;
    for(let j=0;j<height;j++){
      let prev=0;
      for(let i=0;i<width;i++){
        const sample=inside(i,j)===inner?values[i+j*width]:0;
        const d=((sample-prev)<<16)>>16;
        if(d>=-127&&d<128)out.writeInt8(d,k++);
        else{out.writeInt8(-128,k++);out.writeInt16LE(d,k);k+=2;}
        prev=sample;
      }
    }
    if(detail){
      const start=k;
      k+=8;
      let count=0;
      for(const [id,patch] of detail.offsets){
        const i=id%width,j=Math.floor(id/width);
        if(inside(i,j)!==inner)continue;
        count++;out.writeUInt16LE(i,k);out.writeUInt16LE(j,k+2);k+=4;
        let prev=0;
        for(let u=0;u<stride;u++){
          if(!(u%(detail.scale+1)))prev=0;
          out.writeUInt16LE((patch[u]-prev)&65535,k);k+=2;
          prev=patch[u];
        }
      }
      if(!count)k=start;
      else{out.write('BR01',start);out.writeUInt16LE(detail.scale,start+4);out.writeUInt16LE(count,start+6);}
    }
    return gzipSync(out.subarray(0,k),{level:9});
  };
  return [split(true),split(false)];
}
export async function windows(){
  const root=process.env.TILTSHIFT_OUT||'tiles';
  const input=file=>readFile(root+'/'+file).catch(e=>{if(e.code!=='ENOENT')throw e;});
  const catalog=await input('catalog.json');
  const output={windows:{},first:{}};
  await mkdir('dist/start',{recursive:true});
  if(!catalog){
    await writeFile('dist/start/windows.json','{}');
    return output;
  }
  const {outputFiles}=await build({stdin:{contents:`
    export {parseRelief} from './src/terrain'
    export {Camera,mercator} from './src/camera'
    export {opening} from './src/opening'
    export {modelAsset,openingCells} from './src/tiles/spatial'
  `,resolveDir:process.cwd()},write:false,bundle:true,format:'esm',platform:'node'});
  const {parseRelief,Camera,mercator,opening,modelAsset,openingCells}=await import('data:text/javascript;base64,'+Buffer.from(outputFiles[0].contents).toString('base64'));
  const save=async bytes=>{
    const file='/start/'+hash('sha256',bytes).slice(0,20)+'.bkh';
    await writeFile('dist'+file,bytes);
    return file;
  };
  for(const city of JSON.parse(catalog).cities){
    if(!/^[a-z0-9-]+$/.test(city.id)||city.terrain!=='terrain.bkh')continue;
    const file=await input(city.id+'/'+city.terrain);
    if(!file||file.length<48000)continue;
    const raw=gunzipSync(file);
    const grid=parseRelief(raw.buffer.slice(raw.byteOffset,raw.byteOffset+raw.length));
    const [lng,lat]=city.places[0]?.center??city.origin;
    // Keep the border on both the original and overview sample lattice.
    // Every interpolation inside the window must have all four corners.
    const step=256%grid.step===0?256:grid.step;
    const snap=(value,origin)=>origin+Math.round((value-origin)/step)*step;
    const x=snap((lng-city.origin[0])*city.scale[0],grid.x);
    const y=snap((lat-city.origin[1])*city.scale[1],grid.y);
    // Give clusters of landmarks a small shared start. A two-block
    // border keeps even a camera at a district corner on measured ground.
    // Bound both the inline index and build cost as the catalog grows.
    const bins=new Map();
    for(const place of city.places){
      const [u,v]=place.center.map((d,i)=>(d-city.origin[i])*city.scale[i]);
      if(Math.max(Math.abs(u-x),Math.abs(v-y))<1024)continue;
      const a=snap(2048*Math.round(u/2048),grid.x);
      const b=snap(2048*Math.round(v/2048),grid.y);
      const key=a+','+b;
      const item=bins.get(key)??{a,b,count:0};
      item.count++;
      bins.set(key,item);
    }
    const districts=[...bins.values()].filter(p=>p.count>=3).sort((a,b)=>b.count-a.count).slice(0,12);
    const choices=[];
    for(const [cx,cy,radius] of [[x,y,2560],...districts.map(p=>[p.a,p.b,2048]),[x,y,7680]]){
      const size=Math.ceil(radius/step)*step;
      const bounds=[cx-size,cy-size,cx+size,cy+size];
      const [core,rest]=partition(grid,bounds,raw);
      if(core.length>file.length*.75||core.length+rest.length>file.length*1.04)continue;
      choices.push({bounds,core:await save(core),rest:await save(rest)});
    }
    if(!choices.length)continue;
    output.windows[city.id]=choices;
    const manifest=await input(city.id+'/city.json');
    if(!manifest||!city.places.length)continue;
    const survey={...JSON.parse(manifest),relief:grid};
    const first=survey.landmarks.find(m=>m.id===city.places[0].id);
    if(!first||!/^landmarks\/[a-z0-9-]+\.bkm$/.test(first.file))continue;
    // Use the map's own lens and selection at the minimum supported phone
    // viewport. A larger one can only require finer detail at the centre.
    const {view}=opening({cities:[city]},city.id,first.id,false,{clientWidth:360,clientHeight:600});
    const camera=new Camera(survey,view,360,600,undefined,undefined,
      {focal:1.58*600,offset:[0,0],scale:mercator(survey,view.center[1])});
    const blocks=openingCells(camera).filter(c=>c.level===3);
    const [w,s,e,n]=choices[0].bounds;
    if(blocks.length&&modelAsset(first,camera).file===first.file&&view.zoom>=15&&
      x>w+1536&&x<e-1536&&y>s+1536&&y<n-1536)
      output.first[city.id]={id:first.id,name:first.name,files:[first.file,...blocks.map(c=>c.key+'.bkt')].map(f=>'/tiles/'+city.id+'/'+f)};

  }
  // Applications can inline this with their own bootstrap and serve the
  // hashed grids beside the same release of the city files.
  await writeFile('dist/start/windows.json',JSON.stringify(output.windows));
  await writeFile('dist/start/first.json',JSON.stringify(output.first));
  return output;
}
