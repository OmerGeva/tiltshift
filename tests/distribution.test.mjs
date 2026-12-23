import test from 'node:test';
import assert from 'node:assert/strict';
import {build} from 'esbuild';

// webpack fails, and others warn, on a name that the npm package lacks,
// even behind an optional call. Apps must build with either MapLibre.
for(const file of ['map','webgpu'])test('a bundler finds every host import of '+file+'.js in the npm package',async()=>{
  const {warnings,metafile}=await build({entryPoints:['dist/'+file+'.js'],bundle:true,write:false,format:'esm',
    external:['./webgpu.js'],logLevel:'silent',metafile:true});
  assert.deepEqual(warnings.map(w=>w.text),[]);
  assert.equal(Object.keys(metafile.inputs).some(f=>/node_modules\/maplibre-gl\//.test(f)),file==='map');
});
