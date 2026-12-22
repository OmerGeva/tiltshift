// WebGL 2. Surfaces, walls, small objects and independently contributed models
// share one vertex layout, one light rig and a predictable number of passes.
export const vertex = `#version 300 es
precision highp float;
layout(location=0) in vec3 position;
layout(location=1) in vec3 normal;
layout(location=2) in vec4 properties;
layout(location=3) in vec2 uv;
layout(location=4) in vec2 metric;
layout(location=5) in vec4 instance;
layout(location=6) in vec3 orientation;
uniform mat4 transform;
uniform bool instanced;
uniform vec3 viewRight;
uniform vec3 viewUp;
uniform vec3 offset;
out vec3 P;
out vec3 N;
out vec4 UV;
flat out vec4 M;
void main(){
  P=position+offset; N=normal; M=properties; UV=vec4(uv,metric/16.);
  if(dot(normal,normal)<.001) {
    N=vec3(0.,0.,1.);
    if(M.x>=32. && M.x<40.)M.x+=64.;
  }
  if(instanced){
    mat2 rot=mat2(orientation.x,orientation.y,-orientation.y,orientation.x);
    vec3 p=position;
    M.y=mod(instance.w,256.);
    M.z=floor(instance.w/256.);
    if(M.x==50.&&M.w>254.){
      float seed=fract(M.y*.382344);
      float spread=.851+.218*seed;
      if(M.z==1.||M.z==6.)spread*=1.136;
      if(M.z==3.||M.z==5.)spread*=.852;
      P=vec3(instance.xy,orientation.z+.648*instance.z+.14);
      P+=instance.z*(viewRight*p.x*.376*spread+viewUp*p.y*(.353+.026*seed));
      UV.xy=p.xy;
      gl_Position=transform*vec4(P,1.);
      return;
    }
    if(M.x==50. || M.x==51. || M.x==52. || M.x==55.){
      // Vary crown width, tilt and branching height without allocating
      // a second instance stream for each genus.
      float seed=fract(M.y*.382344);
      float spread=.858+.215*seed;
      if(M.z==1.)spread*=1.146;
      else if(M.z==2.)spread*=1.074;
      else if(M.z==3.)spread*=.687+.286*(1.-p.z);
      else if(M.z==4.)spread*=1.044;
      else if(M.z==5.)spread*=.61+.422*p.z;
      else if(M.z==6.)spread*=1.226;
      p.x*=spread;
      p.y*=spread*(.871+.193*fract(M.y*.546));
      if(M.z==2.)p.z+=.119*max(0.,.51-abs(.5-p.z));
      if(M.z==6.)p.z-=.219*length(p.xy);
      p.x+=max(0.,p.z-.056)*(.108*fract(M.y*.838)-.037);
      p.z+=max(0.,.5-abs(.5-p.z))*(.2*seed-.096);
    }
    P.xy=instance.xy+(rot*p.xy)*instance.z;
    P.z=p.z*instance.z+0.14+orientation.z;
    N.xy=rot*normal.xy;
    UV.y=p.z;
  }
  gl_Position=transform*vec4(P,1.);
  // Leave a few depth units behind water at very high altitude.
  if(M.x<.5)gl_Position.z+=.0000017*gl_Position.w;
}`;

export const depth = `#version 300 es
precision highp float;
void main(){}`;

// One continuous gradient for the opening above the skyline and for
// distant silhouettes, in world space so it follows a moving lens.
const atmosphere=`
vec3 skyColor(vec3 ray,vec3 horizon,vec3 sun,float night){
  float a=clamp(ray.z,0.,1.);
  float dusk=4.*night*(1.-night);
  float sunward=max(0.,dot(ray,sun));
  vec3 top=mix(vec3(.331,.683,.961),vec3(.033,.053,.139),night);
  top+=dusk*vec3(.187,-.017,-.003);
  float altitude=1.-exp(-a*(2.77+dusk*1.695));
  vec3 c=mix(horizon,top,altitude);
  c+=vec3(.097,.04,.008)*dusk*exp(-55.*(a-.067)*(a-.067));
  c+=vec3(1.,.692,.381)*(.131*pow(sunward,7.)+.45*pow(sunward,137.))*(1.-night);
  return c;
}`;

export const skyFragment=`#version 300 es
precision highp float;
in vec2 st;
out vec4 color;
uniform vec3 center,east,north,horizon,sun;
uniform float night;
${atmosphere}
void main(){
  vec3 ray=normalize(center+(st.x-.5)*east+(st.y-.5)*north);
  float d=fract(52.982*fract(dot(gl_FragCoord.xy,vec2(.06711056,.00583715))))-.5;
  color=vec4(skyColor(ray,horizon,sun,night)+d/255.,1.);
}`;

