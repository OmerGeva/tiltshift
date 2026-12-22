// Render the landing page's example object, one step of its recipe at a time.
// PYTHON=.venv/bin/python CHANNEL=chrome node tests/website/make.mjs
// The object is a throwaway. It goes through the real modeling tool, then its
// folder is removed again.
import {spawnSync} from 'node:child_process';
import {existsSync} from 'node:fs';
import {mkdir,readFile,rm,writeFile} from 'node:fs/promises';
import {session} from '../engine.mjs';
import {server} from '../../scripts/serve.mjs';

const id='harbor-light-sample',folder='cities/new-york/landmarks/'+id;
if(existsSync(folder))throw Error(folder+' already exists');
const recipe=await readFile('site/home/make/model.py','utf8');
const [head,...parts]=recipe.split(/\n(?=    # )/);
const run=(...args)=>{
  const r=spawnSync('node',['scripts/model.mjs',...args],{encoding:'utf8'});
  if(r.status)throw Error(r.stdout+r.stderr);
  return r.stdout.trim();
};
const overlay='.cache/models/new-york/'+id;
try{
  console.log(run('new','new-york',id,'Harbor Light','-74.0139','40.7409','--invented'));
  await session(async browser=>{
    for(let step=1;step<=parts.length;step++){
      await writeFile(folder+'/model.py',[head,...parts.slice(0,step)].join('\n'));
      console.log(run('check','new-york',id));
      const service=server({overlay});
      await new Promise(r=>service.listen(0,'127.0.0.1',r));
      const page=await browser.newPage({viewport:{width:760,height:760}});
      page.on('pageerror',e=>{throw e});
      await page.goto(`http://127.0.0.1:${service.address().port}/render.html?city=new-york&place=${id}&scale=1.5&locked`);
      await page.waitForFunction(()=>window.map?.city);
      for(const theme of ['day','night']){
        await page.evaluate(async theme=>{map.setTheme(theme,{duration:0});await map.whenIdle();},theme);
        await page.addStyleTag({content:'main a,main div>div:last-child{visibility:hidden}'});
        const png=(await page.screenshot()).toString('base64');
        const webp=await page.evaluate(async png=>{
          const image=new Image();image.src='data:image/png;base64,'+png;await image.decode();
          const c=document.createElement('canvas');c.width=image.width;c.height=image.height;
          c.getContext('2d').drawImage(image,0,0);
          return c.toDataURL('image/webp',.82).split(',')[1];
        },png);
        await writeFile(`site/home/make/${step}-${theme}.webp`,Buffer.from(webp,'base64'));
      }
      await page.close();service.close();service.closeAllConnections();
    }
  });
}finally{
  await rm(folder,{recursive:true,force:true});
  await rm(overlay,{recursive:true,force:true});
}
