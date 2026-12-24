// The land cover Worker without a network. A small synthetic source file
// stands in for ESA's, with the same layout.
import test from 'node:test';
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import {deflateSync,inflateSync,crc32} from 'node:zlib';
import {json,source} from './modules.mjs';
import {COLORS,Source,axes,halve,has,parseHeader,png,sourceName} from '../hosting/cover/tile.js';
import {checkCities,cityNear,cityView,worldCities} from '../site/ui/world-cities.js';
import {around} from '../scripts/cover-world.mjs';

const {hasCover}=await source('src/cover-index.ts');
const grid=json('hosting/cover/grid.json');

/** One block per level. Every level holds a single class. */
function file(classes,block=16){
  const parts=[],at=8,dir=2+12*10+4;
  let data=at+dir*classes.length;
  const head=Buffer.alloc(data);
  head.write('II*\0','latin1');head.writeUInt32LE(at,4);
  classes.forEach((value,i)=>{
    const bytes=deflateSync(Buffer.alloc(block*block,value)),p=at+dir*i;
    const tags=[[256,block],[257,block],[258,8],[259,8],[277,1],[317,1],[322,block],[323,block],[324,data],[325,bytes.length]];
    head.writeUInt16LE(tags.length,p);
    tags.forEach(([tag,v],k)=>{const q=p+2+12*k;head.writeUInt16LE(tag,q);head.writeUInt16LE(4,q+2);head.writeUInt32LE(1,q+4);head.writeUInt32LE(v,q+8);});
    head.writeUInt32LE(i+1<classes.length?p+dir:0,p+dir-4);
    parts.push(bytes);data+=bytes.length;
  });
  return Buffer.concat([head,...parts]);
}
const serve=files=>async(url,{headers})=>{
  const body=files[/_v200_(\w+)_Map/.exec(url)[1]];
  if(!body)return new Response('',{status:404});
  const [a,b]=headers.range.slice(6).split('-').map(Number);
  return new Response(body.subarray(a,b+1),{status:206});
};
const only=(...names)=>({rows:grid.rows.map((r,row)=>[...r].map((_,k)=>[0,1,2,3].reduce((n,i)=>n*2+names.includes(sourceName(k*4+i,row)),0).toString(16)).join(''))});

test('the palette matches the compiler',()=>{
  const text=/^COLORS = \{([\s\S]*?)\}/m.exec(readFileSync('compiler/us_cover.py','utf8'))[1];
  assert.deepEqual(Object.fromEntries([...text.matchAll(/(\d+):'(\w+)'/g)].map(m=>[m[1],m[2]])),COLORS);
});

test('the index covers land in both hemispheres and skips open ocean',()=>{
  assert.equal(sourceName(60,11),'N48E000');
  assert.equal(sourceName(110,39),'S36E150');
  let count=0;
  for(let r=0;r<48;r++)for(let c=0;c<120;c++)count+=has(grid,c,r);
  assert.equal(count,2651);
  for(const t of [[12,2074,1409],[12,3637,1612],[12,3768,2457],[4,8,5]])assert.ok(hasCover({grid},{z:t[0],x:t[1],y:t[2]}),t.join('/'));
  for(const t of [[12,300,2600],[12,2074,4095],[12,-1,1409],[12,4096,1409]])assert.equal(hasCover({grid},{z:t[0],x:t[1],y:t[2]}),false,t.join('/'));
});

test('a tile joins neighboring files and leaves the missing ones clear',async()=>{
  // z6 33/22 starts at 5.625 east, inside E003, and crosses into E006 and E009.
  const files={N45E003:file([1,1,1,1,1,1,10]),N45E006:file([1,1,1,1,1,1,40])};
  const pixels=await new Source(only('N45E003','N45E006'),serve(files)).tile(6,33,22);
  const {lon,south}=axes(6,33,22),row=south.findIndex(s=>s>36&&s<39);
  lon.forEach((l,i)=>assert.equal(pixels[row*1024+i],l<186?1:l<189?4:0));
});

test('a broken source fails the whole tile and is tried again',async()=>{
  const grid=only('N45E006'),good=serve({N45E006:file([1,1,1,1,1,1,40])});
  let failures=Infinity;
  const s=new Source(grid,(...a)=>failures-->0?new Response('',{status:503}):good(...a));
  await assert.rejects(s.tile(6,33,22),/HTTP 503/);
  failures=1;
  assert.ok((await s.tile(6,33,22)).includes(4));
  const odd=file([1]);odd.writeUInt16LE(16,8+2+12*2+8);
  assert.throws(()=>parseHeader(odd),/encoding/);
});

test('a request that never finishes does not hold up another',async()=>{
  // Cloudflare drops the pending work of a visitor who leaves.
  const good=serve({N45E006:file([1,1,1,1,1,1,40])});
  let first=true;
  const s=new Source(only('N45E006'),(...a)=>first?(first=false,new Promise(()=>{})):good(...a));
  s.tile(6,33,22);
  assert.ok((await s.tile(6,33,22)).includes(4));
});

test('wide views keep the common class and the PNG is well formed',async()=>{
  assert.deepEqual([...halve(Uint8Array.of(1,2,3,3, 2,4,3,1, 5,6,0,0, 7,8,9,9),4)],[2,3,5,0]);
  const data=Buffer.from(await png(Uint8Array.of(1,2,3,4),2));
  let at=8,scan;
  while(at<data.length){
    const n=data.readUInt32BE(at),name=data.toString('latin1',at+4,at+8);
    assert.equal(data.readUInt32BE(at+8+n),crc32(data.subarray(at+4,at+8+n)));
    if(name==='IDAT')scan=inflateSync(data.subarray(at+8,at+8+n));
    at+=12+n;
  }
  assert.deepEqual([...scan],[0,1,2,0,3,4]);
});

test('a new city is one entry in site/cities.json',()=>{
  checkCities(worldCities,json('tiles/catalog.json').cities.map(c=>c.id));
  const lima={id:'lima',name:'Lima',view:[-77.03,-12.05,14,55,0,0]};
  assert.equal(checkCities([lima])[0],lima);
  const bad=(change,text,taken)=>assert.throws(()=>checkCities([{...lima,...change}],taken),text);
  bad({id:'Lima'},/lowercase/);bad({},/twice/,['lima']);bad({view:[-12.05,-77.03]},/view/);
  bad({view:[-12,-97,14,55,0,0]},/off the map/);bad({name:''},/name/);bad({zoom:3},/unknown field zoom/);
  for(const {id,view} of worldCities){
    assert.deepEqual(cityView(id).center,view.slice(0,2));
    assert.equal(cityNear(view,view[2]).id,id);
    assert.ok(around(view).length<60&&around(view).some(t=>t.z===12));
  }
  assert.equal(cityNear([0,0],14),undefined);
});
