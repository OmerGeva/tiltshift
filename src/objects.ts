/** The same tiny meshes are instanced across a whole tile. Dimensions are
 * fractions of the instance's height (bench uses its width instead). */
import { Mesh, norm, pack, UP } from './mesh';
import type { Vec3 } from './types';

const tau=2*Math.PI;
function ellipsoid(m:Mesh, centre:Vec3, radius:Vec3, steps:number, rows:number,
                   material:number, pear=0) {
  let previous:number[]=[];
  for (let j=0;j<=rows;j++) {
    const phi=Math.PI*(j/rows-.5), h=Math.sin(phi);
    const ring=[];
    for (let i=0;i<steps;i++) {
      const a=tau*(i+.42*(j%2))/steps, x=Math.cos(a)*Math.cos(phi), y=Math.sin(a)*Math.cos(phi);
      const w=(1-h*pear)*(1+.045*Math.sin(a*3+2.2*j));
      const id=m.vertex(centre[0]+radius[0]*x*w,centre[1]+radius[1]*y*w,centre[2]+radius[2]*h,
                        norm(x,y,h),material);
      ring.push(id);
    }
    if (j) for (let i=0;i<steps;i++) {
      const next=(i+1)%steps;
      if (j>1) m.tri(previous[i],previous[next],ring[i]);
      if (j<rows) m.tri(ring[i],previous[next],ring[next]);
    }
    previous=ring;
  }
}
function box(m:Mesh, x:number,y:number,z:number,w:number,d:number,h:number,s:number) {
  const a=x-w/2,b=x+w/2,c=y-d/2,e=y+d/2,t=z+h;
  const vs:Vec3[]=[[a,c,z],[b,c,z],[b,e,z],[a,e,z],[a,c,t],[b,c,t],[b,e,t],[a,e,t]];
  for (const [i,j,k,l] of [[0,1,5,4],[1,2,6,5],[2,3,7,6],[3,0,4,7],[4,5,6,7],[0,3,2,1]]) {
    m.face(vs[i],vs[j],vs[k],s);m.face(vs[i],vs[k],vs[l],s);
  }
}
function pole(m:Mesh, r:number,top:number,mat:number) {
  const n=6;
  for (let i=0;i<n;i++) {
    const a=tau*i/n,b=tau*(i+1)/n;
    const nrm=norm(Math.cos((a+b)/2),Math.sin((a+b)/2),0);
    const first=m.vertex(Math.cos(a)*r,Math.sin(a)*r,0,nrm,mat);
    m.vertex(Math.cos(b)*r,Math.sin(b)*r,0,nrm,mat);
    m.vertex(Math.cos(b)*r*.7,Math.sin(b)*r*.7,top,nrm,mat);
    m.vertex(Math.cos(a)*r*.7,Math.sin(a)*r*.7,top,nrm,mat);
    m.quad(first);
  }
}

// A tapered twig has two small rings. Each ring shares its vertices
// across all sides, including the normals for the rounded edge.
function twig(m:Mesh, a:Vec3, b:Vec3, r:number, t:number, sides=4) {
  const dx=b[0]-a[0],dy=b[1]-a[1],dz=b[2]-a[2];
  const u=Math.atan2(dy,dx),v=Math.atan2(Math.hypot(dx,dy),dz);
  let first=0;
  for(let j=0;j<sides;j++) {
    const phi=j*tau/sides,cs=Math.cos(phi),sn=Math.sin(phi);
    const x=cs*Math.cos(u)*Math.cos(v)-sn*Math.sin(u);
    const y=cs*Math.sin(u)*Math.cos(v)+sn*Math.cos(u);
    const z=-cs*Math.sin(v);
    const normal=norm(x,y,z);
    const id=m.vertex(a[0]+r*x,a[1]+r*y,a[2]+r*z,normal,pack(52));
    m.vertex(b[0]+t*x,b[1]+t*y,b[2]+t*z,normal,pack(52));
    if(!j)first=id;
  }
  for(let j=0;j<sides;j++){
    const k=first+2*j,l=first+2*((j+1)%sides);
    m.tri(k,l,l+1);m.tri(k,l+1,k+1);
  }
}

