/** A short stretch of the decoded centreline suitable for straight type.
 * A caption may move within this interval to clear a roof or a viewport
 * edge. Only two distances survive tile decoding. No extra map payload. */
export function track(points:number[]|undefined,x:number,y:number,angle:number):[number,number]|undefined {
  if(!points||points.length<4)return;
  const ux=Math.cos(angle),uy=Math.sin(angle);
  let low=0,high=0,active=false;
  let u=(points[0]-x)*ux+(points[1]-y)*uy;
  let v=(points[1]-y)*ux-(points[0]-x)*uy;
  for(let i=2;i<points.length;i+=2){
    const a=(points[i]-x)*ux+(points[i+1]-y)*uy;
    const b=(points[i+1]-y)*ux-(points[i]-x)*uy;
    if(a<=u||Math.abs(b-v)>(a-u)*.15||Math.max(Math.abs(v),Math.abs(b))>1.65){
      if(active&&high>=0)break;
      active=false;
    }else {
      if(!active)low=u;
      high=a;
      active=true;
    }
    u=a;v=b;
  }
  if(active&&low<=0&&high>=0)return [Math.max(-60,low),Math.min(60,high)];
}
