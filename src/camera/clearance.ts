import {clamp,ease,mix,rad,toLocal} from '../camera';
import type {CityManifest} from '../types';
import type {RouteCamera} from './route';
import type {Geometry} from '../mesh';

// Enclose the rounded tip and both heels at the largest pitch correction.
// The longer axis also begins to narrow the arrow before a pinch point.
const across=.5,along=1.35;
const margin=.4; // metres, including the outer bevel and quantisation
const gap=4.4;
type Block={x0:number;y0:number;x1:number;y1:number;faces:Float32Array};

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

  capture=(batch:object,{vertices,indices,compact}:Geometry)=>{
    if(compact)return;
    const f=new Float32Array(vertices),words=new Uint32Array(vertices);
    let n=0,x0=Infinity,y0=Infinity,x1=-Infinity,y1=-Infinity;
    for(let k=0;k<indices.length;k+=3){
      const kind=words[indices[k]*8+4]&255;
      if(kind===26||kind===27)n+=6;
    }
    if(!n)return;
    const faces=new Float32Array(n);
    let write=0;
    for(let k=0;k<indices.length;k+=3){
      const kind=words[indices[k]*8+4]&255;
      if(kind!==26&&kind!==27)continue;
      for(let j=0;j<3;j++){
        const i=indices[k+j]*8,x=f[i],y=f[i+1];
        faces[write++]=x;faces[write++]=y;
        x0=Math.min(x,x0);x1=Math.max(x,x1);
        y0=Math.min(y,y0);y1=Math.max(y,y1);
      }
    }
    this.blocks.set(batch,{x0,y0,x1,y1,faces});
  };

  /** Taper into a narrow stretch and back out again. Sample by distance,
   * not the number of polyline vertices or frames. A turn looks down the
   * next street instead of extending a straight ray into the facing wall. */
  alongRoute(batches:readonly object[],city:CityManifest,route:RouteCamera,metres:number,limit:number){
    let best=limit;
    const reach=28;
    const end=Math.min(route.length,metres+reach);
    for(let d=Math.max(0,Math.ceil((metres-reach)/2)*2);d<end;d+=2){
      const [x,y]=toLocal(city,route.pointAt(d));
      const cap=this.width(batches,x,y,route.bearingAt(d),limit);
      best=Math.min(best,mix(cap,limit,ease(Math.abs(d-metres)/reach)));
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
      const f=block.faces;
      if(x>=block.x0&&x<=block.x1&&y>=block.y0&&y<=block.y1)covered=true;
      for(let k=0;k<f.length;k+=6){
        if(Math.min(f[k],f[k+2],f[k+4])>right||Math.max(f[k],f[k+2],f[k+4])<left||
           Math.min(f[k+1],f[k+3],f[k+5])>top||Math.max(f[k+1],f[k+3],f[k+5])<bottom)continue;
        const a=f[k]-x,b=f[k+1]-y,d=f[k+2]-x,e=f[k+3]-y,g=f[k+4]-x,h=f[k+5]-y;
        const u=a*e-b*d,v=d*h-e*g,w=g*b-h*a;
        if(u+v+w===0)continue;
        if((u>=0&&v>=0&&w>=0)||(u<=0&&v<=0&&w<=0))return 0;
        const ax=(a*c-b*s)/across,ay=(a*s+b*c)/along;
        const bx=(d*c-e*s)/across,by=(d*s+e*c)/along;
        const cx=(g*c-h*s)/across,cy=(g*s+h*c)/along;
        nearest=Math.min(nearest,edge(ax,ay,bx,by),edge(bx,by,cx,cy),edge(cx,cy,ax,ay));
      }
    }
    return Math.max(0,Math.min(covered?limit:Math.min(gap,limit),Math.sqrt(nearest)-margin));
  }
}