export const fragment = `#version 300 es
precision highp float;
precision highp sampler2DShadow;
in vec3 P;
in vec3 N;
in vec4 UV;
flat in vec4 M;
out vec4 color;
uniform vec3 eye;
uniform vec3 sun;
uniform float night;
uniform float detail;
uniform vec2 haze;
uniform float farEnd;
uniform vec3 horizon;
uniform vec4 bounds;
uniform bool preview;
uniform highp sampler2D pages;
uniform vec3 viewRight;
uniform vec3 viewUp;
uniform float reflectance;
uniform vec3 plane;
uniform vec2 resolution;
uniform highp sampler2D mirrorImage;
uniform float mpp;
uniform bool shadows;
uniform mat4 light;
uniform sampler2DShadow shade;
uniform highp sampler2D blockers;
uniform float span;
uniform int soft;
uniform float texel;
uniform float time;
${atmosphere}
const vec3 honey=vec3(1.,.736,.378);
float saturate(float v){return clamp(v,0.,1.);}
float hash(vec2 q) {
  vec3 p=fract(vec3(q.xyx)*vec3(.1031,.1030,.0973));
  p+=dot(p,p.yzx+33.33);
  return fract((p.x+p.y)*p.z);
}
float noise2(vec2 p) {
  vec2 i=floor(p);
  vec2 f=fract(p);
  f=f*f*(3.-2.*f);
  return mix(mix(hash(i),hash(i+vec2(1,0)),f.x),
             mix(hash(i+vec2(0,1)),hash(i+1.),f.x),f.y);
}
float box2(vec2 uv,vec2 ext,vec2 aa) {
  vec2 d=smoothstep(ext-aa,ext+aa,abs(uv));
  return (1.-d.x)*(1.-d.y);
}
float coverage(vec3 normal,float lit){
  vec3 s=(light*vec4(P,1.)).xyz*.5+.5;
  float edge=max(abs(s.x-.5),abs(s.y-.5));
  if(edge>=.5 || s.z>1. || s.z<0.) return 0.;
  float fade=1.-smoothstep(.408,.499,edge);
  float depth=max(span,1200.)/.775;
  float bias=texel*(.147+.64*(1.-lit))*span/depth;
  s.z-=bias;
  if(soft==0){
    vec2 t=vec2(texel*.82,texel*.39);
    vec2 u=vec2(-t.y,t.x);
    float c=texture(shade,vec3(s.xy+t,s.z))+texture(shade,vec3(s.xy-t,s.z))
      +texture(shade,vec3(s.xy+u,s.z))+texture(shade,vec3(s.xy-u,s.z));
    return (1.-c*.25)*fade;
  }
  // Search for a nearby caster. A high roof softens a shadow much more
  // than a foot touching the ground. Correct for each receiver's slope.
  vec2 slope=(light*vec4(normal,0.)).xy*(span*.5)*span/depth/max(.115,lit);
  float penumbra=0.,blocked=0.;
  vec2 offset=vec2(.92387953,.38268343);
  for(int i=0;i<5;i++){
    vec2 pt=i==0?vec2(0.):offset*min(.0023,max(.34/span,texel*1.85));
    float d=s.z+dot(slope,pt)-texture(blockers,s.xy+pt).r;
    penumbra+=max(0.,d);
    blocked+=step(.000001,d);
    offset=vec2(offset.y,-offset.x);
  }
  float gap=penumbra*depth/max(blocked,1.);
  // Keep the contact edge tight, even during a fast zoom.
  float spread=clamp((.12+gap*.060)/span,texel*.995,texel*(soft>1?15.:6.5));
  float lightSum=0.;
  int samples=soft>1?16:8;
  offset=vec2(.667614,.744507);
  for(int i=0;i<16;i++) {
    if(i==samples) break;
    offset=mat2(-.737369,.67549,-.67549,-.737369)*offset;
    vec2 delta=offset*spread*sqrt((float(i)+.42)/float(samples));
    lightSum+=texture(shade,vec3(s.xy+delta,s.z+dot(slope,delta)));
  }
  return (1.-lightSum/float(samples))*fade;
}
// A small palette, with individual building variation. Darker masonry on
// low historic blocks helps the pale stone of a tower read at a distance.
vec3 stone(int k,float tint) {
  vec3 base;
  if(k==1) base=vec3(.98,.87,.705);
  else if(k==2) base=vec3(.82,.548,.403);
  else if(k==3) base=vec3(.569,.759,.854);
  else if(k==4) base=vec3(.655,.823,.846);
  else if(k==5) base=vec3(.754,.78,.78);
  else if(k==6) base=vec3(.707,.405,.312);
  else if(k==7) base=vec3(.962,.791,.66);
  else base=vec3(.921,.875,.807);
  return mix(base,vec3(.96,.943,.925),.365+.108*(1.-detail)) * (.941+.093*tint);
}
// A grouping belongs to an apartment or part of an office floor. Set
// brightness at that scale, then vary the blinds in the individual panes.
vec3 rooms(vec2 grid,float seed,bool office,float resolution,float window,float density) {
  vec2 id=floor(grid);
  float r=hash(id+vec2(seed,4.));
  float floorId=hash(vec2(id.y,seed));
  vec2 room=vec2(floor((id.x+floorId*2.)*(office?.18:.53)),id.y);
  float open=hash(room+vec2(seed,31.));
  float scheme=hash(room+vec2(47.,seed));
  float lit=smoothstep(.69,.96,open+floorId*(office?.22:.102)+r*.048);
  float cool=office?.43:.094;
  vec3 warm=mix(vec3(1.,.55,.22),vec3(1.,.888,.592),scheme);
  vec3 rgb=mix(warm,vec3(.543,.821,1.),1.-smoothstep(cool-.08,cool+.05,scheme));
  float strip=1.-smoothstep(.1,.42,abs(fract(grid.y)-.731));
  vec3 close=rgb*lit*window*(.565+.216*r+.19*strip);
  vec3 far=vec3(1.,.795,.542)*(office?.183:.155)*density*(.62+.83*open);
  return mix(far,close,resolution);
}
vec3 cityLights(vec3 n,bool office) {
  // Keep a tower's night silhouette legible between detailed and compact
  // tiles. A world-aligned grid survives a change of footprint vertices.
  bool east=abs(n.x)>abs(n.y);
  vec2 block=vec2((east?P.y:P.x)*.183,P.z*.18);
  vec3 widths=fwidth(P);
  vec2 delta=vec2((east?widths.y:widths.x)*.183,widths.z*.18);
  float fine=1.-smoothstep(.49,1.49,max(delta.x,delta.y));
  float pattern=box2(fract(block)-.5,vec2(.365,.258),clamp(delta*.48,vec2(.02),vec2(.42)));
  float high=smoothstep(1.,15.,M.z);
  vec3 tint=office?vec3(.816,.917,1.):vec3(1.,.721,.462);
  vec3 scatter=rooms(block,M.y,office,fine,pattern,office?.605:.438);
  return (scatter*1.33+.018*tint)*(.632+.584*high);
}
vec3 ground(int k){
  if(k==1 || k==2 || k==13) {
    // Coastlines and river polygons can overlap. Each gets the same hue.
    return k==13?vec3(.377,.784,.891):vec3(.329,.712,.842);
  }
  if(k==31) return vec3(.325,.672,.653);
  if(k==3) return vec3(.70,.827,.561);
  if(k==4) return vec3(.535,.757,.50);
  if(k==5) return vec3(.646,.814,.505);
  if(k==6) return vec3(1.,.887,.656);
  if(k==7) return vec3(.928,.874,.799);
  if(k==8) return vec3(.678,.631,.578);
  if(k==9) return vec3(.795,.801,.795);
  if(k==10) return vec3(.50,.747,.57);
  if(k==11) return vec3(.926,.706,.477);
  if(k==12) return vec3(.818,.483,.37);
  if(k==16) return vec3(.75,.701,.427);
  if(k==17) return vec3(.36,.684,.698);
  if(k==18) return vec3(.48,.747,.53);
  if(k==20) return vec3(.965,.903,.773);
  if(k==22) return vec3(.97,.957,.918);
  if(k==25) return vec3(.967,.963,.917);
  if(k==26) return vec3(.958,.927,.873);
  if(k==27) return vec3(.90,.864,.82);
  if(k==28) return vec3(.68,.81,.49);
  if(k==29){
    float d=P.x*.27+P.y*.36;
    float a=min(.25,fwidth(d)*.63);
    float line=1.-smoothstep(.09-a,.09+a,abs(fract(d)-.5));
    return mix(vec3(.62,.66,.68),vec3(.958,.93,.87),detail*line);
  }
  return vec3(.922,.912,.871);
}
void main() {
  if(preview&&texture(pages,(P.xy-bounds.xy)/(bounds.zw-bounds.xy)).r>.5)discard;
  float side=dot(vec3(P.xy,1.),plane);
  int k=int(M.x+.5);
  bool pane=k==111;
  bool silvered=k==112;
  if(pane||silvered)k=66;
  bool deck=k==110;
  if(deck)k=64;
  bool river=dot(plane.xy,plane.xy)<.1;
  bool water=k==1||k==2||k==13||k==31||k==68;
  if(reflectance<0.) {
    if(river) {
      if(water || P.z<=plane.z+.15 || (k<32 && k!=15 && k!=19)) discard;
    } else if(side<.024) discard;
  }
  float var=M.y/255.;
  vec3 n=normalize(N+vec3(.00001));
  vec3 v=normalize(eye-P);
  if(k==50 && M.w>254.){
    float r=dot(UV.xy,UV.xy);
    if(r>1.)discard;
    vec3 toward=cross(viewRight,viewUp);
    if(dot(toward,v)<0.)toward=-toward;
    n=UV.x*viewRight+UV.y*viewUp+sqrt(max(0.,1.-r))*toward;
  }
  if(k>=96)n=normalize(cross(dFdx(P),dFdy(P)));
  if (k>=64 && k!=69 && dot(v,n)<0.) n=-n;
  float cosine=dot(n,sun);
  float lit=max(0.,cosine);
  vec3 base=vec3(1.);
  vec3 emissive=vec3(0.);
  float glaze=0., ambient=1.;
  float nightMix=night;
  bool road=k==14 || k==15 || k==19;
  if(k>=96) {
    float up=smoothstep(.44,.955,n.z);
    int family=k-96;
    bool office=family==3||family==4;
    base=mix(stone(family,var),vec3(.829,.834,.832),.68*up);
    if(office) base=mix(base,vec3(.433,.66,.792),.56*(1.-up));
    emissive=cityLights(n,office)*(1.-up);
    ambient=.87+.13*up;
    if(office)glaze=.26*(1.-up);
  } else if(road) {
    base=vec3(.613,.655,.68);
    float boulevard=k==19?1.-smoothstep(1.,4.,M.y):.41;
    float distant=smoothstep(.24,3.3,mpp);
    float streetlights=.086+.399*distant;
    float pools=1.;
    if(k==19 && UV.z>.25) {
      // Broad continuous avenues from the air. Resolve individual pools
      // of light and the paint on each lane as the camera comes down.
      float u=UV.x/UV.z;
      float d=abs(u-.5);
      float pool=.5+.5*cos(UV.y*.233+step(.5,u)*2.);
      pools=mix(.24+(.36+.46*pool)*smoothstep(.0,.4,d),1.,distant);
      // A centreline clipped into a surveyed roadbed carries only paint.
      if((int(M.w)&2)==0)base*=1.-.061*smoothstep(.454,.51,d)*detail;
      if(M.w<1.5 && M.y<2.5) base*=.96;
    }
    emissive=vec3(1.,.557,.188)*streetlights*(.527+.637*boulevard)*pools;
    if(k==19 && UV.z>.25 && detail>.06 && M.z>1.5) {
      float w=UV.z;
      float nlanes=clamp(M.z,2.,6.);
      float x=UV.x/max(.1,w)*nlanes;
      float dist=abs(x-round(x))*w/nlanes;
      float aa=max(.014,fwidth(UV.x)*.64);
      float dashed=1.-smoothstep(.18,.24,abs(fract(UV.y/5.2)-.5));
      float center=abs(x-nlanes*.5)<.15 && M.w<4. ? 1. : 0.;
      float paint=(1.-smoothstep(.06-aa,.07+aa,dist))*max(center,dashed)*step(.28,x)*step(x,nlanes-.28);
      base=mix(base,mix(vec3(.985),vec3(1.,.836,.502),center),.88*paint*detail);
    }
  } else if(k==21) {
    base=mix(vec3(.368,.74,.612),vec3(.903,.987,.904),smoothstep(.38,.45,abs(UV.x/UV.z-.5)));
  } else if(k==23) {
    float s=abs(fract(UV.y/.74)-.5);
    base=mix(vec3(.665,.64,.605),vec3(.492,.522,.555),step(.24,s));
  } else if(k==24) {
    float aa=min(.26,fwidth(UV.y));
    float u=abs(fract(UV.y)-.5);
    float stripe=mix(.14,1.-smoothstep(.245-aa,.27+aa,u),detail);
    if(stripe<.34) discard;
    base=vec3(.977,.966,.917);
  } else if(k==26 || k==27) {
    vec2 slab=UV.xy/1.49;
    vec2 aa=clamp(fwidth(slab)*.58,vec2(.002),vec2(.39));
    float fade=1.-smoothstep(.071,.28,max(aa.x,aa.y));
    float inset=box2(fract(slab)-.5,vec2(.491),aa);
    float tint=hash(floor(slab));
    base=ground(k)*(.988+(.033*tint-.016-.123*(1.-inset))*fade);
  } else if(k==30) {
    base=vec3(.817,.781,.727);
  } else if(k<32) {
    base=ground(k);
    if(k==3 || k==5){
      float meadow=noise2(P.xy*.031)-.48;
      base+=vec3(.137,.079,.043)*meadow*(.24+.76*smoothstep(.47,4.,mpp))*(1.-smoothstep(7.,22.,mpp));
    }
  } else if(k<40) {
    int family=k-32;
    bool glass=family==3 || family==4;
    bool historic=family==1||family==2||family==6;
    float ratio=glass?1.95:family==5?4.8:family==7?3.3:family==1?2.35:2.65;
    float cols=max(1.,round(UV.z/ratio));
    vec2 grid=vec2(UV.x/max(.05,UV.z)*cols,UV.y/max(1.,UV.w));
    vec2 cell=fract(grid)-.5;
    vec2 delta=fwidth(grid)*.56;
    vec2 aa=clamp(delta,vec2(.002),vec2(.25));
    float fine=1.-smoothstep(.14,.58,max(delta.x,delta.y));
    // Taller shopfronts on the first storey. The sill line, brick bands
    // and window reveals all come from the same metric facade coordinates.
    bool shop=UV.y<UV.w && M.z>2.5 && family!=5 && family!=7;
    vec2 opening=glass?vec2(.476,.407):shop?vec2(.365,.33):
        family==1?vec2(.262,.315):vec2(.227,.282);
    float window=box2(cell,opening,aa);
    float bay=(UV.z>1.7 && UV.y>.37 && UV.y<UV.w*M.z+.1) ? 1. : 0.;
    float room=hash(floor(grid)+vec2(M.y,4.));
    float density=4.*opening.x*opening.y;
    float mask=mix(density,window,fine)*bay;
    float falloff=1.-smoothstep(.2,5.,UV.y);
    ambient=1.-.166*falloff;
    base=stone(family,var);
    vec3 ray=reflect(-v,n);
    float a=dot(ray.xy,vec2(.64,.73));
    float sky=smoothstep(-.78,.216,ray.z+.2*a+P.z*.002);
    float shine=.5+.5*sin(ray.z*9.-a*2.+P.z*.018);
    vec3 tint=glass?mix(vec3(.351,.55,.682),vec3(.767,.89,.95),.54*sky+.15*shine+.17*var):
      mix(vec3(.307,.412,.471),vec3(.589,.68,.741),.36*sky+.55*var);
    float recess=box2(cell+vec2(-.009,.009),opening+.032,aa)*bay;
    float shade=box2(cell+vec2(.013,.037),opening-.015,aa);
    float sill=1.-smoothstep(.012,.03+aa.y,abs(cell.y+opening.y+.036));
    float mullion=1.-smoothstep(.011,.021+aa.x,abs(cell.x));
    float divider=1.-smoothstep(.014,.025+aa.y,abs(cell.y-.089));
    float frame=(mullion*(glass?.18:.37)+divider*(glass?.04:.45))*fine;
    float edge=1.-smoothstep(.015,.035+aa.y,abs(cell.y+.45));
    if(historic)base*=1.-.067*edge*detail;
    if(!glass)base*=1.-.094*recess*fine;
    if(shop&&!glass)base*=.91;
    tint*=1.-.089*(1.-shade)*fine+.065*room;
    float strength=glass?.70:.49;
    base=mix(base,tint,mask*strength*(.73+.27*fine)*(1.-frame));
    float ledge=1.-smoothstep(.015,.035+aa.y,abs(cell.y-opening.y-.034));
    base+=sill*bay*fine*(glass?.022:.074);
    base*=1.-(glass?.02:.047)*ledge*bay*fine;
    emissive=rooms(grid,M.y,glass,fine,window,density)*bay*(glass?.57:.65)*(1.-frame);
    if(shop)emissive+=honey*.136*mask;
    if(mpp>.88)emissive=mix(emissive,cityLights(n,glass),smoothstep(.88,2.17,mpp));
    if(glass)glaze=.25;
  } else if(k<48) {
    base=mix(stone(k-40,var),vec3(.843,.848,.841),.71);
    if(k==47 || k==46) base=mix(base,vec3(.56,.611,.648),.32);
    if(n.z<.965) base*=vec3(.86,.878,.903);
  } else if(k==50 || k==51 || k==55) {
    // Upper leaves catch the sun. The underside borrows colour from
    // the grass and the crowns lower on the same branching structure.
    float tip=smoothstep(.32,1.,UV.y);
    if(k==50 && M.w>254.)tip=smoothstep(.32,1.,.648+n.z*.351);
    float seed=fract(var*31.753);
    float grade=var*.52+.48*tip;
    vec3 deep=vec3(.186,.548,.402),pale=vec3(.643,.848,.409);
    if(M.z==1.)pale=vec3(.513,.785,.398);
    if(M.z==2.){deep=vec3(.341,.617,.302);pale=vec3(.722,.857,.372);}
    if(M.z==3.)deep=vec3(.142,.468,.32);
    if(M.z==4. && seed>.47){deep=vec3(.873,.458,.499);pale=vec3(1.,.891,.814);}
    if(M.z==5.)pale=vec3(.856,.862,.318);
    if(M.z==6.)pale=vec3(.68,.803,.486);
    if(k==55){deep=vec3(.148,.413,.384);pale=vec3(.379,.701,.483);}
    base=mix(deep,pale,grade);
    if(k==51)base*=vec3(.931,.963,.989);
    ambient=.767+.244*tip;
    float back=pow(saturate(dot(-v,sun)),4.);
    base+=vec3(.042,.059,.013)*back;
    float fine=1.-smoothstep(.062,.247,mpp);
    if(fine>.0)base*=1.+fine*.086*(noise2(P.xy*4.6+P.z*2.2)-.52);
  } else if(k<64) {
    base=k==52?vec3(.54,.393,.26):k==54?vec3(.788,.485,.26):vec3(.337,.374,.391);
    if(k==56){base=vec3(1.,.952,.8);emissive=vec3(1.3,1.08,.68);}
    if(k==57) base=vec3(.991,.647,.155);
    if(k==60) emissive=base=vec3(.968,.249,.103);
    if(k==61) {base=vec3(1.,.73,.23);emissive=base*.88;}
  } else {
    base=M.yzw/255.;
    if(k==89){
      // A moulded seat and a narrow metal frame, at constant metric pitch.
      // Average the pattern when the chairs become subpixel.
      vec2 aa=clamp(.52*fwidth(UV.xy),vec2(.004),vec2(.42));
      float fade=1.-smoothstep(.15,.55,max(aa.x,aa.y));
      vec2 local=vec2(fract(UV.x),UV.y)-.5;
      bool upright=abs(n.z)<.59;
      vec2 q=local;
      q.y+=upright?-.045+.159*q.x*q.x:.045-.05*q.x*q.x;
      vec2 size=upright?vec2(.461,.39):vec2(.462,.416);
      float chair=box2(q,size,aa);
      float bevel=box2(q-vec2(0.,.026),size-vec2(.044,.087),aa);
      float gloss=1.-smoothstep(.015,.044+aa.y,abs(q.y-(upright?.285:.328)));
      float tint=hash(vec2(floor(UV.x),floor(P.z*2.)));
      vec3 shade=base*(.55+.59*chair-.154*bevel+(.098*tint-.043)+.185*q.y);
      base=mix(base*.928,shade+.144*gloss*chair,fade);
      glaze=.078;
      emissive=base*.113;
    }
    if(k==90||k==91){
      float fine=1.-smoothstep(.06,.35,mpp);
      float fiber=noise2(P.xy*8.34)-.5;
      float broad=noise2(P.xy*.61)-.5;
      base*=1.+.086*broad+fine*.144*fiber;
      emissive=base*(k==90?.527:.438);
    }
    if(k==92){
      vec3 axis=normalize(vec3(-n.y,n.x,.00001));
      vec2 grid=vec2(dot(P,axis),P.z)/.202;
      vec2 aa=clamp(.49*fwidth(grid),vec2(.014),vec2(.428));
      float fine=1.-smoothstep(.08,.38,max(aa.x,aa.y));
      float led=box2(fract(grid)-.5,vec2(.352),aa);
      base*=1.-.58*fine*(1.-led);
      emissive=base*.84;
    }
    if(k==79){
      vec2 dims=UV.zw;
      float units=clamp(round(dims.x/max(dims.y,.1)),1.,6.);
      vec2 fan=vec2(fract(UV.x*units)-.5,UV.y-.5)*vec2(dims.x/units,dims.y);
      float r=length(fan)/min(dims.x/units,dims.y);
      float aa=clamp(fwidth(r)*.54,.01,.2);
      float disk=1.-smoothstep(.368-aa,.387+aa,r);
      float hub=1.-smoothstep(.102-aa,.113+aa,r);
      float grille=.065*cos(r*59.)*(1.-smoothstep(.03,.09,aa));
      base=mix(vec3(.737,.75,.77),vec3(.422,.476,.51)+grille+.19*hub,disk);
    }
    if(k==94){
      emissive=base*vec3(.283,.19,.091)*(.6+.4*abs(n.z-1.));
      k=81;
    }
    if(k>=80 && k<=83) {
      // Project courses in metres. No atlas or unwrapping, even on sloped
      // roofs. Filter a pattern away as its spacing approaches one pixel.
      vec3 along=abs(n.z)>.996?vec3(1,0,0):normalize(vec3(-n.y,n.x,0));
      vec3 up=normalize(cross(n,along));
      vec2 panel=vec2(dot(P,along),dot(P,up));
      vec2 pitch=k==80?vec2(.224,.084):k==81?vec2(1.23,.546):vec2(.347,.219);
      if(k==82){
        float u=panel.x/.458;
        float aa=min(.3,fwidth(u)*.57);
        float f=fract(u);
        float rib=1.-smoothstep(.017,.021+aa,abs(f-.47));
        float highlight=1.-smoothstep(.012,.017+aa,abs(f-.514));
        float shade=(.16*highlight-.268*rib+.057*(f-.5))*(1.-smoothstep(.077,.276,aa));
        base*=1.+shade;
        glaze=.175;
      } else if(k==80 || k==83 || abs(n.z)<.87){
        vec2 grid=panel/pitch;
        vec2 delta=fwidth(grid);
        vec2 aa=clamp(delta*.53,vec2(.002),vec2(.316));
        float fine=1.-smoothstep(.23,1.,max(delta.x,delta.y));
        grid.x+=fract(.5*floor(grid.y));
        float shade=hash(floor(grid));
        vec2 size=k==80?vec2(.476,.451):k==81?vec2(.494,.488):vec2(.488,.467);
        float inner=box2(fract(grid)-.5,size,aa);
        float joint=1.-smoothstep(.008,.019+aa.y,abs(fract(grid.y)-.068));
        vec3 mortar=k==80?vec3(.958,.856,.774):base*(k==81?.761:.626);
        base*=1.+(shade-.51)*fine*(k==80?.114:k==81?.044:.087);
        base=mix(base,mortar,(1.-inner)*fine*(k==80?.52:.93));
        base*=1.+(k==83?.114:.045)*joint*fine;
      }
    }
    if(k==95 && abs(n.z)>.86) {
      // Granite setts. Slight changes of course length and hue break up
      // repetition. Average out the recessed joints at grazing angles.
      vec2 st=P.xy/vec2(.292,.167);
      vec2 width=fwidth(st);
      st.x+=.45*mod(floor(st.y),2.)+.35*hash(vec2(floor(st.y),0.));
      vec2 uv=fract(st)-.5;
      float t=hash(floor(st));
      float edge=length(max(abs(uv)-vec2(.411,.354),0.));
      float aa=max(.01,.525*max(width.x,width.y));
      float face=1.-smoothstep(.082-aa,.091+aa,edge);
      float fade=1.-smoothstep(.175,.746,aa);
      base*=1.+((t-.51)*.27+(face-.877)*.415+.066*uv.y)*fade+.074*(noise2(P.xy*.716)-.5);
      base.r+=.038*(t-.51)*fade;
      glaze=.133;
    }
    if(k==93 && abs(n.z)>.86){
      // Herringbone plaza. Diagonal pairs share a brick, including its
      // tint. Filter the mortar away before the pattern aliases.
      vec2 grid=mat2(.87882,.47715,-.47715,.87882)*P.xy/.158;
      vec2 g=floor(grid),f=fract(grid);
      vec2 width=fwidth(grid);
      float tag=mod(g.x+g.y,4.);
      bool horizontal=tag<2.;
      vec2 second=(horizontal?vec2(1.,0.):vec2(0.,1.))*mod(tag,2.);
      vec2 uv=f+second;
      vec2 size=horizontal?vec2(1.,.5):vec2(.5,1.);
      float solid=box2(uv-size,size-.025,clamp(width*.5,vec2(.006),vec2(.39)));
      float fade=1.-smoothstep(.41,1.53,max(width.x,width.y));
      float d=hash(g-second);
      base*=1.+(.19*(d-.49)+.061*(solid-.86)-(horizontal?.034:-.034))*fade;
      base=mix(base,vec3(.98,.861,.694),(1.-solid)*fade*.36);
      base*=.989+.034*noise2(P.xy*.265);
    }
    if(k==84) {
      float beads=.5+.5*cos(P.z*8.92+P.x*3.7+time*11.8);
      base=mix(base,vec3(.984,1.,1.),.345+.51*beads);
      glaze=.244;
      emissive=base*vec3(.314,.562,.721)*(.55+.504*beads);
    }
    if(k==85) {
      vec3 ray=reflect(-v,n);
      float sky=smoothstep(-.71,.715,ray.z);
      float sweep=smoothstep(.49,.995,dot(ray,normalize(vec3(-.59,.128,.796))));
      base=mix(base*vec3(.753,.524,.238),base,sky);
      base+=vec3(.291,.237,.109)*sweep;
      emissive=base*vec3(.774,.685,.492)*(.711+.223*sweep);
      glaze=.371;
    }
    if(k==86)glaze=.123;
    if(k==87){
      // Soft light comes through the tips of overhanging foliage.
      float back=.103*max(0.,dot(-sun,n));
      float tip=.5+.5*n.z;
      float veins=noise2(P.xy*3.0+P.z*.574)-.48;
      base*=.958+.117*tip+.123*veins*detail;
      base+=vec3(.043,.024,-.013)*tip+vec3(.88,.79,.34)*back;
      ambient=.85+.16*tip;
    }
    if(k==65) emissive=base*1.16;
    if(k==66) {glaze=.318;base*=.978+.116*max(n.z,0.);}
    if(k==67) emissive=vec3(1.06,.735,.365)*.82;
    if(k==68) {base*=.906;glaze=.262;emissive=base*.135;}
    if(k==69) {emissive=base*.54;ambient=1.07;}
    if(k==70) {glaze=.42;emissive=base*.27;}
    if(k==71) {emissive=base*(.283+.195*lit);glaze=.16;}
    if(k==72) {glaze=.26;emissive=vec3(.99,.681,.36)*.56;}
    if(k==73||k==88) {
      // Seamless storeys and mullions, even across a sloped two-triangle face.
      vec3 tangent=normalize(vec3(n.y,-n.x,.000001));
      float x=dot(P,tangent);
      vec2 grid=k==88?UV.xy/vec2(1.81,3.79):vec2(x/2.08,P.z/4.07);
      vec2 aa=fwidth(grid);
      float near=1.-smoothstep(.31,.91,max(aa.x,aa.y));
      float panel=box2(fract(grid)-.5,vec2(.469,.39),max(vec2(.01),aa*.53));
      float band=hash(vec2(floor(grid.y),13.));
      float shade=hash(floor(grid*vec2(.41,1.)));
      float shine=.5+.5*sin(7.*dot(reflect(-v,n),vec3(.6,-.52,1.))+.013*P.z);
      float sky=smoothstep(5.,339.,P.z);
      base=mix(base,vec3(.81,.941,.98),.07+.21*sky+.14*shine*shine);
      base*=.853+.11*sky+.056*band+near*(.06*shade+.088*(1.-panel));
      glaze=.27+.11*shine;
      emissive=rooms(grid,197.,true,near,panel,.89)*(.659+.23*shine);
    }
    if(k==78 && abs(n.z)<.22) {
      // At a distance the massing is all we stream. Recreate the rhythm
      // of recessed limestone bays without geometry for every opening.
      float u=dot(P,normalize(vec3(n.y,-n.x,.001)));
      vec2 g=vec2(u/3.29,P.z/3.92);
      vec2 delta=fwidth(g);
      float visible=1.-smoothstep(.29,.98,max(delta.x,delta.y));
      vec2 cell=fract(g)-.5;
      float opening=box2(cell,vec2(.283,.31),clamp(delta*.47,vec2(.013),vec2(.32)));
      float shade=hash(floor(g)+vec2(4.,6.));
      base=mix(base,vec3(.32,.44,.52)+.08*shade,mix(.35,opening,visible)*.83);
      float strip=smoothstep(.37,.51,abs(cell.x));
      base*=1.+.037*visible*strip;
      emissive=vec3(1.,.73,.47)*mix(.061,opening*smoothstep(.67,.79,shade)*.515,visible);
      glaze=.1;
    }
    if(k==77){emissive=base*.61;base=vec3(.942,.95,.975);glaze=.16;}
    if(k==76){
      // A stylised reflection, anchored to the viewing direction rather than
      // a photograph. The horizon moves in the glass as the map rotates.
      vec3 ray=reflect(-v,n);
      float slope=dot(ray.xy,vec2(.39,.34));
      float sky=smoothstep(-.65,.1,ray.z+.24*slope+.0022*P.z);
      float cloud=sin(7.1*ray.z+3.*slope)*.5+.5;
      base=mix(base*.65,vec3(.76,.935,.996),.18+sky*.53+cloud*.12);
      float stripe=smoothstep(.956,.993,cos(ray.x*5.+ray.y*4.+ray.z*6.));
      base+=stripe*vec3(.026,.047,.058);
      glaze=.396;
      vec2 g=vec2(dot(P,vec3(n.y,-n.x,0.))/1.52,P.z/4.);
      vec2 f=clamp(fwidth(g)*.51,vec2(.01),vec2(.43));
      float coverage=box2(fract(g)-.5,vec2(.471,.434),f);
      float v=hash(floor(g*vec2(.45,1.)));
      float face=1.-smoothstep(.14,.43,max(f.x,f.y));
      base*=.855+.145*mix(.75,coverage,face)+v*.022*face;
      emissive=mix(vec3(.47,.792,.94),vec3(1.,.76,.44),step(.882,v))*
               (mix(.056,coverage*smoothstep(.705,.863,v)*.45,face)+.017);
    }
    if(k==74){
      float d=dot(P,normalize(vec3(n.y,-n.x,.001)));
      float froth=sin(d*9.2+time*.7)*.6+sin(d*17.+P.z*2.2+time*3.)*.29;
      base*=1.+detail*froth*.16;
      emissive=base*.55;glaze=.16;
    }
    if(k==75){
      float u=dot(P,normalize(vec3(n.y,-n.x,.0001)));
      vec2 grid=vec2(u/1.54,P.z/.94);
      float a=hash(floor(grid));
      float seam=1.-box2(fract(grid)-.5,vec2(.48),clamp(fwidth(grid)*.53,vec2(.01),vec2(.41)));
      base*=1.+(.09*a-.05)*detail-.112*detail*seam;
      emissive=base*vec3(.74,.478,.20)*(.82+.26*a-.44*seam)*detail;
      glaze=.07;
    }
  }
  float shadow=0.;
  if(shadows && lit>0.) shadow=coverage(n,lit)*(1.-smoothstep(3.4,5.,mpp));
  float ao=ambient*(1.-shadow*.059);
  float dusk=night*(1.-night)*4.;
  float lowSun=1.-smoothstep(.22,.69,sun.z);
  vec3 sky=mix(vec3(.598,.604,.68),vec3(.757,.809,.907),n.z*.5+.5);
  sky*=1.-vec3(.195,.18,.149)*lowSun;
  vec3 direct=mix(vec3(.414,.339,.219),vec3(.775,.445,.115),lowSun);
  vec3 day=base*(sky+direct*lit*(1.-shadow))*ao;
  if(k<32 || k>=96 || (k>=32 && k<48))day*=.956;
  vec3 reflected=reflect(-v,n);
  float spec=pow(max(0.,dot(reflected,sun)),32.)*.67+.235*pow(max(0.,1.-abs(dot(v,n))),2.)+.29*saturate(reflected.z*.5+.5);
  day+=mix(vec3(.766,.908,1.),vec3(1.,.71,.443),lowSun)*spec*glaze;
  vec3 shadeColor=vec3(.176,.255,.398);
  if (k>=64 && k<96) shadeColor=vec3(.391,.442,.59);
  if (k==1 || k==2 || k==13) shadeColor=vec3(.085,.215,.42);
  if (k==31) shadeColor=vec3(.12,.307,.42);
  if (k==3||k==4||k==5||k==50||k==51||k==55||k==87) shadeColor=vec3(.135,.381,.502);
  if (road || k==20 || k==22 || k==24 || k==25 || k==26) shadeColor=vec3(.28,.328,.433);
  vec3 dark=(base*shadeColor+vec3(.012,.022,.064))*(.772+lit*.325+max(0.,n.z)*.109)*ao;
  dark+=glaze*spec*vec3(.23,.411,.717);
  if(road)dark*=1.-.29*smoothstep(.31,2.93,mpp);
  vec3 c=mix(day,dark,smoothstep(.0,.958,nightMix));
  c+=emissive*smoothstep(.23,.964,night);
  if(water){
    float grazing=(1.-abs(v.z))*(k==31?.72:1.);
    // Anchor ripples to east and north. A turn of the camera changes
    // their reflection without sliding the crests along the waterfront.
    vec2 q=P.xy+vec2(.26,.11)*time;
    float scale=1./(1.+mpp*1.64);
    float longwave=2.*noise2(q*.022)-1.;
    vec2 uvw=mat2(.84,.542,-.542,.84)*q;
    float a=2.*noise2(uvw*vec2(.083,.312)+longwave)-1.;
    float b=2.*noise2(uvw*vec2(.251,.873)+vec2(.22,-.52)*time)-1.;
    float wave=sin(a*3.2+b*1.59+longwave);
    float r=wave*.59+b*.32*scale+longwave*.21;
    float sparkle=smoothstep(.837,1.,wave)*smoothstep(.42,.99,b);
    c+=vec3(.102,.242,.197)*grazing*grazing*(1.-night*.77)*(k==68?.34:1.);
    float rippleFade=(1.-.95*smoothstep(.4,4.,mpp))*(k==31?.534:1.);
    c+=vec3(.042,.067,.071)*rippleFade*(.59*r*scale+.56*longwave)*(1.-night*.65);
    c+=vec3(.34,.38,.31)*rippleFade*sparkle*scale*(1.-night*.94);
    if(reflectance>0. && river) {
      vec2 warp=vec2(b*.28+.12*longwave,r)*(.0029+.0062*scale);
      vec2 uv=gl_FragCoord.xy/resolution+warp;
      vec4 ref=texture(mirrorImage,uv);
      // The clear colour has zero alpha. Empty sky leaves water visible,
      // while a lamp can spill light past the edge of a dark reflection.
      float reflectionWeight=reflectance*(.373+.376*grazing+.14*night)*(k==68?.627:1.);
      float level=1.-smoothstep(1.,4.,abs(P.z-plane.z));
      c+=level*reflectionWeight*(ref.rgb*vec3(.793,.937,1.)-ref.a*c);
    }
  }
  if(silvered){
    // A continuous unlit curtain. Mounted mullions and spandrels belong to
    // the mesh, so there are no synthetic storeys across a double-height room.
    vec3 ray=reflect(-v,n);
    vec3 skyLight=skyColor(ray,horizon,sun,night);
    float facing=abs(dot(n,v));
    c=mix(c,skyLight*vec3(.77,.89,1.),(.18+.36*(1.-facing))*
          (.36+.64*smoothstep(-.45,.22,ray.z)));
  }
  if((k==76||silvered) && reflectance>.0 && !river && abs(side)<.10){
    vec3 image=texture(mirrorImage,gl_FragCoord.xy/resolution).rgb;
    c=mix(c,image*vec3(.85,.925,1.),reflectance*(.49-.12*night));
  }
  c+=dusk*(vec3(.246,.081,.009)*lit*(1.-shadow)+vec3(.01,.0,.05));
  float range=distance(eye,P);
  float mist=smoothstep(haze.x,haze.y,range)*(.712-.118*night);
  mist=mix(mist,1.,smoothstep(haze.y*1.13,haze.y*2.71+388.,range));
  if(farEnd>0.){
    mist=smoothstep(haze.x,farEnd,range)*(.893-.095*night);
    mist=mix(mist,1.,smoothstep(.82*farEnd,farEnd,range));
  }
  vec2 edge=min(P.xy-bounds.xy,bounds.zw-P.xy);
  float dissolve=1.-smoothstep(0.,min(1200.,max(84.,mpp*68.)),min(edge.x,edge.y));
  vec3 fog=farEnd>0.?skyColor(-v,horizon,sun,night):horizon;
  // The opacity channel is free in the opaque scene. Carry the visible
  // surface through multisample resolve so a host's native lines can land
  // on paths and elevated roads without painting the walls in front.
  bool receiver=(k<32||deck||k==93||k==95)&&!water&&n.z>.52;
  color=vec4(mix(c,fog,max(mist,dissolve)),receiver&&reflectance>=0.?0.:1.);
  if(pane)color.a=.133+.355*pow(max(0.,1.-abs(dot(n,v))),2.7);
}`;

