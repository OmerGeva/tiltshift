// Use the rendered trip geometry as an independent check of label clearance.
import assert from 'node:assert/strict';
import {session,watch} from '../engine.mjs';

await session(async(browser,origin,family)=>{
  const page=await browser.newPage({viewport:{width:390,height:844},deviceScaleFactor:3,isMobile:true,hasTouch:true});
  const errors=watch(page);
  await page.goto(origin+'/navigation?local&from=124');
  await page.waitForFunction(()=>window.trip&&document.body.classList.contains('interactive'));
  async function check(label,expected){
    const data=await page.evaluate(async()=>{
      const layer=map.tiltshift;
      await layer.whenIdle();
      const c=layer.camera,{origin,scale}=c.city;
      const pixels=d=>{
        const [lng,lat]=trip.at(d);
        return c.project((lng-origin[0])*scale[0],(lat-origin[1])*scale[1],.24);
      };
      const names=[...layer.labels.active.values()].filter(p=>p.alpha>.01);
      const clip=[];
      const controls=[...document.querySelectorAll('section,nav,.back,#recenter,.maplibregl-ctrl-attrib')]
        .map(e=>e.getBoundingClientRect()).filter(r=>r.width&&r.height);
      for(const p of names){
        const contains=([x,y],pad)=>Math.abs((x-p.x)*p.c+(y-p.y)*p.s)<p.w+pad&&
          Math.abs((y-p.y)*p.c-(x-p.x)*p.s)<p.h+pad;
        if(contains(pixels(trip.position),15))clip.push(p.text+' over pointer');
        for(let m=0;m<=trip.length;m+=2)if(contains(pixels(m),5)){
          clip.push(p.text+' over route');break;
        }
        if(p.anchor.guide&&controls.some(r=>p.x+p.w>r.left&&p.x-p.w<r.right&&p.y+p.h>r.top&&p.y-p.h<r.bottom))
          clip.push(p.text+' under control');
      }
      return {clip,labels:names.filter(p=>p.alpha>.5).map(p=>p.text),errors:layer.getStats().errors};
    });
    console.log(family,label,data.labels.join(', '));
    assert.deepEqual(data.clip,[],label);
    assert.equal(data.errors,0);
    for(const text of expected)assert.equal(data.labels.filter(n=>n===text).length,1,label+' '+text);
  }
  const turn=['5th Ave','E 22nd St'];
  await check('approach',turn);
  await page.locator('#overview').click();
  await page.waitForFunction(()=>trip.mode==='overview'&&!trip.transitioning);
  await check('overview',[...turn,'Destination']);
  await page.setViewportSize({width:844,height:390});
  await page.waitForFunction(()=>map.tiltshift.camera?.width===844);
  await check('landscape overview',[...turn,'Destination']);
  await page.locator('#recenter').click();
  await page.waitForFunction(()=>trip.mode==='follow'&&!trip.transitioning);
  await check('landscape approach',turn);
  await page.setViewportSize({width:390,height:844});
  await page.waitForFunction(()=>map.tiltshift.camera?.width===390);
  await page.locator('#theme').click();
  for(const d of [45,10,0,-20,-115]){
    await page.evaluate(d=>trip.seek(trip.junction-d),d);
    await check('night '+d,['E 22nd St']);
  }
  await page.evaluate(()=>trip.seek(trip.length));
  await check('arrival',['Destination','E 22nd St']);
  await page.evaluate(()=>trip.seek(trip.junction-124));
  await check('rewind',turn);
  assert.deepEqual(errors,[]);
  await page.close();
});