function broadleaf(m:Mesh,lod:number) {
  if(lod===4) {
    // Screen-space bounds of a small crown. Resolve the spherical
    // silhouette and its lighting per fragment, much like a point light.
    const paint=pack(50,0,0,255);
    const base=m.vertex(-1,-1,0,UP,paint);
    m.vertex(1,-1,0,UP,paint);
    m.vertex(1,1,0,UP,paint);
    m.vertex(-1,1,0,UP,paint);
    m.quad(base);
    return;
  }
  if(lod===3){
    // Seen by the sun alone. The cap follows the light plane and has
    // a raised centre for a closer approximation to leaf contact depth.
    const material=pack(50,0,0,254);
    const top=m.vertex(0,0,.329,UP,material);
    for(let i=0;i<10;i++)m.vertex(Math.cos(i*tau/10)*.368,Math.sin(i*tau/10)*.351,0,UP,material);
    for(let i=0;i<10;i++)m.tri(top,top+1+i,top+1+(i+1)%10);
    return;
  }
  if(lod===2){
    ellipsoid(m,[0,0,.661],[.375,.358,.35],5,3,pack(50),.06);
    return;
  }
  if(lod===1){
    pole(m,.021,.56,pack(52));
    ellipsoid(m,[.01,0,.747],[.29,.29,.263],6,4,pack(50),.08);
    ellipsoid(m,[.126,.058,.58],[.236,.259,.221],5,3,pack(51),.06);
    ellipsoid(m,[-.152,-.042,.59],[.216,.266,.235],5,3,pack(51),.03);
    return;
  }
  const fork:Vec3=[.004,.011,.254];
  twig(m,[0,0,-.018],[0,0,.085],.039,.022,6);
  twig(m,[0,0,.067],fork,.023,.017,6);
  twig(m,[...fork],[.017,.018,.687],.017,.008);
  for(let j=0;j<4;j++){
    const a=j*1.5708+.357;
    const x=Math.cos(a),y=Math.sin(a);
    const elbow:Vec3=[.097*x,.097*y,.303+j*.022];
    twig(m,[.004,.011,.208+j*.034],elbow,.013,.011);
    twig(m,elbow,[.19*x,.19*y,.616+j*.021],.011,.006);
    const r=j%2?.214:.205;
    ellipsoid(m,[.162*x,.162*y,.563+j*.036],[r,r*1.063,.202+j*.008],7,4,pack(j%2?50:51),.068);
  }
  ellipsoid(m,[.019,-.056,.751],[.247,.235,.257],8,5,pack(50),.015);
  ellipsoid(m,[-.117,.083,.733],[.197,.223,.205],7,4,pack(50),.058);
}
export function objectMesh(kind:number, lod=0) {
  const simple=lod>0;
  const m=new Mesh();
  const bark=pack(52),leaf=pack(50),metal=pack(53), wood=pack(54);
  switch (kind) {
    case 0:
      broadleaf(m,lod);
      break;
    case 1:
      if(simple)ellipsoid(m,[0,0,.56],[.189,.18,.46],6,4,pack(55),.63);
      else {
        pole(m,.021,.68,bark);
        for(let j=0;j<4;j++){
          const r=.197-j*.032;
          ellipsoid(m,[0,0,.37+j*.151],[r,r,.189],8,4,pack(55),.94);
        }
      }
      break;
    case 2:
      pole(m,.021,.9,bark);
      for(let i=0;i<9;i++) {
        const a=tau*i/9;
        const b:Vec3=[.28*Math.cos(a),.28*Math.sin(a),.72+.08*(i%3)];
        const l:Vec3=[.11*Math.cos(a+.44),.11*Math.sin(a+.44),.95];
        const r:Vec3=[.11*Math.cos(a-.44),.11*Math.sin(a-.44),.95];
        m.face([0,0,.90],r,l,leaf);m.face(r,b,l,leaf);
      }
      break;
    case 3:
      for(let j=0;j<4;j++)box(m,0,(j-1.5)*.074,.216,1,.065,.035,wood);
      for(let j=0;j<3;j++)box(m,0,.141+j*.009,.289+j*.068,1,.033,.06,wood);
      for(const x of [-.385,.385]){
        box(m,x,0,.184,.047,.271,.037,metal);
        box(m,x,.132,.186,.032,.039,.302,metal);
        for(const y of [-.089,.113])box(m,x,y,-.039,.038,.038,.236,metal);
      }
      break;
    case 4:
      pole(m,.014,.952,metal);
      pole(m,.029,.152,metal);
      ellipsoid(m,[0,0,.965],[.041,.041,.061],7,4,pack(56),-.195);
      box(m,0,0,1.016,.088,.088,.024,metal);
      box(m,0,0,1.039,.044,.044,.019,metal);
      break;
    case 5:
      pole(m,.016,.955,metal);
      box(m,0,0,0,.05,.05,.109,metal);
      box(m,0,-.171,.923,.028,.368,.033,metal);
      box(m,0,-.322,.666,.095,.083,.26,pack(57));
      box(m,0,-.367,.681,.077,.02,.232,metal);
      for (let i=0;i<3;i++) {
        box(m,0,-.379,.693+i*.079,.046,.017,.046,pack(58+i));
        box(m,0,-.396,.74+i*.079,.063,.054,.01,metal);
      }
      box(m,0,-.042,.478,.088,.085,.102,pack(57));
      box(m,0,-.088,.491,.069,.013,.076,metal);
      box(m,0,-.098,.512,.032,.01,.039,pack(61));
      break;
    case 6:
      pole(m,.2,1,pack(57));
  }
  return m.finish();
}
