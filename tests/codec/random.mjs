// Random tiles in the canonical command stream. Small coordinates make
// shared corners, zero lengths and collinear runs common.
export function rng(seed) {
  let a=seed>>>0;
  return ()=>{a=a+0x6d2b79f5|0;let t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return ((t^t>>>14)>>>0)/4294967296;};
}
const layers=['building','tree','furniture','cut','road','shell','overpass','outline','rail','water','pier'];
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
function writer(magic) {
  const out=[],u8=(...v)=>out.push(...v.map(v=>v&255)),u16=v=>u8(v,v>>8),u32=v=>{u16(v);u16(v>>>16);};
  const f32=v=>u8(...new Uint8Array(new Float32Array([v]).buffer));
  u8(...Buffer.from(magic));
  return {out,u8,u16,u32,f32};
}
/** A few surfaces and shapes, then towers. Repeated corners are common. */
export function randomOverview(seed) {
  const r=rng(seed),int=n=>Math.floor(r()*n),{out,u8,u16,u32}=writer('BA01');
  const ground=int(12),groups=int(12),towers=int(40);
  u32(ground);u32(groups);u32(towers);
  for(let i=0;i<ground+groups;i++) {
    const kinds=i<ground?[1,2,3,5,19,19,31]:[32,32,32,int(110)],rings=r()<.7?1:r()<.1?int(90):1+int(4);
    u8(kinds[int(kinds.length)],int(4)?int(60):0);u16(rings);
    for(let ring=0;ring<rings;ring++) {
      const n=r()<.02?int(3):r()<.05?81+int(80):3+int(9),size=ring?20:200,grid=r()<.4?20:1,wild=r()<.1;
      let [x,y]=[0,0];
      u16(n);
      for(let k=0;k<n;k++) {
        const a=k/n*2*Math.PI,l=size*(.4+.6*r()),shift=ring?int(200)-100:0;
        const p=wild?[int(size),int(size)]:[l*Math.cos(a)+shift,l*Math.sin(a)+shift];
        const [u,v]=p.map(v=>Math.round(v/grid)*grid);
        u16(u-x);u16(v-y);
        [x,y]=[u,v];
      }
    }
  }
  for(let i=0;i<towers;i++){u16(int(8000)-4000);u16(int(8000)-4000);u8(int(5)?int(256):0,int(10)?int(60):0,int(60),int(256));}
  return Uint8Array.from(out).buffer;
}
/** Every version, with rows of chairs, smooth and draped surfaces, panes,
 * lights, trees and cables. */
export function randomModel(seed) {
  const r=rng(seed),int=n=>Math.floor(r()*n),version=2+int(4),{out,u8,u16,u32,f32}=writer('BM0'+version);
  const count=4+int(r()<.2?900:60),triangles=1+int(r()<.2?1500:90),turn=r()*7,wide=r()<.2;
  u16(r()<.01?int(3000):5+int(300));u32(count);u32(triangles);f32(Math.cos(turn));f32(Math.sin(turn));
  // A small lattice, so that edges, planes and heights repeat.
  for(const n of [24,24,6]) {
    const unit=wide&&n>6?2500:1+int(200);
    let last=0;
    for(let i=0;i<count;i++){const v=int(4)?int(n)*unit:int(n*unit);u16(v-last);last=v;}
  }
  const colors=[],ids=[],material=k=>(k|int(1<<24)<<8)>>>0;
  const kinds=[64,65,68,70,75,80,85,86,87,88,89,95,110,111,112];
  while(colors.length<triangles) {
    const kind=r()<.0003?79:kinds[int(kinds.length)],a=int(count),b=int(count),c=int(count),d=int(count);
    const color=material(kind|(r()<.25?128:0));
    colors.push(color);ids.push([a,b,c]);
    if(colors.length<triangles&&r()<.6){colors.push(r()<.9?color:material(kind));ids.push(r()<.8?[a,c,d]:[a,d,c]);}
    if(r()<.3)for(let k=int(12);k>0&&colors.length<triangles;k--){colors.push(color);ids.push([a,int(count),int(count)]);}
  }
  for(const c of colors)u32(c);
  const delta=v=>{v=v<<1^v>>31;for(;v>127;v>>>=7)u8(v&127|128);u8(v);};
  let last=0;
  for(const [a,b,c] of ids){delta(a-last);delta(b-a);delta(c-a);last=a;}
  const spot=()=>{for(let k=0;k<3;k++)u16(int(65536));};
  let n=int(4);
  u16(n);
  while(n-->0){spot();u16(int(400));u32(int(2**32));}
  if(version>2) {
    u16(n=int(6));
    while(n-->0){spot();u16(1+int(r()<.01?65535:9999));u8(int(3)|int(2)<<7,int(7),int(256));}
  }
  if(version>3) {
    u16(n=1+int(20));
    const style=()=>{u16(1+int(1999));u32(material([64,65,69,71,77,90][int(6)]));};
    if(version===5)for(let k=0;k<6*n;k++)u16(int(65536));
    for(let k=0;k<n;k++){if(version===4){spot();spot();}style();}
  }
  return {data:Uint8Array.from(out).buffer,position:[int(16000)-8000+r(),int(16000)-8000,int(3)*r()*10]};
}
