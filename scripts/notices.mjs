// Notices for the code compiled into MapLibre's files. Its own LICENSE.txt
// covers MapLibre and code from Mapbox GL JS, glfx.js and d3-color, but not
// the npm packages in the bundle. The source maps list those exactly.
import {readFile,readdir} from 'node:fs/promises'

const library='node_modules/maplibre-gl/'
const rule='\n\n'+'-'.repeat(79)+'\n\n'

export async function bundled(){
  const names=new Set
  for(const part of ['','-worker']){
    const {sources}=JSON.parse(await readFile(library+'dist/maplibre-gl'+part+'.mjs.map','utf8'))
    for(const source of sources){
      const name=source.match(/.*node_modules\/((?:@[^/]+\/)?[^/]+)\//)?.[1]
      if(name)names.add(name)
    }
  }
  if(!names.size)throw Error('MapLibre source maps list no packages')
  return [...names].sort()
}

async function license(name){
  const folder='node_modules/'+name+'/',files=await readdir(folder)
  const file=files.find(f=>/^licen[cs]e/i.test(f))
  if(file)return readFile(folder+file,'utf8')
  // murmurhash-js keeps its license at the end of the README.
  const readme=files.find(f=>/^readme/i.test(f))
  const text=readme&&(await readFile(folder+readme,'utf8')).match(/^#+ License[\s\S]*/mi)?.[0]
  if(!text||!/copyright/i.test(text))throw Error('No license text for '+name+', which MapLibre bundles')
  return text.replace(/^#+ /,'')
}

export async function mapNotices(own=library+'LICENSE.txt'){
  const parts=[(await readFile(own,'utf8')).trim(),
    'The MapLibre files also contain the packages and code below.\nTiltshift adds their notices here.']
  for(const name of await bundled()){
    const {license:id}=JSON.parse(await readFile('node_modules/'+name+'/package.json','utf8'))
    parts.push(name+' · '+id+'\n\n'+(await license(name)).trim())
  }
  parts.push('Code copied into the MapLibre source\n\n'+(await readFile('vendor/maplibre-snippets.txt','utf8')).trim())
  return parts.join(rule)+'\n'
}
