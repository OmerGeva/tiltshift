import {Camera,clamp,rad,spin} from './camera';
import {scenePivot} from './camera/anchor';
import type {Point,View} from './types';

export interface Controller {
  camera():Camera;
  change(v:View):void;
  zoom(c:Camera,point:Point):(z:number,after?:Point,bearing?:number)=>View;
  tap(p:Point):void;
  stop():void;
  finish():void;
}
const length=(a:Point,b:Point)=>Math.hypot(a[0]-b[0],a[1]-b[1]);
const still=()=>matchMedia('(prefers-reduced-motion: reduce)').matches;

function pair([a,b]:Point[]){
  const centre:Point=[(a[0]+b[0])/2,(a[1]+b[1])/2];
  return {centre,dist:Math.max(8,length(a,b)),angle:Math.atan2(b[1]-a[1],b[0]-a[0])/rad};
}

/** Decide once, after both contacts have moved. A moving pinch midpoint
 * translates the map in both axes. Only a parallel vertical drag tilts. */
export function twoFingers(c:Camera,start:Point[],zoom:Controller['zoom']) {
  const a=pair(start),at=zoom(c,a.centre),v=c.view;
  const pivot=scenePivot(c,a.centre);
  let intent:'tilt'|'pinch'|undefined;
  return (points:Point[]):View|undefined=>{
    const b=pair(points);
    const [x,y]=b.centre,dx=x-a.centre[0],dy=y-a.centre[1];
    const left=points[0][1]-start[0][1],right=points[1][1]-start[1][1];
    const delta=spin(b.angle-a.angle);
    const spread=b.dist-a.dist;
    if(!intent){
      const parallel=left*right>0&&Math.min(Math.abs(left),Math.abs(right))>4
        && Math.abs(dx)<Math.abs(dy)*.7 && Math.abs(Math.cos(a.angle*rad))>.58;
      if(parallel&&Math.abs(spread)<6&&Math.abs(delta)<4)intent='tilt';
      else if(Math.abs(spread)>3||Math.abs(delta)>4||Math.hypot(dx,dy)>8)intent='pinch';
      else return;
    }
    if(intent==='tilt')return pivot({...v,pitch:clamp(v.pitch-dy*.32,0,70)},[x,a.centre[1]]);
    // Absorb a little thumb wobble. Don't snap to a new heading at the threshold.
    const slack=clamp(530/a.dist,2.5,8);
    const rotation=Math.sign(delta)*Math.max(0,Math.abs(delta)-slack);
    return at(v.zoom+Math.log2(b.dist/a.dist),b.centre,v.bearing-rotation);
  };
}

