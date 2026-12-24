// Owner-only maintenance. No public write endpoint, no PR-supplied identities.
import {execFileSync} from 'node:child_process'
import {readFileSync} from 'node:fs'
import {fileURLToPath} from 'node:url'

const owner=1890341
const quote=value=>"'"+value.replaceAll("'","''")+"'"
export function correction(editor,{model,version,pr,authors,reason}){
  if(editor!==owner)throw Error('Only the Tiltshift owner can change credits')
  if(typeof model!=='string'||!/^[a-z0-9-]+\/[a-z0-9-]+$/.test(model)||
     (version==null)===(pr==null)||!Number.isSafeInteger(version??pr)||(version??pr)<1||typeof reason!=='string'||
     !reason.trim()||reason.length>500||reason.includes('\0')||!Array.isArray(authors)||authors.length>50)
    throw Error('Expected model, version or pr, authors and reason')
  const credits=authors.map(({identity,provider=null,model=null,reasoningLevel=null})=>{
    if(typeof identity!=='string'||!/^(github:[1-9][0-9]*|user:[A-Za-z0-9_-]{1,100})$/.test(identity))
      throw Error('Use a numeric GitHub ID or opaque user ID')
    for(const field of [provider,model,reasoningLevel])if(field!==null&&
      (typeof field!=='string'||!/^[a-zA-Z0-9][a-zA-Z0-9 ._:/+-]{0,99}$/.test(field)))
      throw Error('Check public agent fields')
    return {identity,provider,model,reasoningLevel}
  })
  return `INSERT INTO credit_edits(model,version,pr,editor,reason,authors) VALUES(${quote(model)},${version??"NULL"},${pr??"NULL"},${owner},${quote(reason)},${quote(JSON.stringify(credits))});`
}
if(process.argv[1]===fileURLToPath(import.meta.url)){
  const editor=Number(execFileSync('gh',['api','user','--jq','.id'],{encoding:'utf8'}))
  const sql=correction(editor,JSON.parse(readFileSync(0,'utf8')))
  const env={...process.env,WRANGLER_HIDE_BANNER:'true'}
  for(const key of Object.keys(env))if(key.startsWith('CLOUDFLARE_'))delete env[key]
  execFileSync('npx',['--offline','wrangler@4.176.0','d1','execute','tiltshift-authorship',
    '--config','hosting/wrangler.jsonc','--profile','tiltshift-ledger','--remote','--command',sql],{env,stdio:'inherit'})
}
