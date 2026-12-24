// Play the page as a visitor, including the HTML saved outside the site.
// The test serves the pinned city release locally even for a file:// page.
import assert from 'node:assert/strict'
import {mkdir,mkdtemp,readFile,rm} from 'node:fs/promises'
import {pathToFileURL} from 'node:url'
import {session,watch} from '../engine.mjs'
import {examples,initial,snippet} from '../../site/home/sdk/examples.js'

await session(async(browser,origin,family)=>{
  await mkdir('.cache',{recursive:true})
  const folder=await mkdtemp('.cache/sdk-export-')
  try{
    const page=await browser.newPage({viewport:{width:1200,height:840},reducedMotion:'reduce'})
    const errors=watch(page)
    await page.addInitScript(()=>{
      Object.defineProperty(navigator,'clipboard',{value:{writeText:async text=>{window.copied=text}}})
    })
    const chosen=async id=>{
      await page.click('#tab-'+id)
      await page.waitForSelector('#code-map[data-ready="'+id+'"]')
      assert.equal(await page.getAttribute('#tab-'+id,'aria-selected'),'true')
      assert.equal(await page.getAttribute('#example-doc','href'),'/home/sdk/#'+id)
    }
    const {release:{tiles}}=await import('../../dist/home/sdk/release.js')
    const code=page.locator('#snippet code')
    await page.goto(origin+'/?example=highlight#code')
    await page.waitForSelector('#code-map[data-ready="highlight"]')
    // Both themes start in gold, and a choice outlasts the switch.
    assert.ok((await code.textContent()).includes('#ffc21a'))
    await page.click('#theme')
    await page.locator('#snippet code').filter({hasText:'#ffc21a'}).waitFor()
    assert.equal(await page.getAttribute('.swatch[title=Gold]','aria-pressed'),'true')
    await page.getByRole('button',{name:'Jade'}).click()
    await page.click('#theme')
    assert.match(await code.textContent(),/#00a783/)
    await page.click('#copy-sample')
    assert.match(await page.evaluate(()=>window.copied),/#00a783/)
    await page.click('#show-setup')
    assert.match(await code.textContent(),/createMap/)
    assert.ok((await code.textContent()).includes(tiles))
    await page.click('#show-setup')
    const state=initial()
    const plane=await (await page.request.get(origin+'/home/sdk/paper-plane.obj')).text()+'\n# </script><div id="from-obj">'
    const navigation=folder+'/navigation.html'
    const vehicle=folder+'/custom.html'
    for(const id of Object.keys(examples)){
      if(id==='highlight'||examples[id].guide)continue
      await chosen(id)
      if(id==='night')state.theme='night'
      assert.equal(await code.textContent(),snippet(id,state,id==='night'?'night':'day',tiles))
      if(id==='route'||id==='area'){
        await page.getByRole('slider').fill('43')
        assert.match(await code.textContent(),/= 0\.43/)
      }
      if(id==='route'){
        const play=page.locator('#code-map button').filter({hasText:/Play|Pause|Replay/})
        const save=page.waitForEvent('download')
        await page.click('#download-example')
        await (await save).saveAs(navigation)
        await play.click()
        await page.waitForFunction(()=>+document.querySelector('#sample-tools input').value>43)
        await play.click()
        const percent=await page.getByRole('slider').inputValue()
        assert.ok((await code.textContent()).includes('const progress = '+percent/100))
        assert.doesNotMatch(await code.textContent(),/createElement|IntersectionObserver/)
        await page.getByRole('slider').fill('99')
        await play.click()
        await page.waitForFunction(()=>+document.querySelector('#sample-tools input').value<10)
        assert.match(await play.textContent(),/Pause/)
        await play.click()
        await page.getByRole('slider').fill('80')
        await page.getByRole('button',{name:/Play/}).waitFor()
        await page.getByRole('slider').fill('100')
        await page.getByRole('button',{name:/Replay/}).click()
        await play.waitFor()
      }
      if(id==='model'){
        assert.equal(await page.locator('#code-map button').filter({hasText:/Play|Pause|Replay/}).count(),0)
        await page.getByRole('button',{name:'Custom',exact:true}).click()
        assert.match(await code.textContent(),/indices:/)
        const load=async text=>{
          const choice=page.waitForEvent('filechooser')
          await page.getByRole('button',{name:'Open OBJ'}).click()
          await (await choice).setFiles({name:"Amy's plane.obj",buffer:Buffer.from(text),mimeType:'text/plain'})
        }
        await load(plane)
        await page.waitForSelector('.open-model[aria-pressed=true]')
        assert.match(await code.textContent(),/Amy%27s%20plane.obj/)
        const keep=await code.textContent()
        await load('v 1 2 3')
        await page.locator('#note').filter({hasText:'Could not open'}).waitFor()
        assert.equal(await code.textContent(),keep)
        const save=page.waitForEvent('download')
        await page.click('#download-example')
        await (await save).saveAs(vehicle)
        await page.getByRole('button',{name:'Arrow',exact:true}).click()
        assert.match(await code.textContent(),/'arrow'/)
      }
      if(id==='popover')await page.getByRole('group',{name:'Flatiron Building'}).waitFor()
    }
    await page.locator('#tab-night').press('Home')
    assert.equal(await page.getAttribute('#tab-start','aria-selected'),'true')
    await page.setViewportSize({width:360,height:740})
    await chosen('popover')
    const card=page.getByRole('group',{name:'Flatiron Building'})
    await card.waitFor()
    assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth-innerWidth),0)
    const saving=page.waitForEvent('download')
    await page.click('#download-example')
    const download=await saving
    const file=folder+'/'+download.suggestedFilename()
    await download.saveAs(file)
    const html=await readFile(file,'utf8')
    assert.ok(html.indexOf('const map = await createMap')<1000&&html.includes(tiles))
    assert.ok(!html.includes('id="obj"'))
    assert.ok(html.includes('id="licenses"')&&html.includes("city.inspectBuildings()"))
    await page.click('#example-doc')
    await page.waitForURL(origin+'/home/sdk/#popover')
    await page.click('#contents')
    await page.fill('#filter','positionMarker')
    assert.equal(await page.locator('#topics a:visible').count(),1)
    await page.press('#filter','Enter')
    await page.waitForURL(origin+'/home/sdk/#model')
    await page.waitForFunction(()=>document.querySelector('#topics [aria-current]')?.hash==='#model')
    assert.match(await page.textContent('#contents'),/Navigation models/)
    assert.match(await page.textContent('[data-mesh]'),/icon\.update\(\{model: plane\}\)/)
    assert.equal(await page.textContent('[data-tiles]'),tiles)
    assert.ok((await page.textContent('[data-full]')).includes(tiles))
    assert.ok(await page.locator('#model pre[data-full]').evaluate(el=>el.scrollWidth<=el.clientWidth+1))
    assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth-innerWidth),0)
    for(const id of Object.keys(examples))assert.equal(await page.locator('#'+id).count(),1)
    await page.close()
    assert.deepEqual(errors,[])

    const saved=await browser.newPage({viewport:{width:860,height:540},reducedMotion:'no-preference'})
    const failures=watch(saved)
    let requests=0
    await saved.route(tiles+'**',async route=>{
      const path=route.request().url().slice(tiles.length)
      const response=await saved.request.get(origin+'/tiles/'+path)
      requests++
      await route.fulfill({response,headers:{...response.headers(),'access-control-allow-origin':'*'}})
    })
    await saved.goto(pathToFileURL(file).href)
    await saved.waitForSelector('#map[aria-busy=false]')
    await saved.getByRole('group',{name:'Flatiron Building'}).waitFor()
    assert.ok(requests>4)
    await saved.getByRole('button',{name:'Close popover'}).click()
    await saved.goto(pathToFileURL(navigation).href)
    await saved.waitForSelector('#map[aria-busy=false]')
    const drive=saved.locator('#map button').filter({hasText:/Play|Pause|Replay/})
    await saved.waitForFunction(()=>document.querySelector('#map').textContent.includes('Pause'))
    await drive.click()
    assert.match(await drive.textContent(),/Play/)
    await saved.goto(pathToFileURL(vehicle).href)
    await saved.waitForSelector('#map[aria-busy=false]')
    assert.equal(JSON.parse(await saved.textContent('#obj')),plane)
    assert.equal(await saved.locator('#from-obj').count(),0)
    assert.equal(await saved.locator('#map canvas.maplibregl-canvas').count(),1)
    assert.deepEqual(failures,[])
    console.log(family,'playground, copied code, documentation and saved HTML passed')
  }finally{
    await rm(folder,{recursive:true,force:true})
  }
})
