import assert from 'node:assert/strict';
import test from 'node:test';
import {source} from '../modules.mjs';

const {decodeModel}=await source('src/decode.ts');

// BM02, centimetres. Both faces share an edge. The first is a level plaza,
// the second slopes up one metre from it. Both follow the ground.
function plaza(){
  const data=new ArrayBuffer(22+4*6+2*7+2);
  const header=new DataView(data);
  new Uint8Array(data).set([66,77,48,50]);
  header.setUint16(4,10,true);
  header.setUint32(6,4,true);
  header.setUint32(10,2,true);
  header.setFloat32(14,1,true);
  new Int16Array(data,22,12).set([0,4800,-4800,0, 0,0,4800,-3200, 100,0,0,100]);
  for(const start of [46,50])header.setUint32(start,64|128,true);
  new Uint8Array(data,54,6).set([0,2,4,0,2,6]);
  return data;
}

test('model storage can grow beyond three corners per face on sloping terrain',()=>{
  const terrain={x:0,y:0,width:4,height:4,step:16,
    values:Int16Array.from({length:16},(_,i)=>4*((i%4)+Math.floor(i/4)))};
  const {vertices,indices}=decodeModel(plaza(),[0,0,50],terrain);
  const v=new Float32Array(vertices);
  assert.ok(v.length>6*8);
  assert.ok(indices.length>6);
  assert.ok(indices.every(i=>i<v.length/8));
  // Only the final corner of the slope rises two metres above the ground.
  for(let i=0;i<v.length;i+=8){
    const height=(v[i]+v[i+1])/16;
    assert.equal(v[i+2],height+(i===v.length-8?2:1));
  }
  assert.deepEqual([...v.slice(-8,-5)],[0,16,3]);
});
