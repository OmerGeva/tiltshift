import {mkdtemp,rm,writeFile} from 'node:fs/promises';
import {tmpdir} from 'node:os';
import {join} from 'node:path';
import assert from 'node:assert/strict';
import test from 'node:test';
import {json,source} from './modules.mjs';
import {surveyGaps} from '../scripts/survey-gaps.mjs';
import {initialCatalog} from '../dist/ui/startup.js';

const {coverageAt,coverageBand,local}=await source('src/catalog.ts');
const read=()=>json('tiles/catalog.json');

test('the explorer restores the unsurveyed riverbank and keeps parks and landmark views',async t=>{
  const saved=globalThis.location;
  t.after(()=>{if(saved)globalThis.location=saved;else delete globalThis.location;});
  globalThis.location={search:'?local'};
  const raw=read();
  assert.deepEqual(await initialCatalog(read),raw);
  globalThis.location.search='';
  const {cities}=await initialCatalog(read);
  const ny=cities.find(c=>c.id==='new-york');
  const [start,end]=coverageBand(14);
  const depth=(city,point)=>coverageAt(city,...local(city,point));
  const opposite=[-74.012,40.782];
  assert.ok(depth(raw.cities.find(c=>c.id===ny.id),opposite)>end);
  assert.ok(depth(ny,opposite)<start,'West New York needs world streets');
  assert.ok(depth(ny,[-73.967,40.78])>end,'keep Central Park');
  assert.ok(depth(ny,[-74.03,40.743])>end,'keep surveyed Hoboken');
  for(const city of cities)for(const place of city.places)
    assert.ok(depth(city,place.center)>=coverageBand(place.zoom)[1],city.id+'/'+place.id);
});

test('a source-only build or partial set of tiles never implies a gap',async t=>{
  const dir=await mkdtemp(join(tmpdir(),'tiltshift-survey-'));
  t.after(()=>rm(dir,{recursive:true,force:true}));
  assert.deepEqual(await surveyGaps(dir),{});
  await writeFile(join(dir,'catalog.json'),JSON.stringify({cities:read().cities.slice(0,1)}));
  assert.deepEqual(await surveyGaps(dir),{});
});
