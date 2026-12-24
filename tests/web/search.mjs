// The search bar with made-up answers, so nothing here spends a credit.
import assert from 'node:assert/strict'
import {session,watch} from '../engine.mjs'

const row=(title,center=[-73.98569,40.74818],city='new-york')=>({title,detail:'Manhattan, New York · NY 10118',center,city,kind:'address'})
await session(async(browser,origin)=>{
  async function open(answer,{viewport={width:1200,height:760},wait=true,url='/map?local&city=new-york',...more}={}){
    const page=await browser.newPage({viewport,reducedMotion:'reduce',...more}),errors=watch(page),asked=[]
    await page.route('**/search?*',async route=>{
      const q=new URL(route.request().url()).searchParams.get('q')
      asked.push(q)
      try{const {status=200,json,delay=0}=await answer(q)
        await new Promise(done=>setTimeout(done,delay))
        await route.fulfill({status,json,headers:{'retry-after':'1'}})}catch{/* Aborted by a newer search */}
    })
    await page.goto(origin+url)
    if(wait){await page.waitForFunction(()=>window.map?.tiltshift?.city&&!map.isMoving())}
    const input=page.locator('#search input')
    return {page,errors,asked,input,rows:page.locator('#search li:visible b'),bones:page.locator('.bones'),panel:page.locator('.found')}
  }
  async function typing(){
    const {page,errors,asked,input,rows,bones,panel}=await open(q=>({delay:350,json:{results:[row('350 5th Avenue'),row('350 5th Street')]}}))
    await page.keyboard.press('/')
    assert.ok(await input.evaluate(n=>n===document.activeElement),'/ opens the search')
    assert.equal(await rows.count(),4,'landmarks to start with')
    await page.keyboard.type('350',{delay:40})
    await page.locator('.note:visible').waitFor()
    assert.equal(await page.locator('.note').textContent(),'Add a street name')
    await page.keyboard.type(' 5th ave',{delay:50})
    await bones.waitFor({state:'visible'})
    await rows.first().waitFor()
    assert.ok(asked.length<=2,'one burst of typing is not a request per key: '+asked)
    assert.ok(await page.locator('.credit').isVisible());assert.ok(await bones.isHidden())
    await page.keyboard.type('n',{delay:1})
    await page.waitForTimeout(30)
    assert.deepEqual(await rows.allTextContents(),['350 5th Avenue'],'what no longer fits goes at once')
    await page.keyboard.press('Backspace');await page.waitForTimeout(500)
    const before=asked.length
    await page.keyboard.type('n');await page.waitForTimeout(700);await page.keyboard.press('Backspace');await page.waitForTimeout(400)
    assert.ok(asked.length<=before+1,'an earlier answer comes from memory')
    await page.keyboard.press('ArrowDown');await page.keyboard.press('ArrowDown');await page.waitForTimeout(50)
    assert.equal(await input.getAttribute('aria-activedescendant'),'found-1')
    await page.keyboard.press('Escape');await page.waitForTimeout(50)
    assert.equal(await input.getAttribute('aria-activedescendant'),null);assert.ok(await panel.isVisible())
    await page.keyboard.press('Escape');await panel.waitFor({state:'hidden'})
    // From the first suggestions to an answer, the list never blinks.
    await input.fill('');await input.focus();await panel.waitFor()
    await page.evaluate(()=>{window.blinks=0;const n=document.querySelector('.found');new MutationObserver(()=>{if(n.hidden)blinks++}).observe(n,{attributes:true,attributeFilter:['hidden']})})
    await page.keyboard.type('99 zz',{delay:60});await page.waitForTimeout(900)
    assert.equal(await page.evaluate(()=>blinks),0)
    assert.deepEqual(errors,[]);await page.close()
  }
  async function choosing(){
    const {page,errors,asked,input,rows}=await open(q=>({delay:300,json:{results:[row('350 5th Avenue')]}}))
    await input.focus();await page.keyboard.type('350 5th ave',{delay:5});await page.keyboard.press('Enter')
    await page.locator('.pin').waitFor()
    assert.deepEqual(asked,['350 5th ave'],'Enter goes once, with the whole text')
    assert.equal(await input.inputValue(),'350 5th Avenue')
    const state=()=>page.evaluate(()=>({place:document.getElementById('place').value,center:map.getCenter().toArray(),url:new URLSearchParams(location.search).get('view')}))
    const at=await state()
    assert.ok(Math.abs(at.center[0]+73.98569)<.0005&&at.place===''&&at.url,JSON.stringify(at))
    await page.locator('#search .clear').click()
    assert.equal(await page.locator('.pin').count(),0);assert.equal(await input.inputValue(),'')
    await page.keyboard.type('chrysl');await rows.first().waitFor()
    assert.equal(asked.length,1,'a landmark needs no request at once')
    await page.keyboard.press('Enter');await page.waitForFunction(()=>document.getElementById('place').value.includes('chrysler'))
    assert.equal(asked.length,1)
    // Another control takes over.
    await page.locator('#next').click();await page.waitForTimeout(100)
    assert.equal(await input.inputValue(),'')
    assert.deepEqual(errors,[]);await page.close()
  }
  async function elsewhere(){
    const {page,errors,input}=await open(()=>({json:{results:[row('600 Montgomery Street',[-122.4026,37.7954],'san-francisco')]}}))
    await input.focus();await page.keyboard.type('600 montgomery sf');await page.keyboard.press('Enter')
    await page.waitForFunction(()=>map.tiltshift.city==='san-francisco'&&!map.isMoving(),null,{timeout:20000})
    assert.equal(await page.locator('#city').inputValue(),'san-francisco')
    assert.equal(await page.locator('#place').inputValue(),'');assert.equal(await page.locator('.pin').count(),1)
    assert.deepEqual(errors,[]);await page.close()
  }
  async function abroad(){
    const near=[]
    const {page,errors,input,rows}=await open(()=>({json:{results:[{...row('Paris',[2.3483,48.8535]),city:undefined,detail:'France',kind:'area',zoom:12.2}]}}))
    page.on('request',r=>{const u=new URL(r.url());if(u.pathname==='/search')near.push(u.searchParams.get('near'))})
    await input.focus();await page.keyboard.type('paris');await page.keyboard.press('Enter')
    await page.waitForFunction(()=>Math.abs(map.getCenter().lng-2.3483)<.001&&!map.isMoving(),null,{timeout:15000})
    assert.ok(await page.evaluate(()=>map.getZoom())<13);assert.equal(await page.locator('.pin').count(),1)
    assert.equal(await page.locator('#city').inputValue(),'');assert.ok(!new URL(page.url()).searchParams.get('city'))
    await input.focus();await page.keyboard.type('10 rue de rivoli');await page.waitForTimeout(500)
    assert.deepEqual([near[0],near.at(-1)],['new-york','2.3,48.9'])
    await input.fill('');await page.waitForFunction(()=>document.querySelectorAll('#search li:not([hidden])').length===4)
    assert.deepEqual(errors,[]);await page.close()
  }
  async function retry(){
    let bad=true
    const {page,asked,input}=await open(()=>bad?{status:502,json:{}}:{json:{results:[row('350 5th Avenue')]}})
    await input.focus();await page.keyboard.type('350 5th ave',{delay:5});await page.locator('.note:visible').waitFor()
    bad=false;await page.waitForTimeout(1100);await page.keyboard.press('Enter');await page.locator('.pin').waitFor()
    assert.equal(asked.length,2);await page.close()
  }
  async function recovers(){
    // The first answer fails while somebody is still typing.
    let n=0
    const {page,asked,input,rows}=await open(()=>++n===1?{status:502,json:{}}:{json:{results:[row('350 5th Avenue')]}})
    const failed=page.waitForResponse('**/search?*')
    await input.fill('350 5th');await failed
    await input.focus();await page.keyboard.type(' ave',{delay:20})
    await rows.first().waitFor({timeout:5000});assert.deepEqual(asked,['350 5th','350 5th ave']);await page.close()
  }
  async function closed(){
    const {page,asked,input,rows}=await open(()=>({status:503,json:{off:true}}))
    await input.focus();await page.keyboard.type('350 5th ave',{delay:60})
    await page.locator('.note:visible').waitFor();assert.match(await page.locator('.note').textContent(),/resting/)
    const count=asked.length
    await page.keyboard.type(' new york',{delay:60});await page.waitForTimeout(500);assert.equal(asked.length,count,'no more requests once it is off')
    await input.fill('flatiron');await rows.first().waitFor();assert.match(await rows.first().textContent(),/Flatiron/)
    await page.close()
  }
  async function broken(){
    const {page,asked,input}=await open(()=>({status:502,json:{}}))
    await input.fill('350 5th ave');await page.locator('.note:visible').waitFor()
    assert.match(await page.locator('.note').textContent(),/not answering/)
    assert.equal(asked.length,1);await page.close()
  }
  async function early(){
    // Typing and choosing while the map is still on its way.
    const {page,errors,input}=await open(()=>({json:{results:[row('350 5th Avenue')]}}),{wait:false})
    await input.focus();await page.keyboard.type('350 5th ave');await page.keyboard.press('Enter')
    await page.locator('.pin').waitFor({timeout:20000})
    await page.waitForFunction(()=>Math.abs(map.getCenter().lng+73.98569)<.0005)
    assert.deepEqual(errors,[]);await page.close()
  }
  async function phone(){
    for(const [width,height] of [[320,568],[375,667],[390,844],[844,390],[768,1024]]){
      const {page,errors,input,rows}=await open(()=>({json:{results:Array.from({length:5},(_,i)=>row(i+' A Very Long Street Name That Does Not Fit Boulevard'))}}),
        {viewport:{width,height},hasTouch:true,isMobile:true})
      const hit=await page.evaluate(()=>{
        const all=[...document.querySelectorAll('.pane')].filter(n=>n.offsetWidth&&!n.hidden).map(n=>[n.id||n.parentNode.id||n.tagName,n.getBoundingClientRect()])
        const out=[];for(let i=0;i<all.length;i++)for(let j=i+1;j<all.length;j++){const [a,p]=all[i],[b,q]=all[j]
          if((a==='search'||b==='search')&&p.left<q.right&&q.left<p.right&&p.top<q.bottom&&q.top<p.bottom)out.push(a+'/'+b)}
        return out})
      assert.deepEqual(hit,[],'nothing overlaps at '+width+'x'+height)
      await page.touchscreen.tap(...await page.locator('#search').evaluate(n=>{const r=n.getBoundingClientRect();return [r.left+r.width/2,r.top+r.height/2]}))
      await input.fill('12 long');await page.locator('.credit:visible').waitFor()
      const box=await page.locator('.found').boundingBox()
      assert.ok(box.x>=0&&box.x+box.width<=width&&box.y+box.height<=height,JSON.stringify([width,height,box]))
      assert.ok(await input.evaluate(n=>parseFloat(getComputedStyle(n).fontSize))>=16,'iOS zooms in on smaller text')
      await rows.first().tap();await page.locator('.pin').waitFor()
      assert.deepEqual(errors,[]);await page.close()
    }
  }
  const failed=[]
  const run=f=>f().then(()=>console.log('ok',f.name),e=>{failed.push(f.name);console.error('not ok',f.name,e.message)})
  await Promise.all([typing,choosing,elsewhere].map(run))
  await Promise.all([closed,broken,early,phone,abroad,retry,recovers].map(run))
  if(failed.length)process.exitCode=1
})
