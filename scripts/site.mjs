#!/usr/bin/env node
// Prepare tiltshiftmaps.com, which reads its tiles from the public release in
// tiles.json. Nothing here uploads tiles.
//   npm run site               build into .cache/site
//   npm run site -- serve      build, then look at it on this computer
//   npm run site -- deploy     build, then put it live
import {spawnSync} from 'node:child_process'
import {cp,glob,readFile,rm,writeFile} from 'node:fs/promises'
import {fileURLToPath} from 'node:url'
import {placed,release} from './tiles.mjs'

/** Point every page at the release. A whole file goes straight to the folder
 * that has it. A code sample, marked up as <s>'/tiles/'</s>, stays as it is. */
export function address(text,list,base,id){
  return text.replace(/(?<!<s>)(["'`])\/tiles\/([\w./-]*)/g,(_,quote,path)=>
    quote+base+(list.files[path]?placed(list,path):id+'/'+path))
}
export async function stage(out){
  const {pin,files,folders,base}=await release(),list={files,folders}
  await rm(out,{recursive:true,force:true})
  await cp('dist',out,{recursive:true,filter:f=>!/^dist[\\/]types([\\/]|$)/.test(f)})
  for(const file of ['NOTICE.md','hosting/_headers','hosting/_redirects'])await cp(file,out+'/'+file.split('/').pop())
  let changed=0
  for await(const file of glob('**/*.{html,js,mjs,css,json}',{cwd:out})){
    const text=await readFile(out+'/'+file,'utf8'),next=address(text,list,base,pin.id)
    if(next===text)continue
    await writeFile(out+'/'+file,next)
    changed++
  }
  console.log(`Site ready in ${out} · tiles ${pin.id} in ${changed} files`)
}
const run=(command,args)=>{
  const {status,error}=spawnSync(command,args,{stdio:'inherit'})
  if(error||status)throw error??Error(command+' failed')
}
if(process.argv[1]===fileURLToPath(import.meta.url)){
  const [action='build',...rest]=process.argv.slice(2)
  try{
    if(rest.length||!['build','serve','deploy'].includes(action))throw Error('Use npm run site -- [serve|deploy]')
    // The live site must match a commit that others can find.
    if(action==='deploy'){
      const git=(...args)=>spawnSync('git',args,{encoding:'utf8'}).stdout.trim()
      if(git('status','--porcelain'))throw Error('Commit or remove local changes before a deploy')
      run('git',['fetch','--quiet','origin','main'])
      if(git('rev-parse','HEAD')!==git('rev-parse','origin/main'))throw Error('Deploy from the current main branch')
    }
    // The opening views read tiles from disk, so they must be this release.
    run(process.execPath,['scripts/tiles.mjs','check'])
    // Start clean. A page that is gone from the source must not stay live.
    await rm('dist',{recursive:true,force:true})
    run('npm',['run','--silent','build'])
    const out='.cache/site'
    await stage(out)
    if(action==='serve'){
      const {server}=await import('./serve.mjs')
      const site=server({site:out}).listen(0,'127.0.0.1',()=>console.log('http://127.0.0.1:'+site.address().port+'/'))
    }
    if(action==='deploy')run('npx',['wrangler@4.176.0','deploy','--config','hosting/wrangler.jsonc',
      // Automation has a token instead of a person's login.
      ...process.env.CLOUDFLARE_API_TOKEN?[]:['--profile','tiltshift']])
  }catch(error){console.error(error.message);process.exitCode=1}
}
