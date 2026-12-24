import test from 'node:test'
import assert from 'node:assert/strict'
import {address,clean} from '../../hosting/scrub.js'

test('addresses lose the camera position and keep the campaign',()=>{
  assert.equal(address('https://tiltshiftmaps.com/map?city=boston&place=fenway-park&view=-71.1,42.3,16,60,0,0&utm_source=hn#x'),
    'https://tiltshiftmaps.com/map?city=boston&place=fenway-park&utm_source=hn')
  assert.equal(address('https://tiltshiftmaps.com/navigation.html?back=city%3Dboston%26view%3D-71.1'),'https://tiltshiftmaps.com/navigation.html')
  assert.equal(address('https://www.google.com/'),'https://www.google.com/')
  for(const link of ['/map?view=-71.1','./map?view=-71.1','/map#view=1','/map'])assert.match(address(link),/^\.?\/map$/)
  assert.equal(address('?view=-71.1'),'')
  for(const text of ['$direct','New York','','mailto:a@b.c'])assert.equal(address(text),text)
})
test('every part of an event is cleaned',()=>{
  const at='https://tiltshiftmaps.com/map?view=-71.123456,42.3',date=new Date(0)
  const event={event:'$pageview',timestamp:date,properties:{$current_url:at,n:1,none:null,list:[at,{at}],
    $elements:[{tag_name:'a',attr__href:'/navigation.html?back=view%3D-71.123456'}],
    $elements_chain:'a:href="/navigation.html?back=view%3D-71.123456"attr__href="/map?view=-71.123456"nth-child="1"'},
    $set_once:{$initial_current_url:at},$set:{at}}
  const next=clean(event)
  assert.doesNotMatch(JSON.stringify(next),/71\.123/)
  assert.match(next.properties.$elements_chain,/href="\/navigation.html"attr__href="\/map"nth-child="1"/)
  assert.equal(next.properties.n,1)
  assert.equal(next.properties.none,null)
  assert.equal(next.timestamp,date)
  assert.match(event.properties.$current_url,/71\.123/,'The original stays as it was')
  assert.equal(clean(null),null)
})
