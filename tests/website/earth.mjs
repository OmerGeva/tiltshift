// Stitch the shipped relief tiles into the planet used by the landing page.
// CHANNEL=chrome node tests/website/earth.mjs, after npm run build.
import {writeFile} from 'node:fs/promises';
import {session} from '../engine.mjs';

// Zoom 3 Web Mercator pixels. The Pacific side never faces the hero.
export const crop={x:64,y:560,width:2688,height:2064};
await session(async(browser,origin)=>{
  await Promise.all(['day','night'].map(async theme=>{
    const page=await browser.newPage();
    await page.goto(origin+'/mark.svg');
    const webp=await page.evaluate(async({theme,crop})=>{
      const c=new OffscreenCanvas(crop.width,crop.height),g=c.getContext('2d');
      const jobs=[];
      for(let x=0;x<8;x++)for(let y=0;y<8;y++)jobs.push((async()=>{
        const r=await fetch(`/tiles/earth/${theme}/3/${x}/${y}.webp`);
        if(!r.ok)throw Error('Missing relief '+[theme,x,y]);
        // The globe can ship two device pixels per map pixel. Keep the
        // logical footprint fixed so overlapping tiles cannot race.
        const image=await createImageBitmap(await r.blob());
        g.drawImage(image,x*512-crop.x,y*512-crop.y,512,512);
        image.close();
      })());
      await Promise.all(jobs);
      // The planet starts from half the size in each direction.
      const small=new OffscreenCanvas(crop.width/2,crop.height/2),half=small.getContext('2d');
      half.imageSmoothingQuality='high';
      half.drawImage(c,0,0,small.width,small.height);
      return Promise.all([[c,.8],[small,.75]].map(async([canvas,quality])=>{
        const b=new Uint8Array(await (await canvas.convertToBlob({type:'image/webp',quality})).arrayBuffer());
        let s='';for(let i=0;i<b.length;i+=8192)s+=String.fromCharCode(...b.subarray(i,i+8192));
        return btoa(s);
      }));
    },{theme,crop});
    for(const [i,size] of ['','-small'].entries()){
      const data=Buffer.from(webp[i],'base64');
      await writeFile(`site/home/earth-${theme}${size}.webp`,data);
      console.log('earth',theme+size,data.length);
    }
  }));
});
