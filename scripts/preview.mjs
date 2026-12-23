// Serve this checkout only. Pick a port atomically so previews can coexist.
import {execFileSync} from 'node:child_process'
import {existsSync} from 'node:fs'
import {mkdir,mkdtemp,readFile} from 'node:fs/promises'
import {resolve} from 'node:path'
import {server} from './serve.mjs'

const args=process.argv.slice(2)
if(args.some(a=>a!=='--objects'))throw Error('Use npm run preview [-- --objects]')
const tiles=resolve(process.env.TILTSHIFT_OUT||'tiles')
let overlay
if(args.includes('--objects')){
  const venv=process.platform==='win32'?'.venv/Scripts/python.exe':'.venv/bin/python'
  const python=process.env.PYTHON||(existsSync(venv)?venv:'python3')
  await mkdir('.cache',{recursive:true})
  const directory=await mkdtemp('.cache/preview-')
  overlay=resolve(directory,'tiles')
  execFileSync(python,['compiler/assemble.py','--out',overlay],{stdio:'inherit',env:{
    ...process.env,TILTSHIFT_OUT:tiles,TILTSHIFT_CACHE:resolve(directory,'cache')
  }})
}
await import('./build.mjs')
const catalog=JSON.parse(await readFile(resolve(overlay||tiles,'catalog.json'),'utf8'))
const service=server({tiles,overlay})
await new Promise((ok,fail)=>service.once('error',fail).listen(0,'127.0.0.1',ok))
const url='http://127.0.0.1:'+service.address().port
const city=catalog.cities.find(c=>c.id==='new-york')||catalog.cities[0]
console.log(url+'/world.html?city='+encodeURIComponent(city.id))
console.log(url+'/speed.html')
console.log('Preview is local to this checkout. Press Ctrl-C to close.')
