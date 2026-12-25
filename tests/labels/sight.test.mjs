import assert from 'node:assert/strict';
import test from 'node:test';
import {source} from '../modules.mjs';

const {SightLines}=await source('src/labels/sight.ts');
const camera=eye=>({eye,city:{}});
const grid=(x,y,width=8,height=8,step=1,top=100)=>({
  x,y,width,height,step,top,values:new Uint16Array(width*height).fill(top*10)
});

test('a sector keeps both edges, the angle seam, and fields under the eye',()=>{
  const cameraAtOrigin=camera([0,0,35]);
  for(const [x,y] of [[0,50],[0,-50],[50,0],[-50,0],[-50,1],[-50,-1],[50,50],[-50,50],[0,0]]){
    const field=grid(x-1,y-1,2,2);
    const sight=new SightLines(cameraAtOrigin,[{field}],true);
    for(const dx of [-1,0,.999999])for(const dy of [-1,0,.999999]){
      assert.equal(sight.blocked({x:x+dx,y:y+dy,stop:true}),true,`at ${x+dx},${y+dy}`);
    }
  }
});

test('a suspended search reads current offsets and page coverage, and skips the whole source model',()=>{
  const a={landmark:'train',motion:[]},b={landmark:'train',field:grid(500,30),motion:[]};
  const page={field:grid(-4,15)};
  const sight=new SightLines(camera([0,0,45]),[a,b,page],true);
  const stop={x:0,y:52,stop:true};
  assert.equal(sight.model('train'),a);
  assert.equal(sight.model('absent'),undefined);
  assert.equal(sight.blocked(stop),true);
  page.field.cover={replaced:()=>true};
  assert.equal(sight.blocked(stop),false);
  b.offset=[-504,0,0];
  assert.equal(sight.blocked(stop),true);
  assert.equal(sight.blocked({...stop,id:'train'}),false);
  b.offset=[-504,0,-200];
  assert.equal(sight.blocked(stop),false);
});

test('indexed street ends, roofs and stops agree with the full grid walk',()=>{
  let seed=147;
  const random=()=>((seed=seed*16807%2147483647)/2147483647);
  const xy=()=>random()*2400-1200;
  let hits=0;
  for(let view=0;view<12;view++){
    const c=camera([xy(),xy(),random()*500]);
    const batches=Array.from({length:160},(_,i)=>{
      const x=xy(),y=xy();
      const field=grid(x,y,1+Math.floor(30*random()),1+Math.floor(46*random()),
        i%5?.55:3.5,Math.floor(200*random()+10));
      if(i%7===0)field.cover={replaced:(u,v)=>u-x>v-y};
      return {landmark:'m'+i,field,offset:i%17?undefined:[-x,-y,8]};
    });
    const indexed=new SightLines(c,batches),linear=new SightLines(c,batches,false);
    for(let i=0;i<500;i++){
      const {x,y,step}=batches[i%batches.length].field;
      const a={x:x+step/2,y:y+step/2,stop:i%3===1,id:i%5?'':'m'+i%batches.length,z:i%3?1.6:random()*200};
      for(const args of [[a],[a,xy(),xy()]]){
        const hit=linear.blocked(...args);
        assert.equal(indexed.blocked(...args),hit,`view ${view}, ray ${i}`);
        if(hit)hits++;
      }
    }
  }
  assert.ok(hits>1000&&hits<11000);
});
