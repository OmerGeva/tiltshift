import test from 'node:test';
import assert from 'node:assert/strict';
import {source} from './modules.mjs';
import {readFileSync} from 'node:fs';
import {gunzipSync} from 'node:zlib';

const {decodeModel}=await source('src/decode.ts');
const model=id=>{
  const bytes=gunzipSync(readFileSync(new URL('../tiles/boston/landmarks/'+id+'.bkm',import.meta.url)));
  return decodeModel(bytes.buffer.slice(bytes.byteOffset,bytes.byteOffset+bytes.length),[0,0,0]);
};

test('the near ballpark draws seat backs and bottoms from continuous rows',()=>{
  const {vertices}=model('fenway-park');
  const f=new Float32Array(vertices), u=new Uint32Array(vertices);
  let rows=0;
  for(let i=0;i<f.length;i+=8){
    if((u[i+4]&255)!==89)continue;
    const offsets=[0,8,16,24,32,40];
    const n=f[i+13];
    assert.ok(Number.isInteger(n)&&n>0);
    assert.deepEqual(offsets.map(j=>f[i+j+5]),[0,n,n,0,n,0]);
    assert.deepEqual(offsets.map(j=>f[i+j+6]),[0,0,1,0,1,1]);
    i+=40;
    rows++;
  }
  assert.ok(rows>500);
  const far=new Uint32Array(model('fenway-park-small').vertices);
  for(let i=4;i<far.length;i+=8)assert.notEqual(far[i]&255,89);
});
