// Serve a release with both representations over loopback. Use the real
// decoder worker, including its own fetch of mesh.bin, in each browser.
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import {once} from 'node:events';
import {server} from '../../scripts/serve.mjs';
import {FORMAT,packer} from '../../scripts/pack.mjs';
import {session,watch} from '../engine.mjs';

const pack=await packer();
const city=JSON.parse(readFileSync('tiles/new-york/city.json'));
const base='/tiles/new-york/';
const view='-73.981,40.7546,15.1,61,-10';

await session(async(browser,_,family)=>{
  let reference;
  for(const mode of ['plain','packed','damaged','unavailable']){
    const site=server(),[serve]=site.listeners('request');
    const store={folders:['./']};
    if(mode!=='plain')store.packed={format:FORMAT,folders:['packed/']};
    const models=[],tiles=[],packed=[];
    let bad,decoderAt;
    site.off('request',serve);
    site.on('request',(req,res)=>{
      const path=req.url.split('?')[0];
      if(path===base+'city.json'){
        res.setHeader('Content-Type','application/json');
        return res.end(JSON.stringify({...city,store}));
      }
      if(path.endsWith('/mesh.bin')){
        decoderAt=models.length;
        if(mode==='unavailable')return res.end('no WebAssembly module');
      }
      if(path.endsWith('.bkm'))models.push(path);
      if(path.endsWith('.bkt')){
        const file=path.slice(base.length);
        if(!file.startsWith('packed/'))tiles.push(file);
        else {
          const name=file.slice('packed/'.length);
          assert.match(name,/^(?:[0-3]|paint)\/-?\d+_-?\d+\.bkt$/);
          const bytes=readFileSync('tiles/new-york/'+name);
          const data=pack(bytes);
          if(data){
            packed.push(name);
            if(mode==='damaged'&&!bad){bad=name;return res.end(data.subarray(0,4));}
          }
          return res.end(data??bytes);
        }
      }
      serve(req,res);
    });
    site.listen(0,'127.0.0.1');
    await once(site,'listening');
    const page=await browser.newPage({viewport:{width:1440,height:900},deviceScaleFactor:2});
    try{
      const errors=watch(page);
      // A short model round trip without tying up every HTTP/1.1 socket.
      // The worker can still fetch the low-priority decoder in parallel.
      await page.addInitScript(()=>{
        const send=window.fetch;
        window.fetch=async(...args)=>{
          if(String(args[0]).endsWith('.bkm'))await new Promise(done=>setTimeout(done,55));
          return send(...args);
        };
      });
      await page.goto('http://127.0.0.1:'+site.address().port+'/world.html?local&view='+view);
      await page.waitForFunction(()=>window.map?.tiltshift?.getStats().groundTiles>0);
      const {stats,visible}=await page.evaluate(async()=>{
        const layer=map.tiltshift;
        await layer.whenIdle();
        return {stats:layer.getStats(),visible:layer.visible.map(b=>[b.landmark,b.count])};
      });
      assert.deepEqual(errors,[]);
      assert.equal(stats.errors,0);
      assert.equal(stats.pending,0);
      assert.ok(models.length>100);
      assert.equal(new Set(models).size,models.length);
      if(mode==='plain')reference=visible;
      else {
        assert.ok(decoderAt<models.length,'decoder fetched before all models arrived');
        assert.deepEqual(visible,reference);
      }
      if(mode==='plain'||mode==='unavailable')assert.equal(packed.length,0);
      else assert.ok(packed.length,'packed tiles reached the worker');
      if(mode==='damaged')assert.ok(bad&&tiles.includes(bad),'retried the plain copy');
      console.log(family,mode,models.length,'models,',packed.length,'packed,',visible.length,'visible batches');
    }finally{
      await page.close();
      site.close();site.closeAllConnections();
    }
  }
});
