// Render the buildings under "Add your own building", one step at a time, and
// write the code shown beside them.
// PYTHON=.venv/bin/python CHANNEL=chrome node tests/website/make.mjs [ID ...]
// The code on the page is cut from the recipe that draws the building, so a
// recipe edit that breaks a quote stops this script. SKIP_SHOTS=1 only
// refreshes the code.
import {spawnSync} from 'node:child_process';
import {existsSync} from 'node:fs';
import {mkdir,readFile,rm,writeFile} from 'node:fs/promises';
import {resolve} from 'node:path';

// show: the lines on the page, as [first, last] or one line. draw: further
// lines whose surfaces belong to the step. open and trees: see make.py.
const examples=[
  {id:'harbor-light',name:'Lighthouse',alt:'lighthouse',sample:true,steps:[
    {title:'Pier',show:['m.column(0, 0, 0, 13']},
    {title:'Tower',show:[['for i in range(5)','ceramic(color), 28']]},
    {title:'Lantern',show:[['m.column(0, 0, 28, 4.6','m.dome(']]},
    {title:'Light',show:['m.light(']}]},
  {id:'flatiron',name:'Flatiron',alt:'Flatiron Building',view:{zoom:18.35,altitude:40},steps:[
    {title:'Footprint',show:[['def outline','arc(-6.48'],['m.prism(shape,0,','m.prism(shape,5.2,']]},
    {title:'Walls',show:[['m.prism(shape,14.5','m.prism(shape,70.65']],draw:['m.prism(shape,84.25',['roof=[','m.box(x,y,92.48']]},
    {title:'Windows',show:['for row in range(14)','z=15.33',['wall.panel(mid,z-.12','wall.panel(mid,z,ww,2.6']],
      draw:[['for w in m.walls(roof)','w.row(n,88.26'],['# Rhythmic','wall.panel(mid,84.0']]},
    {title:'Cornice and plaza',show:['m.prism(outline(.62)','plaza(m)']}]},
  {id:'chrysler',name:'Chrysler',alt:'Chrysler Building',open:[[0,0,340,340],[-300,-10,130,130],[-200,130,130,100]],view:{zoom:16.95,altitude:155,pitch:67},steps:[
    {title:'Base',show:[['mass(m,plinth','mass(m,rectangle(X,Y,26.7']],draw:['    base(m)']},
    {title:'Shaft',show:['body=rectangle(X,Y,27.1','m.prism(body,113','m.box(X,Y,204'],draw:['    shaft(m)','eagle(m,w,s)']},
    {title:'Crown',show:[['tiers=[(13.5','(2.77,10.54'],'vault(m,r,h,z,'],draw:[['ring=rectangle(X,Y,20.6','if j in (0,3,5)']]},
    {title:'Spire',show:[['m.lathe(X,Y,[(1.38','m.light(X,Y,318.96']]}]},
  {id:'hearst-tower',name:'Hearst Tower',alt:'Hearst Tower',open:[[0,0,340,340]],view:{zoom:17.7,altitude:88,pitch:65},steps:[
    {title:'Stone base',show:[['arcade(m, SITE','pier=1.12']],draw:[['for w in m.walls(SITE)','m.prism(rectangle(-2,-.4,38']]},
    {title:'Folded glass',show:['wide = rectangle',['z,top = 37+k','m.sides(a,z,b']],draw:['m.cap(b,182']},
    {title:'Steel diamonds',show:[['for j in range(count)','.65,steel,4)']],draw:[['m.edge(a,z,.39','ribbon(m,a,b']]},
    {title:'Roof',show:[['m.edge(b,181.7','mechanical(m,x']]}]},
  {id:'oculus',name:'Oculus',alt:'Oculus',steps:[
    {title:'Hall',show:['points=profile(u,s)',['m.quad(last[j]','(SKY,WHITE']]},
    {title:'Steel ribs',show:[['tip=(x*1.114','main=along'],'path=[start','m.quad(left[j]'],
      draw:[['fx,fy,fz','m.beam(points[-1]'],['m.rail([profile(2*i/n-1,s)[-2]','m.rail([profile(2*i/n-1,s)[-1]']]},
    {title:'Doors and lights',show:[['m.box(53.49*s','m.box(54.28*s'],'m.light(54*s']}]},
  {id:'perelman',name:'Perelman Center',alt:'Perelman Performing Arts Center',trees:[[0,0,150,150]],view:{zoom:18.55,altitude:17,pitch:62},steps:[
    {title:'Dark plinth',show:['m.box(0,4.13']},
    {title:'Marble cube',show:['m.box(0,0,10.26'],draw:['m.box(0,1,42.58']},
    {title:'Steps',show:[['for i in range(34)','m.box(-5.17']],draw:[['for x in (-18','m.beam((x,-31.61']]},
    {title:'Lights',show:['m.box(0,-14.37','m.box(0,-20.32','for x in (-15,0,15)']}]}
];
const city='new-york',home='site/home/make',only=process.argv.slice(2);

