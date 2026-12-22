import {Mesh,norm,pack,UP} from './mesh';

const spruce=pack(64,154,114,82),wood=pack(64,190,146,104);
const hoop=pack(64,88,91,95),zinc=pack(64,145,156,165);
const panel=pack(64,203,201,192),edge=pack(64,177,181,181);

// Construct a few sides for every mapped rooftop unit, in one batch with the
// local street overlay. A shader paints fan grilles without geometric blades.
export function fixture(m:Mesh,kind:number,x:number,y:number,z:number,
                        w:number,d:number,h:number,angle:number){
  if(kind===0){
    const c=Math.cos(angle),s=Math.sin(angle);
    const pts=[[-1,-1],[1,-1],[1,1],[-1,1]].map(([i,j])=>[
      x+(c*w*i-s*d*j)*.5,y+(s*w*i+c*d*j)*.5,(i+1)*.5,(j+1)*.5]);
    let top=0;
    for(const [a,b,u,v] of pts){
      const id=m.vertex(a,b,z+h,UP,pack(79),u,v,w,d);
      if(!u&&!v)top=id;
    }
    m.quad(top);
    for(let i=0;i<4;i++){
      const [a,b]=pts[i], [e,f]=pts[(i+1)%4];
      const n=norm(f-b,a-e,0),mat=i%2?edge:panel;
      const j=m.vertex(a,b,z-.13,n,mat);
      m.vertex(e,f,z-.13,n,mat);m.vertex(e,f,z+h,n,mat);m.vertex(a,b,z+h,n,mat);
      m.quad(j);
    }
    return;
  }
  const r=w*.5, lip=z+h-.27, start=z+Math.max(.12,h-w*1.17);
  function band(a:number,b:number,base:number,cap:number,mat:number,staves=false){
    const sides=14;
    for(let i=0;i<sides;i++){
      const t=(i+.5)*Math.PI*2/sides;
      const n=norm(Math.cos(t)*(b-a),Math.sin(t)*(b-a),base-cap);
      const tint=staves && i%4===1 ? wood : mat;
      const p=i*Math.PI*2/sides,q=(i+1)*Math.PI*2/sides;
      const j=m.vertex(x+Math.cos(p)*base,y+Math.sin(p)*base,a,n,tint);
      m.vertex(x+Math.cos(q)*base,y+Math.sin(q)*base,a,n,tint);
      m.vertex(x+Math.cos(q)*cap,y+Math.sin(q)*cap,b,n,tint);
      m.vertex(x+Math.cos(p)*cap,y+Math.sin(p)*cap,b,n,tint);
      m.quad(j);
    }
  }
  function column(a:number,b:number,w:number,d:number,bottom:number,top:number,color:number){
    const v=[[a-w,b-d],[a+w,b-d],[a+w,b+d],[a-w,b+d]];
    for(let i=0;i<4;i++){
      const [u,q]=v[i],[s,t]=v[(i+1)%4];
      const n=norm(t-q,u-s,0);
      const j=m.vertex(u,q,bottom,n,color);
      m.vertex(s,t,bottom,n,color);m.vertex(s,t,top,n,color);m.vertex(u,q,top,n,color);m.quad(j);
    }
  }
  if(kind===1 && start-z>.5){
    for(const dx of [-1,1])for(const dy of [-1,1])
      column(x+r*dx*.51,y+r*dy*.51,.092,.092,z-.32,start,hoop);
    band(start-.25,start,r*.95,r*.94,hoop);
    for(let i=0;i<14;i++){
      const a=i*Math.PI/7,b=(i+1)*Math.PI/7;
      m.face([x,y,start-.22],[x+Math.cos(a)*r*.94,y+Math.sin(a)*r*.94,start-.22],
        [x+Math.cos(b)*r*.94,y+Math.sin(b)*r*.94,start-.22],hoop);
    }
  }else band(z-.1,start,r*.76,r*.69,hoop);
  band(start-.12,lip,r,r,spruce,true);
  for(const f of [0,.21,.46,.79,.98]){
    const a=start+f*(lip-start);
    band(a-.066,a+.066,r+.038,r+.038,hoop);
  }
  band(lip-.07,lip+.015,r+.15,r+.15,hoop);
  band(lip,z+h+.56,r+.15,0,zinc);
  band(z+h+.51,z+h+.72,r*.125,r*.094,hoop);
  band(z+h+.72,z+h+.78,r*.137,0,zinc);
  for (const dx of [-.29,.29])column(x+dx,y-r-.18,.033,.032,z-.065,lip+.28,hoop);
  for(let f=z+.28;f<lip;f+=.42)column(x,y-r-.18,.29,.035,f,f+.043,hoop);
}
