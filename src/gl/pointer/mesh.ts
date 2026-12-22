import type {Point} from '../../types';

/** Original SDK geometry. Local +Y points down the route. Sweep a rounded
 * profile along a symmetric outline, including the hollow between the heels.
 * The first three rings form a feathered contact shadow on the pavement. */
export function pointerMesh(){
  const half:Point[]=[[0,.545]];
  function arc(b:Point,c:Point,d:Point,n:number){
    const a=half.at(-1)!;
    for(let i=1;i<=n;i++){
      const t=i/n,u=1-t;
      const at=(j:number)=>u*u*u*a[j]+3*u*u*t*b[j]+3*u*t*t*c[j]+t*t*t*d[j];
      half.push([at(0),at(1)]);
    }
  }
  arc([.075,.545],[.128,.495],[.17,.415],6);
  arc([.267,.233],[.371,.031],[.454,-.18],4);
  arc([.53,-.38],[.428,-.488],[.263,-.429],8);
  arc([.133,-.382],[.074,-.33],[0,-.33],5);
  const rim=half.concat(half.slice(1,-1).reverse().map(([x,y]):Point=>[-x,y]));
  // Radius, height, finish. Negative finish = contact, 0 = foot, 1 = rim, 2 = face.
  const profile=[
    [0,0,-2],[.92,0,-1.91],[1.33,0,-1],
    [0,.012,0],[.82,.012,0],[.935,.032,0],[.985,.066,.4],[1,.106,1],
    [1,.14,1],[.98,.175,1],[.921,.202,1],[.817,.215,1],
    [.798,.218,2],[.767,.235,2],[.691,.267,2],[.54,.294,2],[.29,.313,2],[0,.321,2]
  ];
  const vertices:number[]=[],indices:number[]=[],n=rim.length;
  for(let k=0;k<profile.length;k++){
    const [radius,z,finish]=profile[k];
    const prev=profile[k-1]??profile[k],next=profile[k+1]??profile[k];
    for(let j=0;j<n;j++){
      const [x,y]=rim[j],a=rim[(j+n-1)%n],b=rim[(j+1)%n];
      const nx=a[1]-b[1],ny=b[0]-a[0];
      const dz=radius?next[1]-prev[1]:0;
      const nz=radius?(prev[0]-next[0])*(x*nx+y*ny):k===3?-1:1;
      const length=Math.hypot(nx*dz,ny*dz,nz);
      // Corresponding circular rings share this topology. Changing zoom
      // can shorten the arrow into the position bead without swapping meshes.
      const angle=2*Math.PI*j/n;
      vertices.push(x*radius,y*radius,z,nx*dz/length,ny*dz/length,nz/length,finish,
        Math.sin(angle),Math.cos(angle),radius);
      if(!k||k===3)continue;
      const i=k*n+j,q=k*n+(j+1)%n;
      if(prev[0])indices.push(i-n,i,q-n);
      if(radius)indices.push(q-n,i,q);
    }
  }
  return {vertices:new Float32Array(vertices),indices:new Uint16Array(indices)};
}
