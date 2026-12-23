import {Mesh,norm,pack,UP} from '../mesh';
import type {Quality} from '../types';

// Below this height in CSS pixels, simplify the lobes and trunk. Both
// cullers must switch at the same scale, even on high-density displays.
export const crownPixels=(quality:Quality)=>quality==='high'?26:quality==='low'?54:34;
export const tinyPixels=(quality:Quality)=>quality==='high'?6.2:13.3;

const turn=2*Math.PI;
const bark=pack(52),leaf=pack(50),needle=pack(55);
const spray=pack(55,0,0,2),frond=pack(51,0,0,1);
const unit=1024; // Mesh writes the two span fields in sixteenths (16384 per tree height).

// Centre and radius at each bend. Join the rings with smooth sides.
// The alternate ridges of the eight-sided trunk widen into buttress roots.
function limb(m:Mesh,sides:number,...path:[number,number,number,number][]) {
  let prev=0;
  for(let j=0;j<path.length;j++){
    const [x,y,z,r]=path[j],a=path[Math.max(0,j-1)],b=path[Math.min(path.length-1,j+1)];
    // Rotate the horizontal ring to the local tangent without twisting
    // it through a half-turn where the trunk changes direction.
    const dx=b[0]-a[0],dy=b[1]-a[1],dz=b[2]-a[2],length=Math.hypot(dx,dy,dz);
    const u=dx/length,v=dy/length,w=dz/length;
    let start=0;
    for(let i=0;i<sides;i++){
      const angle=turn*i/sides+.09*j,p=Math.cos(angle),q=Math.sin(angle);
      const nz=-u*p-v*q,nx=p+u*nz/(1+w),ny=q+v*nz/(1+w);
      const ridge=(i%2)*(1+.21*q);
      const width=sides===8?r+Math.max(0,.031-.215*z)*ridge:r;
      const id=m.vertex(x+nx*width,y+ny*width,z+nz*r,norm(nx,ny,nz+Math.max(0,.4-3*z)),bark,ridge-.55);
      if(!i)start=id;
    }
    if(j)for(let i=0;i<sides;i++){
      const k=(i+1)%sides;
      m.tri(prev+i,prev+k,start+i);m.tri(start+i,prev+k,start+k);
    }
    prev=start;
  }
}

// Each lobe has a world-space centre and a shallow cap facing the lens.
// Raise the middle so overlapping lobes trade places gradually during
// a turn. In the shadow pass the cap faces the sun.
function lobe(m:Mesh,a:number,reach:number,z:number,r:number,h:number,sides:number,paint=leaf) {
  const x=reach*Math.cos(a),y=reach*Math.sin(a);
  const angle=(paint===leaf ? .47 : .139)*Math.cos(4.3*a),c=Math.cos(angle),s=Math.sin(angle);
  // The normal holds the rotated rim. Keep the artwork upright in UV
  // space, so the same brush can lean a different way on each branch.
  function vertex(u:number,v:number,centre=false){
    return m.vertex(x,y,z,centre?UP:norm(c*u-s*v,s*u+c*v,0),paint,u,v,r*unit,h*unit);
  }
  const top=vertex(0,0,true);
  // The evergreen rim has a pointed top and two wide branch tips.
  // Sample just inside the edge of its brush to keep tips at small sizes.
  const rim=paint===needle?[.25,.53,.685,.815,.97]:undefined;
  const uv=rim ? .91 : 1;
  for(let j=0;j<sides;j++){
    const b=(rim?rim[j]:j/sides)*turn;
    vertex(uv*Math.cos(b),uv*Math.sin(b));
  }
  for(let j=0;j<sides;j++)m.tri(top,top+1+j,top+1+(j+1)%sides);
}

