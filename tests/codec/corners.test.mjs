import assert from 'node:assert/strict';
import test from 'node:test';
import {source} from '../modules.mjs';

const {STRIDE,shareCorners}=await source('src/mesh.ts');

// Compare the exact attributes submitted to the GPU, in draw order.
function expand({vertices,indices}){
  const src=new Uint8Array(vertices),dst=new Uint8Array(indices.length*STRIDE);
  for(const [i,id] of indices.entries()){
    assert.ok(id<vertices.byteLength/STRIDE);
    if(indices.BYTES_PER_ELEMENT===2)assert.ok(id<65535);
    dst.set(src.subarray(id*STRIDE,(id+1)*STRIDE),i*STRIDE);
  }
  return dst;
}
test('model faces share only identical corners, preserving pane order and attribute bits',()=>{
  const a=[0,0,0,127,0xffaac044,0,0,0],b=[1,...a.slice(1)],c=[0,1,...a.slice(2)];
  const rows=[a,b,c,a,c,[1,1,...a.slice(2)]];
  for(let j=0;j<8;j++){
    const other=a.slice();
    other[j]^=0x80000000;
    rows.push(a,other,other);
  }
  const mesh={vertices:new Uint32Array(rows.flat()).buffer,
    indices:Uint16Array.from(rows,(_,i)=>(i+6)%rows.length),paneIndices:6};
  const before=expand(mesh);
  shareCorners(mesh);
  assert.deepEqual(expand(mesh),before);
  assert.equal(mesh.paneIndices,6);
  assert.ok(mesh.vertices.byteLength<rows.length*STRIDE);
});

test('sharing a corner can move the last index below the restart value',()=>{
  for(const n of [65535,65536]){
    const words=new Uint32Array((n+1)*8);
    for(let i=0;i<n;i++)words[8*i]=i;
    words[8*n]=n-1;
    const mesh={vertices:words.buffer,indices:new Uint32Array([0,n-1,n])};
    const before=expand(mesh);
    shareCorners(mesh);
    assert.equal(mesh.vertices.byteLength,n*STRIDE);
    assert.equal(mesh.indices.BYTES_PER_ELEMENT,n===65535?2:4);
    assert.deepEqual(expand(mesh),before);
  }
});

test('compact tiles and separate survey tint ranges keep their original vertices',()=>{
  for(const extra of [{compact:true},{field:{spans:new Float32Array([0,0,1,0,0,3])}}]){
    const mesh={vertices:new ArrayBuffer(3*STRIDE),indices:new Uint16Array([0,1,2]),...extra};
    const before=structuredClone(mesh);
    shareCorners(mesh);
    assert.deepEqual(mesh,before);
  }
});
