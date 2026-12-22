import {clamp,ease,mix,rad,toLocal} from '../camera';
import type {CityManifest} from '../types';
import type {RouteCamera} from './route';
import {STRIDE,type Geometry} from '../mesh';

// Enclose the rounded tip and both heels at the largest pitch correction.
// The longer axis also begins to narrow the arrow before a pinch point.
const across=.5,along=1.35;
const margin=.4; // metres, including the outer bevel and quantisation
const gap=4.4;
const stride=STRIDE/4;
type Block={id:number;born:number;x0:number;y0:number;x1:number;y1:number;unit:number;faces:Uint16Array};
type Window={city:CityManifest;limit:number;tiles:number[];distances:Float64Array;widths:Float64Array};

function edge(x:number,y:number,u:number,v:number){
  const dx=u-x,dy=v-y;
  const t=clamp(-(x*dx+y*dy)/(dx*dx+dy*dy||1),0,1);
  x+=t*dx;y+=t*dy;
  return x*x+y*y;
}

/** Each mesh is inspected once, immediately before upload buffers are
 * released. Keep just XY of the two obstructing materials. The batch is
 * the weak key so eviction, city switches and GL recovery shed the data. */
export class StreetClearance {
  private blocks=new WeakMap<object,Block>();
  private serial=0;
  private paths=new WeakMap<RouteCamera,Window>();

  capture=(batch:object,{vertices,indices,compact}:Geometry)=>{
    if(compact)return;
    const f=new Float32Array(vertices),words=new Uint32Array(vertices);
    let n=0,x0=Infinity,y0=Infinity,x1=-Infinity,y1=-Infinity;
    for(let k=0;k<indices.length;k+=3){
      const kind=words[indices[k]*stride+4]&255;
      if(kind!==26&&kind!==27)continue;
      n+=6;
      for(let j=0;j<3;j++){
        const i=indices[k+j]*stride,x=f[i],y=f[i+1];
        x0=Math.min(x,x0);x1=Math.max(x,x1);
        y0=Math.min(y,y0);y1=Math.max(y,y1);
      }
    }
    if(!n)return;
    // Tile-local fixed point. The usual 512 m block has < 8 mm error
    // on either axis. An oversized block must never wrap at 65536.
    const unit=Math.max(1/64,(x1-x0)/65535,(y1-y0)/65535);
    const faces=new Uint16Array(n);
    let write=0;
    for(let k=0;k<indices.length;k+=3){
      const kind=words[indices[k]*stride+4]&255;
      if(kind!==26&&kind!==27)continue;
      for(let j=0;j<3;j++){
        const i=indices[k+j]*stride;
        faces[write++]=Math.round((f[i]-x0)/unit);
        faces[write++]=Math.round((f[i+1]-y0)/unit);
      }
    }
    this.blocks.set(batch,{id:++this.serial,born:performance.now(),x0,y0,x1,y1,unit,faces});
  };

  /** Release only the extra room revealed by a newly loaded block.
   * A tighter cap always wins immediately. Adjacent uploads on an already
   * covered street must not restart the transition. */
  arrival(batches:readonly object[],x:number,y:number,limit:number,now:number){
    if(limit<=gap)return limit;
    let first=Infinity;
    for(const batch of batches){
      const b=this.blocks.get(batch);
      if(b&&x>=b.x0&&x<=b.x1&&y>=b.y0&&y<=b.y1)first=Math.min(first,b.born);
    }
    return mix(gap,limit,ease(clamp((now-first)/240,0,1)));
  }

  /** Taper into a narrow stretch and back out again. Sample by distance,
   * not the number of polyline vertices or frames. A turn looks down the
   * next street instead of extending a straight ray into the facing wall. */
  alongRoute(batches:readonly object[],city:CityManifest,route:RouteCamera,metres:number,limit:number){
    // At most 28 samples per window. Usually just one new query per
    // two metres travelled. Compare tile IDs without retaining GPU batches.
    let path=this.paths.get(route);
    if(!path||city!==path.city||limit!==path.limit){
      path={city,limit,tiles:[],distances:new Float64Array(32).fill(-1),widths:new Float64Array(32)};
      this.paths.set(route,path);
    }
    const {tiles,distances,widths}=path;
    let count=0,changed=false;
    for(const batch of batches){
      const tile=this.blocks.get(batch);
      if(!tile)continue;
      if(tiles[count]!==tile.id)changed=true;
      tiles[count++]=tile.id;
    }
    if(changed||count!==tiles.length)distances.fill(-1);
    tiles.length=count;
    let best=limit;
    const reach=28;
    const end=Math.min(route.length,metres+reach);
    for(let d=Math.max(0,Math.ceil((metres-reach)/2)*2);d<end;d+=2){
      const i=(d/2)&31;
      if(distances[i]!==d){
        const [x,y]=toLocal(city,route.pointAt(d));
        widths[i]=this.width(batches,x,y,route.bearingAt(d),limit);
        distances[i]=d;
      }
      best=Math.min(best,mix(widths[i],limit,ease(Math.abs(d-metres)/reach)));
    }
    return best;
  }

  /** Return a cap in metres, independent of frame rate, theme and pitch.
   * A scaled, rotated ellipse turns into a unit circle. The nearest point
   * on each sidewalk triangle then bounds the whole shape, even at a bend. */
  width(batches:readonly object[],x:number,y:number,heading:number,limit:number){
    const radius=(limit+margin)*along,s=Math.sin(rad*heading),c=Math.cos(rad*heading);
    const left=x-radius,right=x+radius,bottom=y-radius,top=y+radius;
    let nearest=(limit+margin)**2,covered=false;
    for(const batch of batches){
      const block=this.blocks.get(batch);
      if(!block||block.x1<left||block.x0>right||block.y1<bottom||block.y0>top)continue;
      const {faces:f,unit}=block;
      const X=(x-block.x0)/unit,Y=(y-block.y0)/unit,r=radius/unit;
      const l=X-r,hx=X+r,lo=Y-r,hi=Y+r;
      if(x>=block.x0&&x<=block.x1&&y>=block.y0&&y<=block.y1)covered=true;
      for(let k=0;k<f.length;k+=6){
        if(Math.min(f[k],f[k+2],f[k+4])>hx||Math.max(f[k],f[k+2],f[k+4])<l||
           Math.min(f[k+1],f[k+3],f[k+5])>hi||Math.max(f[k+1],f[k+3],f[k+5])<lo)continue;
        const a=f[k]-X,b=f[k+1]-Y,d=f[k+2]-X,e=f[k+3]-Y,g=f[k+4]-X,h=f[k+5]-Y;
        const u=a*e-b*d,v=d*h-e*g,w=g*b-h*a;
        if(u+v+w===0)continue;
        if((u>=0&&v>=0&&w>=0)||(u<=0&&v<=0&&w<=0))return 0;
        const ax=(a*c-b*s)/across,ay=(a*s+b*c)/along;
        const bx=(d*c-e*s)/across,by=(d*s+e*c)/along;
        const cx=(g*c-h*s)/across,cy=(g*s+h*c)/along;
        nearest=Math.min(nearest,unit*unit*Math.min(edge(ax,ay,bx,by),edge(bx,by,cx,cy),edge(cx,cy,ax,ay)));
      }
    }
    return Math.max(0,Math.min(covered?limit:Math.min(gap,limit),Math.sqrt(nearest)-margin));
  }
}
