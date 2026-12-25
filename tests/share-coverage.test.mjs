import {strict as assert} from 'node:assert'
import {test} from 'node:test'
import {compactCoverage,coveredCell} from '../site/ui/coverage.js'
import {regionAt} from '../site/ui/startup.js'

test('packed share coverage has the same boundary and camera selection as survey bytes',()=>{
  for(const bytes of [[0,95,96,255,42,250],[255,255,255,255,255,255],[0,0,0,0,0,0],[96,95,96,95,96,95]]){
    const raw={width:3,height:2,values:Buffer.from(bytes).toString('base64')}
    const packed=compactCoverage(raw)
    const city={scale:[1,1],origin:[0,0],bounds:[0,0,3,2]}
    const regions=[{...city,id:'a',coverage:raw},{...city,id:'b',coverage:raw}]
    for(let i=0;i<bytes.length;i++){
      assert.equal(coveredCell(packed,i),bytes[i]>95)
      const view=[i%3+.5,Math.floor(i/3)+.5,18]
      assert.equal(regionAt(regions,view)?.id,regionAt(regions.map(c=>({...c,coverage:packed})),view)?.id)
    }
  }
})
