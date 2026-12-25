import test from 'node:test';
import assert from 'node:assert/strict';
import {source} from '../modules.mjs';

const {survey}=await source('src/catalog.ts');
const {lotRegion}=await source('src/lot.ts');
const scale=[100000,100000];
const point=(x,y=0)=>[x/scale[0],y/scale[1]];
const district=x=>({id:'district-'+x,origin:point(x),scale,places:[],bounds:[-1024,-1024,1024,1024],
  coverage:{width:8,height:8,values:Buffer.alloc(64,255).toString('base64')}});
const ground=[[-9,-9],[9,-9],[9,9],[-9,9]];
const building=x=>lotRegion({id:'lot-'+x,origin:point(x),scale,ground,replace:[ground],
  place:{id:'tower-'+x,name:'Tower',center:point(x),zoom:18,pitch:55,bearing:0,altitude:25}});

function view(x=0,zoom=16.5){
  const metres=40075016.69/512/2**zoom;
  return {getRoll:()=>0,getZoom:()=>zoom,getCenter:()=>({toArray:()=>point(x)}),
    getCanvas:()=>({clientWidth:400,clientHeight:800}),
    unproject:([u,v])=>({toArray:()=>point(x+(u-200)*metres,(400-v)*metres)})};
}

test('a pack at the edge yields to the block in the middle of a pan',()=>{
  const stadium=district(850),tower=building(0);
  assert.deepEqual(survey(view(),[stadium]),{region:stadium,full:false});
  const both=[stadium,tower];
  assert.equal(survey(view(),both).region,tower);
  assert.equal(survey(view(55),both).region,tower,'the street between buildings stays with the block');
  assert.equal(survey(view(110),both).region,stadium,'inside the stadium survey again');
  const wide=view(0,11.9);
  assert.equal(survey(wide,[tower]),undefined,'lots are hidden below street zoom');
  assert.deepEqual(survey(wide,both),survey(wide,[stadium]));
});

test('a lot at the far edge cannot displace another peripheral survey',()=>{
  const stadium=district(850),corner=building(-155),center=building(15);
  assert.equal(survey(view(),[corner]).region,corner);
  assert.equal(survey(view(),[stadium,corner]).region,stadium);
  assert.equal(survey(view(),[stadium,corner,center]).region,center);
  assert.equal(survey(view(),[corner,center]).region,corner,'a single lot scene keeps its original order');
});

test('a second city at the center wins while ties keep catalog order',()=>{
  const first=district(850),second=district(0),third=district(-10);
  const primary=survey(view(),[second]);
  assert.deepEqual(survey(view(),[first,second]),primary);
  assert.deepEqual(survey(view(),[second,third]),primary);
  assert.deepEqual(survey(view(),[second,building(0)]),primary);
  assert.equal(survey(view(5000),[first,second]),undefined);
});