function read(example,text){
  const lines=text.split('\n');
  const find=(start,from=0)=>{
    const wants=s=>start.startsWith(' ')?s===start:s.trimStart().startsWith(start);
    const at=lines.findIndex((s,i)=>i>=from&&wants(s));
    if(at<0)throw Error(`${example.id}: no line starts with ${start}`);
    return at;
  };
  const span=s=>{if(typeof s==='string'){const at=find(s);return [at,at]}const at=find(s[0]);return [at,find(s[1],at)]};
  return example.steps.map(({title,show,draw=[]})=>{
    const shown=show.map(span).sort((a,b)=>a[0]-b[0]),blocks=[];
    for(const [a,b] of shown){
      const last=blocks.at(-1);
      if(last&&!lines.slice(last[1]+1,a).some(s=>s.trim()))last[1]=b;else blocks.push([a,b]);
    }
    // The excerpts of a step keep their indents. A line of dots marks skipped code.
    const parts=blocks.map(([a,b])=>lines.slice(a,b+1));
    const margin=Math.min(...parts.flat().filter(s=>s.trim()).map(s=>s.search(/\S/)));
    const code=parts.map(part=>part.map(s=>s.slice(margin).trimEnd()).join('\n')).join('\n…\n');
    return {title,code,spans:[...shown,...draw.map(span)].map(([a,b])=>[a+1,b+1])};
  });
}

const pages=[],jobs=[];
for(const example of examples){
  const folder=`cities/${city}/landmarks/${example.id}`;
  const recipe=example.sample?`${home}/${example.id}/model.py`:folder+'/model.py';
  const text=await readFile(recipe,'utf8'),steps=read(example,text);
  pages.push({id:example.id,name:example.name,alt:example.alt,sample:example.sample,
    lines:text.trimEnd().split('\n').length,steps:steps.map(({title,code})=>({title,code}))});
  if(!only.length||only.includes(example.id))jobs.push({...example,folder,text,spans:steps.map(s=>s.spans)});
}
await writeFile(home+'/examples.json',JSON.stringify(pages,null,1)+'\n');
if(process.env.SKIP_SHOTS)process.exit();

const {session}=await import('../engine.mjs'),{server}=await import('../../scripts/serve.mjs');
const python=process.env.PYTHON||(existsSync('.venv/bin/python')?'.venv/bin/python':'python3');
const run=(command,args,input)=>{
  const r=spawnSync(command,args,{encoding:'utf8',input});
  if(r.status)throw Error(r.stdout+r.stderr);
  console.log(r.stdout.trim());
};
async function render(browser,job){
  const cache=resolve('.cache/make',job.id);
  await rm(cache,{recursive:true,force:true});
  // The lighthouse stands nowhere, so it gets a folder only while it compiles.
  if(job.sample&&existsSync(job.folder))throw Error(job.folder+' already exists');
  try{
    if(job.sample){
      run('node',['scripts/model.mjs','new',city,job.id,'Harbor Light','-74.0139','40.7409','--invented']);
      await writeFile(job.folder+'/model.py',job.text);
    }
    run(python,['tests/website/make.py'],JSON.stringify({city,id:job.id,out:cache,steps:job.spans,open:job.open,trees:job.trees}));
  }finally{if(job.sample)await rm(job.folder,{recursive:true,force:true})}
  await mkdir(`${home}/${job.id}`,{recursive:true});
  for(let step=1;step<=job.steps.length;step++){
    const service=server({overlay:`${cache}/${step}`});
    await new Promise(r=>service.listen(0,'127.0.0.1',r));
    const page=await browser.newPage({viewport:{width:760,height:760}});
    page.on('pageerror',e=>{throw e});
    await page.goto(`http://127.0.0.1:${service.address().port}/render.html?city=${city}&place=${job.id}&scale=1.5&locked`);
    await page.waitForFunction(()=>window.map?.city);
    await page.addStyleTag({content:'main a,main div>div:last-child{visibility:hidden}'});
    for(const theme of ['day','night']){
      await page.evaluate(async({theme,id,view})=>{
        map.setTheme(theme,{duration:0});map.jumpTo({...map.viewFor(id),...view});await map.whenIdle();
      },{theme,id:job.id,view:job.view});
      const png=(await page.screenshot()).toString('base64');
      const save=async(name,size,quality)=>writeFile(`${home}/${job.id}/${name}.webp`,Buffer.from(await page.evaluate(async({png,size,quality})=>{
        const image=new Image();image.src='data:image/png;base64,'+png;await image.decode();
        const c=document.createElement('canvas');c.width=c.height=size;
        const g=c.getContext('2d');g.imageSmoothingQuality='high';g.drawImage(image,0,0,size,size);
        return c.toDataURL('image/webp',quality).split(',')[1];
      },{png,size,quality}),'base64'));
      await save(`${step}-${theme}`,1140,.8);
      if(step===job.steps.length)await save(theme,360,.8);
    }
    await page.close();service.close();service.closeAllConnections();
  }
}
await session(async browser=>{
  const worker=async()=>{for(let job;job=jobs.shift();)await render(browser,job)};
  await Promise.all([worker(),worker(),worker()]);
});
