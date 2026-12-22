// Ordinary buildings have two vertex encodings. Their appearance is
// continuous in screen space and independent of which tile arrived first.
export const facades = `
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
  // Fade past individual rooms to their expected energy. Sampling a
  // new random room once windows are subpixel causes sparkling.
  vec3 far=(office?vec3(.212,.189,.164):vec3(.18,.136,.083))*density*(.78+.44*fract(seed*.109));
  return mix(far,close,resolution);
}

vec3 roof(int family,float tint,vec3 n){
  vec3 stonework=mix(stone(family,tint),vec3(.843,.848,.841),.71);
  if(family==7 || family==6) stonework=mix(stonework,vec3(.56,.611,.648),.32);
  if(n.z<.965)stonework*=vec3(.86,.878,.903);
  return stonework;
}

// Close up, openings follow the individual length of each facade and
// its measured roof line. At street scale we can resolve the frames.
void closeFacade(int family,bool glass,float var,vec3 n,vec3 v,vec2 widths,
                 out vec3 base,out vec3 emissive,out float ambient) {
    bool historic=family==1||family==2||family==6;
    float ratio=glass?1.95:family==5?4.8:family==7?3.3:family==1?2.35:2.65;
    float cols=max(1.,round(UV.z/ratio));
    vec2 grid=vec2(UV.x/max(.05,UV.z)*cols,UV.y/max(1.,UV.w));
    vec2 cell=fract(grid)-.5;
    vec2 delta=widths*vec2(cols/max(.05,UV.z),1./max(1.,UV.w))*.56;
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
}

// This pattern lives in world metres, never in tile or screen coordinates.
// The seed, floor phase and palette stay fixed through a topology change.
// The compact mesh shares wall and roof vertices and has no parametric UV.
void facade(int family,bool compact,vec3 n,vec3 v,float metres,vec3 widths,vec2 uvWidths,
            out vec3 base,out vec3 emissive,out float glaze,out float ambient) {
  float var=M.y/255.;
  ambient=1.;
  emissive=vec3(0.);
  glaze=0.;
  if(compact && n.z>.5){
    base=roof(family,var,n);
    return;
  }
  bool office=family==3 || family==4;
  if(office)glaze=.25;
  float blend=compact ? 1. : smoothstep(.32,.91,metres);
  if(blend<1.) {
    closeFacade(family,office,var,n,v,uvWidths,base,emissive,ambient);
    if(blend==0.)return;
  }else base=vec3(0.);
  // Pick the axis tangent to this wall. Collapse the pattern to its
  // average coverage as the viewing angle or footprint gets too small.
  bool east=abs(n.x)>abs(n.y);
  vec2 spacing=office?vec2(.243,.241):vec2(.268,.28);
  vec2 block=vec2(east?P.y:P.x,P.z)*spacing+fract(M.y*vec2(.432,.271));
  vec2 delta=vec2(east?widths.y:widths.x,widths.z)*spacing;
  float fine=1.-smoothstep(.36,1.,max(delta.x,delta.y));
  vec2 extent=office?vec2(.439,.323):vec2(.283,.275);
  float coverage=4.*extent.x*extent.y;
  float pane=box2(fract(block)-.5,extent,clamp(delta*.5,vec2(.018),vec2(.42)));
  float glass=mix(coverage,pane,fine);
  vec3 tint=office?mix(vec3(.39,.566,.69),vec3(.692,.818,.89),.67*var+.33*smoothstep(0.,134.,P.z)):
              mix(vec3(.331,.417,.51),vec3(.645,.715,.793),var);
  vec3 shell=mix(stone(family,var),tint,glass*(office?.69:.48));
  base=mix(base,shell,blend);
  ambient=mix(ambient,.976,blend);
  if(night>.23){
    vec3 scatter=rooms(block,M.y,office,fine,pane,coverage);
    emissive=mix(emissive,scatter*(office?.91:1.09),blend);
  }
}
`;
