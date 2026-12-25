// Ship the tested site as a Git bundle. Existing static assets already live
// in the reviewed source tree, so the bundle transfers only missing objects.
import {execFileSync} from 'node:child_process'
import {access,mkdtemp,rm} from 'node:fs/promises'
import {tmpdir} from 'node:os'
import {join,resolve} from 'node:path'
import {pathToFileURL} from 'node:url'

const site=['.cache/site','.cache/share-index.json','.cache/building-shell.json']
const meshes=['tiles/catalog.json',':(glob)tiles/*/city.json',':(glob)tiles/*/landmarks/*.bkm']
const ref='refs/heads/prepared-site'
const git=(args,env=process.env)=>execFileSync('git',args,{encoding:'utf8',env,maxBuffer:16*1024*1024}).trimEnd()

export async function codeArtifact(action,bundle,{BASE:base,HEAD:head,TREE:tree}=process.env){
  if(![base,head,tree].every(value=>/^[a-f0-9]{40}$/.test(value)))throw Error('Expected the reviewed parents and tested merge tree')
  bundle=resolve(bundle)
  if(action==='save'){
    if(git(['rev-parse','HEAD^{tree}'])!==tree)throw Error('The checkout differs from the tested tree')
    const folder=await mkdtemp(join(tmpdir(),'site-index-')),env={...process.env,GIT_INDEX_FILE:join(folder,'index')}
    try{
      git(['read-tree','--empty'],env)
      git(['add','-f','--',...site,...meshes],env)
      const built=git(['commit-tree',git(['write-tree'],env),'-p',base,'-p',head,'-m','Site for '+tree])
      git(['update-ref',ref,built])
      try{git(['bundle','create',bundle,ref,'^'+base,'^'+head])}
      finally{git(['update-ref','-d',ref,built])}
    }finally{await rm(folder,{recursive:true,force:true})}
  }else if(action==='restore'){
    const listing=git(['bundle','unbundle',bundle])
    const [built,name]=listing.split(' ')
    if(name!==ref||!/^([a-f0-9]{40})$/.test(built)||git(['show','-s','--format=%P%n%s',built])!==base+' '+head+'\nSite for '+tree)
      throw Error('Prepared site belongs to different inputs')
    for(const entry of git(['ls-tree','-rz',built]).split('\0').filter(Boolean)){
      const [header,path]=entry.split('\t')
      if(!/^100(?:644|755) blob [a-f0-9]{40}$/.test(header)||!path||!site.includes(path)&&
          !path.startsWith('.cache/site/')&&!/^tiles\/(?:catalog\.json|[a-z0-9-]+\/(?:city\.json|landmarks\/[a-z0-9-]+\.bkm))$/.test(path))
        throw Error('Unexpected entry in the prepared site: '+entry)
    }
    // Restore only ignored build products. Keep both the reviewed index and
    // tracked sources intact. The queue still validates the tree before merge.
    for(const path of [...site,'tiles']){
      if(await access(path).then(()=>true,()=>false))throw Error('Restore requires a fresh checkout: '+path)
    }
    git(['restore','--source='+built,'--worktree','--',...site,'tiles'])
  }else throw Error('Use save or restore')
}
if(import.meta.url===pathToFileURL(process.argv[1]||'').href)
  await codeArtifact(process.argv[2],process.argv[3])
