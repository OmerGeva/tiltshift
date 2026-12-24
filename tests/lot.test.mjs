import test from 'node:test';
import assert from 'node:assert/strict';
import {library,review} from '../scripts/lot.mjs';
import {json} from './modules.mjs';

const tools=await library();
const box=(w,s,e,n)=>[[w,s],[e,s],[e,n],[w,n]];
const lot={id:'home',name:'Home',origin:[2.35,48.85],scale:[73300,111200],attribution:[],
  place:{id:'home',name:'Home',center:[2.35,48.85],zoom:20,pitch:60,bearing:0,altitude:0},
  ground:box(-10,-15,10,15),replace:[box(-6,-5,6,6)],driveway:{path:[[3,-5],[3,-14]],width:4,color:'#c8c2b6'}};
const street=y=>[{kind:'minor',line:[[-60,y],[60,y]]}];
const found=(streets,buildings=[],more={})=>review(tools,{...lot,...more},{streets,buildings}).problems.join('\n');

test('a lot that fits its surroundings has no findings',()=>{
  assert.equal(found(street(-22),[{id:1,ring:box(-5,-4,7,7)},{id:2,ring:box(20,-5,32,6)}]),'');
});

test('the lot check names what does not fit',()=>{
  assert.match(found(street(-22),[{id:1,ring:box(-60,-5,60,6)}]),/100% of the model/);
  assert.match(found(street(-16)),/reaches into the road/);
  assert.match(found([]),/No street/);
  assert.match(found(street(-44)),/m of driveway/);
  assert.match(found(street(-30),[{id:1,ring:box(-2,-26,8,-20)}]),/neighboring building/);
});

test('a building without a driveway needs no street',()=>{
  assert.equal(found([],[],{driveway:undefined}),'');
});

test('a checked-in lot opens as a region',()=>{
  const r=tools.lotRegion(json('examples/somerset/cities/somerset/landmarks/colonial/lot.json'),'https://example.test/');
  assert.equal(r.places[0].id,'colonial');
  assert.equal(r.replace.length,1);
  assert.equal(r.coverage.width*r.coverage.height,atob(r.coverage.values).length);
});
