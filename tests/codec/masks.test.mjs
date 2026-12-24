import assert from 'node:assert/strict';
import test from 'node:test';
import {source} from '../modules.mjs';
import {binary,Kernel,same} from './compare.mjs';

const {decodeTile,inside}=await source('src/decode.ts');

// Emit the same anchors for each layer. The tile straddles neither axis,
// so an accidental comparison against tile-relative coordinates is visible.
function sample(points) {
  const bytes=[66,80,48,49,3,255,255,0,0]; // BP01, level 3, cell (-1,0)
  const word=n=>bytes.push(n&255,(n>>8)&255);
  for(const [i,[x,y]] of points.entries()){
    const point=()=>{word((x+256)*16);word((y-256)*16);};
    bytes.push(3,0,0,1);word(30);point();word(0);
    for(const type of [0,3]){
      bytes.push(4,type);point();bytes.push(10,1,1);
    }
    bytes.push(5,0);point();bytes.push(0,0,1,65+i);
  }
  return new Uint8Array(bytes).buffer;
}

test('dense masks retain the exact polygon boundaries and layer selection',async()=>{
  const points=[[-270,255],[-260,250],[-260,251],[-256,255],[-252,255],[-250,254],
    [-255,260],[-256,261],[-256,265],[-252,262],[-253,259],[-257,254]];
  const tile=sample(points);
  const masks=[
    {layers:['tree','building'],ring:[[-260,250],[-250,250],[-250,256],[-260,256]]},
    {layers:['road','tree'],ring:[[-260,255],[-252,255],[-252,258],[-256,258],[-256,265],[-260,265]]},
    {layers:['furniture'],ring:[[-260,260],[-254,254],[-250,265]]},
    {layers:['tree'],ring:[]},
  ];
  const others=Array.from({length:300},(_,i)=>({
    layers:['tree','building','furniture'],ring:[[-i,200],[-i,206],[-i-1,203]]
  }));
  const kernel=await Kernel.load(binary);
  kernel.city(undefined,[]);
  same(kernel,tile,[...others,...masks]);
  const mesh=decodeTile(tile,[...others,...masks]);
  const visible=layer=>points.filter(([x,y])=>!masks.some(m=>m.layers.includes(layer)&&inside(x,y,m.ring)));
  const keys=points=>points.map(([x,y])=>x+','+y).sort();
  assert.equal(mesh.buildings,visible('building').length);
  assert.deepEqual(keys(mesh.labels.map(l=>[l.x,l.y])),keys(visible('road')));
  for(const [type,layer] of [[0,'tree'],[3,'furniture']]){
    const a=mesh.instances[type];
    const got=Array.from({length:a.length/7},(_,i)=>[a[7*i],a[7*i+1]]);
    assert.deepEqual(keys(got),keys(visible(layer)));
  }
  assert.deepEqual(mesh,decodeTile(tile,masks));
  assert.deepEqual(decodeTile(tile,others),decodeTile(tile));
});
