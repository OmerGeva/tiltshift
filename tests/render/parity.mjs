// Compare the image of two builds, pixel by pixel, over a set of views.
//   node tests/render/parity.mjs /path/to/before/dist dist
// Compare a build with itself first to see what the machine alone changes.
import {mkdir,writeFile} from 'node:fs/promises';
import {join} from 'node:path';
import {scenes,sizes,open} from './scenes.mjs';

const env=process.env,[before,after]=process.argv.slice(2);
if(!after)throw Error('Usage: parity.mjs BEFORE_DIST AFTER_DIST');
const wanted=env.SCENES?.split(',')??Object.keys(scenes),screens=env.SCREENS?.split(',')??Object.keys(sizes);
const turns=(env.TURNS??'0,95,215').split(',').map(Number);
const {browser,urls,view,close}=await open([before,after],env.RENDERER);
const blank=await browser.newPage();
const compare=([a,b])=>blank.evaluate(async images=>{
  const [p,q]=await Promise.all(images.map(async data=>{
    const image=new Image();image.src='data:image/png;base64,'+data;await image.decode();
    const c=new OffscreenCanvas(image.width,image.height),g=c.getContext('2d',{willReadFrequently:true});
    g.drawImage(image,0,0);
    return g.getImageData(0,0,c.width,c.height);
  }));
  let changed=0,visible=0,most=0,square=0;
  const heat=new ImageData(p.width,p.height);
  for(let i=0;i<p.data.length;i+=4){
    let d=0;
    for(let j=0;j<3;j++){const e=Math.abs(p.data[i+j]-q.data[i+j]);d=Math.max(d,e);square+=e*e;}
    if(d)changed++;
    if(d>8)visible++;
    most=Math.max(most,d);
    const v=255-Math.min(255,d*8);
    heat.data.set([v,v,v,255],i);
  }
  const c=document.createElement('canvas');c.width=p.width;c.height=p.height;c.getContext('2d').putImageData(heat,0,0);
  const pixels=p.width*p.height;
  return {changed:changed/pixels,visible:visible/pixels,most,
    psnr:square?10*Math.log10(255**2*3*pixels/square):Infinity,heat:c.toDataURL().split(',')[1]};
},[a,b].map(x=>x.toString('base64')));

if(env.OUT)await mkdir(env.OUT,{recursive:true});
const rows=[];
for(const screen of screens)for(const scene of wanted){
  const pages=[];
  for(const url of urls)pages.push(await view(url,screen,scene));
  for(const turn of turns){
    const shots=[];
    for(const page of pages){
      await page.bringToFront();
      await page.evaluate(async turn=>{
        map.tiltshift.setLabels(false);
        map.jumpTo({bearing:(window.start??=map.getBearing())+turn});await map.tiltshift.whenIdle();
        // Tiles that arrive on the way fade in. Look again when all is still.
        await new Promise(r=>setTimeout(r,600));
        map.jumpTo({bearing:window.start+turn+.02});await map.tiltshift.whenIdle();
        await new Promise(r=>setTimeout(r,250));
      },turn);
      shots.push(await page.locator('canvas.maplibregl-canvas').screenshot());
    }
    const {heat,...r}=await compare(shots);
    rows.push({screen,scene,turn,...r});
    console.log(screen.padEnd(8),scene.padEnd(8),String(turn).padStart(3),'changed',(r.changed*100).toFixed(3)+'%',
      'over 8/255',(r.visible*100).toFixed(4)+'%','most',r.most,'psnr',r.psnr.toFixed(1));
    if(env.OUT&&r.changed){
      const name=join(env.OUT,[screen,scene,turn].join('-'));
      await Promise.all([writeFile(name+'-before.png',shots[0]),writeFile(name+'-after.png',shots[1]),
        writeFile(name+'-diff.png',Buffer.from(heat,'base64'))]);
    }
  }
  for(const p of pages)await p.close();
}
const worst=rows.reduce((a,b)=>a.psnr<b.psnr?a:b);
console.log('worst',JSON.stringify(worst));
await close();
