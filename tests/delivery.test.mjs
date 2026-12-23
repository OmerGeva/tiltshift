import test from 'node:test';
import assert from 'node:assert/strict';
import {once} from 'node:events';
import {request} from 'node:http';
import {mkdtemp,readFile,writeFile,rm} from 'node:fs/promises';
import {tmpdir} from 'node:os';
import {join} from 'node:path';
import {brotliDecompressSync,gunzipSync} from 'node:zlib';
import {server} from '../scripts/serve.mjs';

test('serve the right representation after a build, an overlay, a range or a revalidation',async t=>{
  const overlay=await mkdtemp(join(tmpdir(),'boroughkit-delivery-'));
  t.after(()=>rm(overlay,{force:true,recursive:true}));
  const app=server({overlay});
  app.listen(0,'127.0.0.1');
  await once(app,'listening');
  t.after(()=>{app.close();app.closeAllConnections();});
  function read(path,accept='gzip, deflate, br',headers={},method='GET'){
    return new Promise((resolve,reject)=>{
      request({hostname:'127.0.0.1',port:app.address().port,path,method,
        headers:{'Accept-Encoding':accept,...headers}},async response=>{
        const data=[];
        try{
          for await(const chunk of response)data.push(chunk);
          resolve({status:response.statusCode,headers:response.headers,data:Buffer.concat(data)});
        }catch(e){reject(e);}
      }).on('error',reject).end();
    });
  }
  for(const path of ['/','/map','/instant/chunk.js','/maplibre-gl.mjs','/tiles/catalog.json','/tiles/new-york/city.json']){
    const raw=await read(path,'identity'),br=await read(path),gzip=await read(path,'br;q=0.5, gzip');
    assert.equal(br.headers['content-encoding'],'br',path);
    assert.equal(br.headers.vary,'Accept-Encoding');
    assert.equal(+br.headers['content-length'],br.data.length);
    assert.ok(br.data.length<gzip.data.length,path);
    assert.deepEqual(brotliDecompressSync(br.data),raw.data);
    assert.deepEqual(gunzipSync(gzip.data),raw.data);
    assert.notEqual(br.headers.etag,gzip.headers.etag);
    assert.equal((await read(path,'br',{'If-None-Match':br.headers.etag})).status,304);
    assert.equal((await read(path,'gzip',{'If-None-Match':br.headers.etag})).status,200);
    const head=await read(path,'BR',{},'HEAD');
    assert.equal(head.data.length,0);
    assert.equal(+head.headers['content-length'],br.data.length);
    const range=await read(path,'gzip,br',{Range:'bytes=3-61'});
    assert.equal(range.status,206);
    assert.equal(range.headers['content-encoding'],undefined);
    assert.deepEqual(range.data,raw.data.subarray(3,62));
  }
  assert.equal((await read('/','*;q=1,br;q=0')).headers['content-encoding'],'gzip');
  assert.equal((await read('/','br;q=0, gzip;q=0')).headers['content-encoding'],undefined);
  const catalog=await readFile('tiles/catalog.json');
  const bytes=Buffer.alloc(catalog.length,32);
  await writeFile(join(overlay,'catalog.json'),bytes);
  const edited=await read('/tiles/catalog.json');
  assert.equal(edited.headers['content-encoding'],'gzip');
  assert.deepEqual(gunzipSync(edited.data),bytes);
  const tile=await read('/tiles/new-york/terrain.bkh');
  assert.equal(tile.headers['content-encoding'],undefined);
  assert.deepEqual(tile.data,await readFile('tiles/new-york/terrain.bkh'));
});
