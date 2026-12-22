import test from 'node:test';
import assert from 'node:assert/strict';
import {source} from './modules.mjs';

const {Mesh,pack}=await source('src/mesh.ts');

test('a rail cut preserves the river, street underneath and tracks past the approach',()=>{
  const mesh=new Mesh();
  for(const type of [2,19,23])mesh.face([1,1,0],[4,1,0],[1,4,0],pack(type));
  mesh.face([11,1,0],[14,1,0],[11,4,0],pack(23));
  mesh.cut([[[0,0],[5,0],[5,5],[0,5]]],'rail');
  const {vertices,indices}=mesh.finish();
  const materials=new Uint32Array(vertices),coords=new Float32Array(vertices);
  assert.equal(indices.length,9);
  const kept=Array.from(indices).map(i=>[materials[8*i+4]&255,coords[8*i]]);
  assert.deepEqual([...new Set(kept.map(([type])=>type))].sort((a,b)=>a-b),[2,19,23]);
  assert.ok(kept.every(([type,x])=>type!==23||x>10));
});

test('replacing the footprint of an elevated deck also removes sidewalk edges',()=>{
  const mesh=new Mesh();
  for(const type of [2,19,23,26,30])mesh.face([1,1,0],[4,1,0],[1,4,0],pack(type));
  mesh.cut([[[0,0],[5,0],[5,5],[0,5]]],'outline');
  const {vertices,indices}=mesh.finish();
  const materials=new Uint32Array(vertices);
  assert.equal(indices.length,9);
  assert.deepEqual([0,3,6].map(i=>materials[8*indices[i]+4]&255),[2,19,23]);
});

test('inland water replacement preserves the sea, lawn and pedestrian path',()=>{
  const mesh=new Mesh();
  for(const type of [1,2,3,26,31])mesh.face([1,1,0],[4,1,0],[1,4,0],pack(type));
  mesh.cut([[[0,0],[5,0],[5,5],[0,5]]],'water');
  const {vertices,indices}=mesh.finish();
  const materials=new Uint32Array(vertices);
  assert.equal(indices.length,9);
  assert.deepEqual([0,3,6].map(i=>materials[8*indices[i]+4]&255),[1,3,26]);
});

test('a replaced pier leaves the channel and the adjacent landing intact',()=>{
  const mesh=new Mesh();
  for(const type of [1,2,8,19,26])mesh.face([1,1,0],[4,1,0],[1,4,0],pack(type));
  mesh.face([11,1,0],[14,1,0],[11,4,0],pack(8));
  mesh.cut([[[0,0],[5,0],[5,5],[0,5]]],'pier');
  const {vertices,indices}=mesh.finish();
  const materials=new Uint32Array(vertices),coords=new Float32Array(vertices);
  assert.equal(indices.length,15);
  assert.deepEqual([0,3,6,9,12].map(i=>materials[8*indices[i]+4]&255),[1,2,19,26,8]);
  assert.ok(coords[8*indices[12]]>10);
});
