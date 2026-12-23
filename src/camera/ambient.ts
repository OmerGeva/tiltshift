import type {Camera} from '../camera';
import type {Batch} from '../gl/scene';
import type {MotionKey} from '../types';

/** A repeated pose is a dwell. Wake once at its end instead of repainting it. */
export function wakeDelay(keys:MotionKey[],seconds:number,interval:number) {
  const duration=keys[keys.length-1][0];
  if(duration<=0)return Infinity;
  const t=seconds%duration;
  for(let i=1;i<keys.length;i++){
    const [end,x,y,z]=keys[i];
    if(end<=t)continue;
    const a=keys[i-1];
    return a[1]===x&&a[2]===y&&a[3]===z?(end-t)*1000:interval;
  }
  return Infinity;
}

/** Only the live host runs ambient clips. Check the path even when the origin is offscreen.
 * A camera can keep a large model resident well outside the viewport. */
export class Ambient {
  private camera?:Camera;
  private visible=new Map<string,boolean>();
  private timer?:number;
  private last?:number;
  private seconds=0;
  private reduced=matchMedia('(prefers-reduced-motion: reduce)');
  constructor(private repaint:()=>void){}
  private visibility=()=>{
    if(document.hidden||this.reduced.matches)this.pause();
    else this.repaint();
  };
  attach(){
    document.addEventListener('visibilitychange',this.visibility);
    this.reduced.addEventListener('change',this.visibility);
  }
  detach(){
    this.pause();
    document.removeEventListener('visibilitychange',this.visibility);
    this.reduced.removeEventListener('change',this.visibility);
  }
  pause(){
    if(this.timer!==undefined)window.clearTimeout(this.timer);
    this.camera=undefined;
    this.visible.clear();
    this.timer=this.last=undefined;
    return this.seconds;
  }
  sample(c:Camera,batches:Batch[],zooming:boolean){
    if(zooming||document.hidden||this.reduced.matches||c.view.zoom<16.5)return this.pause();
    if(c!==this.camera){
      this.camera=c;
      this.visible.clear();
    }
    const now=performance.now();
    const elapsed=this.last===undefined?0:now-this.last;
    const interval=1000/(c.view.zoom>=17.5?30:15);
    const t=this.seconds+elapsed/1000;
    let delay=Infinity;
    for(const b of batches){
      if(!b.motion||!b.landmark?.startsWith('ambient-'))continue;
      if(!this.visible.has(b.landmark)){
        const m=c.city.landmarks.find(m=>m.id===b.landmark);
        if(!m)continue;
        const [x,y,z]=m.position;
        this.visible.set(b.landmark,b.motion.some(([,dx,dy,dz])=>{
          const [u,v]=c.project(x+dx,y+dy,z+dz);
          return u>=0&&u<c.width&&v>=0&&v<c.height;
        }));
      }
      if(this.visible.get(b.landmark))delay=Math.min(delay,wakeDelay(b.motion,t,interval));
    }
    if(!Number.isFinite(delay))return this.pause();
    // Streaming and shadow refinements can render more often than the clock.
    if(this.timer!==undefined)return this.seconds;
    this.last=now;
    this.seconds=t;
    this.timer=window.setTimeout(()=>{
      this.timer=undefined;
      this.repaint();
    },delay);
    return t;
  }
}
