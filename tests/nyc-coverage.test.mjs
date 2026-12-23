import test from 'node:test';
import assert from 'node:assert/strict';
import {statSync} from 'node:fs';
import {bytes,json,source} from './modules.mjs';

const root='tiles/new-york/';
const {landmarks}=json(root+'city.json');
const {cities}=json('tiles/catalog.json');
const {decodeModel,decodeTile,inside,SIZES}=await source('src/decode.ts');
const index=new Map(landmarks.map(m=>[m.id,m]));

// Keep the public links independent of the generated manifests. A deleted
// recipe and a regenerated catalog would otherwise agree with one another.
const districts={
  'Midtown':`
    1221-avenue-of-the-americas 1251-avenue-of-the-americas 1585-broadway 1717-broadway 252-east-57th
    277-park 30-rockefeller-plaza 383-madison 4-times-square 50-hudson-yards 500-fifth 520-fifth
    520-park-avenue 53w53 550-madison 731-lexington 787-seventh americas-tower aro
    carnegie-hall-tower citigroup-center cityspire deutsche-bank-center four-seasons-new-york
    general-motors-building grace-building hearst-tower helmsley-building madison-house
    madison-square-garden metropolitan-tower new-york-public-library new-york-times one-astor-plaza
    one-bryant-park one-grand-central-place one-manhattan-west one-times-square paramount-plaza
    penn-1 seagram-building selene silver-towers solow-building st-patricks-cathedral the-centrale
    the-eugene the-spiral times-square-tower trump-tower trump-world-tower two-manhattan-west
    un-secretariat`,
  'Lower Manhattan':`
    111-murray 125-greenwich 130-william 140-broadway 17-state-street 19-dutch 20-exchange-place
    200-west-street 25-park-row 28-liberty 30-park-place 40-wall-street 50-west 55-water 56-leonard
    60-wall-street 70-pine 8-carlisle 8-spruce javits-federal-building municipal-building
    new-york-city-hall new-york-stock-exchange one-liberty-plaza one-new-york-plaza one-wall-street
    trinity-wall-street woolworth-building`,
  'Downtown Brooklyn':`
    111-willoughby 300-ashland 330-jay 351-jay 388-bridge 4-metrotech 505-state 55-willoughby
    625-fulton 66-rockwell 75-livingston avalon-fort-greene avalon-willoughby hub-brooklyn
    liu-softball-complex montague-court one-clinton one-willoughby-square oro renaissance-plaza
    the-ashland the-brook the-brooklyner the-everly the-paxton the-willoughby toren`,
};

function peak(file){
  const mesh=decodeModel(bytes(root+file),[0,0,0]);
  const vertices=new Float32Array(mesh.vertices);
  let z=-Infinity;
  for(let i=2;i<vertices.length;i+=8)z=Math.max(z,vertices[i]);
  assert.ok(Number.isFinite(z),file);
  return z;
}

for(const [district,places] of Object.entries(districts)){
  test(district+' links have a single destination and a stable skyline',()=>{
    const names=places.trim().split(/\s+/);
    let detail=0,overview=0;
    for(const id of names){
      const destinations=cities.flatMap(c=>c.places.filter(p=>p.id===id).map(()=>c.id));
      assert.deepEqual(destinations,['new-york'],id);
      const model=index.get(id);
      assert.ok(model?.overview,id+' needs a distant mesh');
      const high=peak(model.file);
      const low=peak(model.overview);
      assert.ok(Math.abs(high-low)<1,id+' roof moved by '+(high-low)+' m');
      detail+=statSync(root+model.file).size;
      overview+=statSync(root+model.overview).size;
    }
    // Set a budget for the set, leaving headroom for a few intricate facades.
    assert.ok(detail<=names.length*6144,district+' detailed bytes '+detail);
    assert.ok(overview<=names.length*3072,district+' overview bytes '+overview);
  });
}

// Points are the packed NYC footprint centroids in city metres. These pairs
// are easy to conflate, particularly the ballfield and its adjoining tower.
test('neighboring landmarks remove separate survey buildings at each resolution',()=>{
  for(const [id,x,y] of [
    ['carnegie-hall-tower',1098.875,2883.5],      // BIN 1084455
    ['metropolitan-tower',1128.5,2877.125],       // BIN 1085969
    ['the-willoughby',1070.9375,-5277.125],       // BIN 3426373
    ['liu-softball-complex',1110.625,-5282.25],   // BIN 3429042
    ['new-york-stock-exchange',-1575.875,-3549.875], // BIN 1078981
    ['55-water',-1390.6875,-3961.1875]           // BIN 1083346
  ]){
    const removedBy=landmarks.filter(m=>m.masks.some(mask=>
      mask.layers.includes('building')&&inside(x,y,mask.ring)));
    assert.deepEqual(removedBy.map(m=>m.id),[id]);
    for(const level of [1,2,3]){
      const width=SIZES[level];
      const file=level+'/'+Math.floor(x/width)+'_'+Math.floor(y/width)+'.bkt';
      const buffer=bytes(root+file);
      const before=decodeTile(buffer,[]).buildings;
      const after=decodeTile(buffer,index.get(id).masks).buildings;
      assert.equal(before-after,1,id+' in '+file);
    }
  }
  for(const key of ['file','overview']){
    assert.ok(peak(index.get('liu-softball-complex')[key])<25,'Field became a high-rise');
    assert.ok(peak(index.get('the-willoughby')[key])>120,'Lost the adjacent residential tower');
  }
});
