import {clamp,ease,rad} from '../camera';
import type {CustomLayerInterface,Map as Host} from 'maplibre-gl';
import {Program} from './renderer';
import {fullScreen} from './shaders';
import {webgpu} from './surface';
import {loadGPU} from '../backend';
import type {Orbit} from '../gpu';

/** Soft light on the planet and a painted sky. Solve in view space so
 * the transition follows pitch, asymmetric padding and the host's lens. */
export const orbit=`#version 300 es
precision highp float;
in vec2 st;
out vec4 color;
uniform vec2 size,shift;
uniform float radius,tilt,lens,night,visibility;
float seed(vec2 p){
  vec3 s=fract(vec3(p.xyx)*vec3(.151,.128,.244));
  s+=dot(s,s.yzx+33.53);
  return fract((s.x+s.y)*s.z);
}
void main(){
  vec2 p=(st-.5)*size-shift;
  vec3 ray=normalize(vec3(p,-lens));
  vec3 center=vec3(0.,-sin(tilt),-cos(tilt))*radius-vec3(0.,0.,lens);
  float d=length(cross(ray,center))/radius;
  float light=mix(.34,.44,night);
  vec3 haze=mix(vec3(.78,.933,.982),vec3(.30,.60,.92),night);
  // The sky, limb and ground use the same clock as the raster blend.
  float dusk=4.*night*(1.-night);
  haze=mix(haze,vec3(1.,.662,.456),.74*dusk);
  if(d>1.) {
    float glow=exp(-(d-1.)*34.);
    float wide=exp(-(d-1.)*6.);
    vec3 sky=mix(vec3(.82,.923,.974),vec3(.58,.805,.946),st.y);
    vec2 cell=p/12.;
    float sparkle=smoothstep(.87,1.,seed(floor(cell)));
    float shine=1.-smoothstep(.004,.07,length(fract(cell)-.21-.58*seed(floor(cell)+27.)));
    vec3 stars=vec3(.054,.10,.214)+vec3(.029,.054,.085)*st.y+vec3(.68,.73,.88)*shine*sparkle;
    vec3 outside=mix(sky,stars,night);
    outside+=dusk*mix(vec3(.31,.068,-.047),vec3(.047,-.058,.045),st.y);
    outside=mix(outside,haze,.15*wide+.57*glow);
    // Cover the limb even over a transparent host canvas.
    color=vec4(outside,1.)*visibility;
  } else {
    vec3 at=ray*(dot(ray,center)-radius*sqrt(max(0.,1.-d*d)))-center;
    vec3 n=normalize(at);
    float sun=dot(n,normalize(vec3(-.62,.52,.53)));
    float rim=1.-max(0.,dot(n,-ray));
    float shade=pow(clamp((.69-sun)*.81,0.,1.),1.48);
    float dark=light*(.85*shade+.31*rim);
    float sheen=(.115-.098*night)*smoothstep(.36,1.,sun);
    float air=pow(rim,2.3)*(.68-.15*night);
    vec3 pigment=mix(vec3(.119,.302,.521),vec3(.03,.06,.16),night)*dark;
    pigment=mix(pigment,vec3(1.,.981,.86),sheen);
    pigment+=dusk*vec3(.137,.026,-.013)*(.68+.32*sun);
    pigment=mix(pigment,haze,air);
    float a=1.-(1.-dark)*(1.-sheen)*(1.-air);
    color=vec4(pigment,a)*visibility;
  }
}`;

export function orbitLayer(map:Host):CustomLayerInterface {
  let shader:Program|undefined,gpu:Orbit|undefined;
  return {id:'bk-atmosphere',type:'custom',onAdd(_map,_gl,...rest:unknown[]){
    if(rest[0])void loadGPU().then(m=>{gpu=new m.Orbit();map.triggerRepaint();});
  },render(gl,args){
    const zoom=map.getZoom();
    if(zoom>=5.4||map.getProjection()?.type!=='globe')return;
    const canvas=map.getCanvas(),w=canvas.clientWidth,h=canvas.clientHeight;
    const radius=512*2**zoom/(2*Math.PI*Math.cos(Math.min(85.051129,Math.abs(map.getCenter().lat))*rad));
    const lens=h*.5/Math.tan(map.getVerticalFieldOfView()*.5*rad);
    const {left=0,right=0,top=0,bottom=0}=map.getPadding();
    const host=webgpu(args),visibility=1-ease(clamp((zoom-3.35)/2.05,0,1)),shift=[(left-right)*.5,(bottom-top)*.5];
    const tilt=map.getPitch()*rad,night=Number(map.getGlobalState()['bk-light']);
    if(host){
      gpu?.draw(host,{size:[w,h],shift,radius,tilt,lens,night,visibility});
      return;
    }
    shader??=new Program(gl,fullScreen,orbit);
    gl.disable(gl.DEPTH_TEST);gl.disable(gl.STENCIL_TEST);gl.disable(gl.CULL_FACE);
    gl.depthMask(false);gl.enable(gl.BLEND);gl.blendFunc(gl.ONE,gl.ONE_MINUS_SRC_ALPHA);
    const u=shader.use();
    gl.uniform1f(u.tilt,tilt);
    gl.uniform1f(u.night,night);
    gl.uniform1f(u.radius,radius);gl.uniform1f(u.lens,lens);
    gl.uniform1f(u.visibility,visibility);
    gl.uniform2f(u.size,w,h);gl.uniform2f(u.shift,shift[0],shift[1]);
    gl.bindVertexArray(null);gl.drawArrays(gl.TRIANGLES,0,3);
  },onRemove(){shader?.destroy();gpu?.destroy();shader=gpu=undefined;}};
}
