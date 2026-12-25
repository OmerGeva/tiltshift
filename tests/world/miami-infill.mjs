import assert from 'node:assert/strict';
import {session,watch} from '../engine.mjs';
await session(async(browser,origin)=>{
  const page=await browser.newPage({viewport:{width:900,height:700}});
  const errors=watch(page);
  await page.goto(origin+'/world.html?hide&view=-80.192,25.780,17.5,35,0');
  await page.waitForFunction(()=>window.map?.tiltshift?.city==='miami-arena');
  await page.evaluate(()=>map.tiltshift.whenIdle());
  await page.waitForFunction(()=>map.tiltshift.covered&&map.areTilesLoaded()&&map.getGlobalState()['bk-streets'],null,{timeout:40000});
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

  const points=await page.evaluate(()=>Array.from({length:256},(_,i)=>map.unproject([50+i%16*50,40+Math.floor(i/16)*38]).toArray()));
  const diff=await compare(points);
  console.log('visible OSM samples',diff.filter(v=>v>2).length);
  assert.ok(diff.some(v=>v>2),'OSM roofs visible inside fully covered Miami');
  const arena=[-80.18774,25.78132];
  let resume,requested=false;
  const delay=new Promise(done=>{resume=done});
  await page.route('**/*kaseya-center*.bkm*',async route=>{requested=true;await delay;await route.continue()});
  await page.goto(origin+'/world.html?hide&view='+arena.join(',')+',17.65,30,0');
  const roofId=await page.waitForFunction(([x,y])=>{
    if(!window.map?.getSource?.('bk-planet'))return;
    for(const f of map.querySourceFeatures('bk-planet',{sourceLayer:'building'})){
      if(f.geometry.type!=='Polygon')continue;
      const ring=f.geometry.coordinates[0];let inside=false;
      for(let i=0,j=ring.length-1;i<ring.length;j=i++){
        const [a,b]=ring[i],[c,d]=ring[j];
        if((b>y)!==(d>y)&&x<(c-a)*(y-b)/(d-b)+a)inside=!inside;
      }
      if(inside)return f.id;
    }
  },arena);
  const id=await roofId.jsonValue();
  const hidden=id=>map.getFilter('bk-houses').at(-1)?.[1]?.[2]?.[1]?.includes?.(id)===true;
  assert.equal(await page.evaluate(hidden,id),false,'fallback before model download');
  await page.waitForFunction(()=>window.map?.tiltshift?.city==='miami-arena');
  resume();
  await page.waitForFunction(hidden,id,{timeout:12000});
  assert.ok(requested,'model download was intercepted');
  console.log('arena OSM footprint replaced',id);
  await page.evaluate(()=>map.jumpTo({center:[-80.203,25.781],zoom:17}));
  await page.waitForFunction(()=>!map.tiltshift.covered&&map.areTilesLoaded());
  await page.evaluate(()=>map.jumpTo({center:[-80.192,25.780],zoom:17.5}));
  await page.waitForFunction(()=>map.tiltshift.covered&&map.areTilesLoaded()&&map.getLayoutProperty('bk-houses','visibility')!=='none');
  await page.goto(origin+'/world.html?hide&view=-122.353,47.622,18,30,0');
  await page.waitForFunction(()=>window.map?.tiltshift?.city==='seattle-arena'&&map.tiltshift.covered&&map.areTilesLoaded()&&map.getGlobalState()['bk-streets']);
  assert.ok((await compare(await page.evaluate(()=>Array.from({length:100},(_,i)=>map.unproject([45+(i%10)*85,35+Math.floor(i/10)*65]).toArray())))).some(d=>d>2),'visible world buildings in the Seattle survey');
  assert.deepEqual(errors,[]);
});
