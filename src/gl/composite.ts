import type {Camera} from '../camera';
import {compact,coverageBand,field,type Region} from '../catalog';
import type {Compositor,HostDepth} from './scene';
import {waterMark} from './water';
import {rippleShader} from './ripples';
import {fullScreen} from './shaders';
import {Program,ImageTarget,texture} from './renderer';

/** Reconstruct the ray of a CSS pixel on the ground. Cross-fade at the edge
 * of surveyed land, independent of HTTP tile boundaries and camera bearing. */
export const combine=`#version 300 es
precision highp float;
in vec2 st;
out vec4 color;
uniform highp sampler2D image,coverage,ink,zbuf;
uniform bool drape,hasDepth,lot;
uniform vec2 clip,band,host;
uniform vec3 vertical;
uniform vec2 span,shift;
uniform vec4 limits;
uniform vec3 origin,right,up,forward;
uniform float opacity;
float weight(vec2 xy){
  vec2 uv=(xy-limits.xy)/(limits.zw-limits.xy);
  float mask=texture(coverage,clamp(uv,vec2(0.),vec2(1.))).r;
  vec2 edge=min(uv,1.-uv)*vec2(textureSize(coverage,0));
  return smoothstep(band.x,band.y,mask)*smoothstep(0.,1.,min(edge.x,edge.y));
}
void main(){
  vec2 p=(st-.5)*span-shift;
  vec3 ray=forward+p.x*right+p.y*up;
  float range=origin.z/min(ray.z,-.001);
  float alpha=weight(origin.xy+range*ray.xy);
  vec4 scene=texture(image,st);
  float z=range;
  bool paint=drape&&scene.a<1.&&abs(scene.a-${waterMark})>.00195;
  if(hasDepth && (lot || paint || alpha<1.)){
    float d=texture(zbuf,st).r;
    z=clip.x*clip.y/(clip.y-d*(clip.y-clip.x));
    // A near roof can sit in front of distant, unsurveyed terrain.
    // A mask evaluated only at street elevation cuts the top off the tower.
    if(alpha<1.&&d<1.)alpha=max(alpha,weight(origin.xy+z*ray.xy));
  }
  // Continue the city's aerial perspective across the last strip at the
  // horizon, where a single screen pixel can span several street blocks.
  // A single lot leaves the horizon to the world. Its ground carries no
  // alpha, so the house and trees stay solid where the lawn fades out.
  // Flat paving fades with the lawn. The world continues the driveway.
  if(lot){
    if(hasDepth&&z<clip.y*.999&&abs(scene.a-${waterMark})>.00195)
      alpha=max(alpha,scene.a*smoothstep(.16,.34,z*ray.z-origin.z));
  }else alpha=max(alpha,1.-smoothstep(.105,.204,-ray.z));
  alpha*=opacity;
  if(paint){
    // The depth of the visible pavement gives a position along our ray.
    // Project that position vertically into the host's flat line texture.
    // This accounts for perspective, road grade and elevated bridge decks.
    float dz=origin.z-z*ray.z;
    vec3 flatClip=vec3(st*2.-1.,1.)*z+vertical*dz;
    vec2 sampleAt=.5+.5*flatClip.xy/flatClip.z;
    vec2 edge=min(sampleAt,1.-sampleAt);
    if(min(edge.x,edge.y)>0.&&flatClip.z>0.){
      vec4 nativeLine=texture(ink,sampleAt)*(1.-scene.a);
      scene.rgb=scene.rgb*(1.-nativeLine.a)+nativeLine.rgb;
    }
  }
  // Buildings of the world map can stand in front of a lot. Meet them at
  // their own depth. A little closer, since neighbors can share a wall.
  gl_FragDepth=lot?clamp(host.x-host.y/max(min(z,range)-.25,.01),0.,1.):0.;
  color=vec4(scene.rgb*alpha,alpha);
}`;

