import test from 'node:test';
import assert from 'node:assert/strict';
import {source} from '../modules.mjs';

const {memo}=await source('src/plots.ts');
const {share}=await source('src/access.ts');
const {inside}=await source('src/lot.ts');

test('a tile is split once for the same bytes and lots',()=>{
  let runs=0;
  const run=memo(tile=>{runs++;return new Uint8Array(tile).map(b=>b+1).buffer;},2);
  const tile=(...b)=>Uint8Array.from(b).buffer,lot={id:'a'},other={id:'a'};
  const first=run(tile(1,2),5,6,[lot]);
  // The host transfers what it gets, which empties the buffer.
  structuredClone(first,{transfer:[first]});
  assert.deepEqual([...new Uint8Array(run(tile(1,2),5,6,[lot]))],[2,3]);
  assert.equal(runs,1);
  run(tile(1,3),5,6,[lot]);assert.equal(runs,2,'new bytes');
  run(tile(1,3),5,6,[other]);assert.equal(runs,3,'a changed lot');
  run(tile(1,3),5,6,[]);assert.equal(runs,4,'no lot');
  run(tile(1,3),5,7,[]);assert.equal(runs,5,'another tile');
  run(tile(1,2),5,6,[lot]);assert.equal(runs,6,'the oldest result is gone');
});

test('a failed split is tried again',()=>{
  let runs=0;
  const run=memo(()=>{if(!runs++)throw Error('damaged');return new ArrayBuffer(1);});
  assert.throws(()=>run(new ArrayBuffer(2),0,0,[]),/damaged/);
  assert.equal(run(new ArrayBuffer(2),0,0,[]).byteLength,1);
});

test('leaving out distant footprints does not change the share',()=>{
  let seed=7;
  const random=()=>(seed=seed*16807%2147483647)/2147483647;
  const ring=(spread,size)=>{
    const x=(random()-.5)*spread,y=(random()-.5)*spread,n=3+Math.floor(random()*9);
    return Array.from({length:n},(_,i)=>{const r=size*(.4+random()*.6),a=i/n*2*Math.PI;return [x+r*Math.cos(a),y+r*Math.sin(a)];});
  };
  const all=(outline,footprints)=>{
    const xs=outline.map(p=>p[0]),ys=outline.map(p=>p[1]),w=Math.min(...xs),s=Math.min(...ys);
    const dx=(Math.max(...xs)-w)/24,dy=(Math.max(...ys)-s)/24;
    let n=0,under=0;
    for(let j=0;j<24;j++)for(let i=0;i<24;i++){
      const x=w+(i+.5)*dx,y=s+(j+.5)*dy;
      if(!inside(outline,x,y))continue;
      n++;if(footprints.some(f=>inside(f,x,y)))under++;
    }
    return n?under/n:0;
  };
  const footprints=Array.from({length:20},()=>ring(200,25));
  let covered=0;
  for(let i=0;i<400;i++){
    const outline=ring(400,30),part=share(outline,footprints);
    assert.equal(part,all(outline,footprints));
    if(part)covered++;
  }
  assert.ok(covered>50&&covered<350,covered+' of 400 are covered');
});

test('replacement keeps the original 200 m vertex margin',()=>{
  const square=r=>[[-r,-r],[r,-r],[r,r],[-r,r]];
  assert.equal(share(square(10),[square(400)]),0);
  assert.equal(share(square(10),[square(210)]),0);
  assert.equal(share(square(10),[square(209)]),1);
  assert.equal(share(square(10),[square(400),square(1)]),1);
});
