import test from 'node:test';
import assert from 'node:assert/strict';
import {source,bytes} from './modules.mjs';

const {parseRelief,groundAt,cellStep,overview}=await source('src/terrain.ts');
const {Mesh,UP}=await source('src/mesh.ts');

// Two detailed cells on either side of a coarse seam and a second,
// unrefined row. The coarse grid slopes uphill towards the northeast.
function terrain() {
  const bytes=Buffer.alloc(18+9+8+2*(4+25*2));
  bytes.write('BH01');
  for(const [i,v] of [128,3,3].entries())bytes.writeUInt16LE(v,4+i*2);
  bytes.set([0,16,16,16,16,16,32,16,16],18);
  bytes.write('BR01',27);
  bytes.writeUInt16LE(4,31);
  bytes.writeUInt16LE(2,33);
  let pos=35;
  for(let x=0;x<2;x++) {
    bytes.writeUInt16LE(x,pos);
    pos+=4;
    for(let j=0;j<=4;j++){
      let prev=0;
      for(let i=0;i<=4;i++){
        const d=j===2 ? (i+x*4===4 ? 48 : -16) : 0;
        bytes.writeInt16LE(d-prev,pos);
        pos+=2;
        prev=d;
      }
    }
  }
  return bytes.buffer;
}
const close=(v,w,eps=1e-5)=>assert.ok(Math.abs(v-w)<eps,v+' != '+w);

test('fine offsets agree across an elevated seam and fade to the coarse surface',()=>{
  const b=terrain(),g=parseRelief(b);
  assert.equal(groundAt(g,128,64),9);
  close(groundAt(g,128-1e-4,64),9,1e-4);
  close(groundAt(g,128+1e-4,64),9,1e-4);
  assert.equal(groundAt(g,112,64),6.5);
  assert.equal(groundAt(g,48,128),5.5);
  assert.equal(cellStep(g,64,12),32);
  assert.equal(cellStep(g,64,149),128);
  assert.equal(groundAt(overview(g),128,64),6);
  assert.equal(groundAt(parseRelief(b.slice(0,27)),128,64),6);
});

test('terrain and paving use identical triangles even across mixed resolutions',()=>{
  const g=parseRelief(terrain());
  for(const style of ['ground','path','model']){
    const m=new Mesh(g),height=style==='ground'?0:.25;
    if(style==='ground')m.ground(0,0,256);
    else{
      m.drape=style==='model';
      const [a,b,c,d]=[[0,0],[256,0],[256,256],[0,256]].map(([x,y])=>
        m.vertex(x,y,height,UP,m.drape?64:14));
      m.tri(a,b,c);
      m.tri(a,c,d);
    }
    const {vertices,indices}=m.finish(),f=new Float32Array(vertices);
    let area=0;
    for(let j=0;j<indices.length;j+=3){
      const a=indices[j]*8,b=indices[j+1]*8,c=indices[j+2]*8;
      const avg=i=>(f[a+i]+f[b+i]+f[c+i])/3;
      close(avg(2),height+groundAt(g,avg(0),avg(1)));
      area+=Math.abs((f[b]-f[a])*(f[c+1]-f[a+1])-(f[b+1]-f[a+1])*(f[c]-f[a]))*.5;
    }
    close(area,256*256);
  }
});

test('invalid terrain patches cannot overwrite a neighbour',()=>{
  for(const [pos,n] of [[27,0],[31,3],[33,3],[35,2],[89,0]]){
    const data=terrain();
    new DataView(data).setUint16(pos,n,true);
    assert.throws(()=>parseRelief(data));
  }
  assert.throws(()=>parseRelief(terrain().slice(0,-1)));
});

test('sparse Central Park elevations leave most of the city on the coarse grid',()=>{
  const t=parseRelief(bytes('tiles/new-york/terrain.bkh'));
  assert.equal(t.step/t.detail.scale,8);
  assert.ok(t.detail.offsets.size>100 && t.detail.offsets.size<t.width*t.height/10);
});
