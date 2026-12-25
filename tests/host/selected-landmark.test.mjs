import test from 'node:test';
import assert from 'node:assert/strict';
import {source} from '../modules.mjs';

const {sceneFor}=await source('src/camera/selection.ts');
const {lotRegion}=await source('src/lot.ts');
const scale=[100000,100000],origin=[0,0];
const survey={id:'stadium',origin,scale,places:[],bounds:[-1024,-1024,1024,1024],
  coverage:{width:8,height:8,values:Buffer.alloc(64,255).toString('base64')}};
const ground=[[-7,-7],[7,-7],[7,7],[-7,7]];
const lot=x=>lotRegion({id:'lot-'+x,origin:[x/scale[0],0],scale,ground,replace:[ground],
  place:{id:'tower-'+x,name:'Tower',center:[x/scale[0],0],zoom:18,pitch:55,bearing:0,altitude:25}});
function host(lng=0,zoom=18,roll=0){
  const center={lng,lat:0,toArray:()=>[lng,0]};
  return {getCenter:()=>center,getZoom:()=>zoom,getRoll:()=>roll,
    getCanvas:()=>({clientWidth:400,clientHeight:800}),
    unproject:([x,y])=>({toArray:()=>[lng+(x-200)/1e6,(400-y)/1e6]})};
}

test('a chosen lot wins over an earlier city survey while its camera is in view',()=>{
  const tower=lot(10),cities=[survey,tower],choice={region:tower,center:origin};
  assert.equal(sceneFor(host(),cities).region,survey);
  const scene=sceneFor(host(),cities,choice);
  assert.equal(scene.region,tower);
  assert.equal(scene.full,false);
  assert.deepEqual(scene.wanted,[tower]);
  assert.equal(sceneFor(host(.003),cities,choice).region,survey);
  assert.equal(sceneFor(host(0,11),cities,choice).region,survey);
  assert.equal(sceneFor(host(0,18,5),cities,choice).region,undefined);
});

test('a tall tower keeps a slot even when the projected street point falls outside its lot',()=>{
  const sites=Array.from({length:45},(_,i)=>lot(i-22)),tower=lot(65);
  const scene=sceneFor(host(),[...sites,tower],{region:tower,center:origin});
  assert.equal(scene.region,tower);
  assert.equal(scene.wanted[0],tower);
  assert.equal(scene.wanted.length,new Set(scene.wanted).size);
  assert.ok(scene.wanted.length>32);
  assert.equal(scene.full,false);
});

test('a selected city cannot put the basemap to sleep outside its coverage',()=>{
  const tower=lot(0),edge={...survey,origin:[.02,0]};
  const scene=sceneFor(host(),[tower,edge],{region:edge,center:origin});
  assert.equal(scene.region,edge);
  assert.equal(scene.full,false);
  assert.deepEqual(scene.wanted,[]);
});
