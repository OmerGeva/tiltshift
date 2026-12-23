// Straddle a real streaming boundary with a subpixel camera movement.
// At a saved camera both versions of the geometry may not be resident,
// so this also covers the transition when the final child arrives.
import {strict as assert} from 'node:assert';
import {session,watch} from './engine.mjs';
import {writeFile} from 'node:fs/promises';

const env=process.env;
await session(async(browser,origin,family)=>{
  const page=await browser.newPage({viewport:{width:900,height:540},deviceScaleFactor:2});
  const errors=watch(page);
  await page.goto((env.ORIGIN||origin)+'/render.html?quality=auto&city=new-york&place=flatiron');
  await page.evaluate(()=>map.ready.then(()=>true));
  const results=[];
  for(const theme of ['night','day']) {
    const report=await page.evaluate(async({theme,capture})=>{
      const m=window.map;
      m.setTheme(theme,{duration:0});
      // A 2 km square containing Midtown. Approach it from the south, and
      // search for the spot where the stream starts to ask for its four
      // children. The distance is a loading decision, so don't repeat it here.
      const city=m.camera.city;
      const center=y=>[city.origin[0]+1024/city.scale[0],city.origin[1]+y/city.scale[1]];
      const view={zoom:15.65,pitch:64,bearing:0,altitude:200};
      const find=(cells,key)=>{
        for(const cell of cells){
          const match=cell.key===key?cell:find(cell.children,key);
          if(match)return match;
        }
      };
      const split=y=>{
        m.jumpTo({...view,center:center(y)});
        m.stream.update(m.camera);
        return !!find(m.stream.cells,'1/0_0')?.children.length;
      };
      let far=-3000,y=1024;
      if(split(far)||!split(y))throw Error('No boundary south of Midtown');
      while(y-far>.02){
        const middle=(far+y)/2;
        if(split(middle))y=middle;else far=middle;
      }
      const snaps=[],frames=[];
      const canvas=m.canvas,ctx=document.createElement('canvas').getContext('2d',{willReadFrequently:true});
      const w=ctx.canvas.width=900,h=ctx.canvas.height=540;
      const render=m.renderer.render.bind(m.renderer);
      let pixels;
      m.renderer.render=f=>{
        const result=render(f);
        if(!m.stream.pending){
          ctx.drawImage(canvas,0,0,w,h);
          pixels=ctx.getImageData(0,0,w,h).data;
        }
        return result;
      };
      for(const step of [-.08,.08,-.08]){
        m.jumpTo({...view,center:center(y+step)});
        const stats=await m.whenIdle();
        if(stats.errors||!pixels)throw Error('Failed to load test region');
        const keys=m.stream.lastCells.map(cell=>cell.key);
        const sums=[];
        for(let j=18;j+56<=h;j+=28)for(let i=2;i+56<=w;i+=28){
          let sum=0;
          for(let l=j;l<j+56;l++)for(let k=i;k<i+56;k++){
            const index=4*(w*l+k);
            sum+=.25*(pixels[index]+2*pixels[index+1]+pixels[index+2]);
          }
          sums.push(sum/(56*56));
        }
        frames.push({sums,coarse:keys.includes('1/0_0'),fine:keys.filter(k=>/^2\/[01]_[01]$/.test(k)).length});
        if(capture)snaps.push(ctx.canvas.toDataURL());
      }
      m.renderer.render=render;
      const delta=(a,b)=>{
        const diff=a.sums.map((x,i)=>Math.abs(b.sums[i]-x)).sort((a,b)=>a-b);
        return {p95:diff[Math.floor(.95*diff.length)],peak:diff.at(-1),mean:diff.reduce((s,t)=>s+t)/diff.length};
      };
      return {snaps,levels:frames.map(({coarse,fine})=>[coarse,fine]),pan:delta(frames[0],frames[1]),back:delta(frames[0],frames[2])};
    },{theme,capture:!!env.CAPTURE});
    for(const [i,s] of report.snaps.entries())await writeFile(env.CAPTURE+'-'+theme+'-'+i+'.png',Buffer.from(s.split(',')[1],'base64'));
    delete report.snaps;
    results.push(report);
    console.log(family,theme,report);
  }
  assert.deepEqual(errors,[]);
  for(const {levels,pan,back} of results){
    assert.ok(levels[0][0]&&levels[1][1]>0&&levels[2][0],'Boundary was not exercised');
    assert.ok(pan.peak<6&&pan.p95<2.1,'A whole block changed brightness on a subpixel pan');
    assert.ok(back.peak<.08,'Lighting changed on returning to the same camera');
  }
});
