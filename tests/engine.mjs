import {chromium,webkit,firefox} from 'playwright';
import {testServer} from '../scripts/serve.mjs';

export async function session(run) {
  const site=await testServer();
  const family=process.env.BROWSER||'chromium';
  let browser;
  try {
    const args=family==='chromium'?{
      channel:process.env.CHANNEL,
      args:['--enable-gpu','--ignore-gpu-blocklist','--disable-background-timer-throttling',
        ...process.platform==='darwin'?['--use-angle=metal']:[]],
    }:{};
    browser=await ({chromium,webkit,firefox})[family].launch({...args,headless:!process.env.HEADED});
    return await run(browser,site.url,family);
  } finally {
    await browser?.close();
    site.close();
  }
}
export function watch(page) {
  const errors=[];
  page.on('pageerror',e=>errors.push(e.message));
  page.on('console',m=>{if(m.type()==='error')errors.push(m.text());});
  page.on('response',r=>{if(r.status()>=400)errors.push(r.status()+' '+r.url());});
  return errors;
}
