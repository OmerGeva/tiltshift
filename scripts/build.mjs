import {build} from 'esbuild';
import {cp,mkdir,readFile,writeFile} from 'node:fs/promises';
import {gzipSync} from 'node:zlib';

const common={bundle:true,minify:true,legalComments:'none',target:['safari17','chrome114','firefox117']};
await mkdir('dist',{recursive:true});
const worker=await build({...common,entryPoints:['src/worker.ts'],write:false,format:'iife',
  define:{__WASM__:JSON.stringify(gzipSync(await readFile('wasm/mesh.wasm'),{level:9}).toString('base64'))}});
const code=worker.outputFiles[0].text;
await writeFile('dist/worker.js',code);
const notice=(await readFile('node_modules/earcut/LICENSE','utf8')).trim();
for(const [entry,file] of [['index','boroughkit'],['map','map']])
  await build({...common,entryPoints:['src/'+entry+'.ts'],outfile:'dist/'+file+'.js',external:['maplibre-gl'],format:'esm',
  define:{__WORKER__:JSON.stringify(code)},banner:{js:'/*! Earcut\n'+notice+'\n*/'}});
await cp('site','dist',{recursive:true});
for(const ext of ['.mjs','-worker.mjs','-shared.mjs','.css']){
  const file='maplibre-gl'+ext;
  await cp('node_modules/maplibre-gl/dist/'+file,'dist/'+file);
}
await cp('node_modules/maplibre-gl/LICENSE.txt','dist/maplibre-license.txt');
const bytes=await readFile('dist/boroughkit.js');
console.log(`BoroughKit ${bytes.length} B · ${gzipSync(bytes).length} B gzip (decoder included)`);
