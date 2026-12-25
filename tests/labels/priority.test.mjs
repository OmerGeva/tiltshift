import assert from 'node:assert/strict';
import test from 'node:test';
import {source} from '../modules.mjs';

const {Labels}=await source('src/labels.ts');
const {Camera}=await source('src/camera.ts');
const city={id:'san-francisco',origin:[-122.396,37.792],scale:[88000,111000],landmarks:[]};
const camera=(landmarks,pitch=0)=>new Camera({...city,landmarks},
  {center:city.origin,zoom:16,bearing:0,pitch,altitude:0},1444,884);

function labels(){
  const ctx={measureText:text=>({width:8*text.length}),scale(){}};
  const l=new Labels({width:1444,height:884,getContext:()=>ctx});
  Object.assign(l,{city:city.id,erase(){},paint(){},reduce:{matches:false}});
  l.configure({});
  return l;
}

test('tour landmarks beat addresses and preferred buildings share five slots through fades',()=>{
  const models=['77 Beale Street','50 California Street','Russ Building','Ferry Building',
    'Salesforce Tower','First Market Tower','One Embarcadero Center','Millennium Tower'].map((name,i)=>({
      id:name,name,position:[(i%4-1.5)*230,i<4?-120:120,0],height:40,radius:20,
      group:i===3||i===4?'attraction':'building',order:[70,71,68,6,2,65,58,52][i]
    }));
  const l=labels(),c=camera(models);
  const initial=l.layout(c,[]);
  assert.equal(initial.length,5);
  assert.deepEqual(initial.slice(0,2).map(p=>p.text).sort(),['Ferry Building','Salesforce Tower']);
  assert.ok(initial.every(p=>!p.text.endsWith('Street')));
  l.configure({preferredLandmarks:models.map(m=>m.id),destination:models[0].id});
  for(const p of initial)l.active.set(p.key,{...p,alpha:1});
  const next=l.layout(c,[]);
  assert.equal(next.length,5);
  assert.equal(next[0].text,'77 Beale Street');
  l.fade(c,next,0,1);
  assert.equal(l.active.size,5);
});

test('a street with its center behind a building moves to a clear block at overview zoom',()=>{
  const l=labels(),c=camera([],50);
  const street={x:0,y:0,text:'Market Street',role:0,rank:190,angle:0};
  const batch={labels:[street],field:{x:-6,y:-55,step:2,width:6,height:10,top:80,
    values:new Uint16Array(60).fill(800)}};
  assert.deepEqual(l.layout(c,[batch]),[]);
  batch.labels.push({...street,x:220});
  assert.deepEqual(l.layout(c,[batch]).map(p=>p.anchor.x),[220]);
});

test('numbered San Francisco street names drop leading zeroes',async()=>{
  const {street}=await source('src/labels/type.ts');
  assert.equal(street('01st Street','san-francisco'),'1st St');
  assert.equal(street('02 Street','san-francisco'),'2nd St');
});

test('a street with a clear center still needs clearance at each end',()=>{
  const c=camera([],50),l=labels();
  const street={x:0,y:0,text:'The Embarcadero',role:0,rank:190,angle:0};
  const [p]=l.layout(c,[{labels:[street]}]);
  const meters=(p.w-10)*6/(c.project(6,0,.24)[0]-p.x);
  for(const side of [-1,1]){
    const field={x:side*meters-5,y:-45,step:2,width:5,height:10,top:80,
      values:new Uint16Array(50).fill(800)};
    assert.deepEqual(l.layout(c,[{labels:[street],field}]),[]);
  }
});
