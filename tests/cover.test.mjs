import test from 'node:test';
import assert from 'node:assert/strict';
import {source} from './modules.mjs';

const {hasCover,matches,coverRoot}=await source('src/cover.ts');

test('land color is opt-in and sparse, including both ends of the Aleutians',()=>{
  assert.equal(coverRoot(false),undefined);
  assert.equal(coverRoot(undefined),undefined);
  const index={rows:{8:{84:[0,2,5,5,251,255]}}};
  const allowed=x=>hasCover(index,{z:8,x,y:84});
  for(const x of [0,1,2,5,251,255])assert.equal(allowed(x),true);
  for(const x of [-1,3,4,6,230,250,256])assert.equal(allowed(x),false);
  assert.equal(hasCover(index,{z:8,x:2,y:85}),false);
  assert.equal(hasCover(index,{z:9,x:2,y:84}),false);
});

test('the texture must use the exact same local projection as the survey',()=>{
  const region={scale:[50,60],bounds:[-8,-4,7,5],origin:[-110,30]};
  assert.equal(matches(region,structuredClone(region)),true);
  for(const key of Object.keys(region)){
    const grid=structuredClone(region);
    grid[key][0]+=.0001;
    assert.equal(matches(region,grid),false);
  }
});
