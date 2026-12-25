// Only reuse artifacts produced by the approved release workflow on main.
import {execFileSync} from 'node:child_process'
import {isDeepStrictEqual} from 'node:util'
import {release} from './tiles.mjs'
import {appendFileSync} from 'node:fs'
import {pathToFileURL} from 'node:url'

const git=(...args)=>execFileSync('git',args,{encoding:'utf8'}).trim()
const api=path=>JSON.parse(execFileSync('gh',['api',path],{encoding:'utf8'}))
export function compatible(base,tip,head){
  if(![base,tip,head].every(s=>/^[a-f0-9]{40}$/.test(s)))return false
  if(base===tip)return true
  if(git('merge-base',base,tip)!==base)return false
  const files=git('diff','--name-only',base,tip).split('\n')
  const modified=git('diff','--name-only',base+'...'+head).split('\n')
  const targets=modified.map(path=>path.startsWith('examples/')?path.split('/').slice(0,2).join('/'):path.split('/').slice(0,4).join('/'))
  return files.every(path=>!targets.some(folder=>path.startsWith(folder+'/'))&&
    /^(?:cities\/[^/]+\/landmarks\/|examples\/[^/]+\/cities\/|site\/home\/license\/(?:records\/|downloads\/|portraits\/|buildings\.json$|datasets\.json$)|hosting\/lot-previews\.json$|hosting\/shares\/|site\/ui\/lots\.json$|tests\/website\/audit\.json$|tiles\.json$)/.test(path))
}
export async function sameSurvey(base,tip){
  const pin=ref=>JSON.parse(git('show',ref+':tiles.json'))
  const before=pin(base),after=pin(tip)
  if(before.index===after.index)return true
  const landscape=files=>Object.fromEntries(Object.entries(files).filter(([name])=>
    name!=='catalog.json'&&!name.endsWith('/city.json')&&!name.includes('/landmarks/')).map(([name,record])=>[name,record[0]]))
  const [old,current]=await Promise.all([release(before),release(after)])
  return isDeepStrictEqual(landscape(old.files),landscape(current.files))
}

if(import.meta.url===pathToFileURL(process.argv[1]||'').href){
  const {GITHUB_REPOSITORY:repo,HEAD:head,BASE:tip,PULL:pull}=process.env
  const name='model-'+pull+'-'+head
  const {artifacts}=api('repos/'+repo+'/actions/artifacts?per_page=100&name='+name)
  const workflow=api('repos/'+repo+'/actions/workflows/release.yml')
  for(const item of artifacts){
    if(item.expired||item.workflow_run?.head_branch!=='main')continue
    const run=api('repos/'+repo+'/actions/runs/'+item.workflow_run.id)
    if(run.workflow_id!==workflow.id||run.event!=='workflow_dispatch'||run.head_repository?.full_name!==repo)continue
    const suffix=' pull request '+pull+' at '+head
    if(!['Prepare'+suffix,'Stage'+suffix,'Release'+suffix].includes(run.display_title))continue
    if(!compatible(run.head_sha,tip,head)||!await sameSurvey(run.head_sha,tip))continue
    appendFileSync(process.env.GITHUB_OUTPUT,'run='+run.id+'\n')
    break
  }
}
