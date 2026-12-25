#!/usr/bin/env node
// Prepare a fresh clone, such as a cloud sandbox, to build and view models.
// Needs Node, Python 3.13 and the network, but no account or key.
import {spawnSync} from 'node:child_process'
import {existsSync} from 'node:fs'

const run=(command,...args)=>{
  const {status,error}=spawnSync(command,args,{stdio:'inherit'})
  if(error||status)throw error??Error(command+' '+args[0]+' failed')
}
const works=(command,...args)=>spawnSync(command,args,{stdio:'ignore'}).status===0
try{
  run('npm','ci','--ignore-scripts','--no-audit','--no-fund')
  const python=process.platform==='win32'?'.venv/Scripts/python.exe':'.venv/bin/python',needs='compiler/model-requirements.txt'
  if(!existsSync(python)||!works(python,'-c','import numpy,shapely,mapbox_earcut')){
    const recent='import sys,venv,ensurepip;sys.exit(sys.version_info[:2]<(3,13))'
    const local=['python3.13','python3','python'].find(p=>works(p,'-c',recent))
    if(local){
      run(local,'-m','venv','--clear','.venv')
      run(python,'-m','pip','install','--quiet','--disable-pip-version-check','--only-binary',':all:','-r',needs)
    }else if(works('uv','--version')){
      run('uv','venv','--allow-existing','--python','3.13','.venv')
      run('uv','pip','install','--python',python,'--exclude-newer','3 days','-r',needs)
    }else throw Error('Install uv, or Python 3.13 with its venv module (python3-venv on Debian and Ubuntu). Then run this again')
  }
  if(!process.argv.includes('--no-tiles'))run(process.execPath,'scripts/tiles.mjs')
  // A sandbox may bring its own Chrome. Set CHANNEL=chrome to use that one.
  if(!process.env.CHANNEL&&!process.argv.includes('--no-browser'))run('npx','--no-install','playwright','install',
    // A bare Linux sandbox also lacks the libraries a browser needs.
    ...process.platform==='linux'&&process.getuid()===0?['--with-deps']:[],'chromium')
  console.log('Ready. Try npm run model -- --help')
}catch(error){console.error(error.message);process.exitCode=1}
