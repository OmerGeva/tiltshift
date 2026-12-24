// CHANNEL=chrome node tests/website/opening-stills.mjs after npm run build.
// The live canvas draws the labels and credits. Only capture the city.
import assert from 'node:assert/strict'
import {writeFile} from 'node:fs/promises'
import {session,watch} from '../engine.mjs'
import {openingView} from '../../site/home/planet.js'

await session(async(browser,site)=>{
  // 790:410 matches the two focal-length limits of the map camera.
  // Phones display a narrower slice of exactly the same projection.
  for(const width of [440,790]){
    const height=410
    const page=await browser.newPage({viewport:{width,height},deviceScaleFactor:1.5})
    const errors=watch(page)
    await page.goto(site+'/render.html?city=new-york&place=flatiron&scale=1.5&quality=auto&locked')
    await page.evaluate(async view=>{await map.ready;map.jumpTo(view)},openingView(width,height))
    await page.addStyleTag({content:'main div>div:last-child{visibility:hidden}'})
    for(const theme of ['day','night']){
      const stats=await page.evaluate(async mode=>{
        map.setTheme(mode,{duration:0})
        return map.whenIdle()
      },theme)
      assert.ok(stats.groundTiles&&!stats.refining&&!stats.errors)
      const png=await page.screenshot()
      const webp=await page.evaluate(async base64=>{
        const image=new Image()
        image.src='data:image/png;base64,'+base64
        await image.decode()
        const c=document.createElement('canvas')
        c.width=image.width;c.height=image.height
        c.getContext('2d').drawImage(image,0,0)
        return c.toDataURL('image/webp',.79).split(',')[1]
      },png.toString('base64'))
      const file='site/home/opening-'+theme+'-'+width+'.webp'
      const bytes=Buffer.from(webp,'base64')
      assert.equal(bytes.toString('ascii',8,12),'WEBP')
      assert.deepEqual(errors,[])
      await writeFile(file,bytes)
      console.log(file,bytes.length)
    }
    await page.close()
  }
})
