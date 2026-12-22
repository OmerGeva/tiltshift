import test from 'node:test';
import assert from 'node:assert/strict';
import {bytes,json,source} from './modules.mjs';

const {decodeModel}=await source('src/decode.ts');
const {parseRelief}=await source('src/terrain.ts');
const pack='tiles/boston/';
const city=json(pack+'city.json');
const ground=parseRelief(bytes(pack+city.terrain));
const find=id=>city.landmarks.find(l=>l.id===id);

// The models stream independently. Check all four combinations of the
// quantized meshes, in the actual terrain frame, at the end of each rail.
const ends=new Map();
function joint(id,level){
  const key=id+'/'+level;
  if(ends.has(key))return ends.get(key);
  const model=find(id);
  const xyz=new Float32Array(decodeModel(bytes(pack+model[level]),model.position,ground).vertices);
  const [x,y]=find('longfellow-bridge').position;
  const a=-5.9*Math.PI/180,c=Math.cos(a),s=Math.sin(a);
  const points=[];
  for(let i=0;i<xyz.length;i+=8){
    const dx=xyz[i]-x,dy=xyz[i+1]-y;
    const u=c*dx+s*dy-285,v=c*dy-s*dx-.42;
    if(Math.abs(u)<.25 && Math.abs(v)<3 && Math.abs(xyz[i+2]-9.318)<.04)
      points.push([u,v,xyz[i+2]]);
  }
  ends.set(key,points);
  return points;
}
for(const deck of ['file','overview'])for(const platform of ['file','overview']){
  test('Boston Red Line has continuous rail heads from '+deck+' bridge to '+platform+' station',()=>{
    const bridge=joint('longfellow-bridge',deck),station=joint('charles-mgh',platform);
    for(const track of [-2.04,2.04])for(const rail of [-.724,.724])for(const edge of [-.083,.083]){
      const v=track+rail+edge;
      const end=points=>points.find(p=>Math.abs(p[1]-v)<.03);
      const a=end(bridge),b=end(station);
      assert.ok(a&&b,'missing rail at cross-section '+v);
      const gap=Math.hypot(a[0]-b[0],a[1]-b[1],a[2]-b[2]);
      assert.ok(gap<.04,'gap of '+gap+' m between corresponding rail heads');
    }
  });
}
