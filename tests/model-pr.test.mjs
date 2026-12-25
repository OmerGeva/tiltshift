import test from 'node:test'
import assert from 'node:assert/strict'
import {changedModels,publishReview,uploadPair} from '../scripts/model-pr.mjs'
import {description,validatePair} from '../scripts/model-review.mjs'

const repo='example/map',head='abc123',branch='ts/object/boston/hall/model'
const row={city:'boston',cityName:'Boston',id:'hall',name:'Hall',folder:'cities/boston/landmarks/hall',
  source:{description:'Estimated upper floors.',sources:[{dataset:'survey'}]},near:{triangles:3456,bytes:6789}}
const review={rows:[row],summary:'Add a clock tower',visual:'Checked the clock lights.',overhead:'Skylight positions match.'}
const jpg=n=>Buffer.from([255,216,255,192,0,17,8,2,128,3,192,n,255,217])
const images={day:jpg(1),night:jpg(2)}
const input={repo,branch,head,review,images}

test('model-only scope deduplicates changes, picks the same lead and recognizes lot projects',()=>{
  assert.deepEqual(changedModels(['cities/ny/landmarks/tower/model.py',row.folder+'/model.py',row.folder+'/source.json']),
    [['boston','hall'],['ny','tower']])
  assert.deepEqual(changedModels(['examples/home/cities/lot/city.json','examples/home/cities/lot/landmarks/hall/model.py'],'examples/home/'),[['lot','hall']])
  assert.throws(()=>changedModels(['site/index.html']),/model-only/)
  assert.throws(()=>changedModels([]),/No changed/)
})

