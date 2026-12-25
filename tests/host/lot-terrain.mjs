// Run with a local tile cache and either renderer. No external map or DEM service.
import assert from 'node:assert/strict';
import {session,watch,webgpu} from '../engine.mjs';

await session(async(browser,origin)=>{
  const page=await browser.newPage({viewport:{width:800,height:600}});
  const errors=watch(page);
  await page.route('**/lot.html*',r=>r.fulfill({contentType:'text/html',body:`
    <link rel="icon" href="data:,">
    <script type="importmap">{"imports":{"maplibre-gl":"/${webgpu?"maplibre-webgpu/":""}maplibre-gl.mjs"}}</script>
    <div id="map" style="width:780px;height:580px"></div>`}));
  // Place a cached building on empty tiles. The model, camera target and
  // lot origin must all have different elevations on the test slope.
  const at=[-110.828,43.587],scale=[80760,111104];
  const east=x=>[at[0]+x/scale[0],at[1]];
  const place={id:'house',name:'House',center:east(8),zoom:18,pitch:52,bearing:25,altitude:0};
  const ground=[[10,-18],[46,-18],[46,18],[10,18]];
  const lot={id:'lot',name:'Lot',origin:east(-28),scale,place,ground,replace:[ground],attribution:[]};
  const model={...place,position:[28,0,0],radius:21,height:36,masks:[],group:'building',
    file:'../san-francisco/landmarks/sentinel-building.bkm'};
  await page.route('**/tiles/lot/city.json',r=>r.fulfill({json:{...lot,version:1,home:place,
    bounds:[-512,-512,512,512],landmarks:[model]}}));
  await page.route('**/tiles/lot/**/*.bkt',r=>{
    const [,level,x,y]=r.request().url().match(/\/(\d+)\/(-?\d+)_(-?\d+)\.bkt$/);
    const data=Buffer.alloc(9);
    data.write('BK01');data[4]=+level;data.writeInt16LE(+x,5);data.writeInt16LE(+y,7);
    return r.fulfill({body:data});
  });
  await page.goto(origin+'/lot.html');
  const png=await page.evaluate(async({lot,at,renderer})=>{
    const {createMap,lotRegion}=await import('/map.js');
    window.map=await createMap({container:'map',center:at,zoom:18,pitch:52,bearing:25,
      catalog:{version:1,cities:[lotRegion(lot)]},renderer,centerClampedToGround:true,
      style:{version:8,sources:{},layers:[]},labels:false,attributionControl:false});
    await map.tiltshift.whenIdle();
    const canvas=document.createElement('canvas');
    canvas.width=canvas.height=256;
    const c=canvas.getContext('2d');
    for(let x=0;x<256;x++){
      const h=119000+3*x; // Mapbox RGB, from 1900 m upwards.
      c.fillStyle='rgb('+(h>>16)+','+((h>>8)&255)+','+(h&255)+')';
      c.fillRect(x,0,1,256);
    }
    return canvas.toDataURL().split(',')[1];
  },{lot,at,renderer:webgpu?'webgpu':'webgl2'});
  assert.equal(await page.evaluate(()=>map.tiltshift.backend),webgpu?'webgpu':'webgl2');
  const check=async exaggeration=>{
    const result=await page.evaluate(async at=>{
      const layer=map.tiltshift,stats=await layer.whenIdle();
      const error=ll=>{
        const p=map.project(ll),[x,y]=layer.project(ll);
        return Math.hypot(p.x-x,p.y-y);
      };
      const roof=layer.project(at,17),anchor=layer.zoomAnchor(roof);
      const pose=anchor?.at(roof,layer.getView(),anchor.opticalZoom,map.getCenterElevation());
      return {error:Math.max(error(at),error(map.getCenter().toArray())),pick:layer.landmarkAt(roof)?.id,
        drift:pose&&map.project(map.getCenter()).dist(map.project(pose.center)),city:stats.city,
        ground:map.queryTerrainElevation(at),camera:map.getCenterElevation()};
    },at);
    assert.equal(result.city,lot.id);
    assert.ok(result.error<1,JSON.stringify(result));
    assert.equal(result.pick,place.id);
    assert.ok(result.drift<.1,JSON.stringify(result));
    if(exaggeration){
      const height=result.ground/exaggeration;
      assert.ok(height>=1900&&height<1977,JSON.stringify(result));
      assert.ok(Math.abs(result.ground-result.camera)>.3,JSON.stringify(result));
    }else assert.equal(result.ground,null);
  };
  await check(0);
  await page.route('**/height/**',r=>r.fulfill({contentType:'image/png',body:Buffer.from(png,'base64')}));
  await page.evaluate(async({origin,center})=>{
    map.jumpTo({center});
    await map.tiltshift.whenIdle();
    map.addSource('height',{type:'raster-dem',encoding:'mapbox',tileSize:256,maxzoom:16,
      tiles:[origin+'/height/{z}/{x}/{y}.png']});
    map.setTerrain({source:'height'});
  },{origin,center:east(20)});
  await page.waitForFunction(()=>map.getCenterElevation()>1800&&map.areTilesLoaded());
  await check(1);
  await page.evaluate(()=>{map.tiltshift.show('house',{duration:0});});
  await check(1);
  await page.evaluate(()=>{map.setTerrain({source:'height',exaggeration:.5});});
  await page.waitForFunction(()=>map.getCenterElevation()>900&&map.getCenterElevation()<1000);
  await check(.5);
  // Check rendered pixels as well as CPU projection. A draped patch must
  // cover its projected center, well away from the building on this slope.
  const patch=await page.evaluate(async point=>{
    const [x,y]=point,d=.00009;
    map.addSource('patch',{type:'geojson',data:{type:'Feature',properties:{},geometry:{
      type:'Polygon',coordinates:[[[x-d,y-d],[x+d,y-d],[x+d,y+d],[x-d,y+d],[x-d,y-d]]]
    }}});
    map.addLayer({id:'patch',source:'patch',type:'fill',paint:{'fill-color':'#ff00ff'}},map.tiltshift.id);
    map.setTerrain({source:'height',exaggeration:1.25});
    await map.once('idle');
    const p=map.project(point);
    const ctx=document.createElement('canvas').getContext('2d');
    await new Promise(resolve=>{
      map.once('render',()=>{
        ctx.drawImage(map.getCanvas(),-Math.floor(p.x),-Math.floor(p.y));
        resolve();
      });
      map.triggerRepaint();
    });
    return [...ctx.getImageData(0,0,1,1).data];
  },east(52));
  assert.ok(patch[0]>220&&patch[1]<35&&patch[2]>220,JSON.stringify(patch));
  await check(1.25);
  await page.evaluate(()=>{map.setTerrain(null);});
  await page.waitForFunction(()=>map.getCenterElevation()===0);
  await check(0);
  await page.evaluate(()=>map.remove());
  assert.deepEqual(errors,[]);
  console.log('Standalone lot follows late terrain, a named view, exaggeration and terrain removal');
});
