import test from 'node:test'
import assert from 'node:assert/strict'
import {randomBytes} from 'node:crypto'
import {execFileSync} from 'node:child_process'
import {mkdtemp,mkdir,readFile,rm,stat,symlink,writeFile} from 'node:fs/promises'
import {dirname,join} from 'node:path'
import {fileURLToPath} from 'node:url'
import {tmpdir} from 'node:os'

test('restore only the tested site, indexes and ledger meshes into a fresh publish checkout',async t=>{
  const root=await mkdtemp(join(tmpdir(),'prepared-site-'))
  t.after(()=>rm(root,{recursive:true,force:true}))
  const checkout=join(root,'build'),publish=join(root,'publish'),bundle=join(root,'site.bundle')
  await mkdir(checkout)
  const git=(cwd,...args)=>execFileSync('git',args,{cwd,encoding:'utf8'}).trim()
  const put=async(path,body)=>{const file=join(checkout,path);await mkdir(dirname(file),{recursive:true});await writeFile(file,body)}
  git(checkout,'init','--quiet')
  git(checkout,'config','user.name','Release rehearsal')
  git(checkout,'config','user.email','release@example.test')
  await put('.gitignore','.cache/\ntiles/\n')
  const originalAsset=randomBytes(128*1024)
  await put('static.jpg',originalAsset)
  git(checkout,'add','.')
  git(checkout,'commit','-qm','base')
  const base=git(checkout,'rev-parse','HEAD')
  await put('code.js','export const model=1')
  git(checkout,'add','code.js')
  git(checkout,'commit','-qm','reviewed code')
  const head=git(checkout,'rev-parse','HEAD'),tree=git(checkout,'rev-parse','HEAD^{tree}')
  git(root,'clone','--quiet',checkout,publish)
  const inputs={...process.env,BASE:base,HEAD:head,TREE:tree}
  const script=fileURLToPath(new URL('../scripts/code-artifact.mjs',import.meta.url))
  const run=(cwd,action,env=inputs)=>execFileSync(process.execPath,[script,action,bundle],{cwd,env,stdio:'pipe'})
  const files={'.cache/site/static.jpg':originalAsset,'.cache/site/start.js':'compiled source','.cache/share-index.json':'[]',
    '.cache/building-shell.json':'{}','tiles/catalog.json':'{}','tiles/boston/city.json':'{}','tiles/boston/landmarks/hall.bkm':'mesh'}
  for(const [path,text] of Object.entries(files))await put(path,text)
  run(checkout,'save')
  assert.ok((await stat(bundle)).size<originalAsset.length/2,'the reviewed static asset is already in both checkouts')
  assert.throws(()=>run(publish,'restore',{...inputs,HEAD:base}),/different inputs/)
  assert.throws(()=>run(publish,'restore',{...inputs,TREE:head}),/different inputs/)
  run(publish,'restore')
  for(const [path,value] of Object.entries(files))assert.deepEqual(await readFile(join(publish,path)),Buffer.from(value))
  assert.equal(git(publish,'status','--porcelain'),'')
  assert.throws(()=>run(publish,'restore'),/fresh checkout/)
  await symlink('../../../static.jpg',join(checkout,'.cache/site/link'))
  run(checkout,'save')
  assert.throws(()=>run(publish,'restore'),/Unexpected entry/)
})
