import assert from 'node:assert/strict';
import test from 'node:test';
import {source} from './modules.mjs';

const {roadType,street,upright}=await source('src/labels/type.ts');
const {track}=await source('src/labels/track.ts');
const {overlaps}=await source('src/labels/collision.ts');

test('street hierarchy grows continuously and hides small roads first',()=>{
  for(const rank of [83,165,200]){
    let last=roadType(rank,10);
    for(let i=1001;i<=2100;i++){
      const cur=roadType(rank,i/100);
      assert.ok(cur.size>=last.size&&cur.size-last.size<.02);
      assert.ok(cur.opacity>=last.opacity&&cur.opacity-last.opacity<.02);
      assert.ok(cur.repeat<=last.repeat);
      last=cur;
    }
    assert.equal(last.opacity,1);
  }
  assert.equal(roadType(200,12.2).opacity,0);
  assert.equal(roadType(200,14.6).opacity,1);
  assert.equal(roadType(83,14.6).opacity,0);
});

test('street names keep their locale and ordinal exceptions',()=>{
  for(const [full,short] of [['West 22 Street','W 22nd St'],['East 111 Street','E 111th St'],
    ['5 Avenue','5th Ave'],['Street 17','St 17'],['11 Street','11th St'],['Avenue A','Ave A'],
    ['West Street','West St'],['East 23 Street','E 23rd St']])assert.equal(street(full,'new-york'),short);
  assert.equal(street('South 12 Avenue','other'),'South 12 Avenue');
});

test('vertical names stay legible through small bearing reversals',()=>{
  let angle;
  for(const offset of [-.012,.01,-.08,.03,-.012]){
    angle=upright(Math.PI/2+offset,angle);
    assert.ok(Math.abs(angle+Math.PI/2)<.1);
  }
  assert.deepEqual(track([0,0,78,0,78,50],39,0,0),[-39,39]);
  assert.equal(track([0,0,80,0],40,10,0),undefined);
  const road={x:0,y:0,w:48,h:7,s:-1,c:0};
  assert.equal(overlaps(road,{...road,x:15}),false);
  assert.equal(overlaps(road,{...road,x:12}),true);
  assert.equal(overlaps(road,{...road,x:22,y:30,c:1,s:0}),true);
});

test('label ink is reused, bounded and released even when a row wraps',async()=>{
  const {LabelAtlas}=await source('src/labels/atlas.ts');
  const atlas=new LabelAtlas(),images=[];
  let paints=0,draws=0;
  const ownerDocument={createElement(){
    const canvas={getContext:()=>({canvas,setTransform(){},resetTransform(){},clearRect(){}})};
    images.push(canvas);
    return canvas;
  }};
  const target={canvas:{ownerDocument},drawImage(image,x,y,w,h){
    assert.ok(x>=0&&x+w<=image.width&&y+h<=image.height);
    draws++;
  }};
  const draw=(name,width=150)=>atlas.draw(target,name,width,()=>paints++);
  assert.ok(draw('day 5th Ave')&&draw('day 5th Ave'));
  assert.equal(paints,1);
  assert.equal(draws,2);
  assert.ok(draw('night 5th Ave'));
  assert.equal(paints,2);
  for(let i=0;i<200;i++)assert.ok(draw('street '+i));
  assert.ok(images.reduce((n,image)=>n+4*image.width*image.height,0)<=2*1024*1024);
  const before=paints;
  assert.ok(draw('day 5th Ave'));
  assert.equal(paints,before+1);
  assert.equal(draw('oversize',900),false);
  assert.equal(draw('tall',Infinity),false);
  atlas.clear();
  assert.ok(images.every(image=>image.width===0));
  assert.ok(draw('another city'));
  atlas.clear();
  assert.equal(atlas.draw({canvas:{ownerDocument:{createElement:()=>({getContext:()=>null})}}},
    'no surface',120,()=>assert.fail()),false);
});

const {Labels}=await source('src/labels.ts');
const {Camera,toGeo}=await source('src/camera.ts');
const {clearance,obstacles}=await source('src/labels/collision.ts');
const city={id:'new-york',origin:[-74,40.7],scale:[84500,111000],landmarks:[]};
const view=(zoom,landmarks=[],bearing=0)=>new Camera({...city,landmarks},
  {center:city.origin,zoom,bearing,pitch:0,altitude:0},390,844);
