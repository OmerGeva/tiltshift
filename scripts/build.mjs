import {build} from 'esbuild';
import {cp,mkdir,readFile,writeFile} from 'node:fs/promises';
import {gzipSync} from 'node:zlib';

const common={bundle:true,minify:true,legalComments:'none',target:['safari17','chrome114','firefox117']};
await mkdir('dist',{recursive:true});
const worker=await build({...common,entryPoints:['src/worker.ts'],write:false,format:'iife'});
const code=worker.outputFiles[0].text;
const notice=(await readFile('node_modules/earcut/LICENSE','utf8')).trim();
const banner={js:'/*! Earcut\n'+notice+'\n*/'};
await writeFile('dist/worker.js',banner.js+'\n'+code);
// The worker fetches this after the first tiles. Zipped like the tiles, since
// many hosts don't compress WebAssembly.
await writeFile('dist/mesh.bin',gzipSync(await readFile('wasm/mesh.wasm'),{level:9}));
for(const [entry,file] of [['index','boroughkit'],['map','map']])
  await build({...common,entryPoints:['src/'+entry+'.ts'],outfile:'dist/'+file+'.js',external:['maplibre-gl'],format:'esm',
  define:{__WORKER__:JSON.stringify(code)},banner});
await cp('site','dist',{recursive:true});
for(const ext of ['.mjs','-worker.mjs','-shared.mjs','.css']){
  const file='maplibre-gl'+ext;
  await cp('node_modules/maplibre-gl/dist/'+file,'dist/'+file);
}
await cp('node_modules/maplibre-gl/LICENSE.txt','dist/maplibre-license.txt');
const bytes=await readFile('dist/boroughkit.js');
console.log(`BoroughKit ${bytes.length} B · ${gzipSync(bytes).length} B gzip (TypeScript decoder included)`);