export function gestures(el:HTMLCanvasElement,controller:Controller) {
  const events=new AbortController();
  const pointers=new Map<number,Point>();
  let right=false,moved=false,last=0,timer=0,inertia=0,pairFrame=0,tapTimer=0;
  let origin:Point=[0,0],velocity:Point=[0,0];
  let pinch:ReturnType<typeof twoFingers>|undefined;
  let lastTap:{time:number;point:Point}|undefined;
  let dragZoom:ReturnType<Controller['zoom']>|undefined,dragStart=0;
  let scroll:{at:ReturnType<Controller['zoom']>;focus:Point;target:number;time:number;frame:number;lag:number}|undefined;
  const pos=(e:MouseEvent):Point=>{
    const b=el.getBoundingClientRect();return [e.clientX-b.left,e.clientY-b.top];
  };
  const halt=()=>{
    clearTimeout(timer);cancelAnimationFrame(inertia);cancelAnimationFrame(pairFrame);pairFrame=0;
    clearTimeout(tapTimer);lastTap=undefined;velocity=[0,0];
    if(scroll)cancelAnimationFrame(scroll.frame);
    scroll=undefined;
  };
  const delay=()=>{
    clearTimeout(timer);
    timer=window.setTimeout(()=>{if(!scroll?.frame){scroll=undefined;controller.finish();}},130);
  };
  const listen=<K extends keyof HTMLElementEventMap>(kind:K,handler:(e:HTMLElementEventMap[K])=>void)=>
    el.addEventListener(kind,handler,{signal:events.signal,passive:false});
  const advance=(now:number)=>{
    const s=scroll;
    if(!s)return;
    s.frame=0;
    const v=controller.camera().view;
    const delta=s.target-v.zoom;
    const amount=still()||s.lag===0?1:1-Math.exp(-clamp(now-s.time,5,48)/s.lag);
    s.time=now;
    const done=Math.abs(delta)*(1-amount)<.001;
    controller.change(s.at(done?s.target:v.zoom+delta*amount));
    if(s!==scroll)return;
    if(done)delay();
    else s.frame=requestAnimationFrame(advance);
  };
  const step=(point:Point,delta:number,lag:number)=>{
    if(!delta)return;
    if(!scroll)controller.stop();
    const c=controller.camera();
    if(!scroll||length(point,scroll.focus)>1){
      const target=scroll?.target??c.view.zoom;
      if(scroll)cancelAnimationFrame(scroll.frame);
      scroll={at:controller.zoom(c,point),focus:point,target,time:performance.now()-12,frame:0,lag};
    }
    const s=scroll;
    s.lag=lag;
    if((s.target-c.view.zoom)*delta<0)s.target=c.view.zoom;
    s.target=clamp(s.target+delta,10,21.5);
    if(!s.frame)s.frame=requestAnimationFrame(advance);
  };
  const updatePair=()=>{
    pairFrame=0;
    const v=pinch?.([...pointers.values()]);
    if(v)controller.change(v);
  };

  listen('contextmenu',e=>e.preventDefault());
  listen('pointerdown',e=>{
    if(pointers.size>=2)return;
    origin=pos(e);last=performance.now();
    const second=e.pointerType==='touch'&&lastTap&&last-lastTap.time<285&&length(origin,lastTap.point)<30;
    controller.stop();
    el.setPointerCapture(e.pointerId);pointers.set(e.pointerId,origin);
    right=e.button!==0||e.shiftKey||e.ctrlKey||e.metaKey;
    moved=pointers.size>1;
    dragZoom=undefined;
    const c=controller.camera();
    if(moved)pinch=twoFingers(c,[...pointers.values()],controller.zoom);
    else if(second){dragZoom=controller.zoom(c,origin);dragStart=c.view.zoom;}
    el.style.cursor='grabbing';
    el.focus({preventScroll:true});
  });
  listen('pointermove',e=>{
    const p=pointers.get(e.pointerId);
    if(!p)return;
    const q=pos(e);
    if(!moved&&length(q,origin)<3)return;
    pointers.set(e.pointerId,q);
    moved=true;
    if(pinch){
      if(!pairFrame)pairFrame=requestAnimationFrame(updatePair);
      return;
    }
    if(dragZoom){controller.change(dragZoom(dragStart+(q[1]-origin[1])/128));return;}
    const c=controller.camera(),v=c.view;
    const dx=q[0]-p[0],dy=q[1]-p[1],now=performance.now(),dt=Math.max(6,now-last);
    last=now;
    if(right)controller.change({...v,bearing:v.bearing-dx*.34,pitch:v.pitch+dy*.28});
    else {
      velocity=[.55*velocity[0]+.45*dx/dt,.55*velocity[1]+.45*dy/dt];
      controller.change(scenePivot(c,p)(v,q));
    }
  });
  const end=(e:PointerEvent)=>{
    if(!pointers.has(e.pointerId))return;
    if(pairFrame){cancelAnimationFrame(pairFrame);updatePair();}
    pointers.delete(e.pointerId);
    pinch=undefined;
    if(pointers.size){velocity=[0,0];last=performance.now();return;}
    el.style.cursor='grab';
    if(!moved&&e.type==='pointerup'&&!right){
      const point=pos(e);
      if(dragZoom){dragZoom=undefined;step(point,1,42);return;}
      if(e.pointerType!=='touch')controller.tap(point);
      else {
        lastTap={time:performance.now(),point};
        tapTimer=window.setTimeout(()=>{lastTap=undefined;controller.tap(point);},285);
      }
      return;
    }
    if(moved&&!right&&e.type==='pointerup'&&!still()&&performance.now()-last<57&&Math.hypot(...velocity)>.16){
      const start=performance.now(),c=controller.camera();
      const p:Point=[c.width/2,c.height/2],at=scenePivot(c,p);
      const speed=Math.min(1,2.8/Math.hypot(...velocity));
      const drift=(now:number)=>{
        const f=Math.exp(-(now-start)/142),t=142*(1-f)*speed;
        controller.change(at(c.view,[p[0]+velocity[0]*t,p[1]+velocity[1]*t]));
        if(f<.006){controller.finish();return;}
        inertia=requestAnimationFrame(drift);
      };
      inertia=requestAnimationFrame(drift);
    } else if(moved)controller.finish();
  };
  listen('pointerup',end);listen('pointercancel',end);listen('lostpointercapture',end);
  listen('wheel',e=>{
    e.preventDefault();
    if(pointers.size)return;
    const c=controller.camera(),v=c.view;
    const d=clamp(e.deltaY*(e.deltaMode===1?16:e.deltaMode===2?c.height:1),-200,200);
    if(e.shiftKey||e.altKey){
      controller.stop();
      controller.change(e.shiftKey?{...v,pitch:v.pitch+d*.15}:{...v,bearing:v.bearing+d*.25});
      delay();return;
    }
    // Coalesce a burst into a frame. A precision pinch tracks the fingers
    // directly, while a notched wheel gets a short, interruptible ease.
    const coarse=e.deltaMode!==0||Math.abs(d)>=80;
    step(pos(e),-d*(e.ctrlKey?Math.LOG2E/100:.005),e.ctrlKey?0:coarse?42:13);
  });
  listen('dblclick',e=>{
    e.preventDefault();
    if((e as PointerEvent).pointerType==='touch')return;
    controller.stop();step(pos(e),e.shiftKey?-1:1,42);
  });
  listen('keydown',e=>{
    const c=controller.camera(),v=c.view;
    const dx=e.key==='ArrowLeft'?66:e.key==='ArrowRight'?-66:0;
    const dy=e.key==='ArrowUp'?66:e.key==='ArrowDown'?-66:0;
    const dz=['+','='].includes(e.key)?1:e.key==='-'?-1:0;
    if(!dx&&!dy&&!dz)return;
    e.preventDefault();
    const p:Point=[c.width/2,c.height/2];
    if(dz){step(p,dz,42);return;}
    controller.stop();
    if(e.shiftKey)controller.change({...v,bearing:v.bearing-dx*.22,pitch:v.pitch+dy*.16});
    else controller.change(scenePivot(c,p)(v,[p[0]+dx,p[1]+dy]));
    delay();
  });
  return {halt,destroy:()=>{halt();events.abort();}};
}