function broadleaf(m:Mesh,lod:number){
  if(lod===4){
    // A pair of triangles for the most distant trees.
    const paint=pack(50,0,0,255);
    const base=m.vertex(-1,-1,0,UP,paint);
    m.vertex(1,-1,0,UP,paint);m.vertex(1,1,0,UP,paint);m.vertex(-1,1,0,UP,paint);
    m.quad(base);
    return;
  }
  if(lod===3){
    // Sun-facing shadow proxy. The centre is raised towards the light.
    const paint=pack(50,0,0,254);
    const top=m.vertex(0,0,.32,UP,paint);
    for(let i=0;i<10;i++)m.vertex(Math.cos(i*turn/10),Math.sin(i*turn/10),0,UP,paint);
    for(let i=0;i<10;i++)m.tri(top,top+1+i,top+1+(i+1)%10);
    return;
  }
  if(lod===2){
    lobe(m,0,0,.676,.396,.377,8);
    return;
  }
  // Build the silhouette from the top down so the high shoots
  // occlude hidden branches when viewed from above.
  const simple=lod===1,n=simple?6:9;
  lobe(m,.83,.094,.797,.224,.23,n);
  lobe(m,2.91,.16,.721,.218,.208,n);
  lobe(m,5.05,.149,.705,.218,.19,n);
  for(let i=0;i<4;i++){
    const a=.15+i*turn/4,u=Math.cos(a),v=Math.sin(a);
    const reach=.226+.017*Math.cos(2.31*i),z=.586+.036*Math.sin(i*2.16);
    const fullness=1+.079*Math.sin(i*2.4+.82);
    lobe(m,a,reach,z,.19*fullness,.179*fullness,n);
    if(!simple)limb(m,3,[-.012,.008,.223+i*.034,.027],
      [u*.122-v*.019,v*.122+u*.019,.327+i*.03,.02],[u*reach,v*reach,z,.009]);
  }
  if(simple)limb(m,3,[0,0,-.045,.055],[0,0,.64,.025]);
  else limb(m,8,[0,0,-.047,.096],[.009,-.003,.042,.051],[.016,-.011,.128,.041],
    [-.007,.004,.226,.038],[-.011,.008,.311,.041],[.015,.003,.629,.014]);
}

// A pair of triangles pivots around the axis from stem to tip. The
// position stores the tip, while the metrics store width and joint height.
function blade(m:Mesh,paint:number,a:number,r:number,z:number,width:number,root:number){
  const x=r*Math.cos(a),y=r*Math.sin(a);
  const point=(u:number,v:number)=>m.vertex(x,y,z,UP,paint,u,v,width*unit,root*unit);
  const first=point(-1,-1);
  point(1,-1);point(1,1);point(-1,1);
  m.quad(first);
}

// A conifer branch is a folded fan. Its centre vein arches above
// both sides and the tip curls away from the trunk.
function bough(m:Mesh,a:number,r:number,root:number,drop:number,width:number,roll:number){
  const dx=Math.cos(a),dy=Math.sin(a);
  function point(u:number,t:number,bend:number){
    const wing=t===1 ? .59 : 1;
    const x=r*t*(1+.052*u),y=u*wing*width,z=root-t*drop+u*roll-bend;
    return m.vertex(x*dx-y*dy,x*dy+y*dx,z,
      norm(.8*dx-.66*u*dy,.8*dy+.66*u*dx,.82-.62*Math.abs(u)),spray,u,1-2*t,root*unit,(1+Math.cos(11.6*a))*unit);
  }
  const i=point(0,0,0);
  const sag=.018+.306*r;
  point(-1,.44,sag);
  point(1,.44,sag);
  point(-1,1,sag*.82);
  point(1,1,sag*.82);
  point(0,.49,.025);
  m.tri(i,i+2,i+5);
  m.tri(i,i+5,i+1);
  m.tri(i+1,i+5,i+3);
  m.tri(i+5,i+2,i+4);
  m.tri(i+3,i+5,i+4);
}

function conifer(m:Mesh,simple:boolean){
  if(simple){
    // Four pointed skirts preserve the stepped silhouette at map scale.
    for(let i=0;i<4;i++)lobe(m,i*2.4,.007,.872-.129*i-.013*i*i,.098+i*.073,.158+.014*i,5,needle);
  }else{
    // A single upright shoot and staggered tiers of radial branches.
    blade(m,pack(55,0,0,1),0,.009,1.008,.022,.829);
    const counts=[3,4,4,5,5,5];
    for(let j=0;j<counts.length;j++){
      const r=.077+.044*j;
      for(let i=0;i<counts[j];i++){
        const a=j*2.19+turn*i/counts[j]+.122*Math.cos(4*i+j);
        const length=r*(1+.094*Math.cos(4*i+j));
        const root=.949-.079*j-.0055*j*j-.017*Math.sin(2*i-j);
        const drop=.057+.047*j/5+.019*Math.sin(i+j*.91);
        bough(m,a,length,root,drop,.012+.614*r,.117*r*Math.cos(2*i-j));
      }
    }
  }
  if(simple)limb(m,3,[0,0,-.05,.046],[0,0,.872,.008]);
  else limb(m,6,[0,0,-.05,.059],[.006,0,.162,.036],[0,0,.963,.005]);
}

function palm(m:Mesh,simple:boolean){
  limb(m,3,[0,0,-.05,.032],[0,0,.807,.022]);
  // The oldest leaves hang around the skirt. Young shoots point up.
  for(let i=0;i<12;i++){
    if(simple&&i%4===2)continue;
    const a=i*2.4,t=i/11,r=.186+.12*Math.sin(t*4.39);
    blade(m,frond,a,r,.577+.42*t,.118,.796);
  }
}

export function tree(m:Mesh,kind:number,lod:number) {
  if(kind===0)broadleaf(m,lod);
  else if(kind===1)conifer(m,lod>0);
  else palm(m,lod>0);
}
