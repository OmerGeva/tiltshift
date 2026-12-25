// The buildings outside the city packs, for scripts that list every place.
import {fileURLToPath} from 'node:url'
import {build} from 'esbuild'
const {outputFiles:[file]}=await build({entryPoints:[fileURLToPath(new URL('../site/ui/homes.js',import.meta.url))],
  bundle:true,format:'esm',platform:'node',write:false})
export const {homes}=await import('data:text/javascript;base64,'+Buffer.from(file.contents).toString('base64'))
