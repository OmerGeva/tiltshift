// Smoke-test the *geometry* at each authored view. An HTTP 200 or a valid
// WebGL buffer won't tell us that a different building fills the whole shot.
// Count line-of-sight hits with labels off, and optionally save contact frames.
import {mkdir} from 'node:fs/promises';
import {session,watch} from './engine.mjs';

const sizes={phone:[390,844], desktop:[1200,760], narrow:[320,568], wide:[1600,800], tablet:[820,1120]};
const failures=[];
const output=process.env.FRAMES;
if(output)await mkdir(output,{recursive:true});
await session(async(browser,origin)=>{
  for (const size of (process.env.VIEW||'phone,desktop').split(',')){
    const [width,height]=sizes[size];
    const page=await browser.newPage({viewport:{width,height}});
    const errors=watch(page);
    const cities=(process.env.CITIES||'new-york,boston,san-francisco,austin').split(',');
    await page.goto((process.env.ORIGIN||origin)+'/render.html?city='+cities[0]+'&quality='+(process.env.QUALITY||'auto'));
    await page.waitForFunction(()=>window.map?.city);
    for (const city of cities) {
      const places=await page.evaluate(async city=>{
        const m=await window.map.ready;
        if(m.city!==city)await m.setCity(city);
        return m.landmarks.map(l=>[l.id,l.group]);
      },city);
      for(const [id,group] of places){
        if(process.env.PLACE&&!process.env.PLACE.split(',').includes(id)) continue;
        const stats=await page.evaluate(async id=>{
          const m=window.map;
          m.show(id,{duration:0});
          const {errors}=await m.whenIdle();
          let hits=0,central=0;
          const span=Math.min(innerWidth,innerHeight)/23;
          // The central square is present on a tablet and on a phone.
          for(let dx=-10;dx<=10;dx++) for(let dy=-10;dy<=10;dy++) {
            const name=m.landmarkAt([innerWidth/2+dx*span,innerHeight/2+dy*span])?.id;
            if(name!==id)continue;
            hits++;
            if(Math.abs(dx)<=4&&Math.abs(dy)<=4)central++;
          }
          return {hits,central,errors};
        },id);
        const tag=[city,id,size].join('/');
        console.log(tag,stats.hits,stats.central);
        if(stats.errors||stats.hits===0||(!['detail','park','bridge'].includes(group)&&!stats.central))
          failures.push({tag,...stats});
        if(output) await page.screenshot({path:output+'/'+city+'-'+id+'-'+size+'.png'});
      }
    }
    failures.push(...errors);
    await page.close();
  }
});
if (failures.length) {
  console.error('Review these views',failures);
  process.exitCode=1;
}
