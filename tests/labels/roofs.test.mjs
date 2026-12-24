import test from 'node:test';
import assert from 'node:assert/strict';
import {bytes,json,source} from '../modules.mjs';
const {decodeModel}=await source('src/decode.ts');
const {findRoofs}=await source('src/labels/roofs.ts');
const root='tiles/new-york/';
const city=json(root+'city.json');
for(const [id,x,y,roof] of [['one-vanderbilt',5,6,396.5],['one-bryant-park',39,-11,241.8]]){
  test(id+' keeps the spire and roof at both detail levels',()=>{
    const model=city.landmarks.find(m=>m.id===id);
    for(const file of [model.file,model.overview]){
      const data=bytes(root+file),mesh=decodeModel(data,model.position);
      findRoofs(mesh,model.height);
      const {tip,shelves}=mesh.field;
      const [cs,sn]=[14,18].map(i=>new DataView(data).getFloat32(i,true));
      assert.ok(Math.abs(tip[0]-model.position[0]-x*cs+y*sn)<.1);
      assert.ok(Math.abs(tip[1]-model.position[1]-x*sn-y*cs)<.1);
      assert.ok(Math.abs(tip[2]-model.height)<.1);
      assert.ok(shelves.some(s=>Math.abs(s[0][2]-roof)<1));
      assert.ok(shelves.every(s=>s.every(p=>p[2]<tip[2]-4)));
    }
  });
}

test('a prominent nearby roof can qualify at city zoom without adding distant towers',async()=>{
  const {Labels}=await source('src/labels.ts');
  const {Camera}=await source('src/camera.ts');
  const l=new Labels({getContext:()=>({measureText:()=>({width:80,actualBoundingBoxLeft:40,actualBoundingBoxRight:40,actualBoundingBoxAscent:8,actualBoundingBoxDescent:7})})});
  l.configure({});
  const pose={center:city.origin,zoom:15,bearing:0,pitch:65,altitude:150};
  const names=(height,y,pitch=65)=>{
    const m={id:'spire',name:'Spire',position:[0,y,0],group:'tower',height,radius:30};
    const c=new Camera({...city,landmarks:[m]},{...pose,pitch},1030,800);
    return l.layout(c,[]).map(p=>p.text);
  };
  assert.deepEqual(names(320,0),['Spire']);
  assert.deepEqual(names(320,0,0),[]);
  assert.deepEqual(names(320,1600),[]);
});
