import {toLocal,type Camera} from '../camera';
import type {CityManifest,Point} from '../types';
import {overlaps,type Box} from './collision';
import type {Caption,LabelPoint} from './policy';

/** Inclusive indices into the original route coordinates. */
interface Street {name:string;from:number;to:number}
export interface LabelNavigation {
  /** Supply the local portion of a route, including the next turn. */
  coordinates:readonly (readonly number[])[];
  current:Street;
  next?:Street;
  /** Full width including the casing, in CSS pixels. Defaults to 18. */
  lineWidth?:number;
}

export interface Guidance {guide:'current'|'next'|'destination';side:-1|1|2}

// The same world anchors work through a turn, even as "next" becomes
// "current". Sample by length so a dense corner cannot monopolize the map.
function samples(line:Point[],leg:Street,guide:Guidance['guide'],out:Caption[]){
  const {name,from,to}=leg;
  if(!name||!Number.isInteger(from)||!Number.isInteger(to)||from<0||from>=to||to>=line.length)return;
  let distance=0;
  for(let i=from;i<to;i++)distance+=Math.hypot(line[i+1][0]-line[i][0],line[i+1][1]-line[i][1]);
  const count=Math.min(24,Math.max(1,Math.ceil(distance/36)));
  let start=0,pos=0;
  for(let i=from;i<to;i++){
    const [x,y]=line[i],dx=line[i+1][0]-x,dy=line[i+1][1]-y;
    const span=Math.hypot(dx,dy);
    if(!span)continue;
    for(;pos<count;pos++){
      const t=(distance*(pos+.5)/count-start)/span;
      if(t>1)break;
      const a={text:name,x:x+t*dx,y:y+t*dy,angle:Math.atan2(dy,dx),role:0,rank:pos,guide};
      out.push({...a,side:1},{...a,side:-1});
    }
    start+=span;
  }
}

/** A capsule sits outside the route at either normal to a fixed ground
 * anchor. Its corners, including the halo, must clear the whole bend. */
export function offset(c:Camera,a:Caption,w:number,h:number,pad:number):Point {
  const [x,y]=c.project(a.x,a.y,.24);
  if(a.side===2)return [x,y-h-Math.max(40,pad+8)];
  const [u,v]=c.project(a.x+Math.cos(a.angle),a.y+Math.sin(a.angle),.24);
  const n=Math.hypot(u-x,v-y);
  const nx=(y-v)/n,ny=(u-x)/n;
  const gap=(pad+(a.destination?30:6)+w*Math.abs(nx)+h*Math.abs(ny))*a.side!;
  return [x+nx*gap,y+ny*gap];
}

export class RouteLabels {
  readonly names:Caption[]=[];
  readonly radius:number;
  private line:Point[];
  private boxes:Box[]=[];
  private pose?:Camera;
  constructor(city:CityManifest,nav:LabelNavigation,destination?:LabelPoint) {
    const line=this.line=nav.coordinates.map(ll=>toLocal(city,[ll[0],ll[1]]));
    const width=nav.lineWidth??18;
    this.radius=Number.isFinite(width)&&width>0?width/2:9;
    samples(line,nav.current,'current',this.names);
    if(nav.next)samples(line,nav.next,'next',this.names);
    if(destination){
      const [x,y]=toLocal(city,destination.center);
      const before=line.at(-2);
      const angle=before?Math.atan2(y-before[1],x-before[0]):0;
      const a:Caption={text:destination.name,x,y,angle,role:3,rank:0,guide:'destination',destination:true};
      // Above the endpoint or along either normal, clear of the arrival marker.
      this.names.push({...a,side:2},{...a,side:1},{...a,side:-1});
    }
  }
  // If a segment runs behind the camera, keep the visible half. The
  // endpoint behind us projects to NaN, so clip before making its box.
  private clip(c:Camera,front:Point,back:Point):Point {
    let [x,y]=front,[u,v]=back;
    for(let i=0;i<12;i++){
      const a=(x+u)/2,b=(y+v)/2;
      if(Number.isFinite(c.project(a,b,.24)[0])){x=a;y=b;}
      else{u=a;v=b;}
    }
    return c.project(x,y,.24);
  }
  project(c:Camera) {
    if(c===this.pose)return;
    this.pose=c;
    this.boxes.length=0;
    let prior:Point|undefined;
    for(let i=0;i<this.line.length;i++){
      const point=c.project(...this.line[i],.24);
      if(prior&&(Number.isFinite(prior[0])||Number.isFinite(point[0]))){
        const [x,y]=Number.isFinite(prior[0])?prior:this.clip(c,this.line[i],this.line[i-1]);
        const [u,v]=Number.isFinite(point[0])?point:this.clip(c,this.line[i-1],this.line[i]);
        const dx=u-x,dy=v-y,len=Math.hypot(dx,dy),r=this.radius;
        if(len>0)this.boxes.push({x:x+dx/2,y:y+dy/2,c:dx/len,s:dy/len,w:len/2+r,h:r});
      }
      prior=point;
    }
  }
  covers(p:Box) {return this.boxes.some(box=>overlaps(p,box));}
}
