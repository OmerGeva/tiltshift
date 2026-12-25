// Run after npm run build. Exercise the explorer at phone scale, including
// the canvas-only fades between 3D frames. Timing belongs in a separate run.
import assert from 'node:assert/strict';
import {session,watch} from '../engine.mjs';

const scenes=[
  ['Central Park',-73.9662,40.784,13.55,15,28,'Central Park'],
  ['Midtown',-73.98365,40.75849,14,38,27,'W 42nd St'],
  ['Fenway',-71.0972,42.3467,14,34,-22,'Fenway Park']
];
const phone={width:390,height:844};

await session(async(browser,origin,family)=>{
  const page=await browser.newPage({viewport:phone,deviceScaleFactor:3,isMobile:true,hasTouch:true});
  const errors=watch(page);
  for(const [name,x,y,zoom,pitch,bearing,expected] of scenes){
    const view=[x,y,zoom,pitch,bearing,0].join(',');
    await page.goto(origin+'/map?local&view='+view+'&theme='+(name==='Midtown'?'night':'day'));
    await page.waitForFunction(()=>window.map?.tiltshift?.getStats().groundTiles);
    const result=await page.evaluate(async expected=>{
      const t=map.tiltshift,L=t.labels;
      await t.whenIdle();
      const names=()=>[...L.active.values()].filter(p=>p.alpha>.5);
      const first=names(),focus=first.find(p=>p.text===expected);
      const controls=[...document.querySelectorAll('.pane,.maplibregl-ctrl-attrib')]
        .map(e=>e.getBoundingClientRect()).filter(b=>b.width&&b.height);
      let drift=0,covered=0,swaps=0,flips=0,draws=0,frames=0,lost=0,close=true;
      let previous=[],peak=0;
      const fade=L.fade;
      L.fade=function(c,...args){
        const changing=fade.call(this,c,...args);
        frames++;
        const current=[];
        let buildings=0;
        for(const p of this.active.values()){
          if(p.alpha<.01)continue;
          draws++;
          const a=p.anchor,[u,v]=c.project(a.x,a.y,a.z??.24);
          if(a.id&&a.group!=='park'&&!a.moving)buildings++;
          // The text sits 31px above the pin and the box center is 12px below the text.
          drift=Math.max(drift,Math.hypot(u+(a.leader??0)-p.x,v-p.y-(a.id||a.destination||a.stop?19:0)));
          // Independently sample the whole baseline and its halo, including
          // rotated type. A clear centre alone doesn't prove the text fits.
          const w=p.w-(a.role===0?10:6),h=p.size*.57+1;
          for(let dx=-w;dx<=w;dx+=3)for(const dy of [-h,0,h]){
            const x=p.x+p.c*dx-p.s*dy,y=p.y+p.s*dx+p.c*dy;
            if(controls.some(b=>x>=b.left&&x<=b.right&&y>=b.top&&y<=b.bottom))covered++;
          }
          if(p.alpha<=.5)continue;
          // A long street may be legitimately repeated on a tall screen.
          const nearby=previous.find(q=>q.text===p.text&&Math.hypot(q.x-p.x,q.y-p.y)<p.repeat*.8);
          if(nearby&&nearby.key!==p.key)swaps++;
          if(nearby?.key===p.key&&Math.cos(nearby.angle-p.angle)<0)flips++;
          current.push({text:p.text,key:p.key,x:p.x,y:p.y,angle:p.angle});
        }
        peak=Math.max(peak,buildings);
        const reference=current.find(p=>p.text===expected);
        if(close&&reference?.key!==focus?.key)lost++;
        previous=current;
        return changing;
      };
      const start={center:map.getCenter().toArray(),zoom:map.getZoom(),pitch:map.getPitch(),bearing:map.getBearing()};
      const away={center:[start.center[0]+.00065,start.center[1]+.00045],zoom:start.zoom+.17,bearing:start.bearing+1.5};
      const move=async(end,duration)=>{
        const done=new Promise(resolve=>map.once('moveend',resolve));
        map.easeTo({...end,duration,essential:true});
        await done;
      };
      for(const end of [away,start,away,start])await move(end,430);
      await t.whenIdle();
      const end=names().map(p=>p.text);
      // Cross several tile levels, the onset of ordinary model labels,
      // and the angle where a near-vertical road changes reading order.
      close=false;
      const [lon,lat]=start.center;
      await move({center:[lon+.00095,lat+.0015],zoom:17,pitch:55,bearing:35},1300);
      await move({center:[lon-.00055,lat-.00065],zoom:15.25,pitch:46,bearing:20},1050);
      await move(start,900);
      await t.whenIdle();
      L.fade=fade;
      return {peak,frames,draws,drift,covered,swaps,flips,lost,first:first.map(p=>p.text),
        roads:first.filter(p=>p.anchor.role===0).length,models:first.filter(p=>p.anchor.id).length,
        end,errors:t.getStats().errors};
    },expected);
    const {frames,draws,drift,covered,swaps,flips,lost}=result;
    console.log(family,name,{frames,draws,drift,covered,swaps,flips,lost});
    assert.ok(result.first.includes(expected)&&result.end.includes(expected),expected);
    assert.ok(result.frames>10&&result.draws>50);
    assert.ok(result.peak<=5);
    assert.ok(result.drift<.01,'captions must follow their world anchors');
    assert.equal(result.covered,0);
    assert.equal(result.swaps,0);
    assert.equal(result.flips,0);
    assert.equal(result.lost,0,'the reference stays on its original anchor through a reversal');
    assert.equal(result.errors,0);
    if(name==='Midtown'){
      assert.ok(result.models<=3&&result.roads>result.models);
      assert.equal(await page.locator('#place').inputValue(),'');
    }
  }
  assert.deepEqual(errors,[]);
  await page.close();
});
