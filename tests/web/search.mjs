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
    await page.evaluate(()=>{window.blinks=0;const n=document.getElementById('search');new MutationObserver(()=>{if(!n.classList.contains('open'))blinks++}).observe(n,{attributes:true,attributeFilter:['class']})})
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
    assert.deepEqual([near[0].replace(/\d,/,','),near.at(-1)],['-73.9,40.74','2.35,48.85'])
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
    for(const [width,height] of [[320,568],[375,667],[390,844],[844,390],[768,1024],[382,580],[594,368],[669,867],[951,585],[385,571]]){
      const {page,errors,input,rows}=await open(()=>({json:{results:Array.from({length:5},(_,i)=>row(i+' A Very Long Street Name That Does Not Fit Boulevard'))}}),
        {viewport:{width,height},hasTouch:true,isMobile:true})
      const hit=await page.evaluate(()=>{
        const all=[...document.querySelectorAll('.pane')].filter(n=>n.offsetWidth&&!n.hidden).map(n=>[n.id||n.parentNode.id||n.tagName,n.getBoundingClientRect()])
        const out=[];for(let i=0;i<all.length;i++)for(let j=i+1;j<all.length;j++){const [a,p]=all[i],[b,q]=all[j]
          if((a==='search'||b==='search')&&p.left<q.right&&q.left<p.right&&p.top<q.bottom&&q.top<p.bottom)out.push(a+'/'+b)}
        return out})
      assert.deepEqual(hit,[],'nothing overlaps at '+width+'x'+height)
      await page.touchscreen.tap(...await input.evaluate(n=>{const r=n.getBoundingClientRect();return [r.left+r.width/2,r.top+r.height/2]}))
      await input.fill('12 long');await page.locator('.credit:visible').waitFor()
      await page.waitForFunction(()=>{const f=document.querySelector('.found'),i=f.firstElementChild;return f.offsetHeight===Math.min(i.offsetHeight,parseFloat(getComputedStyle(f).maxHeight))})
      const box=await page.locator('#search').boundingBox()
      // Nothing peeks out from below the open search.
      await page.waitForTimeout(220)
      const under=await page.evaluate(b=>['aside','#share','#zoom','#locate'].filter(s=>{const n=document.querySelector(s),r=n.getBoundingClientRect()
        return getComputedStyle(n).visibility!=='hidden'&&r.left<b.x+b.width&&r.right>b.x&&r.top<b.y+b.height&&r.bottom>b.y}),box)
      assert.deepEqual(under,[],'covered at '+width+'x'+height)
      assert.ok(box.x>=0&&box.x+box.width<=width&&box.y+box.height<=height,JSON.stringify([width,height,box]))
      assert.ok(await input.evaluate(n=>parseFloat(getComputedStyle(n).fontSize))>=16,'iOS zooms in on smaller text')
      await rows.first().tap();await page.locator('.pin').waitFor()
      await page.waitForFunction(()=>getComputedStyle(document.querySelector('aside')).opacity==='1')
      assert.deepEqual(errors,[]);await page.close()
    }
  }
  async function bar(){
    // It widens and opens in place, while map labels keep to its closed size.
    const {page,errors,input}=await open(()=>({json:{results:[row('350 5th Avenue')]}}),{reducedMotion:'no-preference'})
    const box=()=>page.locator('#search').boundingBox(),closed=await box(),rest=await page.locator('header').boundingBox()
    await input.focus()
    const steps=await page.evaluate(async()=>{const n=document.getElementById('search'),all=[],from=performance.now()
      while(performance.now()-from<450){await new Promise(requestAnimationFrame);all.push([n.offsetWidth,n.offsetHeight])}
      return all})
    const wide=await box()
    assert.ok(steps.some(([w,h])=>w>closed.width&&w<wide.width&&h>closed.height&&h<wide.height),'grows step by step')
    assert.deepEqual([wide.x,wide.y,wide.width],[closed.x,closed.y,440]);assert.ok(wide.height>200)
    assert.deepEqual(await page.locator('header').boundingBox(),rest)
    await page.keyboard.press('Escape');await page.waitForTimeout(400);assert.deepEqual(await box(),closed)
    assert.deepEqual(errors,[]);await page.close()
  }
  async function menu(){
    // Places with a model or two stay out of the menu, except while they are on.
    const {page,errors,input}=await open(()=>({json:{results:[]}}),{url:'/map?local&city=yale'})
    const names=()=>page.locator('#city option:not([hidden])').allTextContents(),main=['Boston','New York','San Francisco','Austin','Washington, DC']
    assert.equal(await page.locator('#city').inputValue(),'yale');assert.equal((await names()).length,6)
    await input.focus();await page.keyboard.type('flatiron');await page.keyboard.press('Enter')
    await page.waitForFunction(()=>map.tiltshift.city==='new-york'&&!map.isMoving(),null,{timeout:20000})
    assert.deepEqual(await names(),main)
    await input.focus();await page.keyboard.type('harkness');await page.keyboard.press('Enter')
    await page.waitForFunction(()=>map.tiltshift.city==='yale'&&!map.isMoving(),null,{timeout:20000})
    assert.equal(await page.locator('#city').inputValue(),'yale');assert.equal((await names()).length,6)
    await page.locator('#city').selectOption('boston');await page.waitForFunction(()=>map.tiltshift.city==='boston')
    assert.deepEqual(await names(),main);assert.deepEqual(errors,[]);await page.close()
  }
  async function duo(){
    // As Safari reports the closed iPhone Duo. Its own column can't be drawn here.
    for(const [width,height] of [[382,580],[594,368]]){
      const page=await browser.newPage({viewport:{width,height},hasTouch:true,isMobile:true,reducedMotion:'reduce',userAgent:'Mozilla/5.0 (iPhone; CPU iPhone OS 27_1 like Mac OS X) AppleWebKit/605.1.15 Version/27.1 Mobile/15E148 Safari/604.1'}),errors=watch(page)
      await page.addInitScript(()=>{for(const [k,v] of [['width',466],['height',678]])Object.defineProperty(Screen.prototype,k,{get:()=>v})})
      await page.goto(origin+'/map?local&city=new-york');await page.waitForFunction(()=>window.map?.tiltshift?.city&&!map.isMoving())
      const got=await page.evaluate(()=>({map:map.getCanvas().clientWidth,page:document.documentElement.clientWidth,
        out:[...document.querySelectorAll('.pane,#credits')].filter(n=>n.offsetWidth&&n.getBoundingClientRect().right>document.documentElement.clientWidth+.5).map(n=>n.id||n.tagName)}))
      assert.deepEqual(got,{map:width+84,page:width,out:[]})
      // Unfolding gives an ordinary page, without a reload.
      await page.evaluate(()=>{for(const [k,v] of [['width',669],['height',951]])Object.defineProperty(Screen.prototype,k,{get:()=>v})})
      await page.setViewportSize({width:669,height:867});await page.waitForFunction(()=>map.getCanvas().clientWidth===669)
      assert.deepEqual(errors,[]);await page.close()
    }
  }
  const failed=[]
  const run=f=>f().then(()=>console.log('ok',f.name),e=>{failed.push(f.name);console.error('not ok',f.name,e.message)})
  await Promise.all([typing,choosing,elsewhere].map(run))
  await Promise.all([bar,menu,duo].map(run))
  await Promise.all([closed,broken,early,phone,abroad,retry,recovers].map(run))
  if(failed.length)process.exitCode=1
})
