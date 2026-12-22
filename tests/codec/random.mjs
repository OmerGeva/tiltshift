// Random tiles in the canonical command stream. Small coordinates make
// shared corners, zero lengths and collinear runs common.
export function rng(seed) {
  let a=seed>>>0;
  return ()=>{a=a+0x6d2b79f5|0;let t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return ((t^t>>>14)>>>0)/4294967296;};
}
const layers=['building','tree','furniture','cut','road','shell','overpass','outline'];
export function randomTile(seed) {
  const r=rng(seed),int=n=>Math.floor(r()*n),out=[];
  const u8=(...v)=>out.push(...v.map(v=>v&255)),u16=v=>u8(v,v>>8),u32=v=>{u16(v);u16(v>>>16);};
  const d=int(4),overlay=r()<.4,size=[8192,2048,1024,512][d],q=[1,.25,.125,.0625][d];
  const i=int(3)-1,j=int(3)-1,reach=size/q/2,ways=new Set();
  u8(66,overlay?80:75,48,49,d);u16(i);u16(j);
  const spot=()=>[int(reach*2.2)-reach*1.1,int(reach*2.2)-reach*1.1].map(Math.round);
  const point=([x,y])=>{u16(x);u16(y);};
  const rise=()=>u16(int(400));
  // Mostly star-shaped, sometimes anything at all.
  function ring([cx,cy],radius,slope) {
    const n=r()<.05?int(3):r()<.04?80+int(120):3+int(9),wild=r()<.1,grid=r()<.4?Math.max(1,radius>>2):1;
    const turn=r()*7,way=r()<.5?1:-1;
    u16(n);
    for(let k=0;k<n;k++){
      const a=turn+way*(k+r()*.7)/n*2*Math.PI,l=radius*(.4+.6*r());
      const p=wild?[int(2*radius)-radius,int(2*radius)-radius]:[l*Math.cos(a),l*Math.sin(a)];
      point(p.map((v,k)=>Math.round(v/grid)*grid+(k?cy:cx)));
      if(slope)rise();
    }
  }
  function outline(center,radius,slope=false) {
    const holes=r()<.3?int(r()<.1?90:5):0;
    u16(1+holes);
    ring(center,radius,slope);
    for(let k=0;k<holes;k++)ring(center.map(v=>Math.round(v+(r()-.5)*radius)),1+(radius>>3),slope);
  }
  function road(kind) {
    const measured=kind===9&&r()<.6,n=int(8);
    u8(kind,int(16),int(90),int(5),int(32)|(measured?32:0));
    if(kind===9){const way=int(9);u32(way);if(way&&r()<.3)ways.add(way);}
    u16(n);
    let [x,y]=spot();
    for(let k=0;k<n;k++){point([x,y]);if(measured)rise();x+=int(400)-200;y+=int(400)-200;if(r()<.2)y=y>>4<<4;}
  }
  const surfaces=[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,25,26,27,28,29,31];
  const radius=()=>Math.round((r()<.1?reach*.8:20+r()*200/q)+1);
  for(let k=int(40);k>=0;k--) {
    const kind=int(11);
    if(kind===0||kind===1){u8(1,surfaces[int(surfaces.length)]);outline(spot(),radius());}
    else if(kind===2)road(2);
    else if(kind===3)road(9);
    else if(kind<=6){
      const at=spot(),parts=int(4);
      u8(3,r()<.02?int(256):int(8),int(256),int(60));u16(int(3000));point(at);u16(parts);
      for(let p=0;p<parts;p++){const flat=r()<.6?1+int(3000):0;u16(flat);outline(at,20+int(60/q),!flat);}
    }
    else if(kind===7){u8(4,int(7));point(spot());u8(int(256),int(256),int(256));}
    else if(kind===8){u8(5,int(3));point(spot());const n=int(9);u8(int(256),int(256),n);for(let c=0;c<n;c++)u8(r()<.1?int(256):65+int(26));}
    else if(kind===9){
      if(overlay){u8(7,int(3));point(spot());point(spot());u16(int(900));u8(int(120),int(120),int(160),int(256));}
      else if(d===0){u8(6,1+int(80));outline(spot(),radius());}
      else if(d===1){const n=int(60);u8(8,1);u16(n);for(let c=0;c<3*n;c++)u8(int(256));}
    }
  }
  const x=(i+.5)*size,y=(j+.5)*size;
  const masks=Array.from({length:int(5)},()=>{
    const cx=x+(r()-.5)*size,cy=y+(r()-.5)*size,l=size*(.05+.4*r()),n=3+int(6);
    // The cuts expect a convex loop with this winding, but take any.
    const side=r()<.8?1:-1;
    return {ring:Array.from({length:n},(_,k)=>[cx+l*Math.cos(side*k/n*2*Math.PI),cy+l*Math.sin(side*k/n*2*Math.PI)]),
      layers:layers.filter(()=>r()<.35)};
  });
  return {data:Uint8Array.from(out).buffer,masks,ways,size};
}
export function randomTerrain(seed) {
  const r=rng(seed),kind=Math.floor(r()*5);
  if(kind===0)return;
  const step=[0,64,128,48,512][kind],width=1+Math.max(1,24576/step),height=width;
  const values=Int16Array.from({length:width*height},(_,k)=>Math.round(200*Math.sin(k/7)+r()*60));
  const terrain={step,width,height,x:-12288,y:-12288,values};
  if(r()<.6){
    const scale=[0,8,16,4,4][kind],offsets=new Map();
    for(let k=0;k<width*height;k++)if(k%width<width-1&&k<width*(height-1)&&r()<.2)
      offsets.set(k,Int16Array.from({length:(scale+1)**2},()=>Math.round(r()*80-40)));
    terrain.detail={scale,offsets};
  }
  return terrain;
}
