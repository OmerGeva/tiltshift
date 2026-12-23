import {chromium,webkit,firefox} from 'playwright';
import {testServer} from '../scripts/serve.mjs';

/** Tests of the MapLibre host run on WebGL 2 unless RENDERER=webgpu asks for
 * the other renderer, or RENDERER=auto for the choice of the page. */
export const webgpu=process.env.RENDERER==='webgpu';
function choose(browser) {
  const create=browser.newPage.bind(browser);
  browser.newPage=async options=>{
    const page=await create(options),open=page.goto.bind(page);
    // Without a GPU the page picks WebGL 2 by itself, at the same address.
    if(!webgpu){
      await page.addInitScript(()=>Object.defineProperty(navigator,'gpu',{value:undefined}));
      return page;
    }
    page.goto=(url,o)=>{
      const next=new URL(url);
      next.searchParams.set('renderer','webgpu');
      return open(next.href,o);
    };
    // Tests read pixels through the canvas of the map. Copy the frame for
    // them, since a WebGPU canvas has no readPixels.
    await page.addInitScript(()=>{
      const get=HTMLCanvasElement.prototype.getContext;
      const copy=document.createElement('canvas');
      HTMLCanvasElement.prototype.getContext=function(type,...rest){
        const context=get.call(this,type,...rest);
        if(context||type!=='webgl2')return context;
        return {canvas:this,getError:()=>0,readPixels:(x,y,w,h,_format,_type,out)=>{
          copy.width=w;copy.height=h;
          const c=get.call(copy,'2d',{willReadFrequently:true});
          c.drawImage(this,x,this.height-y-h,w,h,0,0,w,h);
          const {data}=c.getImageData(0,0,w,h);
          for(let row=0;row<h;row++)out.set(data.subarray((h-1-row)*w*4,(h-row)*w*4),row*w*4);
        }};
      };
    });
    return page;
  };
}

export async function session(run) {
  const site=await testServer();
  const family=process.env.BROWSER||'chromium';
  let browser;
  try {
    const args=family==='chromium'?{
      channel:process.env.CHANNEL,
      args:['--enable-gpu','--ignore-gpu-blocklist','--disable-background-timer-throttling',
        ...process.platform==='darwin'?['--use-angle=metal']:[],
        ...webgpu?['--enable-unsafe-webgpu']:[]],
    }:{};
    browser=await ({chromium,webkit,firefox})[family].launch({...args,headless:!process.env.HEADED});
    if(process.env.RENDERER!=='auto')choose(browser);
    return await run(browser,site.url,family);
  } finally {
    await browser?.close();
    site.close();
  }
}
export function watch(page) {
  const errors=[];
  page.on('pageerror',e=>errors.push(e.message));
  page.on('console',m=>{if(m.type()==='error'||/WGSL|Invalid|While calling/.test(m.text()))errors.push(m.text());});
  page.on('response',r=>{if(r.status()>=400)errors.push(r.status()+' '+r.url());});
  return errors;
}
