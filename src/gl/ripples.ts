import {waterMark} from './water';
import type {Camera} from '../camera';
import {eachPool} from './pools';
import type {Batch} from './scene';

// Use the same frustum-culled water triangles as the reflection pass. Only
// check once the camera has settled. Skip distant water and tiny fountains.
export function visibleWater(c:Camera,batches:Pick<Batch,'water'>[]) {
  if(c.mpp>1.65)return false;
  const threshold=c.width*c.height*.008;
  let area=0;
  const add=(w:Float32Array,i:number)=>{
    if(area>=threshold)return;
    const z=w[i+2],depth=c.depth(w[i],w[i+1],z);
    if(depth<=c.near)return;
    const scale=c.focal/depth;
    area+=w[i+4]*scale*scale*Math.min(1,Math.abs(c.eye[2]-z)/depth);
  };
  for(const batch of batches)if(batch.water){
    eachPool(c,batch.water,add);
    if(area>=threshold)return true;
  }
  return false;
}

/** A presentation-only clock. Never schedule a scene or host map render. */
export class Ripples {
  private timer?:number;
  private raf?:number;
  private interval=0;
  private start=0;
  private next=0;
  private onscreen=true;
  private observer?:IntersectionObserver;
  private reduced=matchMedia('(prefers-reduced-motion: reduce)');
  constructor(private present:(seconds:number)=>void){}
  attach(canvas:HTMLCanvasElement){
    this.onscreen=true;
    document.addEventListener('visibilitychange',this.visibility);
    this.reduced.addEventListener('change',this.visibility);
    if(typeof IntersectionObserver!=='undefined'){
      this.observer=new IntersectionObserver(entries=>{
        const visible=entries[entries.length-1].isIntersecting;
        if(visible===this.onscreen)return;
        this.onscreen=visible;
        this.visibility();
      });
      this.observer.observe(canvas);
    }
  }
  detach(){
    this.stop();
    this.observer?.disconnect();
    document.removeEventListener('visibilitychange',this.visibility);
    this.reduced.removeEventListener('change',this.visibility);
  }
  private cancel(){
    if(this.timer!==undefined)window.clearTimeout(this.timer);
    if(this.raf!==undefined)cancelAnimationFrame(this.raf);
    this.timer=this.raf=undefined;
  }
  stop(){this.cancel();this.interval=0;}
  private visibility=()=>{
    this.cancel();
    if(this.interval&&this.onscreen&&!document.hidden&&!this.reduced.matches){
      this.start=performance.now();
      this.next=this.start+this.interval;
      this.schedule();
    }
  };
  show(c:Camera,batches:Batch[],compact:boolean){
    if(!visibleWater(c,batches)){this.stop();return;}
    this.interval=1000/(compact?15:24);
    this.visibility();
  }
  private schedule(){
    this.timer=window.setTimeout(()=>{
      this.timer=undefined;
      this.raf=requestAnimationFrame(this.tick);
    },Math.max(1,this.next-performance.now()-6));
  }
  private tick=(now:number)=>{
    this.raf=undefined;
    if(!this.interval||document.hidden||!this.onscreen||this.reduced.matches)return;
    this.present(Math.max(0,now-this.start)/1000);
    // A stalled device drops late updates instead of racing to catch up.
    this.next=(now-this.next>this.interval*.5?now:this.next)+this.interval;
    this.schedule();
  };
}

// Both source pixels must be water. This holds the banks still and keeps
// boats, bridge decks and the surrounding trees out of the displacement.
export const rippleShader=`#version 300 es
precision highp float;
in vec2 st;
out vec4 color;
uniform highp sampler2D image;
uniform vec4 motion;
void main(){
  vec4 scene=texture(image,st);
  vec3 rgb=scene.rgb;
  if(abs(scene.a-${waterMark})<.00195){
    float t=motion.x;
    float fade=smoothstep(0.,.48,t);
    vec2 p=(st-.5)/motion.yz;
    float a=sin(dot(p,vec2(.25,.58))-.97*t);
    float b=sin(dot(p,vec2(-.15,1.32))-1.63*t+.81*a);
    float c=sin(dot(p,vec2(.57,-.62))+.63*t+.66*b);
    vec2 offset=vec2(.34*a+.17*b,.125*b+.117*c);
    vec4 other=texture(image,st+offset*motion.yz*fade);
    float valid=1.-smoothstep(.0003,.0015,abs(other.a-${waterMark}));
    float line=sin(1.83*p.y+.51*c+.74*a-1.68*t);
    float gleam=smoothstep(.946,1.,line)*smoothstep(1.3,1.96,c+b);
    rgb=mix(rgb,other.rgb,valid);
    rgb+=(vec3(.012,.016,.016)*(.65*a+b)+vec3(.35,.37,.35)*gleam)*(1.-.8*motion.w)*fade*valid;
  }
  color=vec4(rgb,1.);
}`;
