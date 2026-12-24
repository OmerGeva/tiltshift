// Take a day and a night studio portrait of every building in the catalog.
// CHANNEL=chrome node tests/website/portraits.mjs [ID ...]
// New buildings rarely need setup. The model stands alone under studio lights that
// exist only in this script. The camera, crop and backdrop follow its shape
// and color. OUT=folder writes somewhere else for a trial.
import {mkdir,readFile,readdir,writeFile} from 'node:fs/promises';
import {session} from '../engine.mjs';

const only=process.argv.slice(2),jobs=[],W=720,H=864,out=process.env.OUT||'site/home/license/portraits';
for(const city of await readdir('cities')){
  const doc=JSON.parse(await readFile(`tiles/${city}/city.json`,'utf8').catch(()=>'{"landmarks":[]}'));
  for(const m of doc.landmarks)if(!only.length||only.includes(m.id))jobs.push([city,m,doc]);
  if(doc.landmarks.length)await mkdir(out+'/'+city,{recursive:true});
}

// A few buildings have one side everybody knows. The rest need nothing.
// Trees hide a few others up close, so those use their view in the city.
const inCity=['painted-ladies','vessel','bow-bridge','copley-square','domino-square','washington-street',
  'congress-avenue-bridge','pennybacker-bridge','pfluger-bridge','lamar-bridge','longhorn-dam',
  'barton-springs-pool','texas-memorial-stadium','q2-stadium','cota-tower','zilker-park',
  'zilker-botanical-garden','umlauf-museum','wildflower-center','mount-bonnell','mayfield-park',
  'pease-park','waterloo-park','auditorium-shores','texas-state-cemetery','bergstrom-airport',
  'disch-falk-field','myers-stadium','austin-motel','moonlight-tower',
  'texas-state-capitol','paramount-theatre','moody-center','french-legation','saint-mary-cathedral',
  'st-davids-church','st-edwards-main','littlefield-building','jones-center',
  'allens-boots','antones','gregory-gym','moody-theater','thinkery','victory-grill','mohawk',
  'us-capitol','white-house','lincoln-memorial','jefferson-memorial','supreme-court','union-station',
  'national-cathedral','national-mall','reflecting-pool','dc-war-memorial','capitol-reflecting-pool',
  'air-and-space','national-gallery-west','national-gallery-east','hirshhorn','botanic-garden',
  'building-museum','haupt-garden','basilica','old-post-office','national-zoo',
  'healy-hall','meridian-hill','key-bridge','tidal-basin','st-johns-church',
  'russell-senate','pan-american-union','franciscan-monastery','union-market','bartholdi-fountain',
  'douglass-bridge','capitol-columns','sculpture-garden','nationals-park','audi-field',
  'district-pier','kennedy-center','american-indian','portrait-gallery','holocaust-museum',
  'capital-one-arena','reagan-building','arena-stage','institute-of-peace'];
const sides={flatiron:{bearing:-166},'fenway-park':{lift:27},
  // A pool is a hole in the ground, so this one keeps its plaza and trees.
  memorial:{scene:[-1744,-2985],lift:47,bearing:205,reach:132},
  oculus:{lift:14,bearing:-75},'shops-at-hudson-yards':{lift:6,bearing:80},...JSON.parse(process.env.SIDES||'{}')};

