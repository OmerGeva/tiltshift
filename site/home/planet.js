// The planet behind the hero. One full-screen shader over the map's own
// relief tiles, using the light and haze of src/gl/orbit.ts. It is kept apart
// from the maps so the opening needs neither MapLibre nor a tile service.
const rad=Math.PI/180
const vertex=`#version 300 es
void main(){vec2 p=vec2((gl_VertexID<<1)&2,gl_VertexID&2);gl_Position=vec4(p*2.-1.,0.,1.);}`
const fragment=`#version 300 es
precision highp float;
uniform vec2 size,centre;
uniform vec4 box;
uniform float radius,ratio,night,clock,lat,lon,ready;
uniform sampler2D dayMap,nightMap;
out vec4 color;
const vec4 crop=vec4(64.,560.,2688.,2064.);
float seed(vec2 p){
  vec3 s=fract(vec3(p.xyx)*vec3(.151,.128,.244));
  s+=dot(s,s.yzx+33.53);
  return fract((s.x+s.y)*s.z);
}
float seed3(vec3 p){p=fract(p*.1031);p+=dot(p,p.zyx+31.32);return fract((p.x+p.y)*p.z);}
float noise(vec3 p){
  vec3 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);
  return mix(mix(mix(seed3(i),seed3(i+vec3(1,0,0)),f.x),mix(seed3(i+vec3(0,1,0)),seed3(i+vec3(1,1,0)),f.x),f.y),
    mix(mix(seed3(i+vec3(0,0,1)),seed3(i+vec3(1,0,1)),f.x),mix(seed3(i+vec3(0,1,1)),seed3(i+vec3(1)),f.x),f.y),f.z);
}
float clouds(vec3 p){
  vec3 q=p*vec3(3.1,3.1,5.4)+vec3(clock*.006,0.,clock*.002);
  q+=.55*vec3(noise(q*1.7+4.),noise(q*1.7+19.),0.);
  float v=0.,a=.52;
  for(int i=0;i<5;i++){v+=a*noise(q);q=q*2.13+7.1;a*=.5;}
  return smoothstep(.53,.79,v);
}
void main(){
  vec2 at=vec2(gl_FragCoord.x,size.y-gl_FragCoord.y)/ratio;
  // The live city covers most of the close-up planet on a phone.
  if(all(greaterThan(at,box.xy))&&all(lessThan(at,box.zw))){color=vec4(0.,0.,0.,1.);return;}
  vec2 page=size/ratio;
  vec2 v=vec2(at.x-centre.x,centre.y-at.y)/radius;
  float d=length(v),edge=1.2/radius;
  vec3 haze=mix(vec3(.65,.91,1.),vec3(.152,.542,.97),night);

  // Sky above. Light spills from a sun waiting behind the right limb.
  vec3 dayTop=vec3(.60,.79,.95),dayLow=vec3(.93,.976,1.);
  vec3 blue=mix(dayTop,dayLow,smoothstep(0.,.62,at.y/page.y));
  vec3 space=mix(vec3(.018,.034,.088),vec3(.035,.066,.152),at.y/page.y);
  if(night>0.)for(int k=0;k<2;k++){
    float cell=k==0?17.:43.;
    vec2 id=floor(at/cell),in_=fract(at/cell);
    float pick=seed(id+float(k)*71.);
    float shine=1.-smoothstep(.0,k==0?.055:.036,length(in_-.2-.6*vec2(seed(id+27.),seed(id+91.))));
    float blink=.72+.28*sin(clock*(.5+pick)+pick*90.);
    space+=vec3(.78,.86,1.)*shine*smoothstep(k==0?.8:.62,1.,pick)*blink;
  }
  vec3 sky=mix(blue,space,night);
  float out_=max(0.,d-1.);
  float glow=exp(-out_*mix(17.,23.,night)),wide=exp(-out_*4.2);
  sky=mix(sky,mix(vec3(1.),haze,night),mix(.62,.52,night)*glow+mix(.3,.2,night)*wide);
  vec2 dawn=vec2(.57,.8216);
  float near=length(v-dawn);
  float arc=pow(max(0.,dot(v/max(d,.001),dawn)),260.);
  vec3 amber=vec3(1.,.77,.43);
  sky+=night*(amber*(.50*exp(-near*13.)+.75*arc*exp(-out_*60.))+vec3(1.,.96,.86)*.9*exp(-near*62.));

  vec3 ground=vec3(0.);
  if(d<1.+edge){
    vec3 n=vec3(v,sqrt(max(0.,1.-min(1.,d*d))));
    float up=n.y*cos(lat)+n.z*sin(lat),toward=n.z*cos(lat)-n.y*sin(lat);
    float phi=asin(clamp(up,-1.,1.)),theta=lon+atan(n.x,toward);
    const float turn=6.28318531;
    vec2 merc=vec2(fract(theta/turn+.5),.5-log(tan(.78539816+clamp(phi,-1.3,1.3)*.5))/turn)*4096.;
    vec2 uv=(merc-crop.xy)/crop.zw;
    vec3 day=texture(dayMap,uv).rgb;
    vec3 dark=texture(nightMap,uv).rgb;
    vec3 spread=textureLod(nightMap,uv,3.4).rgb;
    float lamps=smoothstep(.12,.55,dark.r-dark.b*.72);
    dark=dark*1.18+vec3(1.,.67,.31)*(lamps*.72+smoothstep(.02,.24,spread.r-spread.b*.85)*.22);
    vec3 map=mix(vec3(.31,.62,.82),mix(day*1.03,dark,night),ready);

    vec3 solid=vec3(cos(phi)*sin(theta),cos(phi)*cos(theta),up);
    float cover=clouds(solid),umbra=clouds(solid+vec3(.012,0.,-.012));
    map*=1.-umbra*mix(.17,.3,night);
    map=mix(map,mix(vec3(1.),vec3(.16,.27,.45),night),cover*mix(.8,.36,night));

    float sun=dot(n,normalize(mix(vec3(-.4,.66,.64),vec3(-.62,.52,.53),night)));
    float rim=1.-n.z;
    float shade=pow(clamp((.69-sun)*.81,0.,1.),1.48);
    float dim=mix(.42,.5,night)*(.85*shade+.31*rim);
    map=mix(map,mix(vec3(.115,.285,.49),vec3(.01,.037,.094),night),dim);
    map=mix(map,vec3(1.,.981,.86),(.12-.11*night)*smoothstep(.4,1.,sun));
    map=mix(map,mix(vec3(.93,.985,1.),haze,night),pow(rim,mix(3.2,3.8,night))*mix(.9,.82,night));
    map+=night*amber*pow(rim,3.)*exp(-near*5.5)*.95;
    ground=map;
  }
  color=vec4(mix(ground,sky,smoothstep(1.-edge,1.+edge,d)),1.);
}`

