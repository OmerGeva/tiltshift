import {toLocal} from '../camera';
import type {CityManifest} from '../types';

// Project the two local colour accents just once per city. The last two
// channels are inverse lengths in metres. Zero leaves an accent disabled.
const regions=new WeakMap<CityManifest,Float32Array>();
export function waterRegion(city:CityManifest) {
  const known=regions.get(city);
  if(known)return known;
  const region=new Float32Array(4);
  if(city.id==='washington-dc'){
    // Fade from the Potomac towards the siltier Anacostia in the east.
    region[0]=toLocal(city,[-77.04314,38.89])[0];
    region[2]=1/3000;
  }else if(city.id==='austin'){
    // A clear, deep pocket by the diving board at Barton Springs.
    region.set(toLocal(city,[-97.770695,30.26378]));
    region[3]=1/37;
  }
  regions.set(city,region);
  return region;
}

// The city target is RGBA8. Mark flat water one step below an obstacle
// and restore its full route mask before handing the image to the host.
export const waterMark='254./255.';

export const waterShader=`
uniform vec4 waterRegion;

// A tapered brush stroke and a shorter second arc on some crests.
// Measure the feather in pixels, even where the surface recedes.
float crest(vec2 p,vec2 right,float footprint) {
  vec2 cell=vec2(p.x+.43*floor(p.y),p.y);
  float seed=hash(floor(cell));
  vec2 delta=fract(cell)-.5-.434*(fract(seed*vec2(73.65,41.36))-.5);
  vec2 f=vec2(dot(delta,right),dot(delta,vec2(-right.y,right.x)));
  float pulse=.5+.5*sin(time*.97+seed*42.);
  float x=f.x/(.073+.154*pulse);
  float drift=f.y+.047*(pulse-.5);
  float d=drift+(.081*fract(seed*8.)-.056)*x*x+.008*x;
  float aa=max(.002,.058*footprint);
  float fade=smoothstep(.36,.85,seed)*(.17+.83*pulse);
  float line=1.-smoothstep(-aa,aa,abs(d)-.019*(1.-x*x));
  float light=fade*max(0.,1.-x*x*x*x);
  float echo=1.-smoothstep(-aa,aa,abs(d+.055-.011*x)-.011+.054*(x+.42)*(x+.42));
  vec2 spark=abs(vec2(f.x-.023,.48*drift));
  float star=1.-smoothstep(.029-aa,.056+aa,spark.x+spark.y+112.*spark.x*spark.y);
  return (line+.68*echo*step(.68,seed)+star*step(.951,seed))*light;
}

vec3 waterColor(int k,vec3 v,vec2 dx,float footprint,bool river){
  vec2 p=mat2(.857,.515,-.515,.857)*P.xy;
  // Broad washes and low, rolling curves follow world space through a pan.
  float bed=noise2(p*vec2(.00593,.01142));
  float swell=noise2(p*vec2(.045,.089)+vec2(.042,.096)*time+bed*2.5);
  float bend=(swell-.5)*2.;
  float fine=1.-smoothstep(.246,.696,footprint);
  // Open channels and their overlapping polygons share the same blue.
  // The overview tags every inland stream as a pond.
  float inland=k==1?0.:smoothstep(.35,3.,P.z);
  float mud=saturate((P.x-waterRegion.x)*waterRegion.z)*(1.-inland);
  float reach=1.-smoothstep(.72,2.67,footprint);
  float shallows=mix(.46,smoothstep(.17,.87,bed+.034*bend),.31+.69*reach);
  vec3 deep=mix(vec3(.094,.44,.692),vec3(.045,.493,.631),inland);
  vec3 pale=mix(vec3(.162,.641,.779),vec3(.14,.75,.657),inland);
  vec3 silt=mix(vec3(.506,.364,.222),vec3(.678,.503,.315),shallows);
  vec3 body=mix(mix(deep,pale,shallows),silt,mud);
  if(k==13)body=vec3(.151,.732,.823);
  if(k==68){
    body=M.yzw/255.;
    if(waterRegion.w>0.){
      vec2 basin=(P.xy-waterRegion.xy)*waterRegion.w;
      basin.y=(basin.y-.18*basin.x)*2.19;
      float depth=dot(basin,basin)+bend*.08;
      vec3 clear=mix(vec3(.023,.289,.702),vec3(.121,.825,.778),smoothstep(.015,1.13,depth));
      body=mix(clear,body,smoothstep(2.4,6.4,depth));
    }
  }
  // A flat receiver needs only the four closest shadow samples.
  float shadow=0.;
  if(shadows)shadow=coverage(vec3(0.,0.,1.),sun.z,true)*(1.-smoothstep(3.4,5.,mpp))*(1.-smoothstep(.8,1.,night));
  float grazing=1.-abs(v.z);
  vec3 c=mix(body,body*vec3(.21,.272,.448)+vec3(.01,.017,.077),night);
  c=mix(c,horizon,.031+.55*grazing*grazing);
  c+=vec3(.022,.029,.03)*bend*(1.-.64*night)*reach;
  c*=1.-shadow*vec3(.38,.296,.217);
  if(reflectance>0. && river){
    // One tap from the same mirror. Curves break the silhouettes into bands.
    float pool=k==68||k==13?1.:0.;
    float ripple=fine*sin(p.y*1.21+.85*sin(p.x*.53+time*.37)+2.4*bend-time);
    vec2 warp=(vec2(.26,.51)*bend+vec2(.112,.49)*ripple)*(.008+.012*fine)*(1.-.46*pool);
    vec4 ref=texture(mirrorImage,gl_FragCoord.xy/resolution+warp);
    float weight=reflectance*(.251+.351*grazing+.207*night)*(1.-.28*pool);
    float level=1.-smoothstep(1.,4.,abs(P.z-plane.z));
    c+=level*weight*(ref.rgb*vec3(.77,.942,1.)-ref.a*c);
  }
  // Turn each curved stroke around a fixed midpoint when the camera orbits.
  vec2 right=normalize(dx+vec2(.000001,0.));
  float shine=0.;
  // Crossfade the two sizes before the finer strokes become subpixel.
  if(fine>0.)shine=crest(P.xy/10.,right,footprint)*fine;
  if(fine<1. && reach>0.)shine+=crest(P.xy/31.,right,footprint*.323)*reach*.84*(1.-fine);
  c+=vec3(.798,.789,.711)*shine*(1.-.754*night)*(1.-.69*shadow);
  return c;
}
`;

