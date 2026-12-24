/** The same tiny meshes are instanced across a whole tile. Dimensions are
 * fractions of the instance's height (bench uses its width instead). */
import { Mesh, norm, pack } from './mesh';
import { tree } from './gl/trees';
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

export function objectMesh(kind:number, lod=0) {
  const m=new Mesh();
  const metal=pack(53), wood=pack(54);
  switch (kind) {
    case 0: case 1: case 2:
      tree(m,kind,lod);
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
