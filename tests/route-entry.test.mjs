import {strict as assert} from 'node:assert'
import test from 'node:test'
import {readFileSync} from 'node:fs'
import {gzipSync} from 'node:zlib'
import {RouteCamera,routeProjector} from '@tiltshift-maps/sdk/route'

test('the optional route import stays small and usable before the host starts',()=>{
  const code=readFileSync(new URL(import.meta.resolve('@tiltshift-maps/sdk/route')),'utf8')
  assert.doesNotMatch(code,/maplibre-gl|\.bkt|new-york|new Worker\(/)
  assert.ok(gzipSync(code).length<6000)
  const line=[[179.999,0],[-179.999,0],[-179.999,.001]]
  const route=new RouteCamera(line)
  const frame={width:390,height:765,padding:{top:110,left:20,right:20,bottom:130}}
  const project=routeProjector(frame,route.overview(frame))
  for(const [x,y] of line.map(project)){
    assert.ok(x>=20&&x<=370&&y>=110&&y<=635)
  }
  assert.deepEqual(project(line[0]),project(route.pointAt(0)))
  assert.ok(route.length>330&&route.length<335)
})