test('two images first, measured sizes, sources, only supplied observations, notes survive refresh',()=>{
  const first=description(review,'images','sources','Already reviewed.')
  assert.match(first,/^\| Light mode \| Dark mode \|\n.*\n.*day.jpg.*night.jpg/)
  assert.equal(first.match(/!\[/g).length,2)
  assert.match(first,/3,456 \| Same mesh \| 6,789/)
  assert.match(first,/Estimated upper floors/)
  assert.match(first,/Checked the clock lights/)
  assert.match(first,/Skylight positions match/)
  const next=description({summary:'Refresh',rows:[{...row,far:{triangles:321,bytes:654}}]},'new','sources',first)
  assert.match(next,/3,456 \| 321 \| 6,789 \/ 654/)
  assert.doesNotMatch(next,/Already reviewed.*Already reviewed|Skylight|clock lights|images\//)
  assert.ok(next.endsWith('Already reviewed.'))
  assert.equal(next.match(/!\[/g).length,2)
  assert.throws(()=>description(review,'x','y','a'.repeat(65000)),/too long/)
})

test('large batches stay within the PR limit and record text cannot insert images or markup',()=>{
  const model={...row,name:'Hall | Tower',source:{description:'![more](secret)\n<img> @owner',sources:[]}}
  const body=description({...review,rows:Array(1500).fill(model)},'images','sources')
  assert.equal(body.match(/!\[/g).length,2)
  assert.doesNotMatch(body,/<img>|@owner/)
  assert.match(body,/first 100 of 1,500/)
  assert.ok(body.length<65000)
})

test('a malformed image or duplicate theme fails before a GitHub write',()=>{
  assert.throws(()=>validatePair({...images,night:images.day}),/identical/)
  assert.throws(()=>uploadPair(repo,{...images,day:Buffer.from('wrong')},'x',assert.fail),/960 × 640/)
})

function server({current,race=false}={}){
  let tip,tree,commits=0,writes=0,uploads=0
  const calls=[]
  function api(path,method='GET',data){
    calls.push([path,method])
    if(path.endsWith('/blobs')){
      assert.equal(data.encoding,'base64')
      return {sha:'blob'+ ++uploads}
    }
    if(path.endsWith('/trees')){
      assert.deepEqual(data.tree.map(f=>f.path),['day.jpg','night.jpg'])
      return {sha:'pair'}
    }
    if(path.includes('matching-refs'))return tip?[{ref:'refs/heads/previews',object:{sha:tip}}]:[]
    if(path.endsWith('/commits/'+tip))return {tree:{sha:tree},message:'Day and night · boston/hall'}
    if(path.endsWith('/commits')){
      assert.deepEqual(data.parents,tip?[tip]:[])
      return {sha:'preview'+ ++commits}
    }
    if(path.endsWith('/refs')||path.endsWith('/refs/heads/previews')){
      if(race){race=false;tip='other';throw Error('conflict')}
      if(tip)assert.equal(data.force,false)
      tip=data.sha
      tree='pair'
      return {}
    }
    if(path.includes('/pulls?'))return current?[current]:[]
    if(method==='GET'&&path.endsWith('/pulls/7'))return current
    if(path.endsWith('/pulls')||path.endsWith('/pulls/7')){
      if(!current)assert.equal(data.head,branch)
      current={number:7,head:{sha:head},state:'open',base:{ref:'main'},html_url:'https://github.com/'+repo+'/pull/7',...current,body:data.body}
      writes++
      return current
    }
    assert.fail(path)
  }
  return {api,calls,read:()=>({current,writes,commits})}
}

test('create, refresh and repeat use immutable links and keep the existing title and notes',()=>{
  const {api,read}=server({race:true})
  publishReview(input,api)
  const {current}=read()
  assert.match(current.body,/raw\.githubusercontent\.com\/example\/map\/preview2\/day.jpg/)
  assert.match(current.body,/blob\/abc123\/cities\/boston\/landmarks\/hall\/source.json/)
  current.body+='\n\nOwner notes'
  current.title='Custom title'
  const updated={...input,review:{...review,summary:'Change lights'}}
  publishReview(updated,api)
  publishReview(updated,api)
  assert.equal(read().writes,2)
  assert.equal(read().commits,2)
  assert.equal(read().current.title,'Custom title')
  assert.ok(read().current.body.endsWith('Owner notes'))
})

test('workflow edits the specified fork PR and aborts on stale heads',()=>{
  const current={number:7,base:{ref:'main'},head:{sha:head,repo:{full_name:'owner/fork'}},state:'open',body:'Fork notes'}
  const {api,read,calls}=server({current})
  publishReview({...input,pull:7},api)
  assert.match(read().current.body,/github.com\/owner\/fork\/blob\/abc123/)
  assert.match(read().current.body,/raw.githubusercontent.com\/example\/map\//)
  const count=calls.length
  assert.throws(()=>publishReview({...input,pull:7,head:'different'},api),/changed/)
  assert.equal(calls.length,count+1)
})

test('a fork pushes previews to its own repository and proposes the fork branch upstream',()=>{
  const {api,read}=server()
  publishReview({...input,repo:'author/map',base:repo},(path,method,data)=>{
    if(path.endsWith('/pulls')&&method==='POST'){
      assert.equal(path,'repos/example/map/pulls')
      assert.equal(data.head,'author:'+branch)
      return api(path,method,{...data,head:branch})
    }
    if(path.includes('/git/'))assert.ok(path.startsWith('repos/author/map/'))
    return api(path,method,data)
  })
  assert.match(read().current.body,/raw\.githubusercontent\.com\/author\/map\//)
})

test('a release pushes both previews together and never replaces another contributor’s history',async t=>{
  const {mkdtemp,rm}=await import('node:fs/promises')
  const {tmpdir}=await import('node:os')
  const {join}=await import('node:path')
  const {execFileSync}=await import('node:child_process')
  const dir=await mkdtemp(join(tmpdir(),'preview-pair-'))
  t.after(()=>rm(dir,{recursive:true,force:true}))
  const origin=join(dir,'upstream')
  const git=(...args)=>execFileSync('git',args,{cwd:dir,encoding:'utf8',stdio:'pipe'}).trim()
  git('init','-q','-b','previews')
  git('config','user.email','test@example.com')
  git('config','user.name','Test')
  git('config','commit.gpgsign','false')
  git('init','--bare','-q',origin)
  git('remote','add','origin',origin)
  git('commit','-qm','Day and night · previous','--allow-empty')
  const parent=git('rev-parse','HEAD')
  git('push','-q','origin','previews')
  const script=new URL('../scripts/model-pr.mjs',import.meta.url).href
  const upload=()=>execFileSync(process.execPath,['--input-type=module','-e',`
    import {pushPair} from '${script}'
    const images=Object.fromEntries(Object.entries(${JSON.stringify(images)}).map(([name,value])=>[name,Buffer.from(value.data)]))
    console.log(pushPair("local/repo",images,"town/hall",()=>{throw Error("API fallback")}))
  `],{cwd:dir,encoding:'utf8',stdio:'pipe'}).trim()
  const sha=upload()
  assert.equal(git('-C',origin,'rev-parse','previews'),sha)
  assert.equal(git('-C',origin,'rev-parse',sha+'^'),parent)
  for(const key of ['day','night'])
    assert.deepEqual(execFileSync('git',['-C',origin,'show',sha+':'+key+'.jpg']),images[key])
  assert.equal(upload(),sha)
  git('commit','-qm','Day and night · concurrent','--allow-empty')
  const concurrent=git('rev-parse','HEAD')
  git('merge','--no-edit','-q',sha)
  git('push','-q','origin','HEAD:refs/heads/previews')
  const remote=git('-C',origin,'rev-parse','previews')
  git('update-ref','refs/remotes/origin/previews',parent)
  assert.throws(upload,/API fallback/)
  assert.equal(git('-C',origin,'rev-parse','previews'),remote)
  assert.equal(git('-C',origin,'rev-parse','previews^'),concurrent)
  git('update-ref','refs/remotes/origin/previews',remote)
  assert.throws(upload,/belongs to another project/)
})
