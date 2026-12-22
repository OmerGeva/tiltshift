import assert from 'node:assert/strict';
import test from 'node:test';
import {source} from './modules.mjs';

const {unpackTile}=await source('src/wire.ts');

// A district with a single home, two walls sharing all corners. The
// centre occupies a quarter-metre grid and corners a half-metre grid.
function encoded() {
  const tile=new Uint8Array(49+2+8+10+4+6+3+3);
  const header=new DataView(tile.buffer);
  tile.set([66,75,48,50,1,0,0,0,0]);
  header.setUint32(9,9+12+2*(2+2+2+12),true);
  const columns=[
    [3,2],[],[17,5,80,0,1,0,1,0],
    [2,1,3,1,3,0,0,0,0,0],[80,82,0,0],
    [0,0,0,3,2,1],[0,5,251],[0,0,5],[],
  ];
  let p=49;
  for(const [k,bytes] of columns.entries()){
    tile.set(bytes,p);p+=bytes.length;
    header.setUint32(13+4*k,p,true);
  }
  return tile;
}

test('reference corners recover the same walls across roof tiers',()=>{
  const bytes=new Uint8Array(unpackTile(encoded().buffer));
  const ring=[1,0,3,0,0,0,0,0,10,0,0,0,0,0,10,0];
  assert.deepEqual(Array.from(bytes),[66,75,48,49,1,0,0,0,0,
    3,2,17,5,80,0,1,0,1,0,2,0,80,0,...ring,82,0,...ring]);
  assert.equal(unpackTile(bytes.buffer),bytes.buffer);
});

test('reject inconsistent columns, forward references and excessive expansion',()=>{
  for(const [at,value] of [[12,1],[13,0],[49,97],[49+2+8+10+4,1]]){
    const tile=encoded();
    tile[at]=value;
    assert.throws(()=>unpackTile(tile.buffer));
  }
  for(let n=0;n<encoded().length;n++)assert.throws(()=>unpackTile(encoded().buffer.slice(0,n)));
});
