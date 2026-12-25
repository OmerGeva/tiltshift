// Write to the tile bucket with S3 requests, so nothing else is installed.
// The key is never printed. It comes from the first of these that exists:
//   AWS_ACCESS_KEY_ID and AWS_SECRET_ACCESS_KEY
//   CLOUDFLARE_API_TOKEN, one token for the bucket and the site
//   the profile tiltshift-r2, or AWS_PROFILE, in ~/.aws/credentials
import {createHash,createHmac} from 'node:crypto'
import {readFile} from 'node:fs/promises'
import {homedir} from 'node:os'
import {join} from 'node:path'

const bucket=process.env.TILTSHIFT_BUCKET||'tiltshift-tiles'
const endpoint=process.env.TILTSHIFT_S3||'https://bdc13f4444d49354abf4a8e14a6b9060.r2.cloudflarestorage.com'
const api=process.env.TILTSHIFT_CLOUDFLARE_API||'https://api.cloudflare.com/client/v4'
const sha=data=>createHash('sha256').update(data).digest('hex')
// S3 signs a stricter form of the path than encodeURIComponent makes.
const path=key=>key.split('/').map(p=>encodeURIComponent(p).replace(/[!'()*]/g,c=>'%'+c.charCodeAt(0).toString(16).toUpperCase())).join('/')
const hmac=(key,text)=>createHmac('sha256',key).update(text).digest()

async function credentials(){
  const {AWS_ACCESS_KEY_ID:id,AWS_SECRET_ACCESS_KEY:secret,CLOUDFLARE_API_TOKEN:token,AWS_PROFILE:profile='tiltshift-r2'}=process.env
  if(id&&secret)return {id,secret}
  if(token){
    // R2 accepts the ID of a token with the hash of its value.
    const account=new URL(endpoint).hostname.split('.')[0]
    for(const at of [`accounts/${account}/tokens/verify`,'user/tokens/verify']){
      const found=await fetch(`${api}/${at}`,{headers:{authorization:'Bearer '+token}}).then(r=>r.ok?r.json():undefined)
      if(found?.result?.status==='active')return {id:found.result.id,secret:sha(token)}
    }
    throw Error('Cloudflare did not accept CLOUDFLARE_API_TOKEN')
  }
  const text=await readFile(process.env.AWS_SHARED_CREDENTIALS_FILE||join(homedir(),'.aws/credentials'),'utf8').catch(()=>'')
  const part=text.split(/^\s*\[/m).find(p=>p.startsWith(profile+']'))??''
  const value=name=>new RegExp(`^\\s*${name}\\s*=\\s*(\\S+)`,'m').exec(part)?.[1]
  if(!value('aws_access_key_id')||!value('aws_secret_access_key'))
    throw Error('No key for the tile bucket. Set CLOUDFLARE_API_TOKEN, or add the AWS profile '+profile)
  return {id:value('aws_access_key_id'),secret:value('aws_secret_access_key')}
}
let known
export const ready=()=>known??=credentials()

async function send(method,key,body,extra={}){
  const {id,secret}=await ready()
  const url=new URL(`${endpoint}/${bucket}/${path(key)}`)
  for(let tries=1;;tries++){
    const time=new Date().toISOString().replace(/[-:]|\.\d+/g,''),day=time.slice(0,8)
    const headers={...extra,host:url.host,'x-amz-content-sha256':sha(body??''),'x-amz-date':time}
    const names=Object.keys(headers).sort(),signed=names.join(';'),scope=day+'/auto/s3/aws4_request'
    const request=[method,url.pathname,'',...names.map(n=>n+':'+headers[n]),'',signed,headers['x-amz-content-sha256']].join('\n')
    const key4=['auto','s3','aws4_request'].reduce(hmac,hmac('AWS4'+secret,day))
    const signature=createHmac('sha256',key4).update(['AWS4-HMAC-SHA256',time,scope,sha(request)].join('\n')).digest('hex')
    const {host,...sent}=headers
    let problem
    try{
      const response=await fetch(url,{method,body,signal:AbortSignal.timeout(Math.max(120000, Math.ceil((body?.length ?? 0) / 262144) * 1000)),
        headers:{...sent,authorization:`AWS4-HMAC-SHA256 Credential=${id}/${scope}, SignedHeaders=${signed}, Signature=${signature}`}})
      const text=await response.text()
      // A copy can answer 200 and still hold an error.
      if(response.ok&&!text.includes('<Error>'))return
      problem=Error(`The bucket refused ${key}: HTTP ${response.status} ${/<Code>(.*?)<\/Code>/.exec(text)?.[1]??''}`)
      if(response.status<500&&response.status!==429&&!response.ok)throw Object.assign(problem,{final:true})
    }catch(error){if(error.final)throw error;problem??=error}
    if(tries===4)throw problem
    await new Promise(done=>setTimeout(done,500*2**tries))
  }
}
export const put=(key,body,type,cache)=>send('PUT',key,body,{'content-type':type,'cache-control':cache})
/** Copy inside the bucket. The type and cache settings stay as they are. */
export const copy=(from,to)=>send('PUT',to,undefined,{'x-amz-copy-source':`/${bucket}/${path(from)}`})
export const remove=key=>send('DELETE',key)
