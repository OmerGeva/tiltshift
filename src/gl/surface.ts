import type {CustomLayerInterface,Map as Host} from 'maplibre-gl';
import {Program,texture} from './renderer';
import {fullScreen} from './shaders';

type GL=WebGL2RenderingContext;

/** Two custom layers bracket a group of native MapLibre layers. Their
 * paint expressions, line joins, dash arrays and GeoJSON updates stay in
 * MapLibre. Only the premultiplied screen texture crosses the boundary.
 * No readPixels or per-frame GeoJSON processing. */
const restore=`#version 300 es
precision highp float;
in vec2 st;
uniform sampler2D under,ink;
out vec4 color;
void main(){
  vec4 route=texture(ink,st);
  color=route+texture(under,st)*(1.-route.a);
}`;

export class Surface {
  readonly start:CustomLayerInterface;
  readonly finish:CustomLayerInterface;
  private gl?:GL;
  private composite?:Program;
  private width=0;
  private height=0;
  private under?:WebGLTexture;
  private ink?:WebGLTexture;
  private capturing=false;
  private active=false;
  private full=false;
  private group:string[]=[];
  constructor(private map:Host,private city:string) {
    this.start={id:city+'-ink-start',type:'custom',render:g=>this.begin(g)};
    this.finish={id:city+'-ink-end',type:'custom',render:g=>this.end(g),onRemove:()=>this.destroy()};
  }
  /** Place overlays above the base streets but below the city and world buildings. */
  set(ids:string[],before:string){
    const {map,start,finish}=this;
    for(const id of ids){
      if(!map.getLayer(id))throw Error('Missing layer '+id);
      if([start.id,finish.id,this.city,before].includes(id))throw Error('Invalid surface layer '+id);
    }
    for(const id of this.group)if(!ids.includes(id)&&map.getLayer(id))map.moveLayer(id);
    this.group=[...new Set(ids)];
    if(!ids.length) {
      if(map.getLayer(start.id))map.removeLayer(start.id);
      if(map.getLayer(finish.id))map.removeLayer(finish.id);
      return;
    }
    if(!map.getLayer(start.id))map.addLayer(start,before);else map.moveLayer(start.id,before);
    for(const id of this.group)map.moveLayer(id,before);
    if(!map.getLayer(finish.id))map.addLayer(finish,before);else map.moveLayer(finish.id,before);
  }
  prepare(visible:boolean,full:boolean) {
    this.active=visible;
    this.full=full;
    this.capturing=false;
    this.result=undefined;
  }
  result?:WebGLTexture;
  private begin(gl:GL) {
    if(!this.active||!this.map.getLayer(this.city)||!this.map.getLayer(this.finish.id))return;
    const order=this.map.getLayersOrder();
    const a=order.indexOf(this.start.id),b=order.indexOf(this.finish.id);
    if(b<=a||b>=order.indexOf(this.city))return;
    const w=gl.drawingBufferWidth,h=gl.drawingBufferHeight;
    this.gl=gl;
    gl.activeTexture(gl.TEXTURE0);
    if(!this.ink||this.width!==w||this.height!==h){
      this.free();
      this.ink=texture(gl,w,h,gl.RGBA8,gl.LINEAR);
      this.width=w;this.height=h;
    }
    if(!this.full){
      this.composite??=new Program(gl,fullScreen,restore);
      this.under??=texture(gl,w,h,gl.RGBA8,gl.NEAREST);
      gl.bindTexture(gl.TEXTURE_2D,this.under);
      gl.copyTexSubImage2D(gl.TEXTURE_2D,0,0,0,0,0,w,h);
    }
    // Preserve MapLibre's depth and tile clipping stencil. On a boundary
    // frame restore the base under the route before the city fades over it.
    gl.disable(gl.SCISSOR_TEST);gl.colorMask(true,true,true,true);
    gl.clearColor(0,0,0,0);gl.clear(gl.COLOR_BUFFER_BIT);
    this.capturing=true;
  }
  private end(gl:GL) {
    if(!this.capturing)return;
    this.capturing=false;
    gl.activeTexture(gl.TEXTURE0);gl.bindTexture(gl.TEXTURE_2D,this.ink!);
    gl.copyTexSubImage2D(gl.TEXTURE_2D,0,0,0,0,0,this.width,this.height);
    this.result=this.ink;
    if(this.full)return;
    gl.disable(gl.DEPTH_TEST);gl.disable(gl.STENCIL_TEST);gl.disable(gl.CULL_FACE);
    gl.disable(gl.BLEND);gl.depthMask(false);gl.bindVertexArray(null);
    const u=this.composite!.use();
    gl.uniform1i(u.ink,0);
    gl.activeTexture(gl.TEXTURE1);gl.bindTexture(gl.TEXTURE_2D,this.under!);
    gl.uniform1i(u.under,1);
    gl.drawArrays(gl.TRIANGLES,0,3);
    gl.activeTexture(gl.TEXTURE0);
  }
  private free(){
    if(this.ink)this.gl?.deleteTexture(this.ink);
    if(this.under)this.gl?.deleteTexture(this.under);
    this.under=this.ink=this.result=undefined;
  }
  destroy(){
    this.free();this.composite?.destroy();this.composite=undefined;
    this.active=false;this.gl=undefined;
  }
}
