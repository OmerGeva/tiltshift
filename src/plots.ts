import {foundationTerrain} from './foundation-terrain';
import {addProtocol,removeProtocol,type RequestParameters,type RequestTransformFunction} from 'maplibre-gl';
import {replaced,share} from './access';
import {local,type Region} from './catalog';
import type {LngLat,Point} from './types';

// A tile of the world map joins buildings of one height into a feature. A
// filter can only leave out all of them. So in the few tiles with a custom
// building, move what it replaces into a feature of its own.
let maps=0;
const detail=14;

/** The id of the buildings that a lot replaces, the same in every tile. */
export function plotID(r:Region) {
  let h=2166136261;
  for(let i=0;i<r.id.length;i++)h=Math.imul(h^r.id.charCodeAt(i),16777619);
  // Far above the ids of OpenStreetMap, and still exact in a double.
  return 2**50+(h>>>0);
}

const mercator=([lng,lat]:LngLat):Point=>
  [(lng+180)/360,.5-Math.log(Math.tan(Math.PI/4+lat*Math.PI/360))/(2*Math.PI)];
const geographic=(x:number,y:number):LngLat=>[x*360-180,Math.atan(Math.sinh(Math.PI*(1-2*y)))*180/Math.PI];

/** Lots with a building in this tile or in the margin around it. */
function within(cities:readonly Region[],x:number,y:number) {
  const n=2**detail;
  return cities.filter(({replace})=>{
    if(!replace?.length)return false;
    const p=replace.flat().map(mercator),u=p.map(q=>q[0]*n-x),v=p.map(q=>q[1]*n-y);
    return Math.max(...u)>-.1&&Math.min(...u)<1.1&&Math.max(...v)>-.1&&Math.min(...v)<1.1;
  });
}

/** Keep the last few results of split(). Close up, the host asks for the same
 * tile once for every level it overzooms to, and again as the view turns. */
export function memo(run:typeof split,size=4):typeof split {
  const kept:{x:number;y:number;tile:Uint8Array;lots:Region[];result:ArrayBuffer}[]=[];
  return (tile,x,y,lots)=>{
    const now=new Uint8Array(tile);
    const at=kept.findIndex(k=>k.x===x&&k.y===y&&k.tile.length===now.length&&
      k.lots.length===lots.length&&k.lots.every((lot,i)=>lot===lots[i])&&k.tile.every((b,i)=>b===now[i]));
    const own=at<0?{x,y,tile:now,lots,result:run(tile,x,y,lots)}:kept.splice(at,1)[0];
    kept.unshift(own);
    kept.length=Math.min(kept.length,size);
    // The host moves the buffer that it gets to a worker, so keep this one.
    return own.result.slice(0);
  };
}

/** Prepare world buildings and terrain only on tiles containing a standalone lot. */
export function plots(cities:()=>readonly Region[],inner?:RequestTransformFunction|null,levelTerrain=false) {
  // Each map has its own catalog.
  const scheme='tiltshift-plots-'+maps++,apart=memo(split);
  const foundations=levelTerrain?foundationTerrain(cities):undefined;
  addProtocol(scheme,async(request,abort)=>{
    const mark=request.url.lastIndexOf('#'),url=request.url.slice(scheme.length+3,mark);
    const target=request.url.slice(mark+1);
    const {headers,credentials}=request as RequestParameters;
    const response=await fetch(url,{headers,credentials,signal:abort.signal});
    if(!response.ok)throw Object.assign(Error('HTTP '+response.status+' '+url),{status:response.status});
    const data=await response.arrayBuffer();
    let result=data;
    // The tile still serves as it is.
    try{
      if(target==='terrain'){
        const tile=foundations?.tile(url);
        if(foundations&&tile)result=await foundations.level(tile,data,abort.signal);
      }else{
        const [x,y]=target.split('/').map(Number);
        result=apart(data,x,y,within(cities(),x,y));
      }
    }catch(error){if(abort.signal.aborted)throw error;console.warn(error);}
    return {data:result,cacheControl:response.headers.get('Cache-Control'),expires:response.headers.get('Expires')};
  });
  const route=(request:RequestParameters):RequestParameters=>{
    if(foundations?.tile(request.url))return {...request,url:scheme+'://'+request.url+'#terrain'};
    const at=/\/(\d+)\/(\d+)\/(\d+)\.(?:pbf|mvt)(?:\?|$)/.exec(request.url);
    if(!at||+at[1]!==detail||!/^https?:/.test(request.url)||!within(cities(),+at[2],+at[3]).length)return request;
    return {...request,url:scheme+'://'+request.url+'#'+at[2]+'/'+at[3]};
  };
  const transform:RequestTransformFunction=(url,type)=>{
    const own=inner?.(url,type);
    if(type!=='Tile')return own;
    return own instanceof Promise?own.then(r=>route(r??{url})):route(own??{url});
  };
  return {route:transform,remove:()=>removeProtocol(scheme)};
}

