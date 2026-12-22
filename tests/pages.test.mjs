import test from 'node:test';
import assert from 'node:assert/strict';
import {source} from './modules.mjs';
const {PageTable,selectResidents}=await source('src/tiles/pages.ts');
const {SIZES,pageId}=await source('src/tiles/grid.ts');

function cell(level,i,j,split=false){
  const size=SIZES[level];
  const c={level,size,x:(i+.5)*size,y:(j+.5)*size,key:level+'/'+i+'_'+j,children:[]};
  if(split){
    const n=size/SIZES[level+1];
    for(let x=0;x<n;x++)for(let y=0;y<n;y++)c.children.push(cell(level+1,i*n+x,j*n+y));
  }
  return c;
}

test('a delayed sibling can never evict ready detail',()=>{
  const table=new PageTable([-8192,-8192,8192,8192]);
  const root=cell(0,-1,-1,true);
  const ready=new Set([root.key]);
  let previous=[];
  for(const child of [...root.children].reverse()){
    ready.add(child.key);
    const {active,partial,missing}=selectResidents([root],previous,key=>ready.has(key));
    assert.equal(missing,0);
    assert.equal(partial.has(root),ready.size<17);
    const masks=table.forCells(active);
    assert.equal(table.forCells(active),masks);
    for(const c of root.children){
      assert.equal(active.includes(c),ready.has(c.key));
      assert.equal(masks[1].replaced(c.x,c.y),ready.has(c.key));
      assert.equal(masks[2].replaced(c.x,c.y),false);
      assert.equal(masks[0].replaced(c.x,c.y),true);
    }
    assert.equal(masks[0].replaced(2,2),false);
    previous=active;
  }
  assert.equal(previous.includes(root),false);
});

test('reversing over several levels keeps each cached child and clips both parents',()=>{
  const r=cell(1,0,0,true);
  r.children[0]=cell(2,0,0,true);
  const has=key=>new Set(['1/0_0','2/0_0','3/0_0']).has(key);
  const table=new PageTable([0,0,2048,2048]);
  const result=selectResidents([r],[],has);
  assert.deepEqual(result.active.map(c=>c.level),[3,2,1]);
  const next=selectResidents([cell(0,0,0)],result.active,has);
  assert.equal(next.missing,1);
  assert.equal(next.partial.size,2);
  const masks=table.forCells(next.active);
  assert.deepEqual([...masks[0].data],[4,3,2,2,3,3,2,2,2,2,2,2,2,2,2,2]);
  assert.equal(masks[3].replaced(511,511),true);
  assert.equal(masks[3].replaced(512,512),false);
});

test('ownership wraps consistently on every side of the city origin',()=>{
  for(const x of [-8193,-8192,-1,0,511,512,15401])for(const y of [-8888,-512,512,8192]){
    const id=pageId(x,y);
    const a=id%16,b=id>>4;
    assert.equal(a+16*Math.round((Math.floor(x/512)-a)/16),Math.floor(x/512));
    assert.equal(b+16*Math.round((Math.floor(y/512)-b)/16),Math.floor(y/512));
  }
});