type GL=WebGL2RenderingContext;
export class Composite implements Compositor {
  private program:Program;
  private waves?:Program;
  private coverage:WebGLTexture;
  private frame?:ImageTarget;
  private previous?:ImageTarget;
  constructor(private gl:GL,private region:Region){
    this.program=new Program(gl,fullScreen,combine,true);
    const {width:w,height:h}=region.coverage;
    this.coverage=texture(gl,w,h,gl.R8,gl.LINEAR);
    gl.pixelStorei(gl.UNPACK_ALIGNMENT,1);
    gl.texSubImage2D(gl.TEXTURE_2D,0,0,0,w,h,gl.RED,gl.UNSIGNED_BYTE,field(region));
    gl.pixelStorei(gl.UNPACK_ALIGNMENT,4);
  }
  check(){this.program.finish();}
  target(w:number,h:number) {
    const back=this.previous;
    this.previous=this.frame;
    if(!back||back.w!==w||back.h!==h){
      back?.destroy();
      this.frame=new ImageTarget(this.gl,w,h);
    }else this.frame=back;
    return this.frame;
  }
  draw(c:Camera,opacity:number,ink?:WebGLTexture,zbuf?:WebGLTexture,host?:HostDepth){
    if(!this.frame)return;
    const {gl}=this;
    if(host&&zbuf){gl.enable(gl.DEPTH_TEST);gl.depthFunc(gl.LEQUAL);}else gl.disable(gl.DEPTH_TEST);gl.disable(gl.CULL_FACE);gl.disable(gl.STENCIL_TEST);
    gl.depthMask(false);gl.enable(gl.BLEND);
    gl.blendFunc(gl.ONE,gl.ONE_MINUS_SRC_ALPHA);
    const u=this.program.use();
    gl.uniform2fv(u.host,host??[0,0]);
    gl.uniform1i(u.drape,+(!!ink&&!!zbuf));
    gl.uniform1i(u.hasDepth,+!!zbuf);gl.uniform1i(u.lot,+compact(this.region));
    if(ink){
      gl.activeTexture(gl.TEXTURE2);gl.bindTexture(gl.TEXTURE_2D,ink);
    }
    if(zbuf){
      gl.activeTexture(gl.TEXTURE3);gl.bindTexture(gl.TEXTURE_2D,zbuf);
      gl.uniform2f(u.clip,c.near,c.far);
      if(ink)gl.uniform3f(u.vertical,c.matrix[8],c.matrix[9],c.matrix[11]);
    }
    gl.uniform1i(u.ink,ink?2:0);gl.uniform1i(u.zbuf,zbuf?3:0);
    gl.activeTexture(gl.TEXTURE1);gl.bindTexture(gl.TEXTURE_2D,this.coverage);
    gl.uniform1i(u.coverage,1);
    gl.activeTexture(gl.TEXTURE0);gl.bindTexture(gl.TEXTURE_2D,this.frame.color);
    gl.uniform1i(u.image,0);
    const {offset,scale}=c.framing!;
    gl.uniform4fv(u.limits,this.region.bounds);
    gl.uniform2f(u.span,c.width/c.focal,c.height/c.focal);
    gl.uniform2f(u.shift,offset[0]/c.focal,-offset[1]/c.focal);
    gl.uniform3f(u.origin,c.target[0]+(c.eye[0]-c.target[0])/scale[0],
      c.target[1]+(c.eye[1]-c.target[1])/scale[1],c.target[2]-c.view.altitude-c.eye[2]);
    for(const key of ['right','up','forward'] as const){
      const v=c[key];gl.uniform3f(u[key],v[0]/scale[0],v[1]/scale[1],v[2]);
    }
    gl.uniform2fv(u.band,coverageBand(c.view.zoom,this.region));
    gl.uniform1f(u.opacity,opacity);
    gl.bindVertexArray(null);gl.drawArrays(gl.TRIANGLES,0,3);
  }
  // Present the cached image directly between host frames. No depth,
  // geometry or second context. Restore the shared WebGL state afterwards.
  ripple(canvas:HTMLCanvasElement,seconds:number,dx:number,dy:number,night:number) {
    const {gl,frame}=this;
    if(!frame||gl.isContextLost())return;
    const program=this.waves??=new Program(gl,fullScreen,rippleShader);
    const before=gl.getParameter(gl.CURRENT_PROGRAM),target=gl.getParameter(gl.DRAW_FRAMEBUFFER_BINDING);
    const viewport=gl.getParameter(gl.VIEWPORT),vao=gl.getParameter(gl.VERTEX_ARRAY_BINDING);
    const old=gl.getParameter(gl.TEXTURE_BINDING_2D),sampler=gl.getParameter(gl.SAMPLER_BINDING);
    const unit=gl.getParameter(gl.ACTIVE_TEXTURE)-gl.TEXTURE0;
    const mask=gl.getParameter(gl.COLOR_WRITEMASK);
    const enabled=[gl.DEPTH_TEST,gl.STENCIL_TEST,gl.CULL_FACE,gl.SCISSOR_TEST,gl.BLEND,gl.RASTERIZER_DISCARD].filter(t=>gl.isEnabled(t));
    try{
      for(const cap of enabled)gl.disable(cap);
      gl.colorMask(true,true,true,true);
      gl.bindFramebuffer(gl.DRAW_FRAMEBUFFER,null);
      gl.bindVertexArray(null);
      gl.viewport(0,0,canvas.width,canvas.height);
      gl.bindSampler(unit,null);
      gl.bindTexture(gl.TEXTURE_2D,frame.color);
      const u=program.use();
      gl.uniform1i(u.image,unit);
      gl.uniform4f(u.motion,seconds,dx,dy,night);
      gl.drawArrays(gl.TRIANGLES,0,3);
    }finally{
      gl.bindTexture(gl.TEXTURE_2D,old);gl.bindSampler(unit,sampler);
      gl.viewport(viewport[0],viewport[1],viewport[2],viewport[3]);
      gl.bindVertexArray(vao);gl.bindFramebuffer(gl.DRAW_FRAMEBUFFER,target);
      gl.useProgram(before);
      gl.colorMask(mask[0],mask[1],mask[2],mask[3]);
      for(const cap of enabled)gl.enable(cap);
    }
  }
  destroy() {
    this.waves?.destroy();
    this.frame?.destroy();this.previous?.destroy();
    this.program.destroy();
    this.gl.deleteTexture(this.coverage);
  }
}

/** MapLibre invalidates its own state after each custom pass. Restore the
 * bindings that aren't tracked, including the raw shadow sampler. */
export function begin(gl:GL) {
  gl.bindVertexArray(null);
  gl.disable(gl.CULL_FACE);gl.disable(gl.STENCIL_TEST);gl.disable(gl.BLEND);
  gl.disable(gl.SCISSOR_TEST);gl.disable(gl.POLYGON_OFFSET_FILL);
  gl.depthRange(0,1);gl.depthMask(true);gl.colorMask(true,true,true,true);
  gl.depthFunc(gl.LEQUAL);gl.clearDepth(1);
  gl.activeTexture(gl.TEXTURE0);
}
export function end(gl:GL) {
  gl.bindVertexArray(null);gl.bindFramebuffer(gl.FRAMEBUFFER,null);
  gl.bindSampler(3,null);gl.activeTexture(gl.TEXTURE0);
  gl.viewport(0,0,gl.drawingBufferWidth,gl.drawingBufferHeight);
}
