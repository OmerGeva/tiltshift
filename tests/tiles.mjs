// Exhaustive CPU decode and geometry check of a release. The raw GIS data
// isn't required. Set CITIES to a comma-separated subset for quick iteration.
import assert from 'node:assert/strict';
import {readdirSync,readFileSync,statSync} from 'node:fs';
import {bytes,json,source} from './modules.mjs';

const {SIZES,decodeModel,decodeTile}=await source('src/decode.ts');
const {unpackTile}=await source('src/wire.ts');
const {parseRelief}=await source('src/terrain.ts');
const cities=process.env.CITIES?.split(',')||readdirSync('tiles',{withFileTypes:true}).filter(d=>d.isDirectory()&&d.name!=='earth').map(d=>d.name);
const results=[];
function check(mesh) {
  const stride=mesh.compact?4:8;
  const v=new Float32Array(mesh.vertices);
  if(mesh.wires) {
    assert.equal((mesh.wires.length-8)%11,0);
    assert.ok(mesh.wires.every(Number.isFinite));
  }
  assert.equal(v.length%stride,0);
  assert.equal(mesh.indices.length%3,0);
  for(let i=0;i<v.length;i+=stride){
    if(!Number.isFinite(v[i]+v[i+1]+v[i+2]))throw Error('Non-finite vertex');
  }
  const size=v.length/stride;
  for(let i=0;i<mesh.indices.length;i++)if(mesh.indices[i]>=size)throw Error('Index outside vertex buffer');
  for(const a of mesh.instances) {
    assert.equal(a.length%7,0);
    if(!a.every(Number.isFinite))throw Error('Non-finite instance');
  }
  for(const x of mesh.labels) assert.ok(x.text && Number.isFinite(x.x+x.y+x.angle));
}

for (const city of cities) {
  const root='tiles/'+city+'/';
  const doc=json(root+'city.json');
  const ways=new Set(doc.landmarks.flatMap(l=>l.replaceWays??[]));
  assert.equal(doc.id,city);
  const grid=doc.terrain?parseRelief(bytes(root+doc.terrain)):undefined;
  const [w,s,e,n]=doc.bounds;
  const masks=doc.landmarks.flatMap(m=>m.masks).map(m=>{
    const x=m.ring.map(p=>p[0]), y=m.ring.map(p=>p[1]);
    return {mask:m,left:Math.min(...x),right:Math.max(...x),south:Math.min(...y),north:Math.max(...y)};
  });
  for(const [name,key,multiple] of [['bounds','ceilings',2],['paint','pavement',1]]) {
    if(!doc[key])continue;
    const encoded=Buffer.from(doc[key],'base64');
    assert.equal(encoded.length,(e-w)*(n-s)/(512*512)*multiple);
    assert.deepEqual(encoded,readFileSync(root+name+'.bki'));
  }
  const paint=Buffer.from(doc.pavement||'','base64');
  const todo=new Map();
  for(const place of doc.landmarks) {
    for(const f of [place.file,place.overview].filter(Boolean))todo.set(f,place);
  }
  let expected=0;
  for(let d=0;d<SIZES.length;d++) {
    const length=SIZES[d];
    for(let i=Math.floor(w/length);i<Math.ceil(e/length);i++)for(let j=Math.floor(s/length);j<Math.ceil(n/length);j++){
      const padding=120;
      const within=masks.filter(m=>m.left<=(i+1)*length+padding && m.right>=i*length-padding &&
                                   m.south<=(j+1)*length+padding && m.north>=j*length-padding).map(m=>m.mask);
      const base=i+'_'+j+'.bkt';
      todo.set(d+'/'+base,{d,i,j,within});
      if(d===3){
        expected++;
        if(paint[(j-s/512)*((e-w)/512)+i-w/512])todo.set('paint/'+base,{d,i,j,within});
      }
    }
  }
  const actual=readdirSync(root,{recursive:true}).filter(f=>/\.bk[mt]$/.test(f));
  assert.deepEqual(new Set(actual),new Set(todo.keys()),'Orphaned or missing tile in '+city);
  let buildings=0,hidden=0,triangles=0,maxBytes=0,total=0,trees=0;
  for(const [file,meta] of todo){
    try {
      const buffer=bytes(root+file);
      const byteCount=statSync(root+file).size;
      total+=byteCount;
      maxBytes=Math.max(maxBytes,byteCount);
      if(meta.position){
        const m=decodeModel(buffer,meta.position,grid);
        check(m);assert.ok(m.indices.length>0);
        continue;
      }
      const header=new DataView(unpackTile(buffer));
      assert.equal(header.getUint8(4),meta.d);
      assert.equal(header.getInt16(5,true),meta.i);
      assert.equal(header.getInt16(7,true),meta.j);
      assert.equal(header.getUint32(0),file.startsWith('paint/')?0x42503031:0x424b3031);
      const m=decodeTile(buffer,meta.within,grid,ways);
      check(m);
      if(file.startsWith('3/')){
        if(meta.within.length) hidden+=decodeTile(buffer,[],grid).buildings-m.buildings;
        buildings+=m.buildings;
        triangles+=m.indices.length/3;
        for(const kind of [0,1,2])trees+=m.instances[kind].length/7;
      }
    } catch(e){console.error(root+file,e.message);throw e;}
  }
  const stats=json('cities/'+city+'/coverage.json');
  assert.equal(expected,stats.fine_tiles);
  assert.equal(buildings+hidden,stats.footprints);
  const fitted=stats.lidar_shapes??0;
  assert.equal(stats.footprints,stats.survey+stats.parts+fitted+stats.single_height);
  assert.ok((stats.lidar_height_only??0)<=stats.single_height);
  if (stats.roof_fit) {
    const {gable,hip,shed,steps,validation_points,baseline_m,error_m}=stats.roof_fit;
    assert.equal(fitted,gable+hip+shed+steps);
    assert.ok(validation_points>=6*fitted && error_m<baseline_m);
  }
  // The compiler counts Hudson County laser-derived roofs independently
  // of municipal footprints and geographic infill.
  const hudson=stats.hudson_volumes??0;
  assert.ok(Number.isInteger(hudson)&&hudson>=0&&hudson<=stats.single_height);
  assert.equal(stats.footprints,stats.municipal+stats.infill+hudson);
  results.push({city,files:todo.size,models:doc.landmarks.length,buildings,hidden,trees,triangles,maxBytes,total});
  console.log(city,'checked',todo.size,'files');
}
console.table(results);
