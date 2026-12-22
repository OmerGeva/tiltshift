// Measure actual wire bytes and expansion in one JS engine. Supply the
// folder from before optimization for an exhaustive byte-for-byte check.
import {strict as assert} from 'node:assert';
import {existsSync,readdirSync,readFileSync} from 'node:fs';
import {join} from 'node:path';
import {gzipSync,gunzipSync} from 'node:zlib';
import {source} from './modules.mjs';

const {unpackTile}=await source('src/wire.ts');
const base=process.env.TILES||'tiles',before=process.env.BEFORE;
const totals={tiles:0,packed:0,bytes:0,original:0,largest:0};
const times=[],samples=[];
const cities=readdirSync(base).filter(city=>existsSync(join(base,city,'city.json')));
assert.ok(cities.length);
for(const city of cities){
  const root=join(base,city);
  const files=readdirSync(root,{recursive:true}).filter(path=>path.endsWith('.bkt')).sort();
  let bytes=0,original=0,packed=0;
  for(const file of files){
    const payload=readFileSync(join(root,file));
    const raw=gunzipSync(payload);
    const input=raw.buffer.slice(raw.byteOffset,raw.byteOffset+raw.length);
    const start=performance.now();
    const output=unpackTile(input);
    const ms=performance.now()-start;
    if(output!==input){
      packed++;
      times.push(ms);
      if(payload.length>70000)samples.push([input,payload.length]);
    }
    const canonical=Buffer.from(output);
    if(before){
      const source=readFileSync(join(before,city,file));
      assert.ok(gunzipSync(source).equals(canonical),city+'/'+file);
      original+=source.length;
    }else original+=gzipSync(canonical,{level:8}).length;
    bytes+=payload.length;
    totals.largest=Math.max(totals.largest,payload.length);
  }
  console.log(city,{count:files.length,packed,original,bytes,saved:((1-bytes/original)*100).toFixed(1)+'%'});
  totals.tiles+=files.length;totals.packed+=packed;totals.bytes+=bytes;totals.original+=original;
}
assert.ok(totals.tiles>0);
if(times.length){
  times.sort((a,b)=>a-b);
  const slowest=samples.sort((a,b)=>b[1]-a[1])[0];
  let largest;
  if(slowest){
    const batch=Array.from({length:25},()=>{
      const t=performance.now();unpackTile(slowest[0]);return performance.now()-t;
    }).sort((a,b)=>a-b);
    largest=batch[12];
  }
  const at=p=>+times[Math.floor((times.length-1)*p)].toFixed(4);
  console.log(totals,{unpackMs:{median:at(.5),p95:at(.95),p99:at(.99),largestTileMedian:largest},
    byteComparison:before?'all':'no reference tree supplied'});
}
