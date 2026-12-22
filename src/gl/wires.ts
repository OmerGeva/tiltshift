// Analytic strips keep thin cables continuous in motion. One instanced draw
// per bridge, independent of cable length, radius, screen size or sample count.
export const cableVertex = `#version 300 es
precision highp float;
layout(location=0) in vec2 corner;
layout(location=1) in vec3 start;
layout(location=2) in vec3 finish;
layout(location=3) in float radius;
layout(location=4) in vec4 paint;
uniform mat4 transform;
uniform float focal;
uniform vec2 size;
out vec2 arc;
flat out vec4 tint;
void main(){
  vec4 a=transform*vec4(start,1.);
  vec4 b=transform*vec4(finish,1.);
  tint=paint;
  arc=vec2(0.);
  // Clip in homogeneous space before normalising the tangent. Otherwise
  // a cable passing behind the eye can cross the entire screen.
  float p=a.w+a.z,q=b.w+b.z;
  if(p<0. && q<0.){gl_Position=vec4(2.,2.,2.,1.);return;}
  if(p<0.)a=mix(a,b,p/(p-q));
  else if(q<0.)b=mix(b,a,q/(q-p));
  vec2 d=(b.xy/b.w-a.xy/a.w)*size;
  vec2 normal=vec2(-d.y,d.x)/max(length(d),.001);
  vec4 pos=mix(a,b,corner.y);
  float r=radius*focal;
  // Cancel perspective correction in the fragment when measuring the
  // signed distance to the line. Width still falls off with distance.
  arc=vec2((r+1.21*pos.w)*corner.x,r);
  pos.xy+=normal*(arc.x*2.)/size;
  gl_Position=pos;
}`;

export const cableFragment = `#version 300 es
precision highp float;
in vec2 arc;
flat in vec4 tint;
uniform float night;
uniform vec3 sky;
uniform vec2 fog;
out vec4 color;
void main(){
  vec2 line=arc*gl_FragCoord.w;
  float rad=line.y;
  float distance=abs(line.x);
  // Length of overlap with a one-pixel filter. A subpixel wire shared by
  // two pixels gives up the same energy as it gains while it moves.
  float cover=clamp(min(2.*rad,.5+rad-distance),0.,1.);
  float shade=clamp(line.x/max(.5,rad),-1.,1.);
  float highlight=smoothstep(-.4,.7,shade);
  vec3 day=tint.rgb*(.79+.265*highlight);
  vec3 dark=tint.rgb*mix(vec3(.24,.32,.47),vec3(1.14,1.11,1.1),tint.a);
  float t=smoothstep(fog.x,fog.y,1./gl_FragCoord.w);
  color=vec4(mix(mix(day,dark,night),sky,.81*t),cover*(1.-t*.76));
}`;

type GL=WebGL2RenderingContext;

export class Cables {
  private vao:WebGLVertexArrayObject;
  private vbo:WebGLBuffer;
  readonly count:number;
  constructor(private gl:GL,data:Float32Array<ArrayBuffer>){
    this.vao=gl.createVertexArray()!;
    this.vbo=gl.createBuffer()!;
    this.count=(data.length-8)/11;
    gl.bindVertexArray(this.vao);
    gl.bindBuffer(gl.ARRAY_BUFFER,this.vbo);
    gl.bufferData(gl.ARRAY_BUFFER,data,gl.STATIC_DRAW);
    gl.enableVertexAttribArray(0);
    gl.vertexAttribPointer(0,2,gl.FLOAT,false,8,0);
    let offset=32;
    for(const [i,size] of [3,3,1,4].entries()){
      gl.enableVertexAttribArray(i+1);
      gl.vertexAttribPointer(i+1,size,gl.FLOAT,false,44,offset);
      gl.vertexAttribDivisor(i+1,1);
      offset+=size*4;
    }
    gl.bindVertexArray(null);
  }
  draw(){
    const gl=this.gl;
    gl.bindVertexArray(this.vao);
    gl.drawArraysInstanced(gl.TRIANGLE_STRIP,0,4,this.count);
  }
  destroy(){
    this.gl.deleteVertexArray(this.vao);
    this.gl.deleteBuffer(this.vbo);
  }
}
