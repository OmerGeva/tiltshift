import assert from 'node:assert/strict';
import test from 'node:test';
import {source} from './modules.mjs';
const {Camera}=await source('src/camera.ts');
const {FadeClock,reprojection,retention}=await source('src/gl/history.ts');

test('reprojection follows the previous lens at each depth and host padding',()=>{
  const city={origin:[-74,40.75],scale:[84460,111126]};
  for(const mobile of [true,false])for(const framed of [false,true]){
    const w=mobile?390:1420,h=mobile?844:670;
    const camera=i=>new Camera(city,{zoom:16.4+i*.065,center:[-73.9631+i*.0001,40.7682+i*.00008],
      pitch:64.8+i*4,bearing:-43.15+i*3,altitude:28},w,h,undefined,undefined,
      framed?{focal:h*1.58,offset:[i*28,-47],scale:[1.003,.998]}:undefined);
    const c=camera(0),p=camera(1),R=reprojection(c,p);
    for(let j=-2;j<3;j++)for(const z of [4,75,130]){
      const x=c.target[0]+17*j,y=c.target[1]-35*j;
      const [u,v]=c.project(x,y,z),[a,b]=p.project(x,y,z);
      const M=c.matrix;
      const d=M[3]*x+M[7]*y+M[11]*z+M[15];
      const map=i=>R[i]*(u/w-.5)*d+R[i+4]*(.5-v/h)*d+R[i+8]*d+R[i+12];
      assert.ok(Math.abs((.5+.5*map(0)/map(3))*w-a)<.015);
      assert.ok(Math.abs((.5-.5*map(1)/map(3))*h-b)<.015);
    }
  }
});
test('uneven frame intervals preserve the same response at a given time',()=>{
  let weight=1,t=0;
  for(const next of [.03,.12,.327,.41,.5,.61,.93,1]){
    weight*=retention(t,next);
    assert.ok(Math.abs(weight-(.5+.5*Math.cos(Math.PI*next)))<1e-6);
    t=next;
  }
});

test('lot turns drop old silhouettes even during a fade and resume fading at rest',()=>{
  const city={origin:[13,52],scale:[68500,111126]};
  const clock=new FadeClock(190);
  const step=(bearing,pitch,id,lots=true)=>{
    const camera=new Camera(city,{zoom:19,center:city.origin,pitch,bearing,altitude:0},1400,900);
    return clock.advance({camera,lots,night:1,batches:[{id}]},1400,900,true);
  };
  assert.equal(step(-85,65,1).retain,0);
  assert.ok(step(-85,65,2).retain>0);
  assert.equal(step(-84.5,65,2).retain,0);
  assert.equal(clock.active,false);
  assert.equal(step(-84,65,3).retain,0);
  assert.equal(step(-84,65,3).retain,0);
  assert.ok(step(-84,65,4).retain>0);
  assert.equal(step(-84,64,4).retain,0);
  assert.ok(step(-83,64,5,false).retain>0);
});
