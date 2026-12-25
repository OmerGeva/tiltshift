/** A contributor can render one object in place without a survey rebuild. */
import {spawnSync} from 'node:child_process';
import {existsSync} from 'node:fs';
import {mkdir,readFile,rm} from 'node:fs/promises';
import {resolve} from 'node:path';
import {server} from './serve.mjs';

const [action,city,id,...args]=process.argv.slice(2);
if(action==='pr'){
  try{await (await import('./model-pr.mjs')).openModelPR(process.argv.slice(3))}
  catch(error){console.error(error.message);process.exitCode=1}
  process.exit(process.exitCode||0);
}
const query=action==='lookup'||action==='sources';
if(!query&&(!['new','check','preview','shots','cite','add'].includes(action)||!city||!id)){
  console.log('npm run model -- new CITY ID "Name" LONGITUDE LATITUDE [--moving] [--invented]\n'+
              'npm run model -- cite CITY ID DATASET "Record ID" "Use"\n'+
              'npm run model -- sources [--release] [--preview URL]\n'+
              'npm run model -- lookup CITY TILE_X TILE_Y ORDINAL\n'+
              'npm run model -- check|preview|shots CITY ID\n'+
              'npm run model -- pr [--dry-run]    open or update the model PR with light and dark screenshots\n'+
              'npm run model -- add CITY ID    put it in the local tiles, ready to publish');
  process.exit(action==='--help'?0:1);
}
if(!query&&![city,id].every(s=>/^[a-z0-9]+(?:-[a-z0-9]+)*$/.test(s)))throw Error('Use lowercase identifiers with dashes');
const venv=process.platform==='win32'?'.venv/Scripts/python.exe':'.venv/bin/python';
const python=process.env.PYTHON||(existsSync(venv)?venv:'python3');
const tiles=resolve(process.env.TILTSHIFT_OUT||'tiles');
const overlay=resolve('.cache','models',city||'',id||'');
const build=query||['new','cite','add'].includes(action)?process.argv.slice(2):['check',city,id,'--out',overlay];
const task=spawnSync(python,['compiler/object_cli.py',...build],{stdio:'inherit'});
if(task.error)throw task.error;
if(task.status!==0)process.exit(task.status||1);
// A building on its own lot also has to fit the live map around it.
const place=resolve(process.env.TILTSHIFT_PROJECT||'.','cities',city||'','landmarks',id||'','lot.json');
const lot=!query&&existsSync(place)?JSON.parse(await readFile(place,'utf8')):undefined;
if(lot&&['check','shots'].includes(action))await (await import('./lot.mjs')).check(lot);
if(action!=='shots'&&action!=='preview')process.exit(0);

if(!existsSync(resolve(process.env.TILTSHIFT_REVIEW_SITE||'dist','render.html')))await import('./build.mjs');
const data=JSON.parse(await readFile(resolve(overlay,city,'city.json'),'utf8'));
const entry=data.landmarks.find(m=>m.id===id);
const service=server({tiles,overlay});
await new Promise((done,fail)=>service.once('error',fail).listen(0,'127.0.0.1',done));
const url='http://127.0.0.1:'+service.address().port+'/render.html?city='+city+'&place='+id;
if(action==='preview'){
  console.log(url+(entry.motion?'&play':''));
  console.log(url+'&theme=night'+(entry.motion?'&play':''));
  console.log('Run the check command again after edits, then reload. Press Ctrl-C to finish.');
}else{
  let browser;
  try{
    const library=await import('playwright');
    const engine=process.env.BROWSER||'chromium';
    browser=await library[engine].launch({channel:process.env.CHANNEL||undefined});
    const page=await browser.newPage({viewport:{width:960,height:640}});
    const errors=[];
    page.on('pageerror',error=>errors.push(error.message));
    page.on('response',r=>{if(r.status()>=400)errors.push(r.url())});
    await page.goto(url);
    await page.waitForFunction(()=>window.map?.ready);
    await page.evaluate(async()=>{await map.ready;await map.whenIdle()});
    const path=resolve(overlay,'shots');
    await mkdir(path,{recursive:true});
    await rm(resolve(path,'pair.sha256'),{force:true});
    for(const [name,theme,turn,zoom,t] of [['day','day',0,0,0],['night','night',0,0,0],
      ['reverse','day',180,0,.5],['wide','night',40,-2.65,1]]){
      const result=await page.evaluate(async({theme,id,turn,zoom,t})=>{
        const p=map.landmarks.find(x=>x.id===id);
        if(p.motion)map.setTime(p.motion[0][0]+(p.motion.at(-1)[0]-p.motion[0][0])*t);
        const v=map.viewFor(id);
        map.setTheme(theme,{duration:0}).jumpTo({...v,zoom:v.zoom+zoom,bearing:v.bearing+turn});
        const stats=await map.whenIdle();
        return {errors:stats.errors,gl:map.canvas.getContext('webgl2').getError()};
      },{theme,id,turn,zoom,t});
      if(result.errors||result.gl||errors.length)throw Error(JSON.stringify({result,errors}));
      await page.screenshot({path:resolve(path,name+'.png')});
    }
    console.log('Day, night, reverse and wide views in '+path);
    if(lot){
      await (await import('./lot.mjs')).shots(page,service,lot,path);
      if(errors.length)throw Error(errors.join('\n'));
      console.log('Four views on the live map in '+path+'/lot-*.png');
    }
    await (await import('./model-review.mjs')).recordShots(city,id,page);
  }finally{
    service.close();service.closeAllConnections();
    await browser?.close();
  }
}
