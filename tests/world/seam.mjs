// Across the southern edge of San Francisco's survey the bay continues
// uninterrupted. Any stripe here comes from the palette or compositor.
import assert from 'node:assert/strict';
import {PbfWriter} from 'pbf';
import {session,watch,webgpu} from '../engine.mjs';

// A vector tile covered by a single water polygon. Use the real world
// style and city tiles, independent of the live tile service.
const tile=new PbfWriter();
tile.writeMessage(3,(_,layer)=>{
  layer.writeVarintField(15,2);
  layer.writeStringField(1,'water');
  layer.writeVarintField(5,4096);
  layer.writeMessage(2,(_,feature)=>{
    feature.writeVarintField(3,3);
    feature.writePackedVarint(4,[9,0,0,26,8192,0,0,8192,8191,0,15]);
  });
});
const water=Buffer.from(tile.finish());

// One identical name on each side. Read the actual drawn text, since a
// feature under the opaque city is still returned by a symbol query.
const points=[[-122.359,37.713],[-122.359,37.703]];
function names(url){
  const [z,x,y]=url.match(/(\d+)\/(\d+)\/(\d+)\.pbf$/).slice(1).map(Number);
  const tile=new PbfWriter();
  tile.writeMessage(3,(_,layer)=>{
    layer.writeVarintField(15,2);
    layer.writeStringField(1,'poi');
    layer.writeVarintField(5,4096);
    for(const key of ['class','name'])layer.writeStringField(3,key);
    for(const value of ['park','Brookland Park'])layer.writeMessage(4,(_,p)=>p.writeStringField(1,value));
    for(const [lon,lat] of points){
      const u=Math.round(((lon+180)/360*2**z-x)*4096);
      const v=Math.round(((1-Math.asinh(Math.tan(lat*Math.PI/180))/Math.PI)/2*2**z-y)*4096);
      if(Math.min(u,v)<0||Math.max(u,v)>=4096)continue;
      layer.writeMessage(2,(_,f)=>{
        f.writePackedVarint(2,[0,0,1,1]);
        f.writeVarintField(3,1);
        f.writePackedVarint(4,[9,2*u,2*v]);
      });
    }
  });
  return Buffer.from(tile.finish());
}

