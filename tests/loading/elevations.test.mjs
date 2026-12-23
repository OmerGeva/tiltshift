import test from 'node:test';
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import {hash} from 'node:crypto';
import {source,bytes} from '../modules.mjs';
import {partition} from '../../scripts/height-parts.mjs';

const {parseRelief,readRelief,groundAt,cellStep,overview,outside}=await source('src/terrain.ts');
const {staging,restore}=await source('src/tiles/elevations.ts');
const buffer=data=>data.buffer.slice(data.byteOffset,data.byteOffset+data.byteLength);

test('every published pair is addressable, bounded and restores the original byte values',async()=>{
  const windows=JSON.parse(readFileSync('dist/start/windows.json'));
  assert.ok(windows['new-york']&&windows.boston);
  for(const [id,entries] of Object.entries(windows)){
    const original=readFileSync('tiles/'+id+'/terrain.bkh');
    const ground=await readRelief(buffer(original));
    assert.ok(entries.length<=14);
    for(const {core,rest,bounds} of entries){
      const parts=[core,rest].map(path=>{
        assert.match(path,/^\/start\/[a-f0-9]{20}\.bkh$/);
        const data=readFileSync('dist'+path);
        assert.equal(path,'/start/'+hash('sha256',data).slice(0,20)+'.bkh');
        return data;
      });
      assert.ok(parts[0].length<=original.length*.75);
      assert.ok(parts[0].length+parts[1].length<=original.length*1.04);
      const [first,last]=await Promise.all(parts.map(p=>readRelief(buffer(p))));
      const [west,south,east,north]=bounds;
      for(const [x,y] of [[west,south],[east-.01,north-.01]]){
        assert.equal(groundAt(first,x,y),groundAt(ground,x,y));
        assert.equal(groundAt(overview(first),x,y),groundAt(overview(ground),x,y));
      }
      assert.deepEqual(restore(first,last),ground);
    }
  }
});

for(const [id,bounds] of [
  ['new-york',[-2560,-2560,2560,2560]],
  ['new-york',[-7680,-7680,7680,7680]],
  ['boston',[-5120,-3584,0,1536]]
])test(id+' first window '+bounds+' keeps every elevation and every fine cell',async()=>{
  const file='tiles/'+id+'/terrain.bkh';
  const raw=bytes(file),original=parseRelief(raw);
  const [first,last]=partition(original,bounds,Buffer.from(raw));
  const size=readFileSync(file).length;
  assert.ok(first.length<size*.55&&first.length+last.length<size*1.04);
  const core=await readRelief(buffer(first)),rest=await readRelief(buffer(last));
  const [w,s,e,n]=bounds,guarded={...core,window:bounds};
  for(const [x,y] of [[w,s],[e-.001,s],[w,n-.001],[e-.001,n-.001],[w+136.6,s+750],[1772,3784]]){
    if(x<w||y<s||x>=e||y>=n)continue;
    assert.equal(groundAt(guarded,x,y),groundAt(original,x,y));
    assert.equal(groundAt(overview(guarded),x,y),groundAt(overview(original),x,y));
    assert.equal(cellStep(guarded,x,y),cellStep(original,x,y));
  }
  for(const [x,y] of [[w-1,s],[w,s-1],[e,s],[w,n]]){
    for(const sample of [groundAt,cellStep])assert.throws(()=>sample(guarded,x,y),error=>error===outside);
  }
  assert.throws(()=>restore(core,{...rest,step:rest.step*2}),/Mismatched/);
  assert.deepEqual(restore(core,rest),original);
});

test('the first view does not wait for the complement and concurrent requests restore it once',async()=>{
  const raw=bytes('tiles/new-york/terrain.bkh'),original=parseRelief(raw);
  const bounds=[-2560,-2560,2560,2560];
  const [first,last]=partition(original,bounds,Buffer.from(raw));
  const make=(broken=[],controller=new AbortController())=>{
    const files={start:first,rest:last,full:raw};
    const reads=[];
    const manifest=Promise.resolve({city:{id:'new-york'},bytes:0});
    const result=staging({core:'start',rest:'rest',bounds},'full',manifest,controller.signal,async url=>{
      reads.push(url);
      if(broken.includes(url))throw Error('offline');
      return new Response(files[url]);
    });
    return {...result,reads};
  };
  for(const [broken,expected] of [
    [[],['start','rest']],[['start'],['start','full']],[['rest'],['start','rest','full']]
  ]){
    const {city,elevations,reads}=make(broken);
    const data=await city;
    assert.ok(!reads.includes('rest'));
    assert.equal(data.bytes,broken.includes('start')?raw.byteLength:first.byteLength);
    await Promise.all([elevations.finish(),elevations.finish()]);
    assert.deepEqual(reads,expected);
    assert.deepEqual(data.city.relief,original);
    if(!broken.length)assert.equal(data.bytes,first.length+last.length);
  }
  const controller=new AbortController();
  const stopped=make(['rest'],controller);
  await stopped.city;
  controller.abort();
  await assert.rejects(stopped.elevations.finish(),{name:'AbortError'});
  assert.ok(!stopped.reads.includes('full'));
  // A stalled complement, including a response that stops mid-body, may
  // not leave the decoder waiting for heights forever.
  const reads=[];
  const stalled=staging({core:'start',rest:'rest',bounds},'full',Promise.resolve({city:{},bytes:0}),
    new AbortController().signal,async url=>{
      reads.push(url);
      if(url==='rest')return new Response(new ReadableStream({start(c){c.enqueue(last.subarray(0,12));}}));
      return new Response(url==='start'?first:raw);
    },60);
  await stalled.elevations.finish();
  assert.deepEqual(reads,['start','rest','full']);
  assert.deepEqual((await stalled.city).city.relief,original);
  const failed=make(['rest','full']);
  await failed.city;
  await assert.rejects(failed.elevations.finish(),/offline/);
});
