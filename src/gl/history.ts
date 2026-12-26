import type {Camera} from '../camera';
import type {Frame} from './renderer';
import type {Frame as Scene} from './scene';

type GL=WebGL2RenderingContext;

/**
 * A full-screen fade would drag the old map behind the finger. Instead,
 * transform each visible point, at its actual depth, through the previous
 * camera. Work in local metres and fold the two large translations together
 * on the CPU to avoid precision loss on roofs and near the street.
 *
 * The shader supplies [(u-.5)*depth,(v-.5)*depth,depth,1].
 */
export function reprojection(now:Camera,prior:Camera):Float32Array {
  const scale=now.framing?.scale??[1,1];
  const offset=now.framing?.offset??[0,0];
  const from=new Float64Array(16),into=new Float32Array(16);
  for(let i=0;i<3;i++) {
    const ratio=1/(scale[i]??1);
    from[i]=now.right[i]*ratio*now.width/now.focal;
    from[4+i]=now.up[i]*ratio*now.height/now.focal;
    from[8+i]=now.forward[i]*ratio-from[i]*offset[0]/now.width+from[4+i]*offset[1]/now.height;
    from[12+i]=now.target[i]+(now.eye[i]-now.target[i])*ratio;
  }
  from[15]=1;
  for(let i=0;i<16;i++) {
    let sum=0;
    for(let k=0;k<4;k++)sum+=prior.matrix[4*k+(i&3)]*from[(i&12)+k];
    into[i]=sum;
  }
  return into;
}

export const historyShader=`
uniform highp sampler2D priorImage;
uniform mat4 priorClip;
uniform float retain;
vec3 refine(vec3 fresh,float z){
  if(retain<=0.)return fresh;
  vec4 p=priorClip*vec4((st-.5)*z,z,1.);
  if(p.w<=0.)return fresh;
  vec2 uv=p.xy*(.5/p.w)+.5;
  vec2 rim=min(uv,1.-uv)/pixel;
  // Disoccluded edges have no history. At high velocities shorten the
  // response to protect the foreground from streaks and double images.
  vec2 shift=(uv-st)/pixel;
  float motion=dot(shift,shift);
  float weight=retain*smoothstep(.5,6.,min(rim.x,rim.y))*
    (1.-smoothstep(144.,6400.,motion));
  if(weight<=0.)return fresh;
  vec3 old=texture(priorImage,uv).rgb;
  return mix(fresh,old,weight);
}`;

/** Frame-rate independent cosine ease, expressed as the fraction of the
 * last frame still visible. More than one batch may finish during a fade. */
export function retention(progress:number,next:number) {
  if(progress>=1||next>=1)return 0;
  const value=(t:number)=>.5+.5*Math.cos(Math.PI*t);
  return value(next)/value(progress);
}

/** Decides how much of the last frame stays visible while detail arrives.
 * The drawing backends own the images. */
