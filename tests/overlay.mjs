// Check screen projection of a real MapLibre line and DOM marker on the
// same sloping street before, during and after the turn.
import {strict as assert} from 'node:assert';
import {session,watch} from './engine.mjs';

await session(async(browser,origin,family)=>{
  const page=await browser.newPage({viewport:{width:390,height:765},deviceScaleFactor:2,isMobile:true,hasTouch:true});
  const errors=watch(page);
  for(const theme of ['night','day']){
    await page.goto((process.env.ORIGIN||origin)+'/navigation.html?from=97&theme='+theme);
    await page.waitForFunction(()=>window.trip&&document.body.classList.contains('ready'));
    const result=await page.evaluate(async()=>{
      const b=map.borough,cv=map.getCanvas(),gl=cv.getContext('webgl2');
      const w=cv.width,h=cv.height;
      const {Marker}=await import('/maplibre-gl.mjs');
      const probe=direction=>{
        const point=trip.at(trip.junction+direction);
        const pin=new Marker({anchor:'center',subpixelPositioning:true}).setLngLat(point).addTo(map);
        const remove=b.anchor(pin);
        return {point,pin,remove};
      };
      const pins=[3,21,30,36,51,60].map(probe);
      const read=(x,y)=>{
        const pixel=new Uint8Array(4);
        gl.readPixels(Math.floor(x*w/innerWidth),h-1-Math.floor(y*h/innerHeight),1,1,gl.RGBA,gl.UNSIGNED_BYTE,pixel);
        return pixel;
      };
      const routeColor=([r,g,b])=>r<70&&g>81&&b>221;
      const trace=fn=>new Promise(resolve=>{map.once('render',()=>resolve(fn()));map.triggerRepaint()});
      const depth=await trace(()=>pins.map(({point,pin})=>{
        const visible=pin.getElement().style.visibility!=='hidden';
        return [visible,routeColor(read(...b.project(point,.19)))];
      }));
      for(const {pin,remove} of pins){remove();pin.remove()}
      const arrow=document.querySelector('.vehicle');
      const samples=[];
      for (let i=124;i>=-195;i-=2){
        trip.seek(trip.junction-i);
        const snap=await trace(()=>{
          const point=trip.at(trip.position);
          const [x,y]=b.project(point,.18);
          const rect=arrow.getBoundingClientRect();
          const delta=Math.hypot(x-rect.x-rect.width/2,y-rect.y-rect.height/2);
          const forward=trip.at(trip.position+6);
          const colors=Array.from(read(...b.project(forward,.19)));
          return {i,delta,hidden:arrow.style.visibility==='hidden',lost:!routeColor(colors),colors};
        });
        samples.push(snap);
      }
      return {depth,samples:samples.length,worst:Math.max(...samples.map(s=>s.delta)),
        hidden:samples.filter(s=>s.hidden).map(s=>s.i),missing:samples.filter(s=>s.lost).map(s=>[s.i,s.colors]),
        glError:gl.getError()};
    });
    console.log(family,theme,JSON.stringify(result).slice(0,720));
    assert.equal(result.glError,0);
    assert.deepEqual(result.depth,[true,false,false,false,true,true].map(v=>[v,v]));
    assert.ok(result.worst<1,'Route marker jumps off its ground point');
    assert.deepEqual(result.hidden,[],'Arrow hidden on open road');
    assert.deepEqual(result.missing,[],'Route missing in front of the arrow');
  }
  assert.deepEqual(errors,[]);
  await page.close();
});
