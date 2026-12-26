// Run trusted recipes only, after the usual source checks and tile setup.
// node scripts/benchmark-model-render.mjs new-york intrepid-museum metal
import {spawnSync} from 'node:child_process'
import {fileURLToPath} from 'node:url'
import {resolve} from 'node:path'
import {mkdirSync,readFileSync,copyFileSync} from 'node:fs'
import {chromium} from 'playwright'

if(process.env.MODEL_RENDER_PROBE){
  // Only instrument the benchmark children. Record the adapter actually used.
  const angle=process.env.MODEL_RENDER_PROBE
  const launch=chromium.launch.bind(chromium)
  chromium.launch=async(options={})=>{
    const args=(options.args||[]).filter(arg=>!arg.startsWith('--use-angle='))
    if(angle!=='default')args.push('--enable-gpu','--use-angle='+angle)
    const browser=await launch({...options,args})
    const create=browser.newPage.bind(browser)
    browser.newPage=async options=>{
      const page=await create(options)
      const close=page.close.bind(page)
      const report=async()=>{
        const gl=await page.evaluate(()=>{
          for(const canvas of document.querySelectorAll('canvas')){
            const ctx=canvas.getContext('webgl2')
            const ext=ctx?.getExtension('WEBGL_debug_renderer_info')
            if(ext)return ctx.getParameter(ext.UNMASKED_RENDERER_WEBGL)
          }
        })
        if(gl)console.log('WebGL adapter:',gl)
      }
      page.close=async(...args)=>{await report();return close(...args)}
      const shot=page.screenshot.bind(page)
      page.screenshot=async options=>{if(options.path.endsWith('/day.png'))await report();return shot(options)}
      return page
    }
    return browser
  }
}else{
  const [city,id,angle='default']=process.argv.slice(2)
  if(![city,id].every(x=>x&&/^[a-z0-9-]+$/.test(x))||!['metal','swiftshader','default'].includes(angle))throw Error('Expected CITY ID [default|swiftshader|metal]')
  const out=resolve('.cache/render-bench',city,id,angle)
  mkdirSync(out,{recursive:true})
  const results={}
  for(const [stage,...args] of [['views','scripts/model.mjs','shots',city,id],['portraits','tests/website/portraits.mjs',id]]){
    const start=performance.now()
    const run=spawnSync(process.execPath,['--import',fileURLToPath(import.meta.url),...args],
      {stdio:'inherit',env:{...process.env,MODEL_RENDER_PROBE:angle,OUT:out,TILTSHIFT_REVIEW_SITE:'.cache/model-review-site'}})
    if(run.status!==0)throw run.error||Error(stage+' failed')
    results[stage]=Math.round(performance.now()-start)
    if(stage==='views')for(const view of ['day','night','reverse','wide'])
      copyFileSync('.cache/models/'+city+'/'+id+'/shots/'+view+'.png',out+'/'+view+'.png')
    else for(const theme of ['day','night'])
      if(!readFileSync(out+'/'+city+'/'+id+'-'+theme+'.webp').length)throw Error('Missing portrait')
    console.log(stage,results[stage],'ms')
  }
  console.log(JSON.stringify({city,id,angle,ms:results}))
}