export const fullScreen = `#version 300 es
out vec2 st;
void main(){
  st=vec2((gl_VertexID<<1)&2,gl_VertexID&2);
  gl_Position=vec4(st*2.-1.,0.,1.);
}`;

export const post = `#version 300 es
precision highp float;
precision highp sampler2D;
in vec2 st;
out vec4 color;
uniform sampler2D image;
uniform sampler2D zbuf;
uniform vec2 clip;
uniform vec2 pixel;
uniform float focal;
uniform float night;
uniform float radius;
uniform float orbit;
uniform float focus;
uniform float aperture;
uniform sampler2D halo;
uniform sampler2D aura;
uniform int taps;
uniform bool keepSurface;
float at(vec2 p) {
  float d=texture(zbuf,p).r;
  return clip.x*clip.y / (clip.y-d*(clip.y-clip.x));
}
// Reconstruct a view-space normal from the closer pair of neighbours.
// A receding avenue should receive shadow from its buildings, never from
// its own sloping image in the depth buffer.
vec3 tangent(vec2 axis,float z,vec3 ray) {
  float a=at(st-pixel*axis),b=at(st+pixel*axis);
  return abs(a-z)<abs(b-z)? vec3(axis*a/focal,0.)+ray*(z-a) :
                            vec3(axis*b/focal,0.)+ray*(b-z);
}
void main(){
  vec4 texelColor=texture(image,st);
  vec3 raw=texelColor.rgb;
  float z=at(st);
  vec3 ray=vec3((st-.5)/pixel/focal,1.);
  vec3 n=normalize(cross(tangent(vec2(0,1),z,ray),tangent(vec2(1,0),z,ray)));
  float r=clamp(radius*focal/z,4.,64.);
  float world=r*z/focal;
  vec2 off=vec2(.924,.383);
  float occlusion=0.;
  vec3 bokeh=raw;
  float weight=1.;
  float blur=clamp(abs(1.-focus/z)*aperture,0.,46.);
  for(int i=0;i<24;i++) {
    if(i>=taps)break;
    off=mat2(-.73737,.67549,-.67549,-.73737)*off;
    float f=(float(i)+.5)/float(taps);
    vec2 shift=off*(1.3+r*f*f);
    float sampleZ=at(st+shift*pixel);
    vec3 delta=vec3(shift*sampleZ/focal,0.)+ray*(sampleZ-z);
    float d=max(length(delta),.0001);
    float hemisphere=max(0.,dot(n,delta)/d-.087);
    occlusion+=hemisphere*(1.-smoothstep(.18,1.63,d/world));
    if(blur>.55){
      vec2 b=st+off*pixel*(blur*sqrt(f));
      float w=smoothstep(.72,.98,at(b)/z);
      vec3 c=texture(image,b).rgb;
      w*=1.+1.8*smoothstep(.62,.975,max(c.r,c.g));
      bokeh+=c*w; weight+=w;
    }
  }
  raw=mix(raw,bokeh/weight,smoothstep(.55,1.9,blur));
  float ao=min(.43,1.37*occlusion/float(taps))*(1.-smoothstep(orbit*1.42+41.,orbit*3.71+115.,z));
  raw*=1.-ao*vec3(1.,.916,.724)*(1.-night*.34);
  if(night>.07) {
    vec3 bloom=texture(halo,st).rgb*.239+texture(aura,st).rgb*.471;
    float lum=max(raw.r,max(raw.g,raw.b));
    raw+=bloom*smoothstep(.07,.89,night)*(1.-smoothstep(.32,.957,lum)*.915)*(1.-raw*.5);
  }
  float vignette=dot(st-.5,st-.5);
  raw*=1.017-.115*vignette;
  color=vec4(raw,keepSurface?texelColor.a:1.);
}`;

