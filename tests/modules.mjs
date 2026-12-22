// Test TypeScript source with the same bundler the SDK uses. No installed
// package, network, browser or changes to the project source tree required.
import {build} from 'esbuild';
import {readFileSync} from 'node:fs';
import {gunzipSync} from 'node:zlib';

export async function source(path) {
  const result=await build({entryPoints:[path],bundle:true,format:'esm',platform:'node',write:false});
  return import('data:text/javascript;base64,'+Buffer.from(result.outputFiles[0].contents).toString('base64'));
}
export function bytes(file) {
  const b=gunzipSync(readFileSync(file));
  return b.buffer.slice(b.byteOffset,b.byteOffset+b.length);
}
export const json=file=>JSON.parse(readFileSync(file,'utf8'));