export const shoreShader=`
// In the existing resolve, use nearby land coverage in place of the
// contact-shadow search on flat water. The sampled alpha is zero on land.
// Compare depths to exclude bridge decks high above the water.
float land(vec2 uv,float z,float reach){
  float a=texture(image,uv).a;
  if(a>.99)return 0.;
  return (1.-a)*(1.-smoothstep(reach,reach*1.63,abs(at(uv)-z)));
}
float bank(vec2 u,vec2 v,float z,float reach){
  float sum=land(st+u,z,reach)+land(st-u,z,reach)+land(st+v,z,reach)+land(st-v,z,reach);
  return min(1.,sum*.63);
}
vec3 shore(vec3 c,float z){
  float scale=clamp(2.65*focal/z,1.38,22.);
  vec2 reach=pixel*scale*vec2(1.,.76);
  float dz=scale*z/focal;
  float outer=bank(vec2(reach.x,0.),vec2(0.,reach.y),z,1.4+1.97*dz);
  float rim=bank(vec2(pixel.x,0.)*1.72,vec2(0.,pixel.y)*1.61,z,1.67+3.3*z/focal);
  if(rim+outer==0.)return c;
  float middle=bank(reach*.44,reach*vec2(-.44,.44),z,1.4+1.04*dz);
  vec3 light=mix(vec3(.343,.945,.833),vec3(1.,.845,.552),smoothstep(-.078,.082,c.r-c.g));
  light=mix(light,vec3(.104,.408,.506),night);
  c=mix(c,light,.157*outer+.245*middle);
  return mix(c,mix(vec3(.821,1.,.949),light,night),.575*rim);
}
`;
