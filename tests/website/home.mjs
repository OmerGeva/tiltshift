// Load the landing page in both themes and at both sizes. Exercise each
// control and save frames when FRAMES is set. Uses the built files.
import assert from 'node:assert/strict';
import {mkdir} from 'node:fs/promises';
import {session,watch} from '../engine.mjs';

const output=process.env.FRAMES;
if(output)await mkdir(output,{recursive:true});
await session(async(browser,origin)=>{
  await Promise.all([[1360,850,'day'],[1360,850,'night'],[390,844,'day'],[390,844,'night']].map(async([width,height,theme])=>{
    const name=(width<500?'phone':'desktop')+'-'+theme;
    const page=await browser.newPage({viewport:{width,height},hasTouch:width<500,
      deviceScaleFactor:width<500?2:1,colorScheme:theme==='night'?'dark':'light'});
    const errors=watch(page),external=[];
    page.on('request',r=>{if(!r.url().startsWith(origin)&&/^http/.test(r.url()))external.push(r.url());});
    const shot=async label=>output&&page.screenshot({path:`${output}/${name}-${label}.png`});
    const began=Date.now();
    await page.goto(origin+'/');
    await page.waitForFunction(()=>!document.documentElement.classList.contains('wait'));
    console.log(name,'box opens',Date.now()-began,'ms');
    await page.waitForLoadState('networkidle');
    assert.equal(await page.evaluate(()=>document.documentElement.classList.contains('night')),theme==='night');
    assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth-innerWidth),0,name+' overflows');
    await shot('1-hero');
    const total=await page.evaluate(()=>Math.round(performance.getEntriesByType('resource')
      .filter(f=>/\/tiles\/|\/tiltshift\.js$|\/earth-/.test(new URL(f.name).pathname)).reduce((sum,f)=>sum+f.encodedBodySize,0)/1000));
    assert.ok(total>700&&total<2200,'weight '+total);
    console.log(name,'first view',total,'KB');
    // The box grows for a moment after it appears.
    await page.waitForFunction(()=>getComputedStyle(document.querySelector('#stage')).transform==='none');
    // A plain wheel over the map belongs to the page.
    await page.mouse.move(width/2,height*.75);
    if(width>500){
      await page.mouse.wheel(0,300);
      await page.waitForFunction(()=>scrollY>100);
      assert.ok((await page.textContent('#hint')).length);
      await page.evaluate(()=>scrollTo({top:0,behavior:'instant'}));
    }
    for(const [section,label] of [['.code','3-code'],['.landmarks','4-landmarks'],['.closing','5-closing']]){
      await page.locator(section).evaluate(el=>scrollTo({top:el.offsetTop,behavior:'instant'}));
      await page.waitForLoadState('networkidle');await page.waitForTimeout(900);
      await shot(label);
    }
    await page.locator('.code').evaluate(el=>scrollTo({top:el.offsetTop,behavior:'instant'}));
    for(const tab of ['fly','night']){
      await page.click('#tab-'+tab);
      assert.equal(await page.getAttribute('#tab-'+tab,'aria-selected'),'true');
      await page.waitForTimeout(tab==='fly'?3400:1500);
      await shot('6-'+tab);
    }
    const flipped=await page.evaluate(()=>document.documentElement.classList.contains('night'));
    assert.equal(flipped,theme!=='night','the sample lights the page');
    await page.evaluate(()=>scrollTo({top:0,behavior:'instant'}));
    await page.click('#theme');
    await page.click('#next');
    assert.equal(await page.textContent('#place'),'Chrysler Building');
    for(let i=0;i<3;i++)await page.click('#next');
    assert.equal(await page.textContent('#place'),'Financial District');
    assert.equal(await page.textContent('#city'),'San Francisco');
    await page.waitForTimeout(3200);
    await shot('7-west');
    let steps=0;
    while(await page.textContent('#city')!=='Austin'&&steps<6){await page.click('#next');steps++}
    assert.equal(await page.textContent('#place'),'Texas State Capitol');
    assert.equal(await page.textContent('#city'),'Austin');
    assert.match(await page.getAttribute('[data-map]','href'),/city=austin&place=texas-state-capitol/);
    await page.waitForFunction(()=>document.querySelector('#hero-map').textContent.includes('City of Austin'));
    await page.waitForLoadState('networkidle');
    const picker=await page.locator('.picker').boundingBox();
    const credits=await page.locator('#hero-map > div > div:last-child').boundingBox();
    assert.ok(picker.y+picker.height<credits.y,name+' controls cover the Austin credits');
    await shot('7-austin');
    await page.click('#next');
    assert.equal(await page.textContent('#city'),'Washington, DC');
    assert.equal(await page.textContent('#place'),'United States Capitol');
    await page.waitForTimeout(3000);
    await shot('7-dc');
    assert.match(await page.getAttribute('[data-map]','href'),/city=washington-dc&place=us-capitol/);
    await page.waitForFunction(()=>document.querySelector('#hero-map').textContent.includes('Open Data DC'));
    const dcCredit=await page.locator('#hero-map > div > div:last-child').boundingBox();
    assert.ok(picker.y+picker.height<dcCredit.y,name+' controls cover the District credits');
    for(let i=0;i<=steps+1;i++)await page.click('#prev');
    await page.waitForTimeout(3000);
    assert.equal(await page.textContent('#city'),'Boston');
    await shot('8-boston');
    await page.locator('#build').scrollIntoViewIfNeeded();
    await page.waitForFunction(()=>document.querySelector('#steps').children[3]?.getAttribute('aria-pressed')==='true',null,{timeout:12000});
    await page.waitForFunction(()=>document.querySelector('#build img.on')?.dataset.key.includes('/4-'));
    await page.locator('#steps button').first().click();
    await page.waitForFunction(()=>document.querySelector('#build img.on')?.dataset.key.includes('/1-'));
    await shot('9-extend');
    // Every example builds itself, and the code beside it follows.
    const examples=await page.locator('#examples button').count();
    assert.equal(examples,6);
    for(let i=1;i<examples;i++){
      await page.locator('#examples button').nth(i).click();
      const steps=await page.locator('#steps button').count();
      await page.waitForFunction(n=>document.querySelector('#steps').children[n-1].getAttribute('aria-pressed')==='true'&&
        new RegExp('/'+n+'-').test(document.querySelector('#build img.on')?.dataset.key),steps,{timeout:12000});
      assert.equal(await page.locator('#build img.on').count(),1);
      assert.match(await page.textContent('#source'),/\d+-line recipe/);
      assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth-innerWidth),0,name+' example overflows');
      await page.waitForTimeout(600);
      await shot('9-extend-'+(i+1));
    }
    assert.deepEqual(external,[],'no outside requests');
    assert.deepEqual(errors,[]);
    await page.close();
  }));
});
// The page has to hold together without motion, WebGL or a planet picture.
await session(async(browser,origin)=>{
  const open=async(name,options,before)=>{
    const page=await browser.newPage(options),errors=[];
    page.on('pageerror',e=>errors.push(e.message));
    await before?.(page);
    await page.goto(origin+'/');
    await page.waitForFunction(()=>getComputedStyle(document.querySelector('#stage')).opacity==='1',null,{timeout:9000});
    await page.waitForTimeout(4600);
    assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth-innerWidth),0,name+' overflows');
    const label=await page.locator('#city').boundingBox();
    if(name!=='plain')assert.ok(label.x>=0&&label.x+label.width<=options.viewport.width,name+' label '+JSON.stringify(label));
    if(output)await page.screenshot({path:`${output}/edge-${name}.png`});
    assert.deepEqual(errors,[],name);
    await page.close();
  };
  const desk={width:1360,height:850};
  const cases=[
    ()=>open('still',{viewport:desk,reducedMotion:'reduce'}),
    ()=>open('plain',{viewport:desk},page=>page.addInitScript(()=>{
      const get=HTMLCanvasElement.prototype.getContext;
      HTMLCanvasElement.prototype.getContext=function(kind,...rest){return this.id==='planet'?null:get.call(this,kind,...rest)};
    })),
    ()=>open('picture',{viewport:desk},page=>page.route('**/earth-*.webp',r=>r.abort())),
    ()=>open('tablet',{viewport:{width:820,height:1120}}),
    ()=>open('narrow',{viewport:{width:320,height:640}}),
    ()=>open('laptop',{viewport:{width:1100,height:700},colorScheme:'dark'}),
    ()=>open('wide',{viewport:{width:2200,height:1150}})
  ];
  const worker=async()=>{for(let run;run=cases.shift();)await run()};
  await Promise.all([worker(),worker(),worker()]);
});
console.log('Landing page passed');
