// Views shared by the frame benchmark and the image comparison.
import {chromium} from 'playwright';
import {server} from '../../scripts/serve.mjs';

export const sizes={phone:{viewport:{width:390,height:844},deviceScaleFactor:3,isMobile:true,hasTouch:true},
  desktop:{viewport:{width:1440,height:900},deviceScaleFactor:2}};
export const scenes={
  midtown:['day','-73.98966,40.74132,16.2,55,31'],
  street:['day','-73.98566,40.75332,17.6,64,31'],
  skyline:['day','-73.9857,40.7484,14.4,58,-20'],
  park:['day','-73.9712,40.7721,16.3,62,-30'],
  harbor:['day','-74.0135,40.7035,15.4,60,20'],
  boston:['day','-71.0589,42.3601,15.6,55,20'],
  night:['night','-73.98966,40.74132,16.2,55,31'],
  lights:['night','-73.98566,40.75332,17.6,64,31']
};

/** Serve builds side by side and open the same view of each. The renderer is
 * webgl2 or webgpu, or one for each build with a comma between them. */
export async function open(dirs,renderer='webgl2') {
  const kinds=dirs.map((_,i)=>renderer.split(',')[i]??renderer.split(',')[0]);
  const servers=await Promise.all(dirs.map(site=>new Promise(done=>{
    const s=server({site});s.listen(0,'127.0.0.1',()=>done(s));
  })));
  const browser=await chromium.launch({channel:process.env.CHANNEL,headless:!process.env.HEADED,args:['--enable-gpu','--ignore-gpu-blocklist',
    '--disable-background-timer-throttling',...process.platform==='darwin'?['--use-angle=metal']:[],
    ...kinds.includes('webgpu')?['--enable-unsafe-webgpu']:[]]});
  const urls=servers.map(s=>'http://127.0.0.1:'+s.address().port);
  async function view(url,screen,scene) {
    const renderer=kinds[urls.indexOf(url)];
    const [theme,at]=scenes[scene],page=await browser.newPage(sizes[screen]);
    page.on('pageerror',e=>{console.error(e.message);process.exitCode=1;});
    await page.goto(url+'/world.html?local&'+new URLSearchParams({theme,view:at,...renderer==='webgpu'?{renderer}:{}}));
    await page.waitForFunction(()=>window.map?.tiltshift?.getStats().groundTiles>0,null,{timeout:60000});
    const backend=await page.evaluate(()=>map.tiltshift.backend);
    if(backend!==renderer)throw Error('Asked for '+renderer+', got '+backend);
    // Faster shaders compile in the background once the first view is up.
    for(let i=0;i<8;i++){
      await page.evaluate(()=>{map.jumpTo({bearing:map.getBearing()+.01});return map.tiltshift.whenIdle();});
      await page.waitForTimeout(500);
    }
    return page;
  }
  async function close() {
    await browser.close();
    for(const s of servers){s.close();s.closeAllConnections();}
  }
  return {browser,urls,view,close};
}
