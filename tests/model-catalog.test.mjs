import test from 'node:test';
import assert from 'node:assert/strict';
import {readFileSync,readdirSync} from 'node:fs';
import {createHash} from 'node:crypto';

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
