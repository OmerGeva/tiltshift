import test from 'node:test';
import assert from 'node:assert/strict';
import {bytes,json,source} from './modules.mjs';

const {displacement}=await source('src/camera.ts');
const {decodeModel}=await source('src/decode.ts');
const {parseRelief,groundAt}=await source('src/terrain.ts');
const pack='tiles/new-york/';
const city=json(pack+'city.json');
const ground=parseRelief(bytes(pack+city.terrain));
const find=id=>city.landmarks.find(l=>l.id===id);

function distanceToWire(wires,x,y,z) {
  let nearest=Infinity;
  for(let i=8;i<wires.length;i+=11){
    const u=wires[i],v=wires[i+1],w=wires[i+2];
    const a=wires[i+3]-u,b=wires[i+4]-v,c=wires[i+5]-w;
    const d=a*a+b*b+c*c;
    if(!d)continue;
    const t=Math.max(0,Math.min(1,((x-u)*a+(y-v)*b+(z-w)*c)/d));
    nearest=Math.min(nearest,Math.hypot(u+t*a-x,v+t*b-y,w+t*c-z));
  }
  return nearest;
}

for(const level of ['file','overview']){
  test('both tram cars contact both ropes at every quarter second in '+level,()=>{
    const line=find('roosevelt-tramway');
    const {wires}=decodeModel(bytes(pack+line[level]),line.position,ground);
    const a=63.1005*Math.PI/180;
    for(const id of ['roosevelt-tram','roosevelt-eastbound']){
      const {motion,anchor:[x,y,h]}=find(id);
      const z=h+groundAt(ground,x,y);
      assert.deepEqual(displacement(motion,0),[0,0,0]);
      for(let t=motion[0][0];t<=motion.at(-1)[0];t+=.25){
        const [dx,dy,dz]=displacement(motion,t);
        for(const side of [-1.423,1.423]){
          const gap=distanceToWire(wires,x+dx+side*Math.cos(a),y+dy+side*Math.sin(a),z+dz);
          assert.ok(gap<.06,id+' at '+t+'s misses the cable by '+gap+' m');
        }
      }
    }
  });
}
