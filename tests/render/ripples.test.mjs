import test from 'node:test';
import assert from 'node:assert/strict';
import {source} from '../modules.mjs';
const {Camera}=await source('src/camera.ts');
const {visibleWater}=await source('src/gl/ripples.ts');

const city={origin:[-73.98,40.75],bounds:[-8192,-8192,8192,8192],
  scale:[111320*Math.cos(40.75*Math.PI/180),111320]};
const camera=zoom=>new Camera(city,{center:city.origin,zoom,bearing:0,pitch:0,altitude:0},390,844);
const pool=(x,size)=>({water:Float32Array.of(x,0,0,size,size*size*.5)});

test('idle ripples need a nearby, appreciable area of water inside the view',()=>{
  const c=camera(18);
  assert.equal(visibleWater(c,[]),false);
  assert.equal(visibleWater(c,[{},pool(1000,120),pool(0,1)]),false);
  assert.equal(visibleWater(c,[pool(0,32)]),true);
  assert.equal(visibleWater(camera(12),[pool(0,2000)]),false);
});