const model=(id,group,x,y,order)=>({id,name:id,position:[x,y,0],height:65,radius:30,order,group});
function captions(options){
  const labels=new Labels({getContext:()=>({measureText:text=>({width:8*text.length,actualBoundingBoxLeft:4*text.length,
    actualBoundingBoxRight:4*text.length,actualBoundingBoxAscent:8,actualBoundingBoxDescent:7})})});
  labels.city=city.id;
  labels.configure(options);
  return labels;
}

test('tilted views hide distant captions except selected destinations',()=>{
  const pose={center:city.origin,zoom:15,pitch:65,bearing:0,altitude:0};
  const camera=new Camera(city,pose,1100,720);
  const park={x:0,y:camera.distance*.25,role:1,text:'Near',rank:145,angle:0};
  const far={...park,y:camera.distance*.7,text:'Far'};
  const labels=[park,far];
  const l=captions();
  assert.deepEqual(l.layout(camera,[{labels}]).map(p=>p.text),['Near']);
  const tower=model('Tower','tower',0,far.y,1);
  const skyline=new Camera({...city,landmarks:[tower]},pose,1100,720);
  assert.deepEqual(l.layout(skyline,[]),[]);
  const landmark=model('Gardens','park',0,far.y,1);
  const c=new Camera({...city,landmarks:[landmark]},pose,1100,720);
  assert.deepEqual(l.layout(c,[]),[]);
  l.configure({destination:landmark.id});
  assert.deepEqual(l.layout(c,[]).map(p=>p.text),['Gardens']);
});

test('survey districts are opt-in and leave space for parks',()=>{
  const district={x:0,y:0,role:2,text:'Midtown',rank:170,angle:0};
  const park={...district,role:1,text:'Green',rank:120};
  const names=(options,labels)=>captions(options).layout(view(14),[{labels}]).map(p=>p.text);
  assert.deepEqual(names(undefined,[district,park]),['Green']);
  assert.deepEqual(names({priorities:{district:1}},[district]),['MIDTOWN']);
});

test('building detail is earned by proximity, with room for stations and selected places',()=>{
  const landmarks=[model('plain','tower',0,0),model('station','station',0,240),model('venue','sport',0,-240,1)];
  const l=captions();
  const names=zoom=>l.layout(view(zoom,landmarks),[]).map(p=>p.text);
  assert.deepEqual(names(14).sort(),['station','venue']);
  assert.ok(names(16.7).includes('plain'));
  l.configure({priorities:{transit:0},preferredLandmarks:['plain']});
  assert.deepEqual(names(14).sort(),['plain','venue']);
  l.configure({priorities:{landmark:0},destination:'plain'});
  assert.deepEqual(names(14).sort(),['plain','station']);
  l.configure();
  assert.ok(!names(14).includes('plain'));
  const blocks=Array.from({length:16},(_,i)=>model('tower '+i,'tower',i%2?60:-60,45*(Math.floor(i/2)-3)));
  const close=l.layout(view(16.9,blocks),[]);
  assert.ok(close.length>=2&&close.length<=6);
});

test('subway stops hold their place, leave room for streets and defer to modeled stations',()=>{
  const at=(name,x,y)=>({name,kind:'station',center:toGeo(city,[x,y])});
  const avenue={x:0,y:0,text:'5 Avenue',role:0,rank:189,angle:0};
  const l=captions(),names=(zoom,options,landmarks,labels=[])=>{
    if(options)l.configure(options);
    return l.layout(view(zoom,landmarks),[{labels}]).map(p=>p.text);
  };
  assert.deepEqual(names(16.5,undefined,[],[avenue]),['5th Ave']);
  const places=[at('23 St',0,0)];
  assert.deepEqual(names(16.5,{places},[],[avenue]),['23 St'],'a stop replaces a street name that can move');
  assert.deepEqual(names(15.5),[],'stops wait until single blocks are clear');
  assert.deepEqual(names(16.5,{places,priorities:{transit:0}}),[]);
  const width=colors=>{
    l.configure({places:[{...places[0],colors}]});
    return l.layout(view(16.5),[])[0].w;
  };
  const colors=['#d82233','#009952','#0062cf','#8e5c33','#f6bc26','#7c858c'];
  assert.equal(width(['#d82233']),width(),'one line fits under any name');
  assert.ok(width(colors)>width()&&width(colors)>=25,'a row of dots reserves its width');
  const hall=model('Terminal','station',40,0);
  assert.deepEqual(names(16.5,{places},[hall]),['Terminal']);
  const many=Array.from({length:60},(_,i)=>at('Stop '+i,(i%6-2.5)*110,(Math.floor(i/6)-4.5)*110));
  const count=names(16.2,{places:many}).length;
  assert.ok(count>=3&&count<=6,`${count} stops on a phone`);
});

