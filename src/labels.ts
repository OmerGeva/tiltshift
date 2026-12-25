import {Camera,clamp,mix} from './camera';
import type {Batch} from './gl/scene';
import type {Landmark,Point,Vec3} from './types';
import {groundAt} from './terrain';
import {covered,hit} from './visibility';
import {shownModels} from './tiles/spatial';
import {darkLabels,face,labelInk,labelDepthLimit,ramp,roadStart,roadType,street,upright} from './labels/type';
import {LabelAtlas} from './labels/atlas';
import {LabelHistory} from './labels/continuity';
import {offset,RouteLabels} from './labels/route';
import {clearance,obstacles,overlaps,type Box} from './labels/collision';
import {category,landmarkImportance,maxLandmarks,landmarkLimit,modelStart,parkStart,points,priority,rankRoads,roomForRoad,stopLimit,type Caption,type LabelOptions} from './labels/policy';

interface Placement extends Box {
  key:string; anchor:Caption; text:string; inkWidth:number; size:number; angle:number; turn?:number;
  opacity:number; alpha:number; repeat:number; tier:number; score:number; limited:boolean;
}
interface Metric {width:number; inkWidth:number; text:string}

const labelLimit=(c:Camera)=>{
  const space=mix(27000,15300,ramp(13,16,c.view.zoom));
  return clamp(Math.ceil(c.width*c.height/space),9,86);
};

const maxPerspective=1.6;
const spacing=(role:number)=>role===2?'2.5px':role===0?'.13px':role===3?'-.15px':'-.12px';
// A key always refers to one world anchor. Snapping to a coarse grid can
// move the ink of a fully opaque label when two tiles trade places.
const keyFor=(a:Caption)=>a.id?a.id:a.role+' '+a.text+' '+a.x+' '+a.y+' '+(a.side??0);
// Follow the actual heading while fading, even beyond the upright range.
const aligned=(angle:number,last:number)=>Math.cos(angle-last)<0?angle+(angle<0?Math.PI:-Math.PI):angle;
// Role 3 covers landmarks and stops, which differ in color.
const inkKey=(a:Caption)=>a.stop?'s':a.role;
/** Distance between the dots of a stop with several lines. */
const dotStep=8.4;
// Center the collision box between the text and the rooftop ring.
const orbitLift=31,orbitCenter=12;
const conflicts=(p:Placement,q:Placement)=>overlaps(p,q)||
  p.text===q.text&&Math.hypot(p.x-q.x,p.y-q.y)<Math.max(p.repeat,q.repeat);

/** Include preferred models, destinations and station buildings. */
const countsAsLandmark=(a:Caption)=>a.id!==undefined&&a.group!=='park'&&!a.moving;

function blocked(c:Camera,batches:Batch[],a:Caption,x=a.x,y=a.y) {
  const end:[number,number,number]=[x,y,groundAt(c.city.relief,x,y)+(a.z??1.6)];
  for(const b of batches){
    if(!b.field || (a.id&&b.landmark===a.id))continue;
    if(hit(b.field,c.eye,end,1,b.offset)<.998)return true;
    if(a.stop&&covered(b.field,...end,b.offset))return true;
  }
  return false;
}

