// Compare presentation cadence during a real pan, with ordinary repaint scheduling.
// CHANNEL=chrome RENDERER=webgpu node tests/render/cadence.mjs BEFORE_DIST [AFTER_DIST]
import {writeFile} from 'node:fs/promises';
import {once} from 'node:events';
import {open,scenes,sizes} from './scenes.mjs';
import {feedback} from './feedback.mjs';

Object.assign(scenes,{
  midtownWide:['day','-73.981,40.7546,15.1,61,-10'],
  grand:['day','-73.975,40.753,16.2,56,-28'],
  union:['day','-122.4073,37.7877,16.2,56,-28'],
  queens:['day','-73.9256,40.7477,16.6,49,-44']
});
const {env}=process,builds=process.argv.slice(2);
if(!builds.length||builds.length>2)throw Error('Usage: cadence.mjs BEFORE_DIST [AFTER_DIST]');
const screens=(env.SCREENS||'desktop').split(','),wanted=(env.SCENES||'midtownWide,grand,union').split(',');
const renderer=env.RENDERER||'webgl2',rounds=Number(env.ROUNDS||4),rates=(env.CPU||'1').split(',').map(Number);
if(!Number.isInteger(rounds)||rounds<1||rates.some(n=>!Number.isFinite(n)||n<1))throw Error('Check ROUNDS and CPU');
if(wanted.some(k=>!Object.hasOwn(scenes,k))||screens.some(k=>!Object.hasOwn(sizes,k)))throw Error('Unknown scene or screen');

async function pan({forward,warm}){
  const layer=map.tiltshift;
  if(!window.panTest){
    const center=map.getCenter(),bearing=map.getBearing(),pitch=map.getPitch(),zoom=map.getZoom();
    const state=window.panTest={from:{center,bearing,pitch,zoom},errors:[],
      to:{center:[center.lng+.0024,center.lat+.0008],bearing:bearing+32,pitch:pitch-3,zoom:zoom+.2}};
    layer.device?.addEventListener('uncapturederror',e=>state.errors.push(e.error.message));
    const render=map._render;
    map._render=function(...args){
      const before=layer.frames,t=performance.now();
      const value=render.apply(this,args);
      const ms=performance.now()-t;
      if(state.frames&&layer.frames!==before){
        const s=layer.getStats();
        state.frames.push([t-state.start,ms,s.triangles,s.drawCalls,s.renderScale,s.pending]);
      }
      return value;
    };
  }
  const state=window.panTest;
  await layer.whenIdle();
  await new Promise(done=>requestAnimationFrame(()=>requestAnimationFrame(done)));
  state.frames=[];
  state.start=performance.mark('pan-start').startTime;
  await new Promise(done=>{
    map.once('moveend',done);
    map.easeTo({...(forward?state.to:state.from),duration:warm?1200:3200,easing:t=>t,essential:true});
  });
  const end=performance.mark('pan-end').startTime;
  const frames=state.frames.filter(([at])=>at>=100&&at<end-state.start-100);
  state.frames=undefined;
  await layer.whenIdle();
  const final=layer.getStats();
  if(final.errors||final.pending||state.errors.length||frames.length<5||!frames.some(f=>f[2]>1))
    throw Error(JSON.stringify({final,errors:state.errors,frames:frames.length}));
  return {frames,settle:performance.now()-end,final};
}

const {browser,urls,view,close}=await open(builds,renderer);
const report={browser:browser.version(),renderer,builds,results:[]};
const quantile=(a,k)=>a.slice().sort((x,y)=>x-y)[Math.ceil(k*a.length)-1];
const names=new Set(['pan-start','pan-end','AnimationFrame::Presentation','PipelineReporter']);
const categories='benchmark,cc,viz,blink.user_timing,disabled-by-default-devtools.timeline.frame,devtools.timeline';
async function measure(page,forward){
  const cdp=await browser.newBrowserCDPSession(),events=[];
  cdp.on('Tracing.dataCollected',({value})=>{
    for(const e of value)if(names.has(e.name)&&e.ph!=='e')events.push(e);
  });
  try{
    await cdp.send('Tracing.start',{categories,transferMode:'ReportEvents'});
    const sample=await page.evaluate(pan,{forward});
    await page.waitForTimeout(220);
    const done=once(cdp,'Tracing.tracingComplete',{signal:AbortSignal.timeout(30000)});
    await cdp.send('Tracing.end');
    await done;
    const shown=feedback(events),work=sample.frames.map(f=>f[1]);
    return {...sample,...shown,drawn:work.length,ms:(shown.duration-.2)*1000/work.length,
      cpu:quantile(work,.5),cpu95:quantile(work,.95),p95:quantile(shown.gaps,.95),
      scales:[...new Set(sample.frames.map(f=>f[4]))]};
  }finally{await cdp.detach();}
}

try{
  for(const screen of screens)for(const scene of wanted){
    const pages=[],clients=[];
    try{
      for(const url of urls){
        const page=await view(url,screen,scene);
        pages.push(page);
        clients.push(await page.context().newCDPSession(page));
        for(const forward of [true,false])await page.evaluate(pan,{forward,warm:true});
      }
      for(const slowdown of rates){
        for(const client of clients)await client.send('Emulation.setCPUThrottlingRate',{rate:slowdown});
        for(let trial=0;trial<rounds;trial++){
          // AB, BA, BA, AB balances both directions of the camera move.
          const order=pages.map((_,i)=>i);
          if(trial%4===1||trial%4===2)order.reverse();
          for(const candidate of order){
            await pages[candidate].bringToFront();
            const row={screen,scene,slowdown,trial,candidate,...await measure(pages[candidate],trial%2===0)};
            report.results.push(row);
            const {fps,completeFPS,p95,late,cpu,cpu95}=row;
            console.log(scene,screen,slowdown,trial,candidate,JSON.stringify({fps,completeFPS,p95,late,cpu,cpu95}));
            if(env.OUT)await writeFile(env.OUT,JSON.stringify(report)+'\n');
          }
        }
      }
    }finally{for(const page of pages)await page.close();}
  }
}finally{await close();}