test('a stop is never drawn over a building',()=>{
  const l=captions({places:[{name:'23 St',kind:'station',center:city.origin}]});
  // One 60 m block, 40 m on a side.
  const block=(x,y)=>({labels:[],field:{x:x-20,y:y-20,step:4,width:10,height:10,top:60,
    values:new Uint16Array(100).fill(600)}});
  const names=(pitch,zoom,batch)=>l.layout(new Camera(city,{center:city.origin,zoom,pitch,bearing:0,altitude:0},900,700),
    [batch]).map(p=>p.text);
  for(const zoom of [16.2,17,18]){
    assert.deepEqual(names(50,zoom,block(0,-45)),[],'behind a tower at '+zoom);
    assert.deepEqual(names(50,zoom,block(0,45)),['23 St'],'in front of a tower at '+zoom);
    assert.deepEqual(names(0,zoom,block(0,0)),[],'under a roof at '+zoom);
  }
});

test('a name selected at an intermediate zoom settles with the same contrast',()=>{
  const l=captions(),batches=[{labels:[{x:0,y:0,role:1,text:'Fort Reno',rank:139,angle:0}]}];
  const at=zoom=>l.layout(view(zoom),batches);
  assert.equal(at(11.3).length,0);
  assert.equal(at(11.8)[0].opacity,1);
  assert.equal(at(12.8)[0].opacity,1);
  assert.equal(at(11.58)[0].opacity,1,'hold the incumbent during a slight zoom reversal');
  assert.equal(at(11.3).length,0);
  assert.equal(at(11.58).length,0,'avoid re-entry until the zoom passes the upper threshold');
});

test('a whole rotated name clears controls, even when the anchor itself is free',()=>{
  const box={x:90,y:200,c:Math.SQRT1_2,s:Math.SQRT1_2,w:64,h:8};
  const [corner,across]=obstacles([{x:125,y:153,width:20,height:20},{x:127,y:238,width:35,height:10},
    {x:0,y:0,width:0,height:900},{x:NaN,y:0,width:150,height:100}]);
  assert.ok(clearance(box,corner)>0);
  assert.ok(clearance(box,across)<0);
  const primary={x:0,y:0,role:1,text:'Green',rank:139,angle:0},alt={...primary,y:400};
  const b=[{labels:[primary,alt]}],l=captions();
  assert.equal(l.layout(view(14),b)[0].anchor,primary);
  l.configure({safeAreas:[{x:210,y:400,width:120,height:55}]});
  assert.equal(l.layout(view(14),b)[0].anchor,alt);
  l.configure({safeAreas:[{x:0,y:0,width:390,height:844}]});
  assert.deepEqual(l.layout(view(14),b),[]);
});

test('category weights, an app destination and the position marker participate in the same layout',()=>{
  const road={x:0,y:0,text:'5 Avenue',role:0,rank:189,angle:0};
  const b=[{labels:[road,{...road,text:'Common',role:1,rank:130}]}];
  const l=captions(),c=view(14);
  assert.equal(l.layout(c,b)[0].text,'Common');
  l.configure({priorities:{majorRoad:2}});
  assert.equal(l.layout(c,b)[0].text,'5th Ave');
  l.configure({destination:{name:'Meet here',center:city.origin}});
  assert.equal(l.layout(c,b)[0].text,'Meet here');
  assert.ok(l.reserve([195,422],31));
  assert.deepEqual(l.layout(c,b),[]);
  assert.ok(!l.reserve([195,422],31));
  assert.ok(l.reserve());
  assert.equal(l.layout(c,b)[0].text,'Meet here');
});

