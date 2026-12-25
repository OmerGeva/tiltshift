import test from 'node:test';
import assert from 'node:assert/strict';
import {source} from './modules.mjs';

const {hasCover,matches,coverRoot,cityCover}=await source('src/cover.ts');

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

const region={id:'bay',scale:[50,60],bounds:[-8,-4,7,5],origin:[-110,30]};
const asset=(name,width,bytes)=>({file:`cities/bay-${name}.png`,width,height:width/2,bytes});
/** Serve one city, and decode each image to its size. */
function serve(t,{small=asset('small',200,300),full=asset('full',400,900),missing=[]}={}){
  const requests=[],closed=[];
  t.mock.method(console,'warn',()=>{});
  t.mock.method(globalThis,'fetch',async url=>{
    const name=url.split('/').pop();
    requests.push(name);
    if(missing.includes(name))return new Response('',{status:404});
    return name==='cities.json'?Response.json({bay:{...region,small,full}}):new Response(name);
  });
  globalThis.createImageBitmap=async blob=>{
    const {width,height}=(await blob.text()).includes('small')?small:full;
    return {width,height,close(){closed.push(width);}};
  };
  t.after(()=>{delete globalThis.createImageBitmap;});
  return {requests,closed};
}
const open=(compact,stages,signal=new AbortController().signal)=>cityCover('https://cover.test/',region,compact,signal,stages);

test('a large screen opens with the small land color, then downloads the full one once',async t=>{
  const {requests}=serve(t),cover=open(false,true);
  assert.equal((await cover()).width,200);
  assert.deepEqual(requests,['cities.json','bay-small.png'],'the full size waits until a map asks');
  assert.equal((await cover(200)).width,400);
  assert.equal((await cover(200)).width,400);
  assert.equal((await cover()).width,400,'a later map starts with the best one');
  assert.deepEqual(requests,['cities.json','bay-small.png','bay-full.png']);
});

test('land color has one stage on a phone, in a still and where the small image saves little',async t=>{
  for(const [args,sizes,name] of [[[true,true],{},'small'],[[false,false],{},'full'],
    [[false,true],{small:asset('small',200,500)},'full'],[[false,true],{small:{...asset('small',200),bytes:undefined}},'full']]){
    const {requests}=serve(t,sizes),cover=open(...args);
    assert.equal((await cover()).width,name==='small'?200:400);
    assert.equal(await cover(200),undefined);
    assert.deepEqual(requests,['cities.json',`bay-${name}.png`]);
    t.mock.restoreAll();
  }
});

test('either size of the land color can go missing',async t=>{
  serve(t,{missing:['bay-small.png']});
  let cover=open(false,true);
  assert.equal(await cover(),undefined);
  assert.equal((await cover(0)).width,400);
  t.mock.restoreAll();
  serve(t,{missing:['bay-full.png']});
  cover=open(false,true);
  assert.equal((await cover()).width,200);
  assert.equal(await cover(200),undefined);
  assert.equal((await cover()).width,200);
});

test('nothing is decoded for a city that was left',async t=>{
  const {requests}=serve(t),request=new AbortController(),cover=open(false,true,request.signal);
  await cover();
  request.abort();
  assert.equal(await cover(),undefined);
  assert.equal(await cover(200),undefined);
  assert.ok(requests.length<=3);
});
