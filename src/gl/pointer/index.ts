import {Program,Target,texture} from '../renderer';
import type {PositionModel} from '../scene';
import {pointerMesh} from './mesh';
import {drawRange,place,tileSide,type MarkerStyle,type Pose,type PositionMarkerOptions,type Scene} from './pose';
import {vertex,fragment,blitVS,blitFS} from './shaders';

export type {PositionMarkerOptions};
type GL=WebGL2RenderingContext;

/** A single small, antialiased tile, independent of the map's render scale.
 * The city, including its shadow and depth buffers, can stay entirely still
 * while the marker moves. No readback or city-sized copy. */
export class Pointer implements PositionModel {
  private model:Program;
  private blit:Program;
  private tile:Target;
  private vao:WebGLVertexArrayObject;
  private vbo:WebGLBuffer;
  private ibo:WebGLBuffer;
  private count:number;
  private empty:WebGLTexture;
  private clear:WebGLTexture;
  private crop=new Float32Array(4);
  private visible=false;
  /** Only a road-scale solid can be hidden behind local geometry.
   * At overview scale the whole position symbol stays readable. */
  onRoad=false;

  constructor(private gl:GL,private options:MarkerStyle){
    this.model=new Program(gl,vertex,fragment);
    this.blit=new Program(gl,blitVS,blitFS);
    const side=tileSide(options.size);
    this.tile=new Target(gl,side,side);
    if(!this.tile.valid){
      this.tile.destroy();
      this.tile=new Target(gl,side,side,false);
    }
    this.empty=texture(gl,1,1,gl.R8,gl.NEAREST);
    this.clear=texture(gl,1,1,gl.DEPTH_COMPONENT24,gl.NEAREST);
    gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_COMPARE_MODE,gl.COMPARE_REF_TO_TEXTURE);
    const {vertices,indices}=options.art??pointerMesh();
    this.count=indices.length;
    this.vao=gl.createVertexArray()!;
    this.vbo=gl.createBuffer()!;
    this.ibo=gl.createBuffer()!;
    gl.bindVertexArray(this.vao);
    gl.bindBuffer(gl.ARRAY_BUFFER,this.vbo);
    gl.bufferData(gl.ARRAY_BUFFER,vertices,gl.STATIC_DRAW);
    for(let i=0;i<4;i++){
      gl.enableVertexAttribArray(i);
      gl.vertexAttribPointer(i,i===2?1:3,gl.FLOAT,false,40,i===3?28:i*12);
    }
    gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER,this.ibo);
    gl.bufferData(gl.ELEMENT_ARRAY_BUFFER,indices,gl.STATIC_DRAW);
    gl.bindVertexArray(null);
  }

  prepare(width:number,height:number,pose:Pose,scene?:Scene){
    const {gl,tile}=this;
    const {onRoad,uniforms:v,crop,depth,shade}=place(this.options,width,height,pose,scene);
    this.onRoad=onRoad;
    this.visible=!!v;
    if(!v)return;
    this.crop.set(crop);
    const u=this.model.use();
    gl.uniform4fv(u.crop,this.crop);
    gl.uniform1f(u.side,tile.w);
    gl.uniform1f(u.night,v.night);
    gl.uniform1f(u.bead,v.bead);
    gl.uniform1i(u.direction,+v.direction);
    gl.uniform1f(u.footprint,v.footprint);
    gl.uniform1i(u.local,+v.local);
    gl.uniform1i(u.shadow,+v.shadow);
    gl.uniform3fv(u.sun,v.sun);
    if(v.light)gl.uniformMatrix4fv(u.light,false,v.light);
    gl.activeTexture(gl.TEXTURE1);gl.bindTexture(gl.TEXTURE_2D,(shade as WebGLTexture|undefined)??this.clear);
    gl.activeTexture(gl.TEXTURE0);gl.bindTexture(gl.TEXTURE_2D,(depth as WebGLTexture|undefined)??this.empty);
    gl.uniform1i(u.shade,1);gl.uniform1i(u.depth,0);
    gl.uniform3fv(u.tilt,v.tilt);
    gl.uniformMatrix2fv(u.heading,false,v.heading);
    gl.uniform3fv(u.base,v.base);
    gl.uniform1f(u.baseDepth,v.baseDepth);
    gl.uniform3fv(u.eye,v.eye as Float32List);
    gl.uniformMatrix4fv(u.camera,false,v.camera as Float32List);
    gl.uniform2fv(u.scale,v.scale);
    gl.bindFramebuffer(gl.FRAMEBUFFER,tile.draw);
    gl.viewport(0,0,tile.w,tile.h);
    gl.clearColor(0,0,0,0);gl.clear(gl.COLOR_BUFFER_BIT|gl.DEPTH_BUFFER_BIT);
    gl.enable(gl.DEPTH_TEST);
    gl.bindVertexArray(this.vao);
    const {first,count}=drawRange(this.options,this.count,onRoad);
    gl.drawElements(gl.TRIANGLES,count,gl.UNSIGNED_SHORT,first*2);
    tile.resolve();
  }

  draw(){
    if(!this.visible)return;
    const {gl}=this,u=this.blit.use();
    gl.disable(gl.CULL_FACE);gl.disable(gl.DEPTH_TEST);gl.disable(gl.STENCIL_TEST);
    gl.depthMask(false);gl.enable(gl.BLEND);
    gl.blendFunc(gl.ONE,gl.ONE_MINUS_SRC_ALPHA);
    gl.activeTexture(gl.TEXTURE0);gl.bindTexture(gl.TEXTURE_2D,this.tile.color);
    gl.uniform1i(u.image,0);
    gl.uniform4fv(u.crop,this.crop);
    gl.bindVertexArray(null);gl.drawArrays(gl.TRIANGLE_STRIP,0,4);
  }

  destroy(){
    const {gl}=this;
    this.model.destroy();this.blit.destroy();this.tile.destroy();
    gl.deleteBuffer(this.ibo);gl.deleteBuffer(this.vbo);gl.deleteVertexArray(this.vao);
    gl.deleteTexture(this.empty);gl.deleteTexture(this.clear);
  }
}