class Reader {
  at=0;
  constructor(readonly b:Uint8Array){}
  get more(){return this.at<this.b.length;}
  varint() {
    let value=0,scale=1,c;
    do{
      if(!this.more)throw Error('Incomplete vector tile');
      c=this.b[this.at++];value+=(c&127)*scale;scale*=128;
    }while(c>127);
    return value;
  }
  /** The next field, with its bytes as written. */
  field() {
    const from=this.at,tag=this.varint(),type=tag&7;
    let value=0,body=this.b.subarray(0,0);
    if(type===0)value=this.varint();
    else {
      const size=type===2?this.varint():type===1?8:type===5?4:NaN;
      if(!(this.at+size<=this.b.length))throw Error('Invalid vector tile');
      body=this.b.subarray(this.at,this.at+=size);
    }
    return {id:tag>>>3,value,body,raw:this.b.subarray(from,this.at)};
  }
}
const bytes=(values:number[])=>{
  const out:number[]=[];
  for(let v of values){
    while(v>127){out.push(v%128|128);v=Math.floor(v/128);}
    out.push(v);
  }
  return Uint8Array.from(out);
};
function join(parts:Uint8Array[]) {
  const out=new Uint8Array(parts.reduce((n,p)=>n+p.length,0));
  let at=0;
  for(const p of parts){out.set(p,at);at+=p.length;}
  return out;
}
const block=(id:number,body:Uint8Array)=>join([bytes([id<<3|2,body.length]),body]);

type Ring=Point[];
const area=(r:Ring)=>r.reduce((sum,[x,y],i)=>{const [u,v]=r[(i+1)%r.length];return sum+x*v-u*y;},0);
/** Outer rings, each with its courtyards. */
function polygons(geometry:Uint8Array) {
  const r=new Reader(geometry),rings:Ring[]=[];
  let x=0,y=0;
  const step=()=>{const n=r.varint();return n%2?-(n+1)/2:n/2;};
  while(r.more){
    const command=r.varint(),kind=command&7;
    if(kind===7)continue;
    for(let i=command>>>3;i>0;i--){
      x+=step();y+=step();
      if(kind===1)rings.push([]);
      rings[rings.length-1].push([x,y]);
    }
  }
  const out:Ring[][]=[],outer=Math.sign(area(rings[0]??[]));
  for(const ring of rings){
    if(!out.length||Math.sign(area(ring))===outer)out.push([ring]);
    else out[out.length-1].push(ring);
  }
  return out;
}
function encode(shapes:Ring[][]) {
  const out:number[]=[];
  let x=0,y=0;
  const to=([u,v]:Point)=>{
    for(const d of [u-x,v-y])out.push(d<0?-2*d-1:2*d);
    x=u;y=v;
  };
  for(const [first,...rest] of shapes.flat()){
    out.push(9);to(first);
    out.push(rest.length<<3|2);rest.forEach(to);
    out.push(15);
  }
  return bytes(out);
}

/** The same tile, with the buildings that each lot replaces set apart. */
export function split(tile:ArrayBuffer,x:number,y:number,lots:Region[]):ArrayBuffer {
  const areas=lots.map(lot=>({lot,id:plotID(lot),footprints:lot.replace!.map(ring=>ring.map(p=>local(lot,p)))}));
  const layer=(body:Uint8Array)=>{
    const fields:ReturnType<Reader['field']>[]=[];
    for(const r=new Reader(body);r.more;)fields.push(r.field());
    if(new TextDecoder().decode(fields.find(f=>f.id===1)?.body)!=='building')return;
    const size=(fields.find(f=>f.id===5)?.value??4096)*2**detail;
    const at=size/2**detail;
    const owner=([ring]:Ring[])=>areas.find(({lot,footprints})=>
      share(ring.map(([u,v])=>local(lot,geographic((x*at+u)/size,(y*at+v)/size))),footprints)>=replaced)?.id;
    return join(fields.flatMap(f=>{
      if(f.id!==2)return [f.raw];
      const parts:ReturnType<Reader['field']>[]=[];
      for(const r=new Reader(f.body);r.more;)parts.push(r.field());
      const geometry=parts.find(p=>p.id===4);
      if(!geometry||parts.find(p=>p.id===3)?.value!==3)return [f.raw];
      const rest:Ring[][]=[],own=new Map<number,Ring[][]>();
      for(const shape of polygons(geometry.body)){
        const id=owner(shape);
        if(id===undefined)rest.push(shape);
        else own.set(id,[...own.get(id)??[],shape]);
      }
      if(!own.size)return [f.raw];
      const feature=(shapes:Ring[][],id?:number)=>block(2,join([
        ...id===undefined?[]:[bytes([8,id])],
        ...parts.filter(p=>p.id!==4&&(id===undefined||p.id!==1)).map(p=>p.raw),block(4,encode(shapes))]));
      return [...rest.length?[feature(rest)]:[],...[...own].map(([id,shapes])=>feature(shapes,id))];
    }));
  };
  const out:Uint8Array[]=[];
  for(const r=new Reader(new Uint8Array(tile));r.more;){
    const f=r.field(),changed=f.id===3&&layer(f.body);
    out.push(changed?block(3,changed):f.raw);
  }
  return join(out).buffer;
}
