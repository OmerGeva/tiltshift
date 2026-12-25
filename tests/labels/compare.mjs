// CHANNEL=chrome node tests/labels/compare.mjs /path/to/base-checkout
// Use one settled map, including its actual terrain and page masks. Alternate
// the two placement passes in the same task so neither the clock nor a
// passing train changes the input. The timings exclude drawing the glyphs.
import assert from 'node:assert/strict';
import {join} from 'node:path';
import {build} from 'esbuild';
import {session,watch} from '../engine.mjs';

const base=process.argv[2];
if(!base)throw Error('Pass the previous checkout as the first argument');
const scripts=await Promise.all([base,'.'].map(async (root,i)=>{
  const result=await build({entryPoints:[join(root,'src/labels.ts')],bundle:true,minify:true,
    platform:'browser',format:'iife',globalName:'version'+i,write:false});
  return result.outputFiles[0].text;
}));
const views={
  station:[-73.975,40.753,16.2,56,-28],
  midtown:[-73.981,40.7546,15.1,61,-10],
  skyline:[-73.9857,40.7484,14.4,58,-20],
  queens:[-73.9256,40.7477,16.6,49,-44],
  austin:[-97.7429,30.2678,16.2,56,-28],
  union:[-122.4073,37.7877,16.2,56,-28]
};

await session(async(browser,origin)=>{
  for(const [name,view] of Object.entries(views)){
    const page=await browser.newPage({viewport:{width:1440,height:900}});
    const errors=watch(page);
    await page.goto(origin+'/world.html?local&view='+view.join(','));
    await page.waitForFunction(()=>window.map?.tiltshift?.getStats().groundTiles);
    for(const content of scripts)await page.addScriptTag({content});
    const {before,after,...stats}=await page.evaluate(async()=>{
      const layer=map.tiltshift;
      await layer.whenIdle();
      await document.fonts.ready;
      const {camera,visible}=layer;
      const labels=[window.version0,window.version1].map(({Labels})=>{
        const l=new Labels(document.createElement('canvas'));
        l.configure();
        l.city=camera.city.id;
        return l;
      });
      const outputs=labels.map(l=>l.layout(camera,visible));
      const times=[[],[]];
      for(let turn=-4;turn<11;turn++)for(const i of turn%2?[1,0]:[0,1]){
        const start=performance.now();
        for(let j=0;j<16;j++)labels[i].layout(camera,visible);
        if(turn>=0)times[i].push((performance.now()-start)/16);
      }
      const result=i=>[outputs[i],labels[i].placements].map(list=>list.map(p=>[
        p.key,p.text,p.x,p.y,p.angle,p.size,p.opacity,p.anchor.x,p.anchor.y,p.anchor.z]));
      const [oldMs,newMs]=times.map(row=>row.sort((a,b)=>a-b)[5]);
      return {before:result(0),after:result(1),batches:visible.length,labels:outputs[0].length,oldMs,newMs};
    });
    assert.deepEqual(errors,[]);
    assert.deepEqual(after,before,name);
    console.log(name,stats);
    await page.close();
  }
});
