import test from 'node:test';
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import {createHash} from 'node:crypto';

const read=path=>readFileSync(new URL('../tiles/'+path,import.meta.url));
const json=path=>JSON.parse(read(path));

// These links must keep working even after a clean pack rebuild. Comparing
// recipes with the manifest alone would miss deleting both in the same change.
test('Manhattan skyline links resolve to full and distant geometry',()=>{
  const catalog=json('catalog.json').cities.find(city=>city.id==='new-york');
  const city=json('new-york/city.json');
  for(const [id,top] of [['empire-state',443],['one-world-trade-center',541],
      ['chrysler',319],['edge',387],['flatiron',94]]){
    const link=catalog.places.find(place=>place.id===id);
    const model=city.landmarks.find(place=>place.id===id);
    assert.ok(link&&model,'Missing place '+id);
    assert.deepEqual(link.center,model.center,id);
    assert.ok(Math.abs(model.height-top)<3,'Check height of '+id);
    const receipt=json('new-york/landmarks/'+id+'/source.json');
    assert.equal(receipt.id,'new-york/'+id);
    for(const file of [model.file,model.overview]){
      assert.ok(file,'Missing geometry for '+id);
      const sha=createHash('sha256').update(read('new-york/'+file)).digest('hex');
      assert.equal(sha,receipt.build.sha256[file],file);
    }
  }
});
