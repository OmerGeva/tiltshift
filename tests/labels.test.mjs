import assert from 'node:assert/strict';
import test from 'node:test';
import {source} from './modules.mjs';

const {roadType,street,upright}=await source('src/labels/type.ts');
const {track}=await source('src/labels/track.ts');
const {overlaps}=await source('src/labels/collision.ts');

test('street hierarchy grows continuously and hides small roads first',()=>{
  for(const rank of [83,165,200]){
    let last=roadType(rank,10);
    for(let i=1001;i<=2100;i++){
      const cur=roadType(rank,i/100);
      assert.ok(cur.size>=last.size&&cur.size-last.size<.02);
      assert.ok(cur.opacity>=last.opacity&&cur.opacity-last.opacity<.02);
      assert.ok(cur.repeat<=last.repeat);
      last=cur;
    }
    assert.equal(last.opacity,1);
  }
  assert.equal(roadType(200,12.2).opacity,0);
  assert.equal(roadType(200,14.6).opacity,1);
  assert.equal(roadType(83,14.6).opacity,0);
});

test('street names keep their locale and ordinal exceptions',()=>{
  for(const [full,short] of [['West 22 Street','W 22nd St'],['East 111 Street','E 111th St'],
    ['5 Avenue','5th Ave'],['Street 17','St 17'],['11 Street','11th St'],['Avenue A','Ave A'],
    ['West Street','West St'],['East 23 Street','E 23rd St']])assert.equal(street(full,'new-york'),short);
  assert.equal(street('South 12 Avenue','other'),'South 12 Avenue');
});

test('vertical names stay legible through small bearing reversals',()=>{
  let angle;
  for(const offset of [-.012,.01,-.08,.03,-.012]){
    angle=upright(Math.PI/2+offset,angle);
    assert.ok(Math.abs(angle+Math.PI/2)<.1);
  }
  assert.deepEqual(track([0,0,78,0,78,50],39,0,0),[-39,39]);
  assert.equal(track([0,0,80,0],40,10,0),undefined);
  const road={x:0,y:0,w:48,h:7,s:-1,c:0};
  assert.equal(overlaps(road,{...road,x:15}),false);
  assert.equal(overlaps(road,{...road,x:12}),true);
  assert.equal(overlaps(road,{...road,x:22,y:30,c:1,s:0}),true);
});
