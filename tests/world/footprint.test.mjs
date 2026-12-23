import test from 'node:test';
import assert from 'node:assert/strict';
import {source} from '../modules.mjs';

const {survey}=await source('src/catalog.ts');

// The viewport spans samples 3..9 in each direction. Its original nine
// probes only touch rows and columns 3, 6 and 9.
function view(gap,turn=0,inset=0) {
  const grid=Buffer.alloc(13*13,255);
  if(gap)grid[gap[0]+13*gap[1]]=0;
  const region={origin:[0,0],scale:[25600,25600],bounds:[-1664,-1664,1664,1664],
    places:[],coverage:{width:13,height:13,values:grid.toString('base64')}};
  const c=Math.cos(turn),s=Math.sin(turn);
  const map={
    getCanvas:()=>({clientWidth:600,clientHeight:600}),
    getZoom:()=>15,getRoll:()=>0,getCenter:()=>({toArray:()=>[0,0]}),
    unproject:([x,y])=>({toArray:()=>[
      ((x-300)*c+(y-300)*s)/10000,((x-300)*s-(y-300)*c)/10000
    ]})
  };
  return survey(map,[region],inset)?.full;
}

test('a gap between viewport probes keeps world buildings awake',()=>{
  assert.equal(view(),true);
  assert.equal(view([4,7]),false);
  assert.equal(view([9,5]),false);
  assert.equal(view([5,9]),false);
  assert.equal(view([5,9],0,.2),true);
});

test('a rotated view checks the visible area inside its bounding box',()=>{
  assert.equal(view([6,9],Math.PI/4),false);
  assert.equal(view([10,10],Math.PI/4),true);
});
