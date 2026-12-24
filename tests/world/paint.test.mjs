import assert from 'node:assert/strict';
import test from 'node:test';
import {createExpression} from '@maplibre/maplibre-gl-style-spec';
import {source} from '../modules.mjs';

const {paintOf,paints}=await source('src/world.ts');
const parsed=createExpression(paintOf,'paint');
assert.equal(parsed.result,'success',JSON.stringify(parsed.value));
const group=properties=>parsed.value.evaluateWithoutErrorHandling({zoom:15},{type:3,properties});

test('OpenStreetMap colors fall into the muted groups',()=>{
  const wanted={
    white:['white','#eeeeee','whitesmoke'],dark:['black','#57574f'],
    brick:['#bd8161','brown','firebrick','#372927'],clay:['#ec8859','pink','#d78660'],
    sand:['#b4a995','#d3c2b0','tan'],cream:['beige','#e8dfb4','lightyellow'],
    yellow:['yellow','#ffd700'],green:['lightgreen','green'],blue:['#5a81a0','teal','lightblue']
  };
  for(const [name,colors] of Object.entries(wanted)){
    assert.ok(paints[name]);
    for(const colour of colors)assert.equal(group({colour}),name,colour);
  }
});

test('gray, missing and unreadable colors keep the usual plaster',()=>{
  for(const colour of ['grey','lightgrey','#b0b0b0','light_brown','yellow;white','##b50202',''])
    assert.equal(group({colour}),'',colour);
  assert.equal(group({}),'');
  assert.equal(group({colour:null}),'');
  assert.equal(group({colour:7}),'');
});