// A full globe can finish at the same time as the first city. Even the
// promise-based bitmap decoder can stall an animation frame in Safari.
// Start the worker while the response body is still arriving.
async function decodeGlobe(body){
  let worker,timer
  try{
    worker=new Worker('/home/texture.js')
    const result=new Promise(resolve=>{
      worker.onmessage=event=>resolve(event.data)
      worker.onmessageerror=()=>resolve()
      worker.onerror=event=>{event.preventDefault();resolve()}
    })
    worker.postMessage(await body)
    // Allow a local retry if the browser silently suspends this worker.
    return await Promise.race([result,new Promise(done=>{timer=setTimeout(done,1500)})])
  }catch{
    // A blocked worker or an unsupported transfer can use the page decoder.
  }finally{
    clearTimeout(timer)
    worker?.terminate()
  }
}

// Uploading an HTML image can synchronously decode the WebP a second
// time, even after image.decode(). Give the decoder the original bytes.
async function surface(url,priority){
  const opening=window.__GLOBE__
  if(opening?.url===url)delete window.__GLOBE__
  const response=await (opening?.url===url?opening.response:fetch(url,{priority}))
  if(!response?.ok)throw Error('Globe image unavailable')
  const body=response.blob()
  if(priority==='low'&&typeof createImageBitmap==='function'){
    const decoded=await decodeGlobe(body)
    if(decoded)return decoded
  }
  const file=await body
  if(typeof createImageBitmap==='function'){
    try{return await createImageBitmap(file)}catch{}
  }
  // Some WebKit versions can display more formats than they can turn
  // into a bitmap. Keep the same bytes for the fallback.
  const image=new Image(),src=URL.createObjectURL(file)
  try{image.src=src;await image.decode();return image}
  finally{URL.revokeObjectURL(src)}
}

