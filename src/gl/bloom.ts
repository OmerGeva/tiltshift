// Two scales of bloom. The narrow halo belongs to a window or street lamp.
// The wider one lets a brightly lit avenue spill onto its surroundings.
type GL = WebGL2RenderingContext;

export const bloomShader = `#version 300 es
precision highp float;
precision highp sampler2D;
in vec2 st;
uniform sampler2D image;
uniform vec2 stepBy;
uniform bool extract;
out vec4 color;

vec3 bright(vec2 p) {
  vec3 c=texture(image,p).rgb;
  float light=max(c.r,max(c.g*.887,c.b*.704));
  return c*smoothstep(.357,.90,light)*(.867+light*.48);
}
void main() {
  vec3 c;
  if(extract) {
    vec2 t=stepBy,u=t*vec2(1.,-1.);
    c=.25*(bright(st+t)+bright(st+u)+bright(st-u)+bright(st-t));
  } else {
    // Each bilinear read combines two neighbouring samples.
    vec2 a=stepBy*1.384615, b=stepBy*3.230769;
    c=texture(image,st).rgb*.227027;
    c+=(texture(image,st+a).rgb+texture(image,st-a).rgb)*.316216;
    c+=(texture(image,st+b).rgb+texture(image,st-b).rgb)*.070270;
  }
  color=vec4(c,1.);
}`;

class Surface {
  readonly image: WebGLTexture;
  readonly framebuffer: WebGLFramebuffer;
  constructor(private gl:GL,readonly width:number,readonly height:number) {
    this.image=gl.createTexture()!;
    gl.bindTexture(gl.TEXTURE_2D,this.image);
    gl.texStorage2D(gl.TEXTURE_2D,1,gl.RGBA8,width,height);
    for (const dir of [gl.TEXTURE_WRAP_S,gl.TEXTURE_WRAP_T])
      gl.texParameteri(gl.TEXTURE_2D,dir,gl.CLAMP_TO_EDGE);
    for (const filter of [gl.TEXTURE_MIN_FILTER,gl.TEXTURE_MAG_FILTER])
      gl.texParameteri(gl.TEXTURE_2D,filter,gl.LINEAR);
    this.framebuffer=gl.createFramebuffer()!;
    gl.bindFramebuffer(gl.FRAMEBUFFER,this.framebuffer);
    gl.framebufferTexture2D(gl.FRAMEBUFFER,gl.COLOR_ATTACHMENT0,gl.TEXTURE_2D,this.image,0);
  }
  destroy(){
    this.gl.deleteFramebuffer(this.framebuffer);
    this.gl.deleteTexture(this.image);
  }
}

export class Bloom {
  private targets:Surface[];
  constructor(private gl:GL, w:number, h:number) {
    const factor=Math.max(2,Math.round(Math.max(w,h)/575));
    this.targets=[factor,factor,factor*3,factor*3].map(s=>new Surface(gl,Math.ceil(w/s),Math.ceil(h/s)));
  }
  render(l:Record<string,WebGLUniformLocation>,image:WebGLTexture) {
    const gl=this.gl,[near,tmp,far,wide]=this.targets;
    const pass=(source:WebGLTexture,dest:Surface,x:number,y:number,extract=false)=>{
      gl.bindFramebuffer(gl.FRAMEBUFFER,dest.framebuffer);
      gl.viewport(0,0,dest.width,dest.height);
      gl.bindTexture(gl.TEXTURE_2D,source);
      gl.uniform1i(l.extract,+extract);
      gl.uniform2f(l.stepBy,x/dest.width,y/dest.height);
      gl.drawArrays(gl.TRIANGLES,0,3);
    };
    gl.disable(gl.DEPTH_TEST);
    gl.activeTexture(gl.TEXTURE0);
    gl.uniform1i(l.image,0);
    pass(image,near,.25,.25,true);
    pass(near.image,tmp,1,0);
    pass(tmp.image,near,0,1);
    pass(near.image,wide,1,0);
    pass(wide.image,far,0,1);
    return [near.image,far.image];
  }
  destroy(){for(const t of this.targets)t.destroy();}
}
