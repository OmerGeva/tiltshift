import test from 'node:test';
import assert from 'node:assert/strict';
import {source} from '../modules.mjs';

const {ShadowClock}=await source('src/gl/light.ts');
const a={id:1},b={id:2},c={id:3},d={id:4};

test('draw only insertions into a fixed depth map, in their current order',()=>{
  const clock=new ShadowClock(),camera={};
  assert.equal(clock.due('a',[b,d],camera),true);
  assert.equal(clock.added,undefined);
  assert.equal(clock.due('a',[a,b,c,d],camera),true);
  assert.deepEqual(clock.added,[0,2]);
  assert.equal(clock.due('a',[a,b,c,d],camera),false);
  assert.equal(clock.added,undefined);
  assert.equal(clock.due('a',[a,b,c],camera),true);
  assert.equal(clock.added,undefined);
  assert.equal(clock.due('a',[a,b,c,d],camera),true);
  assert.deepEqual(clock.added,[3]);
});

test('clear when any caster leaves or changes, even if the scene grows',()=>{
  for(const next of [[a,c],[a,c,d],[b,a,c,d]]){
    const clock=new ShadowClock(),camera={};
    clock.due('a',[a,b],camera);
    assert.equal(clock.due('a',next,camera),true);
    assert.equal(clock.added,undefined);
  }
});

test('never reuse a previous or current page mask, offset or clip',()=>{
  for(const property of [{cover:{}},{offset:[1,0,0]},{motion:[]}]){
    const clock=new ShadowClock(),camera={};
    clock.due('a',[a],camera);
    assert.equal(clock.due('a',[a,{...b,...property}],camera),true);
    assert.equal(clock.added,undefined);
    assert.equal(clock.due('a',[a,b,c],camera),true);
    assert.equal(clock.added,undefined);
    assert.equal(clock.due('a',[a,b,c,d],camera),true);
    assert.deepEqual(clock.added,[3]);
  }
});

test('a moving view, a late frame, and a new light each start a fresh depth map',t=>{
  let now=0;
  t.mock.method(performance,'now',()=>now);
  const clock=new ShadowClock(),one={},two={};
  clock.due('a',[a],one);
  assert.equal(clock.due('a',[a,b],two),false);
  assert.equal(clock.late,true);
  assert.equal(clock.due('a',[a,b],two),true);
  assert.equal(clock.added,undefined);
  now=300;
  assert.equal(clock.due('a',[a,b,c],one),true);
  assert.equal(clock.added,undefined);
  assert.equal(clock.due('b',[a,b,c,d],one),true);
  assert.equal(clock.added,undefined);
});
