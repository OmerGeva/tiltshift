// The credential-free build cannot authorize an artifact for promotion.
// Only trusted staging on main writes the receipt. Bind the exact Git bundle
// and Worker identity to the reviewed PR, its parents and this run.
import {join,relative} from 'node:path'
import {createHmac,timingSafeEqual} from 'node:crypto'
import {readdir,readFile,writeFile} from 'node:fs/promises'

async function seal(folder,run){
  const mac=createHmac('sha256',process.env.CLOUDFLARE_API_TOKEN)
  mac.update('tiltshift promotion v1\0'+run+'\0')
  const files=await readdir(folder,{recursive:true,withFileTypes:true})
  const paths=files.filter(f=>!f.isDirectory()).map(f=>{
    if(!f.isFile())throw Error('Unexpected file in staged release')
    return relative(folder,join(f.parentPath,f.name))
  })
  for(const path of paths.sort()){
    if(path==='receipt')continue
    const data=await readFile(folder+'/'+path)
    mac.update(path+'\0'+data.length+'\0').update(data)
  }
  return mac.digest()
}

export async function signCatalog(folder){
  await writeFile(folder+'/receipt',await seal(folder,process.env.GITHUB_RUN_ID))
}

export async function checkCatalog(folder,run){
  const receipt=await readFile(folder+'/receipt')
  const expected=await seal(folder,run)
  if(receipt.length!==expected.length||!timingSafeEqual(receipt,expected))
    throw Error('The staged release does not match its signed receipt')
}

// Avoid installing the CLI just to switch traffic to an existing version.
export async function workerVersion(version,deploy=false,request=fetch){
  if(!/^[a-f0-9-]{36}$/.test(version))throw Error('Invalid Worker version')
  const config=await readFile('hosting/wrangler.jsonc','utf8')
  const {name,account_id}=JSON.parse(config.replace(/^\s*\/\/.*$/gm,''))
  const root='https://api.cloudflare.com/client/v4/accounts/'+account_id+'/workers/scripts/'+name
  const response=await request(root+(deploy?'/deployments':'/versions/'+version),{
    headers:{Authorization:'Bearer '+process.env.CLOUDFLARE_API_TOKEN,'Content-Type':'application/json'},
    method:deploy?'POST':'GET',redirect:'error',signal:AbortSignal.timeout(30000),
    body:deploy?JSON.stringify({strategy:'percentage',versions:[{version_id:version,percentage:100}]}):undefined
  })
  if(!deploy&&response.status===404)return false
  if(!response.ok)throw Error('Worker '+(deploy?'deployment':'lookup')+' returned '+response.status)
  const {success,result}=await response.json()
  if(!success||!result?.id||!deploy&&result.id!==version)throw Error('Could not confirm Worker version')
  if(deploy)console.log('Activated Worker version '+version+' at 100% ('+result.id+')')
  return true
}
