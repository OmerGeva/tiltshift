import test from 'node:test';
import assert from 'node:assert/strict';
import {readFileSync,readdirSync} from 'node:fs';
import {createHash} from 'node:crypto';
import {bytes,source} from './modules.mjs';

const path=file=>new URL('../'+file,import.meta.url);
const json=file=>JSON.parse(readFileSync(path(file)));
const sha=file=>createHash('sha256').update(readFileSync(path(file))).digest('hex');
const folders=dir=>readdirSync(path(dir),{withFileTypes:true}).filter(x=>x.isDirectory()).map(x=>x.name).sort();
const catalog=json('tiles/catalog.json').cities;

test('each city publishes its reviewed models and every place link opens the correct view',()=>{
  assert.deepEqual(catalog.map(c=>c.id).sort(),folders('cities'));
  for(const city of catalog){
    const base='tiles/'+city.id+'/',src='cities/'+city.id+'/';
    const {landmarks}=json(base+'city.json');
    const ids=landmarks.map(m=>m.id).sort();
    assert.deepEqual(ids,landmarks.length?folders(src+'landmarks'):[],city.id);
    assert.deepEqual(city.places,[...landmarks.filter(m=>m.group!=='detail'),
                                  ...landmarks.filter(m=>m.group==='detail')].map(m=>
      Object.fromEntries(['id','name','center','zoom','pitch','bearing','altitude','group','frame','order']
        .map(key=>[key,m[key]]))),city.id);
    for(const item of landmarks){
      const folder='landmarks/'+item.id+'/';
      const {build,...source}=json(base+folder+'source.json');
      assert.deepEqual(source,json(src+folder+'source.json'));
      assert.equal(source.id,city.id+'/'+item.id);
      assert.equal(source.license,'MIT',source.id);
      assert.equal(build.recipeSha256,sha(src+folder+build.recipe),source.id);
      const files=[item.file,item.overview].filter(Boolean);
      assert.deepEqual(build.sha256,Object.fromEntries(files.map(f=>[f,sha(base+f)])),source.id);
    }
  }
});

test('the Jersey City, Williamsburg and Downtown Brooklyn skylines survive pack rebuilds',()=>{
  const ny=catalog.find(c=>c.id==='new-york');
  for(const id of ['99-hudson','30-hudson-street','jersey-city-urby','domino-refinery','domino-park',
                   'one-south-first','325-kent','416-kent','420-kent','brooklyn-tower','brooklyn-point','11-hoyt']){
    assert.ok(ny.places.some(p=>p.id===id),'Missing place '+id);
  }
});

const {decodeModel,inside}=await source('src/decode.ts');
const nyc=json('tiles/new-york/city.json');
const landmark=id=>{
  const item=nyc.landmarks.find(place=>place.id===id);
  assert.ok(item,'Missing New York model '+id);
  return item;
};

function peak(file,radius=Infinity){
  const model=decodeModel(bytes(path('tiles/new-york/'+file)),[0,0,0]);
  const xyz=new Float32Array(model.vertices);
  let top=-Infinity;
  for(let i=0;i<xyz.length;i+=8){
    if(xyz[i]*xyz[i]+xyz[i+1]*xyz[i+1]<=radius*radius)top=Math.max(top,xyz[i+2]);
  }
  assert.ok(Number.isFinite(top),'No geometry in '+file);
  return top;
}

test('Brooklyn and Jersey City keep their rooflines when changing detail',()=>{
  // Inspect the geometry itself. A correct manifest can still describe a
  // coarse mesh that lost the upper storeys or the lantern during export.
  for(const [id,metres] of [
    ['one-hanson-place',158],['brooklyn-borough-hall',42],['barclays-center',44],
    ['one-north-fourth-place',130],['one-northside-piers',100],['two-northside-piers',101],
    ['101-hudson',168],['harborside-plaza-five',147],['ellipse-newport',134],
    ['central-railroad-terminal',42]
  ]){
    const item=landmark(id);
    const high=peak(item.file);
    assert.ok(Math.abs(high-metres)<2,id+' roof height');
    if(item.overview)assert.ok(Math.abs(peak(item.overview)-high)<1,id+' changed skyline');
  }
});

test('the arena replaces its survey shell and preserves the adjoining towers',()=>{
  // NYC footprints. Projected centroids of BINs 3398156, 3418421, 3398591, 3426300.
  const masks=landmark('barclays-center').masks.filter(m=>m.layers.includes('building'));
  const removed=(x,y)=>masks.some(m=>inside(x,y,m.ring));
  assert.ok(removed(1465.978,-6250.493));
  for(const [x,y] of [[1538.594,-6324.503],[1456.050,-6325.818],[1555.788,-6235.827]]){
    assert.equal(removed(x,y),false,'Blocked neighboring building at '+[x,y]);
  }
});

test('the public square link shows only a low map marker at its center',()=>{
  const plaza=landmark('vessel');
  for(const file of [plaza.file,plaza.overview].filter(Boolean)){
    assert.ok(peak(file,9)<2,'Unexpected raised structure in '+file);
  }
});
