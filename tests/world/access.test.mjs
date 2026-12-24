import test from 'node:test';
import assert from 'node:assert/strict';
import {source} from '../modules.mjs';

const {driveway}=await source('src/access.ts');
const {share,replaced}=await source('src/access.ts');
const {lotRegion}=await source('src/lot.ts');
const lot=(more={})=>({id:'home',name:'Home',origin:[2.35,48.85],scale:[73300,111200],attribution:[],
  place:{id:'home',name:'Home',center:[2.35,48.85],zoom:20,pitch:60,bearing:0,altitude:0},
  ground:[[-10,-15],[10,-15],[10,15],[-10,15]],replace:[[[-6,-5],[6,-5],[6,6],[-6,6]]],
  driveway:{path:[[3,-5],[3,-14]],width:4,color:'#c8c2b6'},...more});
const site=more=>lotRegion(lot(more));
const degrees=(r,points)=>points.map(([x,y])=>[r.origin[0]+x/r.scale[0],r.origin[1]+y/r.scale[1]]);
const metres=(r,feature)=>feature.geometry.coordinates[0].map(p=>p.map((v,i)=>(v-r.origin[i])*r.scale[i]));
const near=(a,b)=>assert.ok(Math.hypot(a[0]-b[0],a[1]-b[1])<.02,a+' is not '+b);

const middle=ring=>{const n=(ring.length-1)/2;return ring.slice(0,n).map((p,i)=>{const q=ring[2*n-1-i];return [(p[0]+q[0])/2,(p[1]+q[1])/2];});};

test('a driveway runs straight out to the street in front of it',()=>{
  const r=site(),line=middle(metres(r,driveway(r,r.access[0],[
    degrees(r,[[-60,4],[60,4]]),degrees(r,[[14,-60],[14,60]]),degrees(r,[[-60,-22],[60,-22]])])));
  near(line[0],[3,-5]);near(line.at(-1),[3,-22]);
  assert.ok(line.every(p=>Math.abs(p[0]-3)<.02),'no sideways bend');
});

test('a driveway turns gently into an angled street',()=>{
  const r=site(),line=middle(metres(r,driveway(r,r.access[0],[degrees(r,[[-40,-50],[60,0]])])));
  const [x,y]=line.at(-1);
  assert.ok(Math.abs(y-(x+40)/2+50)<.05,'ends on the street');
  let turn=0;
  for(let i=1;i<line.length-1;i++){
    const a=Math.atan2(line[i][1]-line[i-1][1],line[i][0]-line[i-1][0]);
    const b=Math.atan2(line[i+1][1]-line[i][1],line[i+1][0]-line[i][0]);
    turn=Math.max(turn,Math.abs(b-a));
  }
  assert.ok(turn<.15,'no kink: '+turn);
});

test('a driveway without a street ahead ends with the site',()=>{
  const r=site();
  for(const streets of [[],[degrees(r,[[-60,-90],[60,-90]])],[degrees(r,[[-60,30],[60,30]])]])
  {
    const drive=driveway(r,r.access[0],streets),line=middle(metres(r,drive));
    assert.equal(drive.properties.joined,false);near(line.at(-1),[3,-14]);
  }
});

test('a driveway that already ends at the street does not cross it',()=>{
  const r=site(),drive=driveway(r,r.access[0],[degrees(r,[[-60,-14.5],[60,-14.5]]),degrees(r,[[-60,-30],[60,-30]])]);
  assert.equal(drive.properties.joined,true);
  near(middle(metres(r,drive)).at(-1),[3,-14]);
});

test('a lot can have any outline',()=>{
  const r=site({ground:[[-20,-20],[20,-20],[20,0],[0,0],[0,20],[-20,20]]}),{width,values}=r.coverage,mask=atob(values),cell=(r.bounds[2]-r.bounds[0])/width;
  const at=(x,y)=>mask.charCodeAt(Math.floor(y/cell+width/2)*width+Math.floor(x/cell+width/2));
  assert.deepEqual([at(-10,10),at(10,-10),at(10,10)],[255,255,0]);
});

test('a model replaces its own building and leaves its neighbors',()=>{
  const {replace}=lot(),box=(w,s,e,n)=>[[w,s],[e,s],[e,n],[w,n]];
  for(const [name,ring,hides] of [
    ['the same house, two metres off',box(-4,-3,8,8),true],
    ['an extension under the model',box(4,4,7,8),true],
    ['a row house next door',box(5.6,-5,17,6),false],
    ['a terrace around the model',box(-60,-5,60,6),false],
    ['a house across the street',box(-6,-60,6,-50),false]
  ])assert.equal(share(ring,replace)>=replaced,hides,name);
});
