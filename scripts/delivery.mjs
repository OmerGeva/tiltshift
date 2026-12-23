import {hash} from 'node:crypto';
import {glob,mkdir,readFile,rename,stat,writeFile} from 'node:fs/promises';
import {join,resolve} from 'node:path';
import {promisify} from 'node:util';
import {brotliCompress,constants} from 'node:zlib';

const compress=promisify(brotliCompress);
const minimum=4096,maximum=2*1024*1024;
const fits=n=>n>=minimum&&n<=maximum;
const cache=resolve('.cache/http');
const variant=bytes=>join(cache,hash('sha256',bytes)+'.br');

// Only text on the way to a map. The binary city packs and decoder already
// have their own compression. Never put a second copy in the npm package.
export async function prepareDelivery(){
  await mkdir(cache,{recursive:true});
  for await(const file of glob(['dist/**/*.{js,mjs,css,html}','tiles/catalog.json','tiles/*/city.json','tiles/earth.geojson'])){
    if(!fits((await stat(file)).size))continue;
    const source=await readFile(file);
    const name=variant(source);
    if(await stat(name).catch(()=>false))continue;
    const data=await compress(source,{params:{[constants.BROTLI_PARAM_MODE]:constants.BROTLI_MODE_TEXT}});
    const tmp=name+'.'+process.pid;
    await writeFile(tmp,data);
    await rename(tmp,name);
  }
}

// Use the exact contents. A file edited after the build or an overlay in
// an object preview must never pick up an older copy of a city manifest.
export async function brotli(file,size){
  if(!fits(size))return;
  return readFile(variant(await readFile(file))).catch(()=>undefined);
}

export function encodings(header=''){
  const values=new Map();
  for(const item of header.toLowerCase().split(',')){
    const [name,weight]=item.trim().split(/\s*;\s*q\s*=\s*/);
    const value=Number(weight??1);
    values.set(name,value>=0&&value<=1?value:0);
  }
  const score=name=>values.get(name)??values.get('*')??0;
  const gzip=score('gzip'),br=score('br');
  return {br:br>0&&br>=gzip,gzip:gzip>0};
}
