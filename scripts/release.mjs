#!/usr/bin/env node
// Put every new or changed model into the local tiles and the license page.
// Nothing here is public. The workflow in .github/workflows/models.yml runs
// this on a pull request, and publishes the result once it is on main.
// Contributed recipes run here, so never give this script a key.
import {spawnSync} from 'node:child_process'
import {createHash} from 'node:crypto'
import {existsSync} from 'node:fs'
import {readFile,readdir} from 'node:fs/promises'
import {isDeepStrictEqual} from 'node:util'

const run=(command,...args)=>{
  const {status,error}=spawnSync(command,args,{stdio:'inherit'})
  if(error||status)throw error??Error(command+' '+args[0]+' failed')
}
const node=(...args)=>run(process.execPath,...args)
const list=path=>readdir(path).catch(()=>[])
/** Published models stay byte for byte as they are. Another computer can round
 * a few coordinates differently, and that is no reason to replace them. */
async function pending(){
  const found=[]
  for(const city of await list('cities')){
    if(!existsSync(`cities/${city}/city.json`))continue
    const listed=new Set(JSON.parse(await readFile(`tiles/${city}/city.json`,'utf8')).landmarks.map(m=>m.id))
    for(const id of await list(`cities/${city}/landmarks`)){
      const folder=`cities/${city}/landmarks/${id}/`,recipe=['model.py','model.json'].find(f=>existsSync(folder+f))
      if(/^[_.]/.test(id)||!recipe)continue
      const receipt=await readFile(`tiles/${city}/landmarks/${id}/source.json`,'utf8').then(JSON.parse,()=>undefined)
      const {build,...record}=receipt??{}
      const same=listed.has(id)&&build?.recipeSha256===createHash('sha256').update(await readFile(folder+recipe)).digest('hex')&&
        isDeepStrictEqual(record,JSON.parse(await readFile(folder+'source.json','utf8')))
      if(!same)found.push([city,id])
    }
  }
  return found
}
try{
  // Start from the pinned release. Everything else counts as a change.
  node('scripts/tiles.mjs')
  // Records first, since they need no contributed code.
  node('scripts/model.mjs','sources')
  const models=await pending()
  if(!models.length)console.log('Every model is already in this release')
  else{
    console.log('To release: '+models.map(m=>m.join('/')).join(', '))
    for(const [city,id] of models)node('scripts/model.mjs','add',city,id)
    node('scripts/model.mjs','sources','--release')
    run('npm','run','--silent','build')
    const venv=process.platform==='win32'?'.venv/Scripts/python.exe':'.venv/bin/python'
    run(process.env.PYTHON||(existsSync(venv)?venv:'python3'),'tests/website/audit.py','--live','--changed')
    node('tests/website/portraits.mjs',...models.map(m=>m[1]))
    node('tests/website/license.mjs')
    node('tests/website/proof.mjs')
    console.log('Ready to publish. The license page and its portraits are part of the change')
  }
}catch(error){console.error(error.message);process.exitCode=1}
