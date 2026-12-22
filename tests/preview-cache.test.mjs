import test from 'node:test';
import assert from 'node:assert/strict';
import {mkdtemp,rename,rm,writeFile} from 'node:fs/promises';
import {tmpdir} from 'node:os';
import {join} from 'node:path';
import {server} from '../scripts/serve.mjs';

test('a preview revalidates rebuilt models but leaves the tile cache active',async t=>{
  const tiles=await mkdtemp(join(tmpdir(),'boroughkit-preview-'));
  t.after(()=>rm(tiles,{recursive:true,force:true}));
  const host=server({tiles});
  await new Promise((ok,fail)=>host.once('error',fail).listen(0,'127.0.0.1',ok));
  t.after(()=>{host.close();host.closeAllConnections();});
  const url='http://127.0.0.1:'+host.address().port+'/tiles/';
  for(const file of ['catalog.json','city.json','source.json','a.bkm','a-small.bkm','3.bkt']){
    await writeFile(join(tiles,file),'old');
    const first=await fetch(url+file);
    const tag=first.headers.get('etag');
    assert.ok(tag);
    assert.equal(await first.text(),'old');
    assert.equal(first.headers.get('cache-control'),file==='3.bkt'?'private, max-age=60':'no-cache');
    const headers={'If-None-Match':tag};
    assert.equal((await fetch(url+file,{headers})).status,304);
    await writeFile(join(tiles,'next'),'new');
    await rename(join(tiles,'next'),join(tiles,file));
    const next=await fetch(url+file,{headers});
    assert.equal(next.status,200);
    assert.equal(await next.text(),'new');
  }
});
