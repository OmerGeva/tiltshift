import test from 'node:test';
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import {gunzipSync} from 'node:zlib';
import {source} from '../modules.mjs';
const {usesSurveyInfill,withoutSurveyLawn}=await source('src/survey-context.ts');
const manifest=id=>JSON.parse(readFileSync('tiles/'+id+'/city.json'));
for(const id of ['miami-arena','seattle-arena','milwaukee-arena']){
  test(id+' removes only the generated background lawn',()=>{
    const city=manifest(id);
    assert.ok(usesSurveyInfill(city));
    for(let level=0;level<4;level++){
      const tile=Uint8Array.from(gunzipSync(readFileSync('tiles/'+id+'/'+level+'/0_0.bkt'))).buffer;
      const rest=new Uint8Array(withoutSurveyLawn(tile,city.bounds));
      assert.deepEqual(rest.slice(9),new Uint8Array(tile,31));
      const partial=tile.slice(0);new DataView(partial).setInt16(15,7,true);
      assert.equal(withoutSurveyLawn(partial,city.bounds),partial);
      const park=tile.slice(0);new DataView(park).setUint8(10,3);
      assert.equal(withoutSurveyLawn(park,city.bounds),park);
    }
  });
}
test('complete survey keeps its own surfaces and building coverage',()=>{
  assert.equal(usesSurveyInfill(manifest('new-york')),false);
  assert.equal(usesSurveyInfill({...manifest('miami-arena'),surveyContext:false}),false);
});

test('production packed and plain tiles yield the same corrected survey',async()=>{
  const {Kernel}=await source('src/wasm.ts');
  const kernel=await Kernel.load(readFileSync('wasm/mesh.wasm'));
  const enc=new WebAssembly.Instance(new WebAssembly.Module(readFileSync('wasm/pack.wasm'))).exports;
  const city=manifest('miami-arena');
  const plain=Uint8Array.from(gunzipSync(readFileSync('tiles/miami-arena/3/0_0.bkt')));
  const ptr=enc.reserve(plain.length);
  new Uint8Array(enc.memory.buffer,ptr,plain.length).set(plain);
  const length=enc.pack();assert.ok(length>0);
  const packed=enc.memory.buffer.slice(enc.result(),enc.result()+length);
  assert.deepEqual(withoutSurveyLawn(kernel.unpack(packed),city.bounds),withoutSurveyLawn(plain.buffer,city.bounds));
});
