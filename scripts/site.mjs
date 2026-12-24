#!/usr/bin/env node
// Prepare tiltshiftmaps.com, which reads its tiles from the public release in
// tiles.json. Nothing here uploads tiles.
//   npm run site               build into .cache/site
//   npm run site -- serve      build, then look at it on this computer
//   npm run site -- deploy     build, then put it live
import {spawnSync} from 'node:child_process'
import {hash} from 'node:crypto'
import {cp,glob,readFile,rm,writeFile} from 'node:fs/promises'
import {extname} from 'node:path'
import {fileURLToPath} from 'node:url'
import {build} from 'esbuild'
import {pack} from './delivery.mjs'
import {placed,release,served} from './tiles.mjs'

/** Point every page at the release. A whole file goes straight to the folder
 * that has it. A code sample, marked up as <s>'/tiles/'</s>, stays as it is. */
export function address(text,list,base,id){
  return text.replace(/(?<!<s>)(["'`])\/tiles\/([\w./-]*)/g,(_,quote,path)=>
    quote+base+(list.files[path]?placed(list,path):id+'/'+path))
}
/** A first visit has no connection to the tile host yet. Copy what the map
 * opens with next to the page, and say which address each copy stands for.
 * Of the opening tiles that is the landmark and its block. The map can ask for
 * the others again, and only finds them in the cache at their own address. */
export async function nearby(out,found){
  const {pin,base}=found,near={}
  const {cities}=JSON.parse(await readFile('tiles/catalog.json','utf8'))
  const first=JSON.parse(await readFile('dist/start/first.json','utf8'))
  const names=['catalog.json',...cities.map(c=>c.id+'/city.json'),
    ...Object.values(first).flatMap(home=>home.files.slice(0,2).map(f=>f.replace(/^\/tiles\//,'')))]
  for(const name of names){
    const data=served(found,name,await readFile('tiles/'+name))
    const file='/start/'+hash('sha256',data).slice(0,20)+extname(name)
    await writeFile(out+file,data)
    near[base+(/\.json$/.test(name)?pin.id+'/'+name:placed(found,name))]=file
  }
  return {host:base+pin.id+'/catalog.json',files:near}
}
/** Add visit counts to the public pages. Without a token there are none. */
export async function analytics(out,config){
  if(!config.token)return 0
  const license=(await readFile('node_modules/posthog-js/LICENSE','utf8')).trim().replaceAll('*/','* /')
  await build({entryPoints:['hosting/analytics.js'],outfile:out+'/hello.js',bundle:true,minify:true,format:'iife',
    legalComments:'none',target:['safari17','chrome114','firefox117'],banner:{js:'/*! posthog-js\n'+license+'\n*/'},
    define:{__TOKEN__:JSON.stringify(config.token)}})
  let count=0
  for await(const file of glob('**/*.html',{cwd:out})){
    // This page only draws stills.
    if(file==='render.html')continue
    const html=await readFile(out+'/'+file,'utf8')
    if(!html.includes('<title>'))throw Error('Missing title in '+file)
    await writeFile(out+'/'+file,html.replace('<title>',()=>'<script async fetchpriority="low" src="/hello.js"></script>\n<title>'))
    count++
  }
  return count
}
export async function stage(out){
  const found=await release(),{pin,files,folders,base}=found,list={files,folders}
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
  const near=await nearby(out,found),page=out+'/map.html',html=await readFile(page,'utf8')
  if(!html.includes('<title>'))throw Error('Missing map page title')
  await writeFile(page,html.replace('<title>',()=>
    `<script>__NEAR__=${JSON.stringify(near)}</script>\n<title>`))
  const counted=await analytics(out,JSON.parse(await readFile('hosting/analytics.json','utf8')))
  // Last, since the copies must hold the final contents.
  const small=await pack(out)
  console.log(`Site ready in ${out} · tiles ${pin.id} in ${changed} files · ${small} compressed · ${counted?'visit counts on '+counted+' pages':'no visit counts, hosting/analytics.json has no token'}`)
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
