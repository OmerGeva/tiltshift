import test from 'node:test';
import assert from 'node:assert/strict';
import {source} from './modules.mjs';

const {Mesh,UP,norm,pack}=await source('src/mesh.ts');
const {inside}=await source('src/visibility.ts');

test('a courtyard cut in connected buildings leaves the floor and adjoining facade intact',()=>{
  const m=new Mesh();
  const n=norm(0,-1,0), mat=pack(33,1,4,2);
  const v=(x,z)=>m.vertex(x,0,z,n,mat,x+5,z,10,8);
  const a=v(-5,0),b=v(5,0),c=v(5,8),d=v(-5,8);
  m.tri(a,b,c);m.tri(c,d,a);
  m.tri(m.vertex(-2,-1,0,UP,3),m.vertex(2,-1,0,UP,3),m.vertex(0,1,0,UP,3));
  m.cut([[[-2,-1],[2,-1],[2,1],[-2,1]]],'shell');
  const {vertices,indices}=m.finish();
  const f=new Float32Array(vertices),w=new Uint32Array(vertices);
  let area=0,ground=0;
  for(let i=0;i<indices.length;i+=3){
    const [a,b,c]=Array.from(indices.slice(i,i+3),k=>k*8);
    if(w[a+4]===3){ground++; continue;}
    for(const j of [a,b,c]){
      assert.equal(w[j+3],n);
      assert.equal(w[j+4],mat>>>0);
      assert.equal(f[j+5],f[j]+5);
      assert.equal(f[j+6],f[j+2]);
      assert.ok(Math.abs(f[j])>=2);
      assert.equal(w[j+7],(128<<16)+160);
    }
    area+=Math.abs((f[a]-f[c])*(f[b+2]-f[c+2])-(f[b]-f[c])*(f[a+2]-f[c+2]))/2;
  }
  assert.equal(ground,1);
  assert.ok(Math.abs(area-48)<.0001);
});

test('ground selection respects a nonconvex park boundary and its winding',()=>{
  const path=[[0,0],[0,10],[3,10],[3,4],[8,4],[8,0]];
  for(const ring of [path,[...path].reverse()]){
    assert.equal(inside(2,8,ring),true);
    assert.equal(inside(5,2,ring),true);
    assert.equal(inside(7,6,ring),false);
    assert.equal(inside(13,9,ring),false);
  }
});