// Swap the map's daylight for a warm key, a cool fill and a rim light, and
// leave everything that is not the building transparent.
function studio({x,y,near,far,scene}){
  const swap=(source,pairs)=>{
    for(const [a,b] of pairs){
      if(!source.includes(a))throw Error('The renderer changed. Update the studio light: '+a);
      source=source.replace(a,b);
    }
    return source;
  };
  const proto=WebGL2RenderingContext.prototype,load=proto.shaderSource,clear=proto.clearColor;
  if(!scene)proto.clearColor=function(){clear.call(this,0,0,0,0)};
  proto.shaderSource=function(shader,source){
    if(source.includes('vec3 day=base*'))source=swap(source,[
      ['vec3 day=base*(sky+direct*lit*(1.-shadow))*ao;',`
        vec3 flank=normalize(vec3(-sun.y,sun.x,.12));
        float fill=saturate(dot(n,flank)*.5+.5);
        float rise=smoothstep(-20.,260.,P.z);
        vec3 key=vec3(1.02,.84,.60)*lit*(1.-shadow);
        vec3 soft=mix(vec3(.33,.37,.50),vec3(.58,.63,.75),fill*.55+.45*saturate(n.z*.5+.5));
        vec3 day=pow(base,vec3(1.22))*(soft+key)*ao*(.90+.14*rise);`],
      ['day+=mix(vec3(.766,.908,1.),vec3(1.,.71,.443),lowSun)*spec*glaze;',`
        vec3 mirrorRay=reflect(-v,n);
        float glow=smoothstep(-.35,.75,mirrorRay.z);
        float strip=smoothstep(.55,1.,dot(normalize(mirrorRay.xy+1e-5),normalize(sun.xy)));
        day+=glaze*(vec3(.30,.42,.56)*glow+vec3(1.,.72,.42)*strip*.75+vec3(1.,.8,.55)*spec*.5);
        day+=vec3(1.,.83,.62)*pow(1.-abs(dot(v,n)),4.)*.20;
        day=mix(day,.72+.27*(1.-exp(-(day-.72)/.27)),step(.72,day));`],
      ['c+=emissive*smoothstep(.23,.964,night);',`
        c*=1.-.40*night;
        c+=night*(vec3(.34,.40,.78)*lit*base*.55+vec3(.42,.36,.80)*pow(1.-abs(dot(v,n)),5.)*.16);
        c+=emissive*1.06*smoothstep(.23,.964,night);`],
      ...scene?[]:[['float alpha=receiver&&reflectance>=0.?0.:1.;',
       'float alpha=1.;if(k==0){c=vec3(0.);alpha=shadow*mix(.34,.5,night)*(1.-smoothstep('+near.toFixed(1)+','+far.toFixed(1)+',distance(P.xy,vec2('+x.toFixed(2)+','+y.toFixed(2)+'))));}'],
      ['color=vec4(mix(surface.rgb,fog,max(mist,dissolve)),surface.a);','color=surface;']]
    ]);
    else if(scene);
    else if(source.includes('uniform vec3 center')&&source.includes('horizon'))
      source=source.replace(/color\s*=\s*vec4\([^;]*;/,'color=vec4(0.);');
    else if(source.includes('uniform bool keepSurface'))source=swap(source,[
      // Keep the contact shadow for the opacity. A soft edge is not water.
      ['vec3 shadeSurface(','float ao=0.;\nvec3 shadeSurface('],['float ao=min(','ao=min('],
      ['bool water=abs(','bool water=false&&abs('],
      ['color=vec4(refine(raw,z),keepSurface?texelColor.a:1.);',
       'float a=texelColor.a;color=vec4(raw,max(a,(1.-a)*ao*1.1));']
    ]);
    return load.call(this,shader,source);
  };
  const get=HTMLCanvasElement.prototype.getContext;
  HTMLCanvasElement.prototype.getContext=function(kind,options){
    return get.call(this,kind,kind==='webgl2'?{...options,alpha:true,preserveDrawingBuffer:true}:options);
  };
}

// Runs in the page. Crops the cutout and sets it on its backdrop.
function compose({theme,tall,box,crop,hue,scene}){
  const source=document.querySelector('main canvas'),w=source.width,h=source.height,night=theme==='night';
  const c=document.createElement('canvas');c.width=800;c.height=960;
  const g=c.getContext('2d');g.imageSmoothingQuality='high';
  if(scene){g.drawImage(source,0,0,800,960);return c.toDataURL('image/webp',.88).split(',')[1]}
  // Warm stone stands on blue, blue glass on a sunrise, white on sea green.
  const [top,middle,low,halo]={
    warm:night?['#0a1130','#1c2a63','#4a559f','#8f94f0']:['#2f86d2','#7fbfec','#dcf0f5','#ffffff'],
    cool:night?['#120f35','#3a2a6e','#a0598c','#ff9d7a']:['#f29a74','#f9c199','#fdebd3','#fff7e6'],
    pale:night?['#071a33','#104a6b','#2f8c98','#7fe3dc']:['#1f9aa6','#6cc9c6','#dff3e6','#ffffff']
  }[hue];
  const wash=g.createLinearGradient(0,0,0,960);
  wash.addColorStop(0,top);wash.addColorStop(.55,middle);wash.addColorStop(1,low);
  g.fillStyle=wash;g.fillRect(0,0,800,960);
  const bw=(box.x1-box.x0)*w,bh=(box.y1-box.y0)*h;
  // The building always runs off the bottom, so it never floats.
  const k=tall?Math.max(Math.min(800*.56/bw,960*1.75/bh),960*1.4/bh):800/(crop.s*w);
  const x=tall?400-box.middle*w*k:-crop.x*w*k;
  const y=tall?960*.075-box.y0*h*k:-crop.y*h*k;
  const sun=g.createRadialGradient(400,tall?380:470,20,400,tall?380:470,560);
  sun.addColorStop(0,halo+(night?'70':'d8'));sun.addColorStop(1,halo+'00');
  g.fillStyle=sun;g.fillRect(0,0,800,960);
  g.drawImage(source,x,y,w*k,h*k);
  if(tall){
    // The lower floors sink into the light.
    const mist=g.createLinearGradient(0,700,0,960);
    mist.addColorStop(0,low+'00');mist.addColorStop(1,low+(night?'c8':'d8'));
    g.fillStyle=mist;g.fillRect(0,700,800,260);
  }
  return c.toDataURL('image/webp',.88).split(',')[1];
}

let bytes=0,count=0;
const failed=[];
await session(async(browser,origin)=>{
  const worker=async()=>{
    for(let job;job=jobs.shift();)await take(job).catch(e=>e.message.startsWith('No close crop')?take([...job,'view']):Promise.reject(e))
      .catch(e=>failed.push(job[1].id+': '+e.message.split('\n')[0]));
  };
  const take=async job=>{
      const [city,m,doc,again]=job,errors=[],view=again||inCity.includes(m.id);
      const page=await browser.newPage({viewport:{width:W,height:H}});
      page.on('pageerror',e=>errors.push(e.message));
      const set=sides[m.id]||{},scene=!!(set.scene||view);
      await page.addInitScript(studio,{scene,x:m.position[0],y:m.position[1],near:m.radius*.9,far:m.radius*1.3+Math.min(m.height,m.radius*2)*.9});
      await page.route('**/tiles/'+city+'/**',route=>{
        const url=route.request().url();
        if(url.endsWith('/city.json'))return route.fulfill({json:{...doc,landmarks:view?doc.landmarks:[m],...scene?{}:{overview:undefined,terrain:undefined,pavement:undefined,ceilings:undefined}}});
        return scene||url.includes('/landmarks/')?route.continue():route.fulfill({status:404,body:''});
      });
      await page.goto(`${origin}/render.html?city=${city}&scale=2.7&locked`);
      await page.waitForFunction(()=>window.map?.city).catch(()=>{throw Error(m.id+' '+errors.join('\n'))});
      // Buildings wait for the first streets, and the studio has none.
      if(!scene)await page.evaluate(()=>{
        if(map.stream?.groundOnly===undefined)throw Error('The loader changed. Let the building through without streets');
        map.stream.groundOnly=false;
      });
      const slim=m.height/(m.radius*2),tall=slim>.8,size=Math.max(m.height,m.radius*1.7),rad=Math.PI/180;
      // Stand low beside a tower. Rise only as far as a wide roof needs.
      const lift=tall?0:set.lift??5,reach=size*2.1;
      const [lng,lat]=doc.origin.map((v,i)=>v+m.position[i]/doc.scale[i]);
      if(view){
        // Parks, bridges and stations have no single face. Show them in the
        // city from the view their author chose.
        for(const theme of ['day','night']){
          await page.evaluate(async({id,night})=>{map.setLight(night);map.show(id,{duration:0});await map.whenIdle()},{id:m.id,night:+(theme==='night')});
          const data=Buffer.from(await page.evaluate(compose,{theme,scene}),'base64');
          bytes+=data.length;count++;
          await writeFile(`${out}/${city}/${m.id}-${theme}.webp`,data);
        }
        if(errors.length)throw Error(m.id+' '+errors.join('\n'));
        await page.close();
        return;
      }
      if(scene){
        const [x,y]=set.scene,d=set.reach,b=set.bearing*rad,at=(u,v)=>[doc.origin[0]+u/doc.scale[0],doc.origin[1]+v/doc.scale[1]],f=d*Math.cos(lift*rad);
        for(const theme of ['day','night']){
          await page.evaluate(async({shot,night,sun})=>{map.lookAt(shot).setLight(night,{sun});await map.whenIdle()},{night:+(theme==='night'),sun:[set.bearing+(set.sun??228),50],
            shot:{target:[...at(x,y),0],eye:[...at(x-Math.sin(b)*f,y-Math.cos(b)*f),d*Math.sin(lift*rad)],fieldOfView:40,datum:'city',visibility:30000}});
          const data=Buffer.from(await page.evaluate(compose,{theme,scene}),'base64');
          bytes+=data.length;count++;
          await writeFile(`${out}/${city}/${m.id}-${theme}.webp`,data);
        }
        if(errors.length)throw Error(m.id+' '+errors.join('\n'));
        await page.close();
        return;
      }
      const flat=reach*Math.cos(lift*rad);
      let bearing=set.bearing??m.bearing;
      const place=()=>[lng-Math.sin(bearing*rad)*flat/doc.scale[0],lat-Math.cos(bearing*rad)*flat/doc.scale[1],
        tall?Math.max(8,m.height*.2):m.height*.5+reach*Math.sin(lift*rad)];
      const shot={target:[lng,lat,m.height*.5],eye:place(),fieldOfView:40,datum:'city',visibility:30000};
      const look=(theme)=>page.evaluate(async({shot,theme,sun})=>{
        map.lookAt(shot).setLight(theme==='night'?1:0,{sun});
        await map.whenIdle();
        const s=document.querySelector('main canvas'),c=document.createElement('canvas');c.width=360;c.height=432;
        const g=c.getContext('2d');g.drawImage(s,0,0,360,432);
        const p=g.getImageData(0,0,360,432).data,cols=Array(360).fill(0),rows=Array(432).fill(0);let r=0,b=0,pale=0,all=0;
        for(let y=0;y<432;y++)for(let x=0;x<360;x++){const i=(y*360+x)*4;
          if(p[i+3]>200){cols[x]++;rows[y]++;r+=p[i];b+=p[i+2];all++;
            const hi=Math.max(p[i],p[i+1],p[i+2]),lo=Math.min(p[i],p[i+1],p[i+2]);if(hi>140&&hi-lo<46)pale++}}
        // A thin rail on the ground must not shrink the building. A spire counts.
        const wide=n=>n>4,any=n=>n>0;
        // For a low building, find the largest crop whose bottom edge is all
        // building and whose top edge is mostly open, with no gaps between.
        const filled=(x,y)=>x>=0&&y>=0&&x<360&&y<432&&p[(y*360+x)*4+3]>200;
        let crop;
        for(let s=.96;s>.2&&!crop;s-=.02){
          const a=Math.round(360*s),b=Math.round(432*s);let best=0;
          for(let y=-b>>1;y+b<432;y+=4)for(let x=0;x+a<=360;x+=4){
            let floor=0,roof=0,sides=0,solid=0;
            for(const q of [.3,.5,.7])for(let i=0;i<=10;i++)solid+=filled(x+Math.round(a*q),y+Math.round(b*(.34+.65*i/10)));
            for(let i=0;i<=20;i++){
              const u=x+Math.round((a-1)*i/20),v=y+Math.round((b-1)*i/20);
              floor+=filled(u,y+b-1)&&filled(u,y+b-1-Math.round(b*.08));roof+=filled(u,y+Math.round(b*.1));
              sides+=filled(x,v)+filled(x+a-1,v);
            }
            if(floor<21||roof>9||solid<33)continue;
            const score=100-Math.abs(x+a/2-(cols.findIndex(wide)+cols.findLastIndex(wide))/2)-roof+sides*.2;
            if(score>best){best=score;crop={x:x/360,y:y/432,s}}
          }
        }
        // Center on the upper half. A plaza below the frame has no say.
        const first=rows.findIndex(any),half=first+(rows.findLastIndex(any)-first)/2;let left=360,right=0;
        for(let y=first;y<half;y++)for(let x=0;x<360;x++)if(filled(x,y)){left=Math.min(left,x);right=Math.max(right,x+1)}
        return {crop,middle:(left+right)/720,x0:cols.findIndex(wide)/360,x1:(cols.findLastIndex(wide)+1)/360,y0:rows.findIndex(any)/432,y1:(rows.findLastIndex(any)+1)/432,warm:r/b,pale:pale/all};
      },{shot,theme,sun:[bearing+180+48,tall?30:44]});
      let box=await look('day');
      if(box.x0<0||!(box.x1>box.x0))throw Error('Nothing drawn for '+m.id+' '+errors.join('\n'));
      // A tower seen square on looks flat. Turn it until a corner shows.
      if(slim>1.7&&!set.bearing)for(const turn of [-30,30]){
        const before=[bearing,box];
        bearing=(set.bearing??m.bearing)+turn;shot.eye=place();
        const next=await look('day');
        if(next.x1-next.x0>(before[1].x1-before[1].x0)*1.3)box=next;
        else{[bearing,box]=before;shot.eye=place()}
      }
      const spread=2*Math.max(.5-box.x0,box.x1-.5,.5-box.y0,box.y1-.5);
      shot.fieldOfView=Math.max(5,Math.min(80,2*Math.atan(Math.tan(20*rad)*spread/.94)/rad));
      let hue,crop;
      if(!tall){
        // Aim the lens at the crop and shoot again at full detail.
        box=await look('day');
        for(const turn of [35,-35,80,-80]){
          if(box.crop)break;
          bearing=(set.bearing??m.bearing)+turn;shot.eye=place();box=await look('day');
        }
        if(!box.crop){await page.close();throw Error('No close crop for '+m.id)}
        const [ex,ey,ez]=shot.eye,t=shot.target,f=[(t[0]-ex)*doc.scale[0],(t[1]-ey)*doc.scale[1],t[2]-ez];
        const d=Math.hypot(...f),n=f.map(v=>v/d),l=Math.hypot(n[0],n[1]),right=[n[1]/l,-n[0]/l,0];
        const up=[-n[2]*n[0]/l,-n[2]*n[1]/l,l],half=Math.tan(shot.fieldOfView*rad/2),c=box.crop;
        const u=(c.x+c.s/2-.5)*2*half*W/H,v=(.5-c.y-c.s/2)*2*half;
        const aim=n.map((q,i)=>q+right[i]*u+up[i]*v);
        shot.target=[ex+aim[0]*d/doc.scale[0],ey+aim[1]*d/doc.scale[1],ez+aim[2]*d];
        shot.fieldOfView=2*Math.atan(half*c.s*1.12/Math.hypot(...aim))/rad;
        crop=(await look('day')).crop;
        if(!crop)throw Error('Lost the close crop for '+m.id);
      }
      for(const theme of ['day','night']){
        box=await look(theme);hue??=box.warm>1?'warm':box.pale>.42&&box.warm>.9?'pale':'cool';
        const data=Buffer.from(await page.evaluate(compose,{theme,tall,box,crop,hue}),'base64');
        bytes+=data.length;count++;
        await writeFile(`${out}/${city}/${m.id}-${theme}.webp`,data);
      }
      if(errors.length)throw Error(m.id+' '+errors.join('\n'));
      await page.close();
  };
  await Promise.all([worker(),worker(),worker()]);
});
console.log(count,'portraits',(bytes/1e6).toFixed(1),'MB');
if(failed.length){console.error(failed.join('\n'));process.exitCode=1}
