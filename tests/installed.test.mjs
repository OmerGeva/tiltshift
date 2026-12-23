import test from 'node:test'
import assert from 'node:assert/strict'
import {mkdir,mkdtemp,rm,writeFile} from 'node:fs/promises'
import {tmpdir} from 'node:os'
import {dirname,join} from 'node:path'
import {checkInstalled} from '../scripts/installed.mjs'

test('a build stops when the installed libraries are not those of the lockfile',async t=>{
  const root=await mkdtemp(join(tmpdir(),'tiltshift-installed-'))
  t.after(()=>rm(root,{recursive:true,force:true}))
  const put=async(path,value)=>{
    await mkdir(dirname(join(root,path)),{recursive:true})
    await writeFile(join(root,path),JSON.stringify(value))
  }
  const install=(name,version)=>put(`node_modules/${name}/package.json`,{version})
  await put('package-lock.json',{packages:{
    '':{version:'0.1.0'},
    'node_modules/map':{version:'6.23.0'},
    'node_modules/map/node_modules/@scope/part':{version:'2.0.0'},
    'node_modules/other-platform':{version:'1.0.0',optional:true}
  }})
  await install('map','6.22.0')
  await install('map/node_modules/@scope/part','2.0.0')
  await assert.rejects(checkInstalled(root),e=>/npm ci/.test(e.message)&&/map 6\.23\.0, installed: 6\.22\.0/.test(e.message)&&
    !/scope|other-platform/.test(e.message))
  await install('map','6.23.0')
  await checkInstalled(root)
  await rm(join(root,'node_modules/map/node_modules'),{recursive:true})
  await assert.rejects(checkInstalled(root),/@scope\/part 2\.0\.0, installed: none/)
})

test('this checkout matches its lockfile',()=>checkInstalled())
