import { Camera, clamp, spin, toGeo, toLocal } from './camera';
import type { Point, View } from './types';

export interface Controller {
  camera():Camera;
  change(v:View):void;
  tap(p:Point):void;
  stop():void;
  finish():void;
}
const length=(a:Point,b:Point)=>Math.hypot(a[0]-b[0],a[1]-b[1]);

/** Pointer anchoring is a ray-plane intersection, not a map bearing approximation. */
function anchored(c:Camera, v:View, before:Point, after:Point) {
  const old=c.ground(before,v.altitude);
  const next=new Camera(c.city,v,c.width,c.height).ground(after,v.altitude);
  const [x,y]=toLocal(c.city,v.center);
  return {...v,center:toGeo(c.city,[x+old[0]-next[0],y+old[1]-next[1]])};
}
function pair([a,b]:Point[]){
  const centre:Point=[(a[0]+b[0])/2,(a[1]+b[1])/2];
  return {centre,dist:Math.max(8,length(a,b)),angle:Math.atan2(b[1]-a[1],b[0]-a[0])*180/Math.PI};
}

export function gestures(el:HTMLCanvasElement,controller:Controller) {
  const events=new AbortController();
  const pointers=new Map<number,Point>();
  let right=false, moved=false,last=0,timer=0,inertia=0;
  let origin:Point=[0,0],velocity:Point=[0,0];
  const pos=(e:MouseEvent):Point=>{
    const b=el.getBoundingClientRect();return [e.clientX-b.left,e.clientY-b.top];
  };
  const halt=()=>{clearTimeout(timer);cancelAnimationFrame(inertia);velocity=[0,0];};
  const delay=()=>{clearTimeout(timer);timer=window.setTimeout(()=>controller.finish(),135);};
  const listen=<K extends keyof HTMLElementEventMap>(kind:K,handler:(e:HTMLElementEventMap[K])=>void)=>
    el.addEventListener(kind,handler,{signal:events.signal,passive:false});
  listen('contextmenu',e=>e.preventDefault());
  listen('pointerdown',e=>{
    if(pointers.size>=2)return;
    halt();controller.stop();
    origin=pos(e);last=performance.now();
    el.setPointerCapture(e.pointerId);pointers.set(e.pointerId,origin);
    right=e.button!==0||e.shiftKey||e.ctrlKey;
    moved=pointers.size>1;
    el.style.cursor='grabbing';
    el.focus({preventScroll:true});
  });
  listen('pointermove',e=>{
    const p=pointers.get(e.pointerId);
    if(!p)return;
    const q=pos(e), previous=[...pointers.values()];
    pointers.set(e.pointerId,q);
    if (!moved && length(q,origin)<3) return;
    moved=true;
    const c=controller.camera(), v=c.view;
    const dx=q[0]-p[0],dy=q[1]-p[1],now=performance.now(),dt=Math.max(6,now-last);
    last=now;
    let next:View;
    if(pointers.size===2) {
      const a=pair(previous),b=pair([...pointers.values()]);
      const dz=Math.log2(b.dist/a.dist);
      const delta=spin(b.angle-a.angle);
      const tilt=(b.centre[1]-a.centre[1])*.29;
      const pitch=clamp(v.pitch-tilt,0,70);
      next=anchored(c,{...v,bearing:v.bearing-delta,zoom:v.zoom+dz,pitch},a.centre,[b.centre[0],a.centre[1]]);
      velocity=[0,0];
    } else if (right){
      next={...v,bearing:v.bearing-dx*.34,pitch:v.pitch+dy*.28};
    } else {
      next=anchored(c,v,p,q);
      velocity=[.55*velocity[0]+.45*dx/dt,.55*velocity[1]+.45*dy/dt];
    }
    controller.change(next);
  });
  const end=(e:PointerEvent)=>{
    if(!pointers.delete(e.pointerId))return;
    if(pointers.size) {velocity=[0,0];return;}
    el.style.cursor='grab';
    if(!moved && e.type==='pointerup' && !right) controller.tap(pos(e));
    if(moved && !right && e.type==='pointerup' && performance.now()-last<57 && Math.hypot(...velocity)>.16) {
      const start=performance.now();
      let prev=start;
      const drift=(now:number)=>{
        const dt=Math.min(30,now-prev);prev=now;
        const f=Math.exp(-(now-start)/156);
        if(f<.022){controller.finish();return;}
        const c=controller.camera(),p:Point=[c.width/2,c.height/2];
        controller.change(anchored(c,c.view,p,[p[0]+velocity[0]*dt*f,p[1]+velocity[1]*dt*f]));
        inertia=requestAnimationFrame(drift);
      };
      inertia=requestAnimationFrame(drift);
    } else if (moved) controller.finish();
  };
  listen('pointerup',end);listen('pointercancel',end);listen('lostpointercapture',end);
  listen('wheel',e=>{
    e.preventDefault();halt();controller.stop();
    const c=controller.camera(),p=pos(e),v=c.view;
    const d=clamp(e.deltaY*(e.deltaMode===1?16:1),-200,200);
    if(e.shiftKey)controller.change({...v,pitch:v.pitch+d*.15});
    else if(e.altKey)controller.change({...v,bearing:v.bearing+d*.25});
    else controller.change(anchored(c,{...v,zoom:clamp(v.zoom-d*(e.ctrlKey?.016:.004),10,21.5)},p,p));
    delay();
  });
  listen('dblclick',e=>{
    e.preventDefault();halt();controller.stop();
    const c=controller.camera(),q=pos(e);
    controller.change(anchored(c,{...c.view,zoom:c.view.zoom+(e.shiftKey?-1:1)},q,q));delay();
  });
  listen('keydown',e=>{
    const c=controller.camera(),v=c.view;
    const dx=e.key==='ArrowLeft'?66:e.key==='ArrowRight'?-66:0;
    const dy=e.key==='ArrowUp'?66:e.key==='ArrowDown'?-66:0;
    const dz=['+','='].includes(e.key)?1:e.key==='-'?-1:0;
    if(!dx&&!dy&&!dz)return;
    e.preventDefault();halt();controller.stop();
    if(e.shiftKey)controller.change({...v,bearing:v.bearing-dx*.22,pitch:v.pitch+dy*.16});
    else {
      const p:Point=[c.width/2,c.height/2];
      controller.change(anchored(c,{...v,zoom:v.zoom+dz},p,[p[0]+dx,p[1]+dy]));
    }
    delay();
  });
  return {halt,destroy:()=>{halt();events.abort();}};
}
