import test from 'node:test'
import assert from 'node:assert/strict'
import {card,sharePage} from '../../hosting/share.js'

const cities=[{id:'new-york',name:'New York',origin:[0,0],scale:[1,1],bounds:[0,0,10,10],
  coverage:{width:1,height:1,values:'/w=='},places:[
    {id:'first',name:'First',center:[1,1],portrait:true,still:true},
    {id:'second',name:'A & B',center:[8,8],portrait:true,still:true},
    {id:'third',name:'Third',center:[9,9]}
  ]}]
const link=query=>new URL('https://preview.example/map?'+query)
const tags=query=>card(link(query),cities)

test('named places prefer catalog portraits, with light overriding legacy night',()=>{
  const html=tags('city=new-york&place=second')
  assert.match(html,/<title>A &amp; B · New York<\/title>/)
  assert.ok(html.includes('<meta property="og:title" content="A &amp; B · New York">'))
  assert.ok(tags('view=7,7,15,30,0,0').includes('<meta property="og:title" content="New York">'))
  assert.match(html,/https:\/\/preview.example\/home\/license\/portraits\/new-york\/second-night.webp/)
  assert.match(tags('place=second&theme=night&light'),/second-day.webp/)
  assert.match(tags('place=second&theme=day'),/second-day.webp/)
  assert.match(tags('place=second&light='),/second-day.webp/)
})

test('city, absent portrait, camera and world fallbacks use static images',()=>{
  assert.match(tags('city=new-york'),/share\/new-york\/first-night.jpg/)
  assert.match(tags('place=third'),/share\/new-york\/second-night.jpg/)
  assert.match(tags('view=7,7,15,30,0,0&light'),/share\/new-york\/second-day.jpg/)
  assert.match(tags('view=90,0,15,30,0,0'),/earth-night-small.webp/)
  assert.doesNotMatch(tags('place=%22%3E%3Cscript%3E'),/<script>/)
})

test('legacy cards replace existing tags early, preserve scripts and avoid cross-query validators',async()=>{
  const assets={fetch:()=>new Response('<meta charset="utf-8"><script>init()</script><title>Old</title><meta property="og:image" content="old">',{headers:{etag:'old','content-length':'2'}})}
  for(const method of ['GET','HEAD']){
    const r=await sharePage(new Request('https://preview.example/?place=second',{method}),assets,cities)
    assert.equal(r.headers.get('etag'),null)
    assert.equal(r.headers.get('content-length'),null)
    const html=await r.text()
    if(method==='HEAD')assert.equal(html,'')
    else{
      assert.equal(html.match(/property="og:image"/g).length,1)
      assert.ok(html.indexOf('second-night.webp')<html.indexOf('init()'))
      assert.doesNotMatch(html,/Old/)
    }
  }
})
