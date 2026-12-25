import type {Geometry} from '../mesh';
import type {Vec3} from '../types';
import type {HeightField} from '../visibility';

// Run once in the decoding worker. A thin antenna may fit between samples
// in the visibility grid, so locate its tip from the actual mesh vertices.
export function findRoofs({field:g,vertices,compact}:Geometry,height:number) {
  if(!g||compact||g.top<45)return;
  const f=new Float32Array(vertices);
  let x0=Infinity,y0=Infinity,x1=-Infinity,y1=-Infinity;
  for(let i=0;i<f.length;i+=8){
    if(Math.abs(f[i+2]-g.top)>.08)continue;
    x0=Math.min(x0,f[i]);x1=Math.max(x1,f[i]);
    y0=Math.min(y0,f[i+1]);y1=Math.max(y1,f[i+1]);
    if(x1-x0>6||y1-y0>6)return;
  }
  if(!Number.isFinite(x0))return;
  g.tip=[(x0+x1)/2,(y0+y1)/2,g.top];
  g.shelves=shelves(g,height);
}

// Find level patches, keeping actual surface samples instead of averaging
// disconnected terraces into an imaginary point inside the tower.
function shelves(g:HeightField,modelHeight:number) {
  // Avoid collecting floors the label selector will never consider.
  // Keep the full rounding bin at the cutoff for stable sample positions.
  const min=Math.floor(g.top-Math.min(220,modelHeight*.47)-1)*10;
  const {width:w,height:h,step,values:v}=g;
  const levels=new Map<number,number[]>();
  const d=Math.max(1,Math.round(1/step));
  for(let j=d;j<h-d;j++)for(let i=d;i<w-d;i++){
    const k=j*w+i,z=v[k];
    if(!z||z<min||z<(g.top-220)*10||z>(g.top-5)*10)continue;
    if(Math.abs(z-v[k-d])>4||Math.abs(z-v[k+d])>4||
       Math.abs(z-v[k-w*d])>4||Math.abs(z-v[k+w*d])>4)continue;
    const level=Math.round(z/10);
    let cells=levels.get(level);
    if(!cells)levels.set(level,cells=[]);
    cells.push(k);
  }
  const result:Vec3[][]=[];
  for(const [level,cells] of [...levels].sort(([a],[b])=>b-a)){
    if(cells.length*step*step<8||result.some(r=>Math.abs(r[0][2]-level)<1.5))continue;
    let x=0,y=0;
    for(const k of cells){x+=k%w;y+=Math.floor(k/w)}
    x/=cells.length;y/=cells.length;
    const samples:Vec3[]=[];
    // A central point and exposed alternatives around the same roof.
    for(let n=-1;n<8;n++){
      let best=-Infinity,index=0;
      const u=Math.cos(n*Math.PI/4),vdir=Math.sin(n*Math.PI/4);
      for(const k of cells){
        const a=k%w-x,b=Math.floor(k/w)-y;
        const score=n<0?-a*a-b*b:a*u+b*vdir;
        if(score>best){best=score;index=k}
      }
      samples.push([g.x+(index%w+.5)*step,g.y+(Math.floor(index/w)+.5)*step,v[index]/10]);
    }
    result.push(samples);
    if(result.length===5)break;
  }
  return result;
}
