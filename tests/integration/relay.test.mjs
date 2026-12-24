import test from 'node:test'
import assert from 'node:assert/strict'
import worker from '../../hosting/worker.js'

test('visit counts go on to PostHog with the visitor address and without cookies',async t=>{
  const calls=[],real=globalThis.fetch
  t.after(()=>{globalThis.fetch=real})
  globalThis.fetch=async(url,init)=>{
    calls.push({url,...init})
    return new Response('{"status":1}',{headers:{'content-type':'application/json','set-cookie':'a=1'}})
  }
  const env={ASSETS:{fetch(){throw Error('Not a file')}}}
  const ask=(path,init={})=>worker.fetch(new Request('https://t'+path,{method:'POST',body:'abc',...init}),env)
  const answer=await ask('/hello/e/?compression=gzip-js',{headers:{'content-type':'text/plain','user-agent':'Browser',
    cookie:'secret=1',authorization:'x','cf-connecting-ip':'203.0.113.7','x-forwarded-for':'6.6.6.6'}})
  assert.equal(answer.status,200)
  assert.equal(await answer.text(),'{"status":1}')
  assert.equal(answer.headers.get('set-cookie'),null)
  const [{url,headers,body}]=calls
  assert.equal(url,'https://us.i.posthog.com/e/?compression=gzip-js')
  assert.deepEqual(Object.fromEntries(headers),{'content-type':'text/plain','user-agent':'Browser','x-forwarded-for':'203.0.113.7'})
  assert.equal(Buffer.from(body).toString(),'abc')
  for(const path of ['/hello/','/hello/api/projects','/hello/e/../flags/','/hello//evil.example/e/'])
    assert.equal((await ask(path)).status,404,path)
  assert.equal((await ask('/hello/e/',{method:'GET',body:undefined})).status,405)
  assert.equal((await ask('/hello/e/',{headers:{'content-length':'2000000'}})).status,413)
  assert.equal(calls.length,1)
  globalThis.fetch=async()=>{throw Error('down')}
  assert.equal((await ask('/hello/e/')).status,502)
})

test('visitors are asked in Europe and wherever the country is unknown',async()=>{
  const ask=async cf=>{
    const answer=await worker.fetch(Object.assign(new Request('https://t/hello/region'),{cf}),{})
    assert.equal(answer.headers.get('cache-control'),'no-store')
    return (await answer.json()).ask
  }
  for(const cf of [{country:'DE',isEUCountry:'1'},{country:'GB'},{country:'NO'},{country:'CH'},{country:'RE'},{country:'T1'},{},undefined])
    assert.equal(await ask(cf),true,JSON.stringify(cf))
  for(const country of ['US','CA','IN','BR'])assert.equal(await ask({country}),false,country)
})
