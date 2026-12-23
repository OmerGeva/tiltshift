/** Oriented rectangles keep the empty corners of long street labels
 * available. This also works for a road label aligned almost vertically. */
export interface Box {
  x:number; y:number; c:number; s:number; w:number; h:number;
}

/** Signed separation on the best separating axis. Negative means the
 * padded boxes overlap. Positive gives us room to fade before contact. */
export function clearance(a:Box,b:Box) {
  const x=b.x-a.x,y=b.y-a.y;
  const cos=Math.abs(a.c*b.c+a.s*b.s),sin=Math.abs(a.c*b.s-a.s*b.c);
  return Math.max(Math.abs(x*a.c+y*a.s)-a.w-cos*b.w-sin*b.h,
    Math.abs(y*a.c-x*a.s)-a.h-sin*b.w-cos*b.h,
    Math.abs(x*b.c+y*b.s)-b.w-cos*a.w-sin*a.h,
    Math.abs(y*b.c-x*b.s)-b.h-sin*a.w-cos*a.h);
}

export function overlaps(a:Box,b:Box) {
  const radius=a.w+a.h+b.w+b.h;
  return Math.abs(b.x-a.x)<=radius&&Math.abs(b.y-a.y)<=radius&&clearance(a,b)<0;
}

export function obstacles(areas:readonly {x:number;y:number;width:number;height:number}[]):Box[] {
  return areas.filter(a=>a.width>0&&a.height>0&&[a.x,a.y,a.width,a.height].every(Number.isFinite))
    .map(({x,y,width,height})=>({x:x+width/2,y:y+height/2,w:width/2,h:height/2,c:1,s:0}));
}