function caption(c:Camera,m:Landmark,batches:Batch[]):Caption {
  const [x,y,anchorZ]=m.anchor??[m.position[0],m.position[1],m.height];
  // A building's roof is relative to the model origin, even on a slope.
  const [ox,oy,base]=m.position;
  const roof=!m.motion&&(m.group==='tower'||m.group==='building');
  const z=roof?Math.max(anchorZ,base+m.height+groundAt(c.city.relief,ox,oy)-groundAt(c.city.relief,x,y)):anchorZ;
  const p=m.motion?batches.find(b=>b.landmark===m.id)?.offset:undefined;
  const alt=p?z+p[2]+groundAt(c.city.relief,x,y)-groundAt(c.city.relief,x+p[0],y+p[1]):z;
  const importance=landmarkImportance(m);
  const a:Caption={id:m.id,x:x+(p?.[0]??0),y:y+(p?.[1]??0),z:alt,angle:0,role:3,rank:0,
    text:m.name,importance,featured:importance>=80,group:m.group,
    buildingHeight:roof?m.height:undefined,moving:m.motion?m:undefined};
  if(!roof||m.height<45)return a;
  const field=batches.find(b=>b.landmark===m.id)?.field;
  if(!field?.tip)return a;
  a.roofModel=m;
  const set=([u,v,h]:Vec3)=>{
    a.x=u;a.y=v;a.z=h-groundAt(c.city.relief,u,v);
    return c.project(u,v,a.z);
  };
  const [tx,ty]=set(field.tip);
  if(tx>=0&&tx<=c.width&&ty>=48&&ty<c.height-6&&
     (c.eye[2]>=field.top||hit(field,c.eye,field.tip,1)>=.9999)&&!blocked(c,batches,a))return a;
  // Only use exposed horizontal roof patches. Include the tower itself in
  // the ray test so a rear setback cannot show through its own facade.
  const obstruction={index:-1};
  for(const shelf of field.shelves??[]){
    if(shelf[0][2]<field.top-m.height*.47)break;
    const rim:Vec3[]=[];
    for(const points of [shelf,rim])for(const point of points){
      const [sx,sy]=set(point);
      if(!(sx>10&&sx<c.width-10&&sy>=50&&sy<c.height-6))continue;
      if(hit(field,c.eye,point,.6,undefined,obstruction)<.99999){
        // A recessed deck can be hidden by its glass crown. Only accept
        // the actual lip bordering that deck, never a random wall height.
        if(points===shelf){
          const {index:i}=obstruction,{width:w,step,values}=field;
          const h=values[i]/10;
          if(h>point[2]+2&&h<point[2]+50&&h<field.top-5){
            const u=i%w,v=Math.floor(i/w);
            const r=Math.ceil(2.5/step);
            let deck=false,outside=false;
            for(let dy=-r;dy<=r;dy++)for(let dx=-r;dx<=r;dx++){
              if(u+dx<0||u+dx>=w||v+dy<0||v+dy>=field.height)continue;
              const z=values[i+dx+dy*w]/10;
              if(Math.abs(z-point[2])<1)deck=true;
              if(z<point[2]-4)outside=true;
            }
            if(deck&&outside)rim.push([field.x+(u+.5)*step,field.y+(v+.5)*step,h]);
          }
        }
        continue;
      }
      if(blocked(c,batches,a))continue;
      a.leader=(sx<c.width*.25?1:sx>c.width*.75?-1:sx<tx?-1:1)*29;
      return a;
    }
  }
  a.z=NaN;
  return a;
}