export class FadeClock {
  private width=0;
  private height=0;
  private prior?:Camera;
  private previous:number[]=[];
  private groundOnly=false;
  private light=0;
  private clock=0;
  private progress=1;
  private reduced=globalThis.matchMedia?.('(prefers-reduced-motion: reduce)');
  get active(){return this.progress<1;}
  constructor(readonly duration:number) {}
  /** Undefined means that no image is worth keeping. */
  advance(frame:Scene,w:number,h:number,ready:boolean):{retain:number;clip?:Float32Array}|undefined {
    const {camera:c,night,batches}=frame;
    if(!this.duration||this.reduced?.matches||c.shot||!batches.length){
      this.prior=undefined;
      this.progress=1;
      return;
    }
    const now=performance.now(),prior=this.prior,dt=now-this.clock;
    // Gaps on standalone lots show the host map and have no local depth.
    // Reprojecting through them during a turn can repeat the old facade.
    const turning=frame.lots&&prior&&
      (prior.view.bearing!==c.view.bearing||prior.view.pitch!==c.view.pitch);
    const reset=turning||!prior||prior.city!==c.city||this.width!==w||this.height!==h||
      Math.abs(prior.view.zoom-c.view.zoom)>.35||Math.abs(this.light-night)>.001||
      Math.hypot(prior.eye[0]-c.eye[0],prior.eye[1]-c.eye[1])>c.distance*.38;
    const changed=this.groundOnly!==!!frame.groundOnly||this.previous.length!==batches.length||batches.some((b,i)=>b.id!==this.previous[i]);
    this.groundOnly=!!frame.groundOnly;
    if(changed)this.previous=batches.map(b=>b.id);
    if(reset)this.progress=1;
    // A series of arrivals must not keep resetting the response to zero.
    // Preserve the running slope while the visible set is in flux.
    else if(changed)this.progress=this.active?Math.min(.34,this.progress):0;
    let retain=0,clip:Float32Array|undefined;
    if(this.active&&prior&&ready){
      // A response can arrive after seconds at rest. Give it its first
      // short frame instead of charging all the waiting time to the fade.
      const advance=Math.min(changed?16.67:36,Math.max(1,dt))/this.duration;
      const next=Math.min(1,this.progress+advance);
      retain=retention(this.progress,next);
      this.progress=next;
      clip=reprojection(c,prior);
    }
    this.prior=c;this.width=w;this.height=h;
    this.light=night;this.clock=now;
    return {retain,clip};
  }
}

export class DetailHistory {
  private texture?:WebGLTexture;
  private source?:WebGLTexture;
  private width=0;
  private height=0;
  private clock:FadeClock;
  private capture=false;
  get active(){return this.clock.active;}
  constructor(private gl:GL,duration:number) {this.clock=new FadeClock(duration);}

  bind(uniforms:Record<string,WebGLUniformLocation>,frame:Frame,w:number,h:number,empty:WebGLTexture){
    const gl=this.gl;
    // Units 0, 2 and 4 carry the fresh image and its two glow textures.
    gl.activeTexture(gl.TEXTURE5);
    gl.uniform1i(uniforms.priorImage,5);
    gl.uniform1f(uniforms.retain,0);
    gl.bindTexture(gl.TEXTURE_2D,empty);
    this.capture=false;
    const fade=this.clock.advance(frame,w,h,!!this.source);
    if(!fade)return;
    if(fade.clip){
      gl.uniform1f(uniforms.retain,fade.retain);
      gl.uniformMatrix4fv(uniforms.priorClip,false,fade.clip);
      gl.bindTexture(gl.TEXTURE_2D,this.source!);
    }
    if(frame.output){
      // The host already renders to alternating colour textures. Refer to
      // the latest one in place. No copy and no GPU readback.
      this.source=frame.output.color;
    }else{
      // The browser discards the default drawing buffer after present.
      this.capture=true;
      if(!this.texture||this.width!==w||this.height!==h){
        if(this.texture)gl.deleteTexture(this.texture);
        const tex=this.texture=gl.createTexture()!;
        gl.bindTexture(gl.TEXTURE_2D,tex);
        // The standalone canvas requests an opaque drawing buffer.
        gl.texStorage2D(gl.TEXTURE_2D,1,gl.RGB8,w,h);
        for(const p of [gl.TEXTURE_MIN_FILTER,gl.TEXTURE_MAG_FILTER])gl.texParameteri(gl.TEXTURE_2D,p,gl.LINEAR);
        for(const p of [gl.TEXTURE_WRAP_S,gl.TEXTURE_WRAP_T])gl.texParameteri(gl.TEXTURE_2D,p,gl.CLAMP_TO_EDGE);
      }
      this.source=this.texture;
    }
    this.width=w;this.height=h;
  }
  presented(){
    if(this.capture){
      const gl=this.gl;
      gl.activeTexture(gl.TEXTURE5);
      gl.bindTexture(gl.TEXTURE_2D,this.texture!);
      gl.copyTexSubImage2D(gl.TEXTURE_2D,0,0,0,0,0,this.width,this.height);
      gl.activeTexture(gl.TEXTURE0);
    }
  }
  destroy(){
    if(this.texture)this.gl.deleteTexture(this.texture);
    this.texture=undefined;this.source=undefined;
  }
}
