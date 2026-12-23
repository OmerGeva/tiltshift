// The real provider's first building layer is z13, with no individual
// heights. Use a tile-sized roof to test both sides of a survey edge
// without depending on a particular date's streets or labels.
import assert from 'node:assert/strict';
import {PbfWriter} from 'pbf';
import {session,watch,webgpu} from '../engine.mjs';

function block(hidden=false) {
  const tile=new PbfWriter();
  tile.writeMessage(3,(_,layer)=>{
    layer.writeVarintField(15,2);
    layer.writeStringField(1,'building');
    layer.writeVarintField(5,4096);
    if(hidden){
      layer.writeStringField(3,'hide_3d');
      layer.writeMessage(4,(_,value)=>value.writeBooleanField(7,true));
    }
    layer.writeMessage(2,(_,feature)=>{
      if(hidden)feature.writePackedVarint(2,[0,0]);
      feature.writeVarintField(3,3);
      feature.writePackedVarint(4,[9,0,0,26,8192,0,0,8192,8191,0,15]);
    });
  });
  return Buffer.from(tile.finish());
}

await session(async(browser,origin,family)=>{
  const page=await browser.newPage({viewport:{width:889,height:686}});
  const errors=watch(page),requested=[];
  const roof=block(),hidden=block(true);
  let hide=false;
  await page.route('https://tiles.openfreemap.org/**',route=>{
    const url=route.request().url();
    if(url.endsWith('/planet'))return route.fulfill({json:{
      tilejson:'3.0.0',tiles:['https://tiles.openfreemap.org/{z}/{x}/{y}.pbf'],minzoom:0,maxzoom:14
    }});
    const zoom=+url.split('/').at(-3);
    requested.push(zoom);
    return route.fulfill({contentType:'application/x-protobuf',body:zoom<13?Buffer.alloc(0):hide?hidden:roof});
  });
  const ready=async()=>{
    await page.waitForFunction(()=>window.map?.tiltshift);
    await page.evaluate(()=>map.tiltshift.whenIdle());
    await page.waitForFunction(()=>map.loaded()&&map.areTilesLoaded());
  };
  const open=async(view,options='')=>{
    requested.length=0;
    await page.goto(origin+'/world.html?hide&view='+view.join(',')+options);
    await ready();
  };
  // Read the final frame, since queryRenderedFeatures alone can't tell if
  // the city's ground has covered up the default buildings.
  const compare=points=>page.evaluate(async points=>{
    const canvas=map.getCanvas(),copy=document.createElement('canvas');
    copy.width=canvas.width;copy.height=canvas.height;
    const ctx=copy.getContext('2d',{willReadFrequently:true});
    const read=async()=>{
      await new Promise(resolve=>{
        map.once('render',()=>{ctx.drawImage(canvas,0,0);resolve();});
        map.triggerRepaint();
      });
      return points.map(p=>{
        const {x,y}=map.project(p);
        if(x<5||y<5||x>copy.width-5||y>copy.height-5)throw Error('Test point outside view '+p);
        return ctx.getImageData(x-4,y-4,8,8).data;
      });
    };
    const active=map.getStyle().layers.filter(l=>l.type==='fill-extrusion'&&l.layout?.visibility!=='none');
    const above=await read();
    for(const {id} of active)map.setLayoutProperty(id,'visibility','none');
    const below=await read();
    for(const {id} of active)map.setLayoutProperty(id,'visibility','visible');
    return above.map((row,i)=>row.reduce((s,v,j)=>s+Math.abs(v-below[i][j]),0)/row.length);
  },points);
  const london=[-.095,51.514],west=[-74.011,40.787],east=[-73.977,40.787];
  for(const zoom of [12,12.5,12.77,13.75,14.25]){
    await open([...london,zoom,20,6.8]);
    if(webgpu)assert.equal(await page.evaluate(()=>map.tiltshift.backend),'webgpu');
    const [diff]=await compare([london]);
    assert.ok(diff>2,'missing worldwide buildings at '+zoom+': '+diff);
    assert.ok(requested.includes(zoom<14?13:14),'wrong tile detail at '+zoom);
    if(zoom<14)assert.ok(!requested.includes(14),'street-level tiles fetched early');
  }
  await open([...london,11.9,0,0]);
  assert.ok(!requested.some(z=>z>=13),'distant view fetched building tiles');
  // Zoom through the two tile grids in both directions on the same map.
  for(const zoom of [12.2,12.8,13.1,12.49,11.9]){
    await page.evaluate(zoom=>{map.setZoom(zoom);},zoom);
    await ready();
    const drawn=await page.evaluate(()=>map.queryRenderedFeatures(map.project(map.getCenter()),{
      layers:['bk-houses','bk-houses-blocks']
    }).map(f=>f.layer.id));
    assert.deepEqual(drawn,zoom<12?[]:[zoom<12.5?'bk-houses-blocks':'bk-houses']);
  }
  hide=true;
  await open([...london,12.77,20,6.8]);
  assert.equal(await page.evaluate(()=>map.queryRenderedFeatures({layers:['bk-houses','bk-shadow']}).length),0);
  hide=false;
  await open([-74.0102,40.7871,12.77,20,6.8]);
  assert.equal(await page.evaluate(()=>map.tiltshift.city),'new-york');
  const [gap,city]=await compare([west,east]);
  console.log(family,'west and east bank color changes',gap,city);
  assert.ok(gap>2,'world buildings covered by unsurveyed ground');
  assert.ok(city<1,'world buildings changed the surveyed city');
  await open([...west,15.9,43,7],'&instant&theme=night');
  assert.ok((await compare([west]))[0]>2,'street-level gap');
  for(const point of [[-74.029,40.774],[-71.14002,42.22248],[-97.87469,30.35591]]){
    await open([...point,15.8,35,7]);
    assert.ok((await compare([point]))[0]>2,'missing default buildings at '+point);
  }
  await open([...west,12.77,20,6.8],'&local');
  assert.equal(requested.length,0,'local map fetched world data');
  assert.deepEqual(errors,[]);
  await page.close();
});