// At 300 kB/s the city and the full texture both fit in the zoom.
// Count the whole opening burst. The small globe shares the connection
// with the font, page scripts and visit counter. Cached bodies do not
// measure bandwidth, including revalidations with only a header transfer.
export function fastOpening(sample,resources){
  if(!sample?.transferSize||!sample.responseStart||sample.responseEnd<=sample.responseStart)return false
  let start=sample.responseStart,end=sample.responseEnd,bytes=0
  for(const file of resources){
    if(!file.transferSize||!file.responseStart||file.startTime>sample.responseEnd||file.responseEnd<sample.responseStart)continue
    start=Math.min(start,file.responseStart)
    end=Math.max(end,file.responseEnd)
    bytes+=Math.min(file.encodedBodySize,file.transferSize)
  }
  return bytes>=300*(end-start)
}

export function createPlanet(canvas,{theme},changed=()=>{}){
  const gl=canvas.getContext('webgl2',{alpha:false,antialias:false,powerPreference:'high-performance'})
  if(!gl)return null
  const program=gl.createProgram()
  for(const [kind,text] of [[gl.VERTEX_SHADER,vertex],[gl.FRAGMENT_SHADER,fragment]]){
    const shader=gl.createShader(kind)
    gl.shaderSource(shader,text);gl.compileShader(shader);gl.attachShader(program,shader)
    gl.deleteShader(shader)
  }
  gl.linkProgram(program)
  if(!gl.getProgramParameter(program,gl.LINK_STATUS)){
    console.warn(gl.getProgramInfoLog(program))
    gl.deleteProgram(program)
    return null
  }
  gl.useProgram(program)
  const at=new Proxy({},{get:(memo,name)=>memo[name]??=gl.getUniformLocation(program,name)})
  const slots=['day','night'],textures={},loads={}
  slots.forEach((name,i)=>{
    textures[name]=gl.createTexture()
    gl.activeTexture(gl.TEXTURE0+i);gl.bindTexture(gl.TEXTURE_2D,textures[name])
    gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,1,1,0,gl.RGBA,gl.UNSIGNED_BYTE,new Uint8Array(name==='day'?[116,198,237,255]:[16,40,66,255]))
    gl.uniform1i(at[name+'Map'],i)
  })
  // A quarter of the pixels is enough to start from afar. The full picture
  // follows and replaces it before or soon after the planet is close.
  const load=(name,scene)=>loads[name]??=put(name,'-small').then(url=>{
    // On slow or unknown connections, let the city go first.
    const sample=performance.getEntriesByName(new URL(url,document.baseURI).href,'resource').at(-1)
    const fast=fastOpening(sample,performance.getEntriesByType('resource'))
    const next=scene&&!fast?Promise.race([scene,new Promise(done=>setTimeout(done,2500))]):Promise.resolve()
    next.then(()=>put(name,'')).then(changed,()=>{})
  },()=>put(name,''))
  const put=async(name,size)=>{
    const url='/home/earth-'+name+size+'.webp'
    const image=await surface(url,size?'high':'low')
    gl.activeTexture(gl.TEXTURE0+slots.indexOf(name));gl.bindTexture(gl.TEXTURE_2D,textures[name])
    try{gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,image)}
    finally{image.close?.()}
    gl.generateMipmap(gl.TEXTURE_2D)
    gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR_MIPMAP_LINEAR)
    for(const wrap of [gl.TEXTURE_WRAP_S,gl.TEXTURE_WRAP_T])gl.texParameteri(gl.TEXTURE_2D,wrap,gl.CLAMP_TO_EDGE)
    return url
  }

  let width=1,height=1,ratio=1,view={x:0,y:0,radius:1,lat:0,lon:0},night=+(theme==='night'),ready=0
  const resize=()=>{
    width=canvas.clientWidth;height=canvas.clientHeight
    // The surface is soft. A bounded buffer keeps large displays cool.
    ratio=Math.min(devicePixelRatio||1,1.75,Math.sqrt(2600000/Math.max(1,width*height)))
    const w=Math.round(width*ratio),h=Math.round(height*ratio)
    if(canvas.width!==w)canvas.width=w
    if(canvas.height!==h)canvas.height=h
  }
  return {
    load,resize,
    set(next){Object.assign(view,next)},
    light(value){night=value},
    reveal(value){ready=value},
    draw(seconds,box){
      // Leave the rounded corners and a margin for subpixel placement.
      if(box)gl.uniform4f(at.box,box.x+12,box.y+12,box.x+box.w-12,box.y+box.h-12)
      else gl.uniform4f(at.box,0,0,0,0)
      gl.viewport(0,0,canvas.width,canvas.height)
      gl.uniform2f(at.size,canvas.width,canvas.height)
      gl.uniform2f(at.centre,view.x,view.y)
      gl.uniform1f(at.radius,view.radius);gl.uniform1f(at.ratio,ratio)
      gl.uniform1f(at.lat,view.lat);gl.uniform1f(at.lon,view.lon)
      gl.uniform1f(at.night,night);gl.uniform1f(at.ready,ready);gl.uniform1f(at.clock,seconds)
      gl.drawArrays(gl.TRIANGLES,0,3)
    }
  }
}

