import assert from 'node:assert/strict';
import {execFileSync} from 'node:child_process';
import test from 'node:test';
import {convert} from '../scripts/wgsl.mjs';
import {source} from './modules.mjs';

test('the WGSL is current with the GLSL it comes from',()=>{
  execFileSync(process.execPath,['scripts/wgsl.mjs','--check'],{stdio:'pipe'});
});
test('GLSL constructs keep their meaning in WGSL',()=>{
  const {code,uniforms}=convert(`uniform sampler2D image;uniform float gain;
    void split(float v,out float a){a=v*gain;}
    float main_(vec2 p){float a,b;split(p.x,a);b=a=p.x>0.?1.:p.y;p.xy=vec2(b);p*=2.;return mod(texture(image,p).r,a);}`);
  assert.deepEqual(uniforms.map(u=>u.name),['gain']);
  assert.match(code,/a:ptr<function,f32>/);
  assert.match(code,/split\(p\.x,&a\)/);
  assert.match(code,/a=select\(p\.y,1\.,p\.x > 0\.\);b=a;/);
  assert.match(code,/var p=p_in/);
  assert.match(code,/modulo\(sample_image\(p\)\.r,a\)/);
});
test('uniform structs follow the WGSL layout rules',async()=>{
  const {Block}=await source('src/gpu/device.ts');
  const block=new Block({a:'f32',b:'vec3f',c:'f32',d:'vec2f',e:'mat3x3f',f:'bool'});
  const data=new ArrayBuffer(block.bytes),f=new Float32Array(data);
  block.write(data,{a:1,b:[2,3,4],c:5,d:[6,7],e:[1,2,3,4,5,6,7,8,9],f:true,other:3});
  assert.equal(block.bytes,112);
  assert.deepEqual([...f.slice(0,10)],[1,0,0,0,2,3,4,5,6,7]);
  assert.deepEqual([...f.slice(12,24)],[1,2,3,0,4,5,6,0,7,8,9,0]);
  assert.equal(new Uint32Array(data)[24],1);
});
