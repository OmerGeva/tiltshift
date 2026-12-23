#!/usr/bin/env node
// One task per linked Git checkout. Every write stays in the new checkout.
// This tool does not fetch, push, update a base branch or remove a worktree.
import {execFileSync,spawnSync} from 'node:child_process'
import {constants,cpSync,existsSync} from 'node:fs'
import {dirname,basename,resolve} from 'node:path'
import {branchArea,describe,listAreas,owner,slug,violations} from './areas.mjs'

const git=(...args)=>execFileSync('git',args,{encoding:'utf8',maxBuffer:32*1024*1024})
const rev=(ref)=>git('rev-parse','--verify','--end-of-options',ref+'^{commit}').trim()
const run=(cwd,cmd,...args)=>{
  const child=spawnSync(cmd,args,{cwd,stdio:'inherit'})
  if(child.error)throw child.error
  if(child.status!==0)throw Error(cmd+' failed in '+cwd+'. No checkout has been removed.')
}
const root=git('rev-parse','--show-toplevel').trim()
const current=git('branch','--show-current').trim()
const words=s=>s.split('\0').filter(Boolean)
const trees=()=>git('worktree','list','--porcelain','-z').split('\0\0').filter(Boolean).map(record=>{
  const props=words(record)
  return {path:props[0].slice(9),branch:props.find(p=>p.startsWith('branch '))?.slice(18)}
})
const main=trees()[0].path
const folder=resolve(dirname(main),basename(main)+'-work')
const opt=process.argv.slice(2)
const install=opt.includes('--install')
const [command='list',...args]=opt.filter(v=>v!=='--install')
// A sandbox often has only its own branch and the remote's main.
const base=()=>{
  if(process.env.TILTSHIFT_BASE)return rev(process.env.TILTSHIFT_BASE)
  const local=spawnSync('git',['show-ref','--verify','--quiet','refs/heads/main']).status===0
  return rev(local?'refs/heads/main':'refs/remotes/origin/main')
}

function changed(from,to,local=false){
  // Treat a rename as edits to both source and destination.
  const diff=['--no-renames','--name-only','-z']
  const files=words(git('diff',...diff,from,to,'--'))
  if(local){
    files.push(...words(git('diff',...diff,'HEAD','--')))
    files.push(...words(git('ls-files','-z','--others','--exclude-standard','--')))
  }
  return [...new Set(files)].sort()
}

function check(branch,local=false,area=branchArea(branch)){
  describe(area)
  const ref='refs/heads/'+branch
  const start=git('merge-base',base(),ref).trim()
  const files=changed(start,ref,local)
  const outside=violations(area,files)
  if(outside.length)throw Error(branch+' includes paths outside '+area+'\n'+outside.join('\n'))
  console.log(branch+' · '+files.length+' paths · '+describe(area))
  return {area,files,head:rev(ref)}
}

function setup(path,models){
  if(!install)return
  // Each checkout has its own tools and cache. Never install lifecycle
  // scripts or overwrite the environment of an existing contributor.
  run(path,'npm','ci','--ignore-scripts','--prefer-offline','--no-audit','--no-fund')
  if(models){
    run(path,'uv','venv','--no-python-downloads','--python','3.13','.venv')
    run(path,'uv','pip','install','--python',resolve(path,'.venv',process.platform==='win32'?'Scripts/python.exe':'bin/python'),
        '--exclude-newer','3 days','-r','compiler/model-requirements.txt')
  }
}

function add(area,name,at){
  if(!name||!slug.test(name))throw Error('Name the task in lowercase with single dashes')
  const branch='ts/'+area+'/'+name
  const path=resolve(folder,area)
  const previous=trees().find(t=>t.path===path||t.branch?.startsWith('ts/'+area+'/'))
  if(previous)throw Error('Area already in use by '+previous.branch+' at '+previous.path)
  if(existsSync(path))throw Error('Path exists. Left untouched at '+path)
  run(root,'git','worktree','add','--quiet','--no-track','-b',branch,path,at)
  // Built tiles are outside Git. Each checkout gets its own copy, which takes
  // no extra space on file systems with copy on write.
  const tiles=resolve(main,'tiles')
  if(existsSync(tiles)&&!existsSync(resolve(path,'tiles')))
    cpSync(tiles,resolve(path,'tiles'),{recursive:true,mode:constants.COPYFILE_FICLONE})
  console.log(branch+'\n'+path)
  return path
}

function start(){
  if(args.length!==2)throw Error('Use start AREA TASK, e.g. start labels road-spacing')
  const [area,name]=args
  console.log(describe(area))
  const path=add(area,name,base())
  setup(path,area.startsWith('object/')||area==='models')
  console.log('Work only in this checkout. Run npm run work -- check before handoff.')
}

function combine(){
  const [name,...branches]=args
  if(!name||!slug.test(name)||branches.length<2)throw Error('Use combine NAME BRANCH BRANCH [BRANCH ...]')
  const active=trees()
  const heads=branches.map(branch=>{
    const checked=check(branch)
    const work=active.find(w=>w.branch===branch)
    if(work&&git('-C',work.path,'status','--porcelain').trim())
      throw Error('Uncommitted edits in '+work.path+'. Commit the intended changes there first.')
    return checked
  })
  const areas=new Set(heads.map(h=>h.area))
  if(areas.size<heads.length)throw Error('Choose one branch for each area')
  const path=add('review/'+name,'preview',base())
  // A scratch merge has no commit and does not update any input branch.
  run(path,'git','merge','--no-ff','--no-commit','--no-edit',...heads.map(h=>h.head))
  setup(path,heads.some(h=>h.area.startsWith('object/')||h.area==='models'))
  console.log('Review the combined changes in '+path+'\nRun npm test, then npm run preview -- --objects for trusted models.')
}

function mainCommand(){
  switch(command){
    case 'list':
    case 'status':
      if(command==='list')for(const [area,title] of listAreas())console.log(area.padEnd(18)+title)
      for(const {branch,path} of trees())if(branch?.startsWith('ts/'))console.log(branch+'  '+path)
      break
    case 'start':return start()
    case 'check':return check(current,true,args[0])
    case 'combine':return combine()
    case 'owner':
      for(const file of args)console.log(owner(file)+'  '+file)
      break
    default:throw Error('Use list, status, owner FILE, start AREA TASK, check [AREA], or combine NAME BRANCH BRANCH')
  }
}
try{mainCommand()}catch(error){console.error(error.message);process.exitCode=1}