/** Turn the globe until a place sits under a chosen point on the page. */
export function aim([lon,lat],point,{x,y,radius}){
  const nx=(point[0]-x)/radius,ny=(y-point[1])/radius
  const nz=Math.sqrt(Math.max(.02,1-nx*nx-ny*ny)),phi=lat*rad
  const lean=Math.atan2(nz,ny)-Math.acos(Math.min(1,Math.sin(phi)/Math.hypot(ny,nz)))
  const tilt=Math.abs(lean)<1.45?lean:Math.atan2(nz,ny)+Math.acos(Math.min(1,Math.sin(phi)/Math.hypot(ny,nz)))
  const across=Math.atan2(nx,nz*Math.cos(tilt)-ny*Math.sin(tilt))
  return {lat:tilt,lon:lon*rad-across}
}

/** Page position of a place on the globe. The last value is positive in view. */
export function locate([lon,lat],{x,y,radius,lat:tilt,lon:turn}){
  const phi=lat*rad,delta=lon*rad-turn
  const east=Math.cos(phi)*Math.sin(delta),front=Math.cos(phi)*Math.cos(delta),up=Math.sin(phi)
  return [x+radius*east,y-radius*(up*Math.cos(tilt)-front*Math.sin(tilt)),up*Math.sin(tilt)+front*Math.cos(tilt)]
}

// Match a centered, cover-cropped still to the opening camera. The map's
// focal length is max(1.58 × height, .82 × width). Keep its eye fixed as
// the preview changes shape. Start close enough to see Flatiron in detail.
export function openingView(width,height){
  const scale=Math.max(height/400,width*.82/(1.58*400))
  return {zoom:16.6+Math.log2(scale),pitch:24,bearing:-70}
}
