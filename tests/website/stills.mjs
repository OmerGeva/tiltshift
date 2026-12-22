// Render the landing page stills from the shipped city files.
// CHANNEL=chrome node tests/website/stills.mjs, after npm run build.
import {mkdir,writeFile} from 'node:fs/promises';
import {session,watch} from '../engine.mjs';

const shots=[['new-york','chrysler',700,1312],['new-york','empire-state',700,1312],
  ['new-york','oculus',940,640],['boston','fenway-park',940,640]];
await mkdir('site/home/stills',{recursive:true});
await session(async(browser,origin)=>{
  await Promise.all(shots.map(async([city,place,width,height])=>{
    const page=await browser.newPage({viewport:{width,height}});
    const errors=watch(page);
    await page.goto(`${origin}/render.html?city=${city}&place=${place}&scale=1.5&locked`);
    await page.waitForFunction(()=>window.map?.city);
    for(const theme of ['day','night']){
      await page.evaluate(async theme=>{map.setTheme(theme,{duration:0});await map.whenIdle();},theme);
      // Credits appear in the page footer. Leave them out of the pictures.
      await page.addStyleTag({content:'main a,main div>div:last-child{visibility:hidden}'});
      const png=(await page.screenshot()).toString('base64');
      const webp=await page.evaluate(async png=>{
        const image=new Image();image.src='data:image/png;base64,'+png;await image.decode();
        const c=document.createElement('canvas');c.width=image.width;c.height=image.height;
        c.getContext('2d').drawImage(image,0,0);
        return c.toDataURL('image/webp',.84).split(',')[1];
      },png);
      const data=Buffer.from(webp,'base64');
      await writeFile(`site/home/stills/${place}-${theme}.webp`,data);
      console.log(place,theme,data.length);
    }
    if(errors.length)throw Error(place+' '+errors.join('\n'));
    await page.close();
  }));
});
