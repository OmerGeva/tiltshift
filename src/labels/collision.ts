/** Oriented rectangles keep the empty corners of long street labels
 * available. This also works for a road label aligned almost vertically. */
export interface Box {
  x:number; y:number; c:number; s:number; w:number; h:number;
}

export function overlaps(a:Box,b:Box) {
  const x=b.x-a.x,y=b.y-a.y;
  if(Math.abs(x)>a.w+a.h+b.w+b.h||Math.abs(y)>a.w+a.h+b.w+b.h)return false;
  const cos=Math.abs(a.c*b.c+a.s*b.s),sin=Math.abs(a.c*b.s-a.s*b.c);
  return Math.abs(x*a.c+y*a.s)<a.w+cos*b.w+sin*b.h &&
    Math.abs(y*a.c-x*a.s)<a.h+sin*b.w+cos*b.h &&
    Math.abs(x*b.c+y*b.s)<b.w+cos*a.w+sin*a.h &&
    Math.abs(y*b.c-x*b.s)<b.h+sin*a.w+cos*a.h;
}
