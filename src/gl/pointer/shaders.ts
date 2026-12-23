// Render a cropped camera frustum. Anchors.draw tests the whole arrow at
// its position against buildings and terrain. Only its contact shadow
// needs per-pixel depth, so a branch cannot cut into the direction cue.
export const vertex=`#version 300 es
layout(location=0) in vec3 position;
layout(location=1) in vec3 normal;
layout(location=2) in float material;
layout(location=3) in vec3 disk;
uniform mat4 camera;
uniform vec4 crop;
uniform vec3 base,sun;
uniform mat2 heading;
uniform vec3 tilt;
uniform float bead;
out vec2 plane;
uniform vec2 scale;
uniform float night;
out vec3 world,n;
out float finish,forward;
vec3 lean(vec3 p){
  // Incline the round face slightly towards the eye at steep map pitches.
  float q=dot(p.xy,tilt.xy),s=sin(tilt.z),c=cos(tilt.z);
  return vec3(p.xy+tilt.xy*((c-1.)*q-s*p.z),q*s+p.z*c);
}
void main(){
  vec3 p=vec3(heading*(position.xy*vec2(1.,scale.y)),position.z);
  n=vec3(heading*(normal.xy/vec2(1.,scale.y)),normal.z);
  vec3 roundNormal=vec3(disk.xy*sqrt(max(0.,1.-normal.z*normal.z)),normal.z);
  vec3 ball=vec3(heading*(disk.xy*disk.z*.5),position.z);
  if(material<0.){
    ball.xy*=vec2(3.08);
    p.xy-=sun.xy*(1.-night)*.13/max(sun.z,.36);
  }else{
    ball=lean(ball);
    ball.z+=.475*sin(tilt.z);
    n=mix(n,lean(vec3(heading*roundNormal.xy,roundNormal.z)),bead);
  }
  plane=disk.xy*disk.z*1.54;
  world=base+mix(p,ball,bead)*scale.x;
  finish=material;
  forward=mix(position.y,dot(heading*disk.xy,tilt.xy)*disk.z*.5,bead);
  // The model uses the dot's three spare channels for its vertex color.
  if(material>=3.){plane=disk.xy;forward=disk.z;}
  vec4 clip=camera*vec4(world,1.);
  gl_Position=vec4((clip.xy-crop.xy*clip.w)/crop.zw,clip.zw);
}`;

export const fragment=`#version 300 es
precision highp float;
in vec3 world,n;
in float finish,forward;
in vec2 plane;
uniform float bead,footprint,baseDepth;
uniform bool direction;
uniform vec4 crop;
uniform vec3 sun,eye;
uniform mat4 light;
uniform highp sampler2DShadow shade;
uniform highp sampler2D depth;
uniform float night,side;
uniform bool local,shadow;
out vec4 color;

float direct(){
  if(!shadow)return 1.;
  vec3 uv=(light*vec4(world,1.)).xyz*.5+.5;
  float edge=min(min(uv.x,uv.y),min(1.-uv.x,1.-uv.y));
  if(edge<=0.)return 1.;
  vec2 dx=vec2(.87,.37)/vec2(textureSize(shade,0)),dy=vec2(-dx.y,dx.x);
  uv.z-=.00012;
  float lit=.25*(texture(shade,uv+vec3(dx,0.))+texture(shade,uv-vec3(dx,0.))
                 +texture(shade,uv+vec3(dy,0.))+texture(shade,uv-vec3(dy,0.)));
  return mix(1.,lit,smoothstep(0.,.08,edge));
}

void main(){
  if(local && finish<0.){
    vec2 st=.5+.5*crop.xy+(gl_FragCoord.xy/side-.5)*crop.zw*footprint;
    if(mix(baseDepth,gl_FragCoord.z,footprint)>texture(depth,st).r+.000035)discard;
  }
  float key=mix(direct(),1.,bead)*(1.-night);
  if(finish<0.){
    float a=smoothstep(0.,1.,-finish-1.)*(.32+.18*key);
    vec4 contact=vec4(vec3(.015,.052,.17)*a,a);
    float r=length(plane);
    float glow=.23*(1.-smoothstep(.33,.88,r));
    float cone=direction?smoothstep(.76,.92,plane.y/max(.001,r))*(1.-smoothstep(.54,1.97,r)):0.;
    float alpha=glow+.54*cone;
    vec3 tint=mix(vec3(.04,.41,1.),vec3(.06,.67,1.),cone);
    color=mix(contact,vec4(tint*alpha,alpha),bead);
    return;
  }
  vec3 N=normalize(n),V=normalize(eye-world);
  if(finish>=3.){
    if(dot(N,V)<0.)N=-N;
    vec3 paint=vec3(plane,forward);
    float lightness=.62+.24*N.z+.31*key*max(0.,dot(N,sun))+.06*night;
    float shine=pow(max(0.,dot(N,normalize(V+sun))),22.);
    float edge=pow(1.-max(0.,dot(N,V)),3.);
    vec3 lit=paint*lightness+vec3(.78,.9,1.)*(.09*edge+.32*shine*key);
    color=vec4(finish>3.5?paint:lit,1.);
    return;
  }
  float sky=.5+.5*N.z;
  float fresnel=pow(1.-max(0.,dot(N,V)),3.);
  float diffuse=max(0.,dot(N,sun));
  float gloss=pow(max(0.,dot(N,normalize(sun+V))),32.);
  vec3 sheen=normalize(mix(sun,vec3(0.,0.,1.),.47));
  float skyLight=smoothstep(.79,1.,dot(N,sheen));
  // A pearl edge, cobalt underside and luminous blue crown. Ambient light
  // keeps the heading legible after dusk and in a deep street canyon.
  vec3 pearl=mix(vec3(.28,.55,.89),vec3(1.),smoothstep(-.53,.63,N.z));
  pearl=mix(pearl,pearl*vec3(.8,.96,1.),night);
  vec3 low=mix(vec3(.022,.29,.97),vec3(.023,.47,1.),night);
  vec3 high=mix(vec3(.044,.635,1.),vec3(.19,.86,1.),night);
  vec3 face=mix(low,high,smoothstep(-.4,.45,forward));
  vec3 tint=mix(vec3(.026,.12,.35),pearl,smoothstep(.1,.77,finish));
  tint=mix(tint,face,smoothstep(1.2,1.75,finish));
  vec3 rgb=tint*(.65+.22*sky+.21*diffuse*key+.12*night);
  rgb+=vec3(.65,.9,1.)*(.14*fresnel+gloss*(.10+.26*key)+.18*skyLight);
  color=vec4(rgb,1.);
}`;

export const blitVS=`#version 300 es
uniform vec4 crop;
out vec2 st;
void main(){
  st=vec2(gl_VertexID&1,gl_VertexID>>1);
  gl_Position=vec4(crop.xy+(2.*st-1.)*crop.zw,0.,1.);
}`;
export const blitFS=`#version 300 es
precision highp float;
uniform sampler2D image;
in vec2 st;
out vec4 color;
void main(){color=texture(image,st);}
`;
