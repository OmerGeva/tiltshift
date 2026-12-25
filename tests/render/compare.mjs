// Compare the cost of a frame between two builds on the same camera path.
//   node tests/render/compare.mjs /path/to/before/dist dist
// The display caps the frame rate, so this waits for the GPU after every
// frame and reports milliseconds of work. Both builds draw the same poses in
// short turns, and each pose counts at its fastest, which leaves out most of
// what else the machine is doing. Results describe this GPU only.
import {scenes,sizes,open} from './scenes.mjs';
import {writeFile} from 'node:fs/promises';

const env=process.env,[before,after]=process.argv.slice(2);
if(!before)throw Error('Usage: compare.mjs BEFORE_DIST [AFTER_DIST]');
const builds=[['before',before],...after?[['after',after]]:[]];
const rounds=+(env.ROUNDS||10),frames=+(env.FRAMES||24),renderer=env.RENDERER||'webgl2';
const wanted=env.SCENES?.split(',')??Object.keys(scenes),screens=(env.SCREENS||'phone,desktop').split(',');

const {browser,urls,view,close}=await open(builds.map(([,dir])=>dir),renderer);

const measure=async ({frames,settle})=>{
  const m=map,layer=m.tiltshift,gl=m.getCanvas().getContext('webgl2');
  const device=layer.device,pixel=new Uint8Array(4),wait=()=>device?device.queue.onSubmittedWorkDone():
    gl.readPixels(0,0,1,1,gl.RGBA,gl.UNSIGNED_BYTE,pixel);
  const from=window.from??={center:m.getCenter(),zoom:m.getZoom(),bearing:m.getBearing(),pitch:m.getPitch()};
  const path=i=>({center:[from.center.lng+.0011*Math.sin(i/6),from.center.lat+.0008*Math.sin(i/4)],
    zoom:from.zoom+.12*Math.sin(i/7),bearing:from.bearing+i,pitch:from.pitch});
  // Tiles arrive in any order. Note what each pose shows once it is complete,
  // and draw that later, so that both builds have the same work.
  const renderer=layer.renderer,render=renderer.render;
  if(settle){
    layer.setTime(0);
    await layer.whenIdle();
    const held=window.held=[];
    renderer.render=function(frame){
      // The cache may let go of a tile that a later turn draws again.
      window.shown=frame.batches.map(b=>{b.destroy=()=>{};return [b,b.cover];});
      return render.call(this,frame);
    };
    for(let i=0;i<frames;i++){
      m.jumpTo(path(i));await layer.whenIdle();
      held.push(window.shown);
    }
    delete renderer.render;
    return held.map(list=>list.reduce((n,[b])=>n+b.count/3,0));
  }
  // A held gesture. Names follow the camera instead of being laid out anew.
  const still=m.isMoving,repaint=m.triggerRepaint;
  const out=[],errors=[];
  // A rejected frame takes no time at all, so an error must not pass.
  // The host may have left an old error behind.
  let code=device?0:gl.getError();
  if(device)device.onuncapturederror=e=>errors.push(e.error.message);
  // A second, cached draw can replace the counters while WebGPU finishes.
  // Only the explicit redraw for each pose belongs in this measurement.
  m.isMoving=()=>true;m.triggerRepaint=()=>{};
  try{
    for(let i=-4;i<frames;i++){
      m.jumpTo(path(i));
      const list=window.held[Math.max(0,i)];
      renderer.render=function(frame){
        for(const [b,cover] of list)if(b.cover!==cover)b.cover=cover;
        return render.call(this,{...frame,batches:list.map(([b])=>b)});
      };
      const before=layer.frames;
      const a=performance.now();m.redraw();const b=performance.now();
      const {calls,triangles}=layer;
      await wait();
      const c=performance.now();
      if(layer.frames!==before+1||!(triangles>1&&calls>2))throw Error('Expected one scene draw at pose '+i);
      if(i>=0)out.push([c-a,b-a,calls,triangles]);
    }
  }finally{
    m.isMoving=still;m.triggerRepaint=repaint;delete renderer.render;
  }
  if(device)await device.queue.onSubmittedWorkDone();
  else if(code=gl.getError())errors.push('WebGL error '+code);
  await new Promise(r=>setTimeout(r,30));
  if(errors.length)throw Error(errors.length+' failed frames: '+errors[0]);
  return out;
};
const mean=a=>a.reduce((x,y)=>x+y,0)/a.length;
function summary(runs) {
  const best=runs[0].map((_,i)=>[0,1,2,3].map(j=>Math.min(...runs.map(r=>r[i][j]))));
  const all=runs.flat().map(r=>r[0]).sort((a,b)=>a-b),[ms,cpu,calls,triangles]=[0,1,2,3].map(j=>mean(best.map(r=>r[j])));
  return {ms,slowest:Math.max(...best.map(r=>r[0])),median:all[all.length>>1],p95:all[Math.floor(.95*all.length)],
    cpu,calls:Math.round(calls),triangles:Math.round(triangles)};
}

const report={browser:browser.version(),renderer,frames,rounds,results:[]};
for(const screen of screens)for(const scene of wanted){
  const samples=builds.map(()=>[]),pages=await Promise.all(urls.map(url=>view(url,screen,scene)));
  const scenery=[];
  for(const page of pages){await page.bringToFront();scenery.push(await page.evaluate(measure,{frames,settle:true}));}
  // Tiles off to the side may differ. More than that is another scene.
  const apart=scenery[1]?Math.max(...scenery[0].map((n,i)=>Math.abs(n/scenery[1][i]-1))):0;
  for(let r=0;r<rounds;r++)for(let k=0;k<pages.length;k++){
    const i=r%2?pages.length-1-k:k;
    await pages[i].bringToFront();
    samples[i].push(await pages[i].evaluate(measure,{frames}));
  }
  const best=samples.map(summary);
  const row={screen,scene,apart:+apart.toFixed(3)};
  builds.forEach(([name],i)=>{for(const k in best[i])row[name+' '+k]=+best[i][k].toFixed(2);});
  if(best[1])row.speedup=+(best[0].ms/best[1].ms).toFixed(2);
  report.results.push(row);
  console.log(JSON.stringify(row));
  for(const p of pages)await p.close();
}
const rows=report.results.filter(r=>r.speedup);
if(rows.length)console.log('geometric mean speedup',(report.mean=+Math.exp(rows.reduce((s,r)=>s+Math.log(r.speedup),0)/rows.length).toFixed(2)));
if(env.OUT)await writeFile(env.OUT,JSON.stringify(report,null,2)+'\n');
await close();
