import {changes,headSQL,stateSQL,statements,historySQL,authorsSQL,history} from './ledger.js'

const reply=(data,status=200)=>Response.json(data,{status,headers:{'Cache-Control':'no-store'}})
export async function authorship(request,db,release){
  const path=new URL(request.url).pathname
  if(!db)return reply({error:'unavailable'},503)
  if(path==='/api/authorship/commit'&&request.method==='POST'){
    const bearer=request.headers.get('authorization')||''
    const digest=await crypto.subtle.digest('SHA-256',new TextEncoder().encode(bearer))
    const hex=Array.from(new Uint8Array(digest),x=>x.toString(16).padStart(2,'0')).join('')
    if(!release.id||hex!==release.proof)return reply({error:'forbidden'},403)
    const prior=await db.prepare(headSQL).first()
    if(prior?.id===release.id)return reply({id:prior.id})
    if((prior?.id??'')!==release.parent)return reply({error:'stale deployment'},409)
    const state=await db.prepare(stateSQL).all()
    const rows=changes(state.results,release.models,!prior)
    const batch=statements(release,rows,new Date().toISOString())
    await db.batch(batch.map(([sql,...args])=>db.prepare(sql).bind(...args)))
    return reply({id:release.id,changed:rows.length})
  }
  if(request.method!=='GET')return reply({error:'method'},405)
  if(path==='/api/authorship/head'){
    // A source PR may sit on main through several unrelated site deploys.
    // Each model's last public change is its own authorship boundary.
    const [heads,models]=await db.batch([db.prepare(headSQL),db.prepare(`
      SELECT v.model,d.revision FROM model_versions v JOIN deployments d ON d.id=v.deployment
      WHERE v.version=(SELECT max(version) FROM model_versions WHERE model=v.model)`)])
    return reply({...heads.results[0],since:Object.fromEntries(models.results.map(m=>[m.model,m.revision]))})
  }
  const match=/^\/api\/models\/([a-z0-9-]+\/[a-z0-9-]+)\/(history|authors)$/.exec(path)
  if(!match)return reply({error:'unknown path'},404)
  if(match[2]==='authors'){
    const {results}=await db.prepare(authorsSQL).bind(match[1]).all()
    const people=new Map()
    for(const {identity,pr} of results){
      if(!people.get(identity))people.set(identity,pr)
    }
    const authors=await Promise.all([...people].map(async ([identity,pr])=>{
      const id=identity.slice('github:'.length)
      if(!/^\d+$/.test(id))return null
      const profile=await fetch('https://api.github.com/user/'+id,{
        headers:{'User-Agent':'Tiltshift-Model-Credits'},
        cf:{cacheEverything:true,cacheTtlByStatus:{'200-299':86400,'400-599':0}}
      })
      if(!profile.ok)return null
      const {login}=await profile.json()
      return login?{login,pr}:null
    }))
    return reply(authors.filter(Boolean))
  }
  const {results}=await db.prepare(historySQL).bind(match[1]).all()
  return results.length?reply(history(match[1],results)):reply({error:'unknown model'},404)
}
