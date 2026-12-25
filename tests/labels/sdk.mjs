// The preview, host and standalone map all accept the same options.
import assert from 'node:assert/strict';
import {session,watch,webgpu} from '../engine.mjs';

await session(async(browser,origin,family)=>{
  const page=await browser.newPage({viewport:{width:390,height:844},deviceScaleFactor:3});
  const errors=watch(page);
  await page.route('**/labels.html*',r=>r.fulfill({contentType:'text/html',body:`<!doctype html>
    <script src="/ui/host.js"></script>
    <style>body{margin:0}main{position:fixed;inset:0}</style><main id="map"></main>`}));
  await page.goto(origin+'/labels.html');
  const observed=await page.evaluate(async renderer=>{
    const {createMap}=await import('/instant/instant.js');
    const input={container:document.getElementById('map'),city:'new-york',place:'flatiron',labelOptions:{preferredLandmarks:['flatiron']}};
    const sheet={x:0,y:0,width:390,height:844};
    let preview=false;
    const map=await createMap({...input,renderer,world:false,onFirstView(view){
      preview=!!view;
      view?.setLabelOptions({safeAreas:[sheet]});
    }});
    const layer=map.tiltshift,backend=layer.backend;
    const names=async target=>{
      await target.whenIdle();
      return [...target.labels.active.values()].filter(p=>p.alpha>.5).map(p=>p.text);
    };
    const blocked=await names(layer);
    layer.setLabels(false).setLabelOptions(input.labelOptions).setLabels(true);
    const selected=await names(layer);
    layer.setLabelOptions({priorities:{landmark:0}});
    const muted=await names(layer);
    layer.setLabelOptions();
    const reset=await names(layer);
    map.remove();
    const {TiltshiftMap}=await import('/tiltshift.js');
    const local=new TiltshiftMap({...input,labelOptions:{safeAreas:[sheet]}});
    await local.ready;
    const first=await names(local);
    local.setLabelOptions({destination:'flatiron'});
    const last=await names(local);
    local.destroy();
    return {backend,preview,blocked,selected,muted,reset,first,last};
  },webgpu?'webgpu':undefined);
  if(webgpu)assert.equal(observed.backend,'webgpu');
  assert.equal(observed.preview,true);
  assert.deepEqual(observed.blocked,[]);
  assert.deepEqual(observed.first,[]);
  assert.ok(observed.muted.length&&!observed.muted.includes('Flatiron Building'));
  for(const list of [observed.selected,observed.reset,observed.last])assert.ok(list.includes('Flatiron Building'));
  assert.deepEqual(errors,[]);
  console.log(family,'preview handover, policy replacement, visibility toggle and standalone scene passed');
  await page.close();
});