export class Labels {
  private ctx:CanvasRenderingContext2D;
  private active=new Map<string,Placement>();
  private metrics=new Map<string,Metric>();
  private atlas=new LabelAtlas();
  private city='';
  private last=0;
  private animation=0;
  // While the map moves, a search for names spreads over several frames. The
  // names it chose last follow the camera in every one of them.
  private held:Placement[]=[];
  /** The last complete layout, before individual labels fade in. */
  get placements():readonly Pick<Placement,'key'|'text'|'x'|'y'|'size'|'angle'|'opacity'>[]{return this.held;}
  private work?:Generator<void,Placement[]>;
  private options:LabelOptions={};
  private preferred=new Set<string>();
  private areas:Box[]=[];
  private marker?:Box;
  private extra?:Caption[];
  private route?:RouteLabels;
  private incumbents=new LabelHistory();
  private laid=0;
  private slice=0;
  private catchUp?:ReturnType<typeof setTimeout>;
  get fading(){return !!this.animation||this.catchUp!==undefined;}
  private reduce=globalThis.matchMedia?.('(prefers-reduced-motion: reduce)');
  constructor(private canvas:HTMLCanvasElement) {
    this.ctx=canvas.getContext('2d')!;
  }
  configure(options:LabelOptions={}) {
    if(this.fading)this.halt();
    this.options=options;
    this.preferred=new Set(options.preferredLandmarks);
    this.areas=obstacles(options.safeAreas??[]);
    this.extra=undefined;this.route=undefined;this.work=undefined;this.laid=0;
  }
  pick(x:number,y:number) {
    for(const p of this.active.values()){
      if(p.alpha>.5&&p.anchor.id&&Math.abs(p.x-x)<p.w&&Math.abs(p.y-y)<p.h)return p.anchor.id;
    }
  }
  private erase() {
    this.ctx.resetTransform();
    this.ctx.clearRect(0,0,this.canvas.width,this.canvas.height);
  }
  private forget(){this.work=undefined;this.held=[];this.laid=0;this.extra=undefined;this.route=undefined;this.incumbents.keep([]);}
  private halt(){
    cancelAnimationFrame(this.animation);this.animation=0;
    clearTimeout(this.catchUp);this.catchUp=undefined;
  }
  clear(){
    this.halt();this.forget();
    if(this.active.size)this.erase();
    this.active.clear();this.metrics.clear();
    this.atlas.clear();
  }
  private measure(a:Caption) {
    const key=a.role+' '+a.text;
    let cached=this.metrics.get(key);
    if(!cached){
      const text=a.role===0?street(a.text,this.city):a.role===2?a.text.toUpperCase():a.text;
      this.ctx.font=face(a.role);
      this.ctx.letterSpacing=spacing(a.role);
      this.ctx.textAlign='center';this.ctx.textBaseline='middle';
      const m=this.ctx.measureText(text);
      // Some scripts extend outside the advance or far above the baseline.
      // Give them space or use the original full-canvas text painter.
      const inkWidth=Math.max(m.actualBoundingBoxAscent,m.actualBoundingBoxDescent)>13?Infinity:
        Math.max(m.width,2*m.actualBoundingBoxLeft,2*m.actualBoundingBoxRight);
      cached={text,width:m.width,inkWidth};
      if(this.metrics.size>1600)this.metrics.clear();
      this.metrics.set(key,cached);
    }
    return cached;
  }
  /** A moving position marker can change without a new 3D frame. */
  reserve(point?:Point,size=0) {
    const last=this.marker;
    if(!point||!Number.isFinite(point[0])){
      this.marker=undefined;
      return !!last;
    }
    const [x,y]=point,r=size*.7;
    if(last&&x===last.x&&y===last.y&&r===last.w)return false;
    this.marker={x,y,w:r,h:r,c:1,s:0};
    return true;
  }
  private room(p:Box) {
    let gap=this.marker?clearance(p,this.marker):15;
    const span=p.w+p.h+15;
    for(const area of this.areas){
      // Most labels are far from every control. Skip the rotated box
      // test when even its circumscribed square misses the fade band.
      if(Math.abs(p.x-area.x)>area.w+span||Math.abs(p.y-area.y)>area.h+span)continue;
      gap=Math.min(gap,clearance(p,area));
      if(gap<=0)return 0;
    }
    if(this.route?.covers(p))return 0;
    return gap>=15?1:ramp(0,15,gap);
  }
  private candidate(c:Camera,a:Caption,list:Placement[],alternate=false) {
    const road=a.role===0,park=a.role===1,district=a.role===2;
    const [pinX,screenY]=c.project(a.x,a.y,a.z??.24);
    let x=pinX+(a.leader??0);
    if(!Number.isFinite(x)||x<0||screenY<0||x>c.width||screenY>c.height+25)return;
    if(a.guide){
      const {text,width,inkWidth}=this.measure(a),key=keyFor(a);
      const size=13,w=(Number.isFinite(inkWidth)?inkWidth:width)*size/32+10,h=14;
      const [u,v]=offset(c,a,w,h,this.route!.radius);
      const edge=Math.min(u-w,c.width-u-w,v-h,c.height-v-h);
      if(!(edge>2))return;
      const p:Placement={key,anchor:a,text,inkWidth,size,x:u,y:v,w,h,c:1,s:0,angle:0,
        opacity:1,alpha:this.active.get(key)?.alpha??0,repeat:Infinity,
        tier:a.guide==='next'?5:a.destination?4:3,score:0,limited:false};
      p.opacity=ramp(2,19,edge)*this.room(p);
      if(p.opacity<.006)return;
      const distance=Math.hypot(u/c.width-.5,v/c.height-.5);
      p.score=p.opacity*45-distance*65+
        (this.incumbents.has(key)?36*ramp(.12,.8,p.opacity):0)-(a.guide==='next'?a.rank*9:0);
      list.push(p);
      return;
    }
    const kind=category(a),weight=this.options.priorities?.[kind]??1;
    const destination=a.destination||a.id!==undefined&&this.options.destination===a.id;
    const pinned=destination||a.id!==undefined&&this.preferred.has(a.id);
    if(!destination&&weight<=0)return;
    const dot=a.id||a.destination||a.stop;
    const y=screenY-(dot?orbitLift:0);
    const depth=c.depth(a.x,a.y,groundAt(c.city.relief,a.x,a.y)+(a.z??.24));
    if(!pinned&&depth>labelDepthLimit*c.distance)return;
    const zoom=c.view.zoom+Math.log2(clamp(c.distance/Math.max(c.near,depth),.28,maxPerspective));
    const key=keyFor(a),last=this.active.get(key);
    let strength=1,size=14,angle=0,repeat=Infinity;
    if(road){
      const type=roadType(a.rank,zoom);
      if(!type.opacity)return;
      const next=c.project(a.x+Math.cos(a.angle)*6,a.y+Math.sin(a.angle)*6,.24);
      if(!Number.isFinite(next[0]))return;
      angle=upright(Math.atan2(next[1]-y,next[0]-x),last?.angle);
      size=type.size;repeat=type.repeat;
      strength=type.opacity*(1-ramp(1.04,1.34,depth/c.distance));
    }else if(park){
      size=mix(a.rank>=120?14:12,16,ramp(13,18,zoom));
      const start=parkStart(a.rank);
      strength=ramp(start,start+1.05,zoom);
    }else if(district){
      size=mix(11,14,ramp(11,15,zoom));
      const start=a.rank<100?12.35:a.rank<150?11.8:10.25;
      strength=(1-ramp(14.25,15.35,zoom))*ramp(start,start+1,zoom);
    }else{
      size=mix(12,16.2,ramp(12,19.5,zoom))*(a.stop?.92:1);
      // Several stations on one avenue can share a name.
      if(a.stop)repeat=150;
      // A tower can occupy a large part of a tilted view even at city zoom.
      // Use its apparent vertical extent without extending the far cutoff.
      const height=a.buildingHeight??0;
      const projected=height*c.focal/Math.max(c.near,depth)*Math.abs(c.up[2]);
      const start=modelStart(a,kind)-1.6*ramp(60,170,projected);
      // A stop starts late. Let it claim its place from a street name at once.
      strength=pinned?1:ramp(start,start+(a.stop?.4:1.2),zoom)*(1-ramp(1.2,2.34,depth/c.distance));
    }
    // Zoom and perspective choose which names belong in the layout.
    // Let fade() animate whole labels to the same contrast at rest.
    // Keep a small hysteresis band during slow pinches.
    if(strength<(this.incumbents.has(key)?.2:.3))return;
    const {text,width,inkWidth}=this.measure(a);
    const w=(Number.isFinite(inkWidth)?inkWidth:width)*size/32,h=size*.57;
    const sin=Math.sin(angle),cos=Math.cos(angle);
    const padX=Math.abs(w*cos)+Math.abs(h*sin),padY=Math.abs(w*sin)+Math.abs(h*cos);
    // Keep the dot on its roof while shifting the text clear of a side edge.
    if(a.buildingHeight&&pinX>=6&&pinX<=c.width-6&&2*(padX+18)<c.width){
      const shifted=clamp(x,padX+18,c.width-padX-18);
      if(shifted!==x&&Math.abs(shifted-pinX)<=55){
        x=shifted;
        a={...a,leader:x-pinX};
      }
    }
    const edge=Math.min(x-padX,c.width-x-padX,y-padY,c.height-y-(dot?36:padY));
    const opacity=ramp(2,22,edge);
    if(opacity<.006)return;
    const p:Placement={text,inkWidth,key,anchor:a,x,y:y+(dot?orbitCenter:0),
      w:Math.max(w+(road?13:9),dotStep*(a.colors?.length??0)/2+5,Math.abs(a.leader??0)+6),h:dot?25:h+(road?11:8),
      c:cos,s:sin,size,opacity,angle,repeat,alpha:last?.alpha??0,
      tier:destination?2:pinned?1:0,score:0,limited:kind==='landmark'&&!pinned};
    p.opacity*=this.room(p);
    if(p.opacity<.006)return;
    const distance=Math.hypot((x/c.width-.5),y/c.height-.5);
    const base=pinned?0:priority(a,kind,zoom)*clamp(weight,0,2);
    p.score=base-distance*56+p.opacity*strength*40+(this.incumbents.has(key)?36*ramp(0,.6,p.opacity):0)-(alternate?12:0);
    list.push(p);
  }
  private *plan(c:Camera,batches:Batch[]):Generator<void,Placement[]>{
    const candidates:Placement[]=[];
    if(this.route)for(const a of this.route.names)this.candidate(c,a,candidates);
    let n=0;
    for(const a of this.extra??=points(c.city,this.options)){
      if(!(++n&15)&&performance.now()>this.slice)yield;
      this.candidate(c,a,candidates);
    }
    for(const m of shownModels(c)){
      if(!(++n&15)&&performance.now()>this.slice)yield;
      if(this.route&&!this.preferred.has(m.id)&&m.id!==this.options.destination)continue;
      if(m.group==='detail'&&m.id!==this.options.destination&&!this.preferred.has(m.id))continue;
      const a=caption(c,m,batches);
      this.candidate(c,a,candidates);
    }
    // Even the closest point on the ground has a limited zoom boost.
    // Reject whole classes of minor roads before sampling the terrain.
    const maxZoom=c.view.zoom+Math.log2(maxPerspective);
    for(const b of batches)for(const a of b.labels) {
      if(!(++n&15)&&performance.now()>this.slice)yield;
      // Survey tiles supply only street and park names by default.
      if(a.role!==0&&a.role!==1&&!(a.role===2&&this.options.priorities?.district))continue;
      if(this.route&&(a.role!==0||a.rank<178))continue;
      if(a.role===0&&maxZoom<=roadStart(a.rank)||a.role===1&&maxZoom<=parkStart(a.rank))continue;
      if(b.cover?.replaced(a.x,a.y))continue;
      this.candidate(c,this.incumbents.match(a),candidates);
      if(this.route||!a.run||c.view.zoom<16.45)continue;
      for(const bound of a.run) {
        if(Math.abs(bound)<23)continue;
        const x=a.x+bound*.58*Math.cos(a.angle),y=a.y+bound*.58*Math.sin(a.angle);
        this.candidate(c,this.incumbents.match({...a,x,y}),candidates,true);
      }
    }
    const overview=!this.route&&c.view.zoom<16.5;
    // Before local streets appear, a single name can span several blocks.
    // Keep major routes identifiable through gaps in the skyline.
    const cityScale=overview&&c.view.zoom<roadStart(0)&&c.view.pitch>18;
    const roadCap=clamp(Math.round(c.width*c.height/78000),4,24);
    if(overview)rankRoads(this.city,candidates);
    // Even a maximum category weight or an incumbent bonus must not
    // displace guidance, an explicit destination, or a preferred model.
    candidates.sort((a,b)=>b.tier-a.tier||b.score-a.score);
    const used:Placement[]=[];
    const cap=this.route?5:labelLimit(c);
    let slots=maxLandmarks;
    let available=landmarkLimit(cap,c.view.zoom);
    const roads:Placement[]=[];
    let stops=stopLimit(c.width,c.height,c.view.zoom);
    for(const p of candidates){
      if(used.length>=cap)break;
      if(performance.now()>this.slice)yield;
      if(!slots&&countsAsLandmark(p.anchor)||p.limited&&!available||used.some(q=>conflicts(p,q)))continue;
      const a=p.anchor;
      if(a.stop&&!stops)continue;
      const overviewRoad=overview&&a.role===0;
      if(overviewRoad&&!roomForRoad(this.city,roads,p,roadCap))continue;
      // A stop belongs on the street, so not even an overhead view may
      // draw it on a roof.
      // Spire and setback candidates already passed the same sight-line
      // test in caption(), including when reprojected during a gesture.
      const hidden=!a.roofModel&&!a.guide&&a.role!==2&&(a.stop||c.view.pitch>7)&&blocked(c,batches,a);
      if(hidden&&!(cityScale&&overviewRoad))continue;
      if(a.role===0&&!a.guide&&c.view.pitch>18&&(!cityScale||hidden)) {
        // Sample along the baseline, so a caption can settle on a clear
        // stretch of street instead of running up the corner of a tower.
        const ux=Math.cos(a.angle),uy=Math.sin(a.angle);
        const q=c.project(a.x+ux*6,a.y+uy*6,.24);
        const span=Math.hypot(q[0]-p.x,q[1]-p.y);
        if(span<.4)continue;
        // Include three pixels of halo beyond each end of the ink.
        const half=6*(cityScale?(p.w-13)*.9:p.w-10)/span;
        const left=blocked(c,batches,a,a.x-ux*half,a.y-uy*half);
        if(!cityScale&&left)continue;
        if((!cityScale||left)&&blocked(c,batches,a,a.x+ux*half,a.y+uy*half))continue;
      }
      if(overviewRoad)roads.push(p);
      used.push(p);
      if(countsAsLandmark(a))slots--;
      if(p.limited)available--;
      if(a.stop)stops--;
    }
    return used;
  }
  private retain(names:Placement[]){
    this.held=names;
    this.incumbents.keep(names);
  }
  private layout(c:Camera,batches:Batch[]){
    this.work=undefined;this.slice=Infinity;
    this.retain(this.plan(c,batches).next().value as Placement[]);
    this.laid=performance.now();
    return this.held;
  }
  /** The current names in their current place, and a share of the search. */
  private track(c:Camera,batches:Batch[]){
    const now=performance.now();
    if(!this.work&&now-this.laid>65)this.work=this.plan(c,batches);
    if(this.work){
      // No unbounded catch-up frame during a gesture, even on a slow CPU.
      this.slice=now+.32;
      const step=this.work.next();
      if(step.done){this.work=undefined;this.retain(step.value);this.laid=now;}
    }
    const used:Placement[]=[];
    for(const {anchor} of this.held){
      // There are only a few stops. A tower can cross one between searches.
      if(anchor.stop&&blocked(c,batches,anchor))continue;
      const i=used.length;
      const model=anchor.moving??anchor.roofModel;
      this.candidate(c,model?caption(c,model,batches):anchor,used);
      // The search can be several frames old. Test the actual screen boxes
      // again, in priority order, rather than painting an old arrangement.
      if(used.length>i)for(let j=0;j<i;j++){
        if(conflicts(used[i],used[j])){used.pop();break;}
      }
    }
    return used;
  }
  /** Settle text on its own canvas, without touching WebGL, the map host
   * or tile selection. Each map render supersedes the pending layout. */
  draw(c:Camera,batches:Batch[],night:number,opacity:number,settle:()=>void,moving=false){
    this.halt();
    if(this.city!==c.city.id){
      this.active.clear();this.metrics.clear();this.atlas.clear();this.city=c.city.id;this.forget();
    }
    const {navigation,destination}=this.options;
    if(navigation){
      this.route??=new RouteLabels(c.city,navigation,typeof destination==='object'?destination:undefined);
      this.route.project(c);
    }
    const track=moving&&this.laid>0;
    let used=track?this.track(c,batches):this.layout(c,batches);
    const advance=()=>{
      this.animation=0;
      if(this.fade(c,used,night,opacity))this.animation=requestAnimationFrame(advance);
      else settle();
    };
    // Give a new map render a chance to replace this fade before it
    // paints the old pose. Once still, continue at display cadence.
    if(this.fade(c,used,night,opacity))this.animation=requestAnimationFrame(()=>{
      this.animation=requestAnimationFrame(advance);
    });
    // A finger can rest on the map without lifting. Finish the search then.
    if(track)this.catchUp=setTimeout(()=>{
      this.catchUp=undefined;
      cancelAnimationFrame(this.animation);
      // Draw in a frame, so that a background tab waits until it is seen.
      this.animation=requestAnimationFrame(()=>{used=this.layout(c,batches);advance();});
    },100);
  }
  private fade(c:Camera,used:Placement[],night:number,opacity:number){
    const now=performance.now();
    const step=this.reduce?.matches?1:clamp(this.last?now-this.last:16,4,34)/157;
    this.last=now;
    this.erase();
    const ctx=this.ctx;
    ctx.scale(this.canvas.width/c.width,this.canvas.height/c.height);
    const next=new Map<string,Placement>();
    let changing=false;
    const hidden=new Set<Placement>();
    // Departing names follow the same projection and keep-out rules until
    // they are gone. A replacement waits its turn, even after a reversal.
    let slots=maxLandmarks;
    for(const p of used){
      next.set(p.key,p);
      if(countsAsLandmark(p.anchor))slots--;
    }
    const leaving:Placement[]=[];
    for(const [key,p] of this.active){
      if(next.has(key)||p.alpha<=step)continue;
      const a=p.anchor;
      if(a.roofModel||!slots&&countsAsLandmark(a))continue;
      const [x,y]=c.project(a.x,a.y,a.z??.24);
      if(!Number.isFinite(x)||x<0||x>c.width||y<0||y>c.height)continue;
      p.x=x+(a.leader??0);p.y=y-(a.id||a.destination||a.stop?orbitLift-orbitCenter:0);
      if(a.guide){
        [p.x,p.y]=offset(c,a,p.w,p.h,this.route?.radius??9);
        if(!Number.isFinite(p.x))continue;
      }else if(a.role===0){
        const q=c.project(a.x+Math.cos(a.angle)*6,a.y+Math.sin(a.angle)*6,.24);
        if(Number.isFinite(q[0]))p.angle=aligned(Math.atan2(q[1]-y,q[0]-x),p.angle);
        p.c=Math.cos(p.angle);p.s=Math.sin(p.angle);
      }
      p.alpha=Math.min(p.alpha-step,this.room(p));
      // Two old names can converge faster than either fades during a pinch.
      // Spend the remaining padding on a short fade before their ink meets.
      for(const q of next.values()){
        if(!q.alpha)continue;
        const gap=clearance(p,q);
        if(gap>=4)continue;
        const slack=a.guide||q.anchor.guide?0:a.id||a.destination||a.stop||q.anchor.id||q.anchor.destination||q.anchor.stop?5:10;
        p.alpha=Math.min(p.alpha,ramp(-slack,4,gap));
        if(!p.alpha)break;
      }
      if(p.alpha<=0)continue;
      if(countsAsLandmark(a))slots--;
      next.set(key,p);leaving.push(p);changing=true;
    }
    for(const p of used){
      // Crossing vertical at speed can reverse a street's reading order.
      // Keep drawing the old direction until it is invisible, including
      // when the camera stops halfway through the handoff.
      if(p.alpha&&p.anchor.role===0&&!p.anchor.guide){
        const last=this.active.get(p.key);
        const target=p.turn??p.angle;
        if(last&&Math.cos(target-last.angle)<0){
          p.alpha=Math.max(0,p.alpha-2*step);
          p.turn=p.alpha?target:undefined;
          p.angle=p.alpha?aligned(target,last.angle):target;
          changing=true;continue;
        }
      }
      if(!p.alpha){
        hidden.add(p);
        if(leaving.some(q=>conflicts(p,q)))continue;
      }
      p.alpha+=clamp(p.opacity-p.alpha,-step,step);
      if(Math.abs(p.alpha-p.opacity)>.001)changing=true;
    }
    this.active=next;
    ctx.textAlign='center';ctx.textBaseline='middle';ctx.lineJoin='round';
    // A wide screen shows more names than the smallest atlas can hold and
    // would evict its own text every frame. 2 MiB on a phone, up to 6 MiB.
    this.atlas.limit=Math.max(this.atlas.limit,clamp(Math.ceil(labelLimit(c)*.28),8,24));
    // Drawing the ink of a new name is slow. Bring in a few per frame.
    const tone=darkLabels(night)?'d':'l',until=performance.now()+1.2;
    let fresh=0;
    for(const p of next.values()){
      if(!p.alpha)continue;
      if(hidden.has(p)&&Number.isFinite(p.inkWidth)&&!this.atlas.has(tone+inkKey(p.anchor)+p.text)&&
         fresh++&&performance.now()>until){p.alpha=0;changing=true;continue;}
      this.paint(p,night,opacity);
    }
    return changing;
  }
  private paint(p:Placement,night:number,opacity:number){
    const ctx=this.ctx,role=p.anchor.role,road=role===0,dark=darkLabels(night);
    ctx.save();
    ctx.globalAlpha=p.alpha*opacity*(road?.96:role===2?.85:1);
    ctx.translate(p.x,p.y);ctx.rotate(p.angle);
    if(p.anchor.guide){
      const current=p.anchor.guide==='current';
      ctx.fillStyle=current?(dark?'#172943':'#ffffff'):(dark?'#93cdff':'#104b9e');
      ctx.strokeStyle=dark?'#0c213d':'#12335d38';
      ctx.lineWidth=1;
      ctx.beginPath();ctx.roundRect(-p.w,-p.h,p.w*2,p.h*2,p.h);ctx.fill();ctx.stroke();
      ctx.fillStyle=current?(dark?'#e3f1ff':'#163568'):(dark?'#0c2348':'#fff');
      ctx.scale(p.size/16,p.size/16);
      ctx.font=face(role);ctx.letterSpacing=spacing(role);
      ctx.fillText(p.text,0,0);
      ctx.restore();return;
    }
    if(p.anchor.id||p.anchor.destination||p.anchor.stop) {
      const ink=dark?'#effaff':'#112737',halo=dark?'#101e37':'#fff',blue=dark?'#6eeaff':'#0064c9';
      const dx=p.anchor.leader??0;
      ctx.translate(0,-orbitCenter);
      ctx.save();ctx.translate(-dx,orbitLift);ctx.lineCap='round';ctx.lineJoin='round';
      ctx.beginPath();ctx.moveTo(dx,-19);ctx.lineTo(0,0);
      ctx.lineWidth=3;ctx.strokeStyle=halo;ctx.stroke();
      ctx.strokeStyle=ink;ctx.lineWidth=1.25;ctx.stroke();
      ctx.beginPath();ctx.arc(0,0,4,0,Math.PI*2);
      ctx.fillStyle=halo;ctx.fill();ctx.strokeStyle=halo;ctx.lineWidth=3;ctx.stroke();
      ctx.strokeStyle=ink;ctx.lineWidth=1.4;ctx.stroke();
      ctx.fillStyle=blue;ctx.beginPath();ctx.arc(0,0,1.8,0,Math.PI*2);ctx.fill();
      ctx.restore();
    }
    ctx.scale(p.size/16,p.size/16);
    // Only the ink is reused. Position, perspective, opacity, collision
    // and occlusion are evaluated against the current frame.
    if(!this.atlas.draw(ctx,(dark?'d':'l')+inkKey(p.anchor)+p.text,p.inkWidth,t=>this.text(t,p,dark)))
      this.text(ctx,p,dark);
    ctx.restore();
  }
  private text(ctx:CanvasRenderingContext2D,p:Placement,dark:boolean){
    const role=p.anchor.role,road=role===0,park=role===1;
    ctx.font=face(role);ctx.letterSpacing=spacing(role);
    ctx.strokeStyle=(road?labelInk.roadHalo:labelInk.halo)[+dark];
    ctx.lineWidth=road?2.4:3.4;
    ctx.fillStyle=(road?labelInk.road:park?labelInk.park:role===2?labelInk.district:p.anchor.stop?labelInk.transit:labelInk.landmark)[+dark];
    if(role===3){ctx.lineWidth=3;ctx.strokeStyle=dark?"#101e37":"#fff";ctx.fillStyle=dark?"#effaff":"#112737"}
    ctx.strokeText(p.text,0,0);
    ctx.fillText(p.text,0,0);
  }
}