await session(async(browser,origin,family)=>{
  const page=await browser.newPage({viewport:{width:390,height:460}});
  const errors=watch(page);
  await page.route('https://tiles.openfreemap.org/**',route=>{
    const url=route.request().url();
    return url.endsWith('/planet')?
      route.fulfill({json:{tilejson:'3.0.0',tiles:['https://tiles.openfreemap.org/{z}/{x}/{y}.pbf'],minzoom:0,maxzoom:14}}):
      route.fulfill({contentType:'application/x-protobuf',body:Buffer.concat([water,names(url)])});
  });
  await page.goto(origin+'/world.html?view=-122.359,37.708,14.1,0,0&hide');
  await page.waitForFunction(()=>window.map?.tiltshift?.getStats().groundTiles&&map.loaded());
  if(webgpu)assert.equal(await page.evaluate(()=>map.tiltshift.backend),'webgpu');
  const symbols=await page.evaluate(()=>map.getStyle().layers.filter(l=>l.type==='symbol'&&l['source-layer']));
  const poi=symbols.filter(l=>l['source-layer']==='poi');
  assert.deepEqual(poi.map(l=>l.id),['bk-park-names','bk-station-names']);
  assert.deepEqual(poi[0].filter[1],['all',['has','name'],['in',['get','class'],['literal',['park','national_park','nature_reserve']]]]);
  assert.deepEqual(poi[1].filter[1],['all',['has','name'],['==',['get','subclass'],'subway']]);
  for(const layer of symbols){
    if(layer.id==='bk-waters')assert.equal(layer.filter,undefined);
    else assert.deepEqual(layer.filter.at(-1),['<=',['distance-from-camera'],1.4],layer.id);
  }
  assert.ok(symbols.filter(l=>l['source-layer']==='place').every(l=>l.maxzoom<=13));
  for(const theme of ['day','night']){
    const {changes,colors}=await page.evaluate(async({points,theme})=>{
      const layer=map.tiltshift,canvas=map.getCanvas(),copy=document.createElement('canvas');
      copy.width=canvas.width;copy.height=canvas.height;
      const ctx=copy.getContext('2d',{willReadFrequently:true});
      layer.setTheme(theme,{duration:0});
      const sample=async on=>{
        layer.setLabels(on);
        await layer.whenIdle();
        await new Promise(resolve=>{map.once('idle',resolve);map.triggerRepaint();});
        await new Promise(resolve=>{
          map.once('render',()=>{ctx.drawImage(canvas,0,0);resolve();});
          map.triggerRepaint();
        });
        return points.map(point=>{
          const {x,y}=map.project(point);
          return ctx.getImageData(x-80,y-16,160,32).data;
        });
      };
      const off=await sample(false),colors=[];
      for(let y=20;y<copy.height-20;y+=10){
        const row=ctx.getImageData(copy.width/2-8,y,16,1).data;
        colors.push([0,1,2].map(k=>{
          let sum=0;
          for(let j=k;j<row.length;j+=4)sum+=row[j];
          return Math.round(sum/16);
        }));
      }
      const on=await sample(true);
      const changes=on.map((pixels,i)=>pixels.reduce((sum,value,j)=>sum+Math.abs(value-off[i][j]),0));
      return {changes,colors};
    },{points,theme});
    const target=theme==='day'?[88,188,223]:[12,52,122];
    const delta=[0,1,2].map(k=>{
      const channel=colors.map(c=>c[k]);
      return Math.max(...channel)-Math.min(...channel);
    });
    console.log(family,theme,'water',colors[0],colors.at(-1),delta,'label contrast',changes);
    assert.ok(target.every((value,i)=>Math.abs(value-colors.at(-1)[i])<=3),'world water changed color');
    assert.ok(Math.max(...delta)<=8,theme+' water changed by '+delta+' across the edge');
    assert.ok(Math.min(...changes)>20000,'a park disappeared');
    assert.ok(Math.min(...changes)/Math.max(...changes)>.85,'a park faded into the ground');
  }
  // A local park gets the same slot as the first park. Only
  // the conflicting world name should step aside.
  const count=await page.evaluate(async center=>{
    map.tiltshift.setLabelOptions({places:[{name:'Local Park',kind:'park',center}]});
    await map.tiltshift.whenIdle();
    await new Promise(resolve=>{map.once('idle',resolve);map.triggerRepaint();});
    return map.queryRenderedFeatures({layers:['bk-park-names']}).map(f=>f.geometry.coordinates[1]);
  },points[0]);
  assert.equal(count.length,1);
  assert.ok(Math.abs(count[0]-points[1][1])<.001);
  // A high pitch keeps the basemap alive behind Midtown. Only the
  // city should name its streets and parks, even after toggling labels.
  await page.setViewportSize({width:1178,height:880});
  await page.goto(origin+'/world.html?view=-73.974,40.767,14.5,70,29');
  await page.waitForFunction(()=>window.map?.tiltshift?.getStats().groundTiles&&map.loaded());
  const visibility=await page.evaluate(async()=>{
    const read=()=>['bk-street-names','bk-park-names','bk-station-names','bk-waters'].map(id=>map.getLayoutProperty(id,'visibility')??'visible');
    await map.tiltshift.whenIdle();
    const initial=read();
    map.tiltshift.setLabels(false);
    const off=read();
    map.tiltshift.setLabels(true);
    const on=read();
    map.jumpTo({center:[-74.5,40.7],pitch:0});
    await new Promise(resolve=>{map.once('idle',resolve);map.triggerRepaint();});
    return [initial,off,on,read()];
  });
  const city=['none','none','none','visible'];
  assert.deepEqual(visibility,[city,['none','none','none','none'],city,['visible','visible','visible','visible']]);
  assert.deepEqual(errors,[]);
  await page.close();
});
