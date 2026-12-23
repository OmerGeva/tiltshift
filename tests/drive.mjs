// Track identical points on the roof through a changing perspective.
// A static screenshot, even a sharp one, won't catch competing roof faces.
import {strict as assert} from 'node:assert';
import {session,watch} from './engine.mjs';
import {source,bytes,json} from './modules.mjs';

const env=process.env;
const {parseRelief,groundAt}=await source('src/terrain.ts');
const root=(env.TILTSHIFT_OUT||'tiles')+'/new-york/';
const grid=parseRelief(bytes(root+'terrain.bkh'));
const [x,y,z]=json(root+'city.json').landmarks.find(p=>p.id==='flatiron').position;
const deck=z+groundAt(grid,x,y)+87.24,theta=-29.12*Math.PI/180;
const probes=[];
for(let j=-16;j<=18;j+=.5)
  for(let i of [-8.1,-7.6,-7.1,16.73-.427*(j+20)])
    probes.push([x+i*Math.cos(theta)-j*Math.sin(theta),y+i*Math.sin(theta)+j*Math.cos(theta),deck]);

await session(async(browser,origin,family)=>{
  const page=await browser.newPage({viewport:{width:390,height:765},deviceScaleFactor:2,isMobile:true,hasTouch:true});
  const errors=watch(page);
  let fail=false;
  for(const theme of ['night','day']){
    await page.goto((env.ORIGIN||origin)+'/navigation.html?theme='+theme+'&from=79');
    await page.waitForFunction(()=>window.trip&&document.body.classList.contains('ready'));
    const tally=await page.evaluate(async probes=>{
      const b=map.tiltshift,cv=map.getCanvas(),gl=cv.getContext('webgl2');
      const frames=[],rows=[],w=cv.width,h=cv.height;
      for(let i=0;i<66;i++) {
        const result=await new Promise((resolve,reject)=>{
          const timer=setTimeout(()=>reject(Error('drive render stalled')),3000);
          map.once('render',()=>{
            clearTimeout(timer);
            const a=b.camera.matrix,xy=probes.map(([x,y,z])=>{
              const d=a[3]*x+a[7]*y+a[11]*z+a[15];
              return [((1+(a[0]*x+a[4]*y+a[8]*z+a[12])/d)*w-1)*.5,
                ((1+(a[1]*x+a[5]*y+a[9]*z+a[13])/d)*h-1)*.5];
            });
            const X=xy.map(p=>p[0]),Y=xy.map(p=>p[1]);
            const l=Math.floor(Math.min(...X)),r=Math.ceil(Math.max(...X));
            const d=Math.floor(Math.min(...Y)),t=Math.ceil(Math.max(...Y));
            const width=r-l+1,height=t-d+1;
            const area=new Uint8Array(width*height*4);
            gl.readPixels(l,d,width,height,gl.RGBA,gl.UNSIGNED_BYTE,area);
            resolve(xy.map(([x,y])=>{
              if(x<0||y<0||x>=w||y>=h)return NaN;
              // Reproject between texel centres to keep subpixel motion
              // across a hard shadow from being classified as flicker.
              const u=Math.floor(x),v=Math.floor(y),a=x-u,b=y-v;
              const i=4*((v-d)*width+u-l);
              const L=j=>(area[j]+2*area[j+1]+area[j+2])*.25;
              return (L(i)*(1-a)+L(i+4)*a)*(1-b)+b*(L(i+width*4)*(1-a)+L(i+width*4+4)*a);
            }));
          });
          trip.seek(trip.junction-79+i*11/60);
        });
        if(i){
          const deltas=result.map((p,j)=>Math.abs(p-rows.at(-1)[j])).filter(isFinite);
          frames.push(deltas);
        }
        rows.push(result);
      }
      const count=ds=>ds.filter(v=>v>=12).length;
      const values=frames.flat().sort((a,b)=>a-b);
      return {frames:rows.length,samples:values.length,flashes:count(values),worst:Math.max(...frames.map(count)),
        p95:values[Math.floor(values.length*.95)],p99:values[Math.floor(values.length*.99)],
        median:rows[0].filter(isFinite).sort((a,b)=>a-b)[100],glError:gl.getError()};
    },probes);
    console.log(family,theme,tally);
    assert.equal(tally.glError,0);
    assert.ok(tally.samples>14000&&tally.median>32,'Roof probes missed the model');
    if(tally.flashes>tally.samples*.003||tally.worst>10)fail=true;
  }
  assert.deepEqual(errors,[]);
  assert.ok(!fail,'Repeated changes on the same roof surface during navigation');
  await page.close();
});