test('street samples survive promotion from next turn to current street',async()=>{
  const {RouteLabels}=await source('src/labels/route.ts');
  const coordinates=[[0,-150],[0,-3],[0,0],[0,0],[12,0],[210,0]].map(p=>toGeo(city,p));
  const current={name:'5 Avenue',from:0,to:2},next={name:'East 22 Street',from:2,to:5};
  const a=new RouteLabels(city,{coordinates,current,next});
  const b=new RouteLabels(city,{coordinates,current:next});
  const anchors=r=>r.names.filter(p=>p.text===next.name).map(p=>[p.x,p.y,p.side]);
  assert.deepEqual(anchors(a),anchors(b));
  assert.ok(anchors(b).length>=4);
  const c=view(16);
  a.project(c);
  const label={x:195,y:422,w:40,h:12,c:1,s:0};
  assert.ok(a.covers(label));
  assert.ok(a.covers({...label,x:300}));
  assert.ok(!a.covers({...label,y:300}));
});

test('coarse and fine tiles agree on one street anchor without merging other blocks',()=>{
  const a={x:1,y:1,role:0,text:'5 Avenue',rank:185,angle:.2};
  const next={...a,x:1.5,y:.75,angle:.2+Math.PI};
  const distant={...a,x:4};
  const l=captions();
  const run=labels=>l.layout(view(17),[{labels}]);
  const [old]=run([a]);
  const [fine]=run([next]);
  assert.deepEqual([fine.x,fine.y,fine.key],[old.x,old.y,old.key]);
  assert.notEqual(run([distant])[0].key,old.key);
  assert.deepEqual(run([]),[]);
});

test('a route that passes the camera still protects the visible part of the line',async()=>{
  const {RouteLabels}=await source('src/labels/route.ts');
  const coordinates=[[0,0],[0,-500]].map(p=>toGeo(city,p));
  const route=new RouteLabels(city,{coordinates,current:{name:'Main',from:0,to:1}});
  const c=new Camera(city,{center:city.origin,zoom:19,pitch:65,altitude:0,bearing:0},390,844);
  assert.ok(Number.isNaN(c.project(0,-500)[0]));
  route.project(c);
  const p={x:195,y:642,w:20,h:15,c:1,s:0};
  assert.ok(route.covers(p));
  assert.ok(!route.covers({...p,x:250}));
});

test('a high category weight cannot displace a preferred model or destination',()=>{
  const c=view(14,[model('station','station',0,0),model('tower','building',0,0)]);
  const priorities={transit:2};
  const l=captions({priorities});
  assert.equal(l.layout(c,[])[0].text,'station');
  l.configure({priorities,preferredLandmarks:['tower']});
  assert.deepEqual(l.layout(c,[]).map(p=>p.text),['tower']);
  l.configure({priorities,preferredLandmarks:['tower'],destination:'station'});
  assert.deepEqual(l.layout(c,[]).map(p=>p.text),['station']);
});

function painter(){
  const l=captions();
  Object.assign(l,{canvas:{width:390,height:844},erase(){},paint(){},reduce:{matches:false}});
  l.ctx.scale=()=>{};
  return l;
}

test('text turns upright only while transparent, even when motion stops part way',()=>{
  const road={x:0,y:0,text:'Crossing',role:0,rank:185,angle:0};
  const l=painter(),c=view(16);
  const [p]=l.layout(c,[{labels:[road]}]);
  const angle=80*Math.PI/180;
  l.active.set(p.key,{...p,alpha:1,angle:angle-Math.PI});
  p.alpha=1;p.angle=angle;
  let hidden=false;
  for(let i=0;i<30;i++){
    l.last=performance.now()-16;
    if(!l.fade(c,[p],0,1))break;
    if(!p.alpha)hidden=true;
    if(!hidden)assert.ok(p.angle<0);
  }
  assert.ok(hidden);
  assert.equal(p.angle,angle);
  assert.equal(p.alpha,1);
});

test('two retreating labels cannot run through one another during a fast pinch',()=>{
  const road={x:0,y:0,text:'North',role:0,rank:185,angle:0};
  const b=[{labels:[road,{...road,y:40,text:'South'}]}];
  const l=painter(),items=l.layout(view(17),b);
  assert.equal(items.length,2);
  for(const p of items){p.alpha=1;l.active.set(p.key,p);}
  l.fade(view(13),[],0,1);
  assert.equal(l.active.size,1);
});
