// The deployment carries a fixed manifest. The request cannot supply credits,
// a model identifier, a timestamp or a different deployment.
export function changes(previous,models,baseline){
  const remaining=new Map(previous.map(p=>[p.model,p]))
  const rows=[]
  for(const {model,fingerprint,authors} of models){
    const old=remaining.get(model)
    remaining.delete(model)
    if(old?.fingerprint===fingerprint)continue
    const action=baseline?'baseline':!old?'created':!old.fingerprint?'restored':'updated'
    rows.push({model,version:(old?.version??0)+1,action,fingerprint,authors})
  }
  for(const old of remaining.values())if(old.fingerprint)
    rows.push({model:old.model,version:old.version+1,action:'removed',fingerprint:null,authors:[]})
  return rows
}

export const headSQL='SELECT id,revision FROM deployments ORDER BY seq DESC LIMIT 1'
export const stateSQL=`SELECT v.model,v.version,v.fingerprint FROM model_versions v
  WHERE version=(SELECT max(version) FROM model_versions WHERE model=v.model)`

export function statements({id,parent,revision,tiles},rows,now){
  // The unique parent makes concurrent deploys fail closed. D1 batch is atomic.
  const batch=[['INSERT INTO deployments(id,parent,revision,tiles,verified_at) VALUES(?,?,?,?,?)',
    id,parent,revision,tiles,now]]
  for(let i=0;i<rows.length;i+=50){
    const data=JSON.stringify(rows.slice(i,i+50))
    batch.push([`INSERT INTO model_versions(model,version,deployment,fingerprint,action)
      SELECT value->>'model',value->>'version',?,value->>'fingerprint',
        CASE WHEN value->>'action'='updated' AND EXISTS (
          SELECT 1 FROM model_versions m WHERE m.model=value->>'model' AND m.fingerprint=value->>'fingerprint'
        ) THEN 'restored' ELSE value->>'action' END
      FROM json_each(?)`,id,data])
    batch.push([`INSERT OR IGNORE INTO contributors(identity)
      SELECT DISTINCT a.value->>'identity' FROM json_each(?) v,json_each(v.value,'$.authors') a
      WHERE a.value->>'identity' IS NOT NULL`,data])
    batch.push([`INSERT INTO version_authors(model,version,identity,pr,source_commit,evidence)
      SELECT v.value->>'model',v.value->>'version',a.value->>'identity',a.value->>'pr',
             a.value->>'commit',a.value->>'evidence'
      FROM json_each(?) v,json_each(v.value,'$.authors') a`,data])
  }
  return batch
}

// Resolve owner credits by version, then PR, then the original GitHub author.
// Scope each lookup to this model so opening one place never scans the catalog.
const resolvedCredits=`WITH versions AS (
  SELECT v.*,(SELECT authors FROM credit_edits e WHERE e.model=v.model AND e.version=v.version
    ORDER BY id DESC LIMIT 1) AS edits FROM model_versions v WHERE v.model=?
), credits AS (
  SELECT model,version,NULL AS pr,edits AS authors FROM versions WHERE edits IS NOT NULL
  UNION ALL
  SELECT v.model,v.version,a.pr,COALESCE(
    (SELECT authors FROM credit_edits e WHERE e.model=a.model AND e.pr=a.pr ORDER BY id DESC LIMIT 1),
    json_array(json_object('identity',a.identity,'provider',a.provider,'model',a.agent_model,
                           'reasoningLevel',a.reasoning_level)))
  FROM versions v JOIN version_authors a ON a.model=v.model AND a.version=v.version
  WHERE v.edits IS NULL
)`

export const authorsSQL=resolvedCredits+`
  SELECT DISTINCT j.value->>'identity' AS identity,
    COALESCE(c.pr,(SELECT min(a.pr) FROM version_authors a
      WHERE a.model=c.model AND a.version=c.version AND a.identity=j.value->>'identity')) AS pr,
    c.version
  FROM credits c JOIN json_each(c.authors) j
  WHERE j.value->>'identity' GLOB 'github:[0-9]*'
  ORDER BY c.version,pr`

export const historySQL=resolvedCredits+`
SELECT v.version,v.action,d.verified_at AS verifiedAt,
  d.revision,d.id AS deployment,c.public_id AS id,j.value->>'provider' AS provider,
  j.value->>'model' AS agentModel,j.value->>'reasoningLevel' AS reasoningLevel,
  (SELECT json_group_array(DISTINCT pr) FROM version_authors
   WHERE model=v.model AND version=v.version AND pr IS NOT NULL) AS prs
  FROM versions v JOIN deployments d ON d.id=v.deployment
  LEFT JOIN credits a ON a.model=v.model AND a.version=v.version
  LEFT JOIN json_each(a.authors) j ON true
  LEFT JOIN contributors c ON c.identity=j.value->>'identity'
  ORDER BY v.version`

export function history(model,rows){
  const authors=new Set(),versions=[]
  for(const {version,action,verifiedAt,deployment,revision,id,provider,agentModel,reasoningLevel,prs} of rows){
    if(versions.at(-1)?.version!==version)versions.push({version,action,verifiedAt,deployment,revision,
      reconstructed:action==='baseline',pullRequests:JSON.parse(prs),authors:[]})
    const list=versions.at(-1).authors
    if(id&&!list.some(a=>a.id===id&&a.provider===provider&&a.model===agentModel&&a.reasoningLevel===reasoningLevel)){
      authors.add(id)
      list.push({id,provider,model:agentModel,reasoningLevel})
    }
  }
  return {model,version:versions.at(-1)?.version,authors:[...authors],versions}
}
