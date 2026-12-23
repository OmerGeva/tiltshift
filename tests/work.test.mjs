import test from 'node:test'
import assert from 'node:assert/strict'
import {execFileSync} from 'node:child_process'
import {cpSync,mkdirSync,mkdtempSync,rmSync,writeFileSync,readFileSync} from 'node:fs'
import {resolve,join} from 'node:path'
import {tmpdir} from 'node:os'
import {branchArea,describe,owner,violations} from '../scripts/areas.mjs'

test('object and city ownership is precise, including untracked sources and outputs',()=>{
  const area='object/new-york/flatiron'
  assert.equal(branchArea('ts/'+area+'/cornice'),area)
  assert.equal(owner('cities/new-york/city.json'),'city/new-york')
  assert.equal(owner('cities/new-york/landmarks/flatiron/source.json'),area)
  assert.equal(violations(area,[
    'cities/new-york/landmarks/flatiron/model.py',
    'cities/new-york/landmarks/flatiron-west/model.py',
    'tiles/new-york/city.json','src/types.ts'
  ]).length,3)
  assert.throws(()=>describe('object/../escape'))
  assert.throws(()=>describe('city/test/extra'))
  assert.throws(()=>branchArea('--help'))
  assert.equal(owner('src/labels/track.ts'),'labels')
  assert.equal(owner('src/camera/perspective.ts'),'host')
  assert.equal(owner('site/replay.js'),'navigation')
  assert.equal(owner('src/gl/composite.ts'),'world')
  assert.equal(owner('src/gl/surface.ts'),'navigation')
  assert.equal(owner('src/gl/shaders.ts'),'render')
  assert.equal(owner('src/tiles/cache.ts'),'loading')
  assert.equal(owner('tests/render/contact.test.mjs'),'render')
})

test('two independent folders combine in a third checkout without editing the base',()=>{
  const dir=mkdtempSync(join(tmpdir(),'tiltshift work '))
  const root=join(dir,'project'),area=join(dir,'project-work')
  const exec=(cwd,cmd,...args)=>execFileSync(cmd,args,{cwd,encoding:'utf8',stdio:'pipe',env:{
    ...process.env,TILTSHIFT_BASE:'main',GIT_CONFIG_GLOBAL:process.platform==='win32'?'NUL':'/dev/null',
    GIT_AUTHOR_NAME:'Fixture',GIT_COMMITTER_NAME:'Fixture',GIT_AUTHOR_EMAIL:'fixture@example.invalid',
    GIT_COMMITTER_EMAIL:'fixture@example.invalid'
  }}).trim()
  const git=(cwd,...args)=>exec(cwd,'git',...args)
  const task=(cwd,...args)=>exec(cwd,process.execPath,'scripts/work.mjs',...args)
  try{
    mkdirSync(join(root,'scripts'),{recursive:true})
    for(const name of ['work.mjs','areas.mjs'])cpSync(resolve('scripts',name),join(root,'scripts',name))
    git(root,'init','--quiet','--initial-branch=main')
    mkdirSync(join(root,'tiles/test'),{recursive:true})
    writeFileSync(join(root,'tiles/test/city.json'),'{}')
    writeFileSync(join(root,'.gitignore'),'/tiles/\n')
    git(root,'add','scripts','.gitignore')
    git(root,'commit','-qm','Seed')
    const base=git(root,'rev-parse','HEAD')
    const items=['east','west']
    for(const id of items){
      const scope='object/test/'+id,path=join(area,scope)
      task(root,'start',scope,'demo')
      const model=join(path,'cities/test/landmarks',id)
      mkdirSync(model,{recursive:true})
      writeFileSync(join(model,'model.py'),id)
      assert.match(task(path,'check'),/1 paths/)
      assert.equal(readFileSync(join(path,'tiles/test/city.json'),'utf8'),'{}')
      assert.throws(()=>task(root,'start',scope,'repeat'),/already in use/)
      git(path,'add','cities')
      git(path,'commit','-qm',id)
    }
    const east=join(area,'object/test/east')
    const br=items.map(id=>'ts/object/test/'+id+'/demo')
    writeFileSync(join(east,'surprise.txt'),'x')
    assert.throws(()=>task(east,'check'),/outside/)
    assert.throws(()=>task(root,'combine','pair',...br),/Uncommitted/)
    rmSync(join(east,'surprise.txt'))
    task(root,'combine','pair',...br)
    const preview=join(area,'review/pair')
    for(const id of items)assert.equal(readFileSync(join(preview,'cities/test/landmarks',id,'model.py'),'utf8'),id)
    assert.equal(git(root,'rev-parse','HEAD'),base)
    assert.equal(git(preview,'rev-parse','HEAD'),base)
    assert.equal(git(root,'status','--porcelain'),'')
    assert.equal(git(east,'status','--porcelain'),'')
    assert.match(task(root,'status'),/ts\/review\/pair\/preview/)
    assert.throws(()=>task(root,'start','labels','../bad'),/lowercase/)
  }finally{rmSync(dir,{force:true,recursive:true})}
})