// Each light covers only its projected screen rectangle. Reconstructing the
// visible surface from resolved depth also lets beams reach nearby walls.
export const lightVS = `#version 300 es
precision highp float;
layout(location=5) in vec4 origin;
layout(location=6) in vec3 data;
uniform bool street;
uniform mat3 camera;
uniform vec3 eye;
uniform vec2 scale;
flat out vec3 centre;
flat out vec4 lamp;
void main(){
  vec3 source=origin.xyz;
  lamp=vec4(data,origin.w);
  if(street){
    source.z+=data.z+.14;
    lamp=vec4(1.,.669,.306,origin.z*1.97);
  }
  centre=camera*(source-eye);
  vec2 axis=vec2((gl_VertexID&1)*2-1, (gl_VertexID&2)-1);
  float radius=abs(lamp.w);
  float z=max(.1,centre.z);
  vec2 size=radius*(1.+abs(centre.xy)/z)/max(.1,z-radius);
  vec2 corner=(centre.xy/z+axis*size)/scale;
  gl_Position=centre.z+radius<.1 ? vec4(3.,3.,0.,1.) : vec4(corner,0.,1.);
}`;
export const lightFS = `#version 300 es
precision highp float;
precision highp sampler2D;
flat in vec3 centre;
flat in vec4 lamp;
out vec4 color;
uniform sampler2D zbuf;
uniform vec2 clip;
uniform vec2 pixel;
uniform vec2 scale;
uniform float opacity;
void main() {
  vec2 uv=gl_FragCoord.xy*pixel;
  float d=texture(zbuf,uv).r;
  float depth=clip.x*clip.y/(clip.y-d*(clip.y-clip.x));
  vec3 ray=vec3((2.*uv-1.)*scale,1.);
  vec3 delta=depth*ray-centre;
  float x=max(0.,1.-dot(delta,delta)/(lamp.w*lamp.w));
  float falloff=x*x*x*.235;
  if(lamp.w>0. && depth>centre.z-lamp.w*.07) {
    vec2 offset=(ray.xy*centre.z-centre.xy)/lamp.w;
    float r=dot(offset,offset);
    falloff+=.48/(1.+r*438.) + .55/(1.+r*5850.);
  }
  color=vec4(lamp.rgb*falloff*opacity,0.);
}`;
