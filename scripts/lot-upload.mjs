// Upload the tiles of a building on its own lot. Build them first with
// compiler/lot.py, then run: node scripts/lot-upload.mjs FOLDER
// The address comes from the contents, so an upload never changes one that a
// site already uses. Add the printed line to site/ui/homes.js.
import {createHash} from 'node:crypto'
import {glob,readFile} from 'node:fs/promises'
import {extname} from 'node:path'
import {put} from './r2.mjs'

const [folder,...rest]=process.argv.slice(2)
if(!folder||rest.length)throw Error('Use node scripts/lot-upload.mjs FOLDER')
const types={'.json':'application/json','.bkt':'application/octet-stream','.bkm':'application/octet-stream'}
const paths=[]
for await(const file of glob('**/*.*',{cwd:folder}))paths.push(file)
paths.sort()
if(!paths.some(f=>/^[^/]+\/city\.json$/.test(f)))throw Error('No city.json in '+folder)
const digest=createHash('sha256'),files=[]
for(const file of paths){
  const type=types[extname(file)]
  if(!type)throw Error('Unexpected file '+file)
  const body=await readFile(folder+'/'+file)
  digest.update(file+'\0'+body.length+'\0').update(body)
  files.push({file,body,type})
}
const base='examples/'+digest.digest('hex').slice(0,8)+'/'
for(const {file,body,type} of files)await put(base+file,body,type,'public,max-age=31536000,immutable')
const address='https://tiles.tiltshiftmaps.com/'+base
for(const {file,body} of files){
  const r=await fetch(address+file)
  if(!r.ok||!body.equals(Buffer.from(await r.arrayBuffer())))throw Error('Not served correctly: '+address+file)
}
console.log(files.length+' files at '+address)
