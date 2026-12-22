import {clamp,ease,rad,toLocal,type Camera} from '../../camera';
import {groundAt} from '../../terrain';
import type {LngLat,Point,Vec3} from '../../types';
import {Program,Target,texture,type Renderer} from '../renderer';
import {pointerMesh} from './mesh';
import {vertex,fragment,blitVS,blitFS} from './shaders';

type GL=WebGL2RenderingContext;
type Pose={ll:LngLat;pixel:Point;heading:number;bearing:number;pitch:number;night:number;mpp:number};
export interface PositionMarkerOptions {
  /** A round position fix, or a road-sized driving arrow. */
  kind?:'location'|'navigation';
  /** Upper bound in CSS pixels. */
  size?:number;
  /** Maximum driving arrow width in metres. Default 4.4. */
  maxWidth?:number;
  /** Show a directional fan on a location fix with a known heading. */
  showHeading?:boolean;
}
type Scene={camera:Camera;renderer:Renderer};

/** A single small, antialiased tile, independent of the map's render scale.
 * The city, including its shadow and depth buffers, can stay entirely still
 * while the marker moves. No readback or city-sized copy. */
export class Pointer {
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

  constructor(private gl:GL,private options:Required<PositionMarkerOptions>){
    this.model=new Program(gl,vertex,fragment);
    this.blit=new Program(gl,blitVS,blitFS);
    const side=Math.min(256,Math.max(160,Math.ceil(options.size*5.5)));
    this.tile=new Target(gl,side,side);
    if(!this.tile.valid){
      this.tile.destroy();
      this.tile=new Target(gl,side,side,false);
    }
    this.empty=texture(gl,1,1,gl.R8,gl.NEAREST);
    this.clear=texture(gl,1,1,gl.DEPTH_COMPONENT24,gl.NEAREST);
    gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_COMPARE_MODE,gl.COMPARE_REF_TO_TEXTURE);
    const {vertices,indices}=pointerMesh();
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
    const {gl,tile,options,crop}=this;
    const {ll,pixel,heading,pitch,bearing,night}=pose;
    const c=scene?.camera;
    const [x,y]=c?toLocal(c.city,ll):[0,0];
    const [px,py]=c?c.project(x,y,.18):pixel;
    const z=c?groundAt(c.city.relief,x,y)+.18:0,m=c?.matrix;
    const mpp=c&&m?(m[3]*x+m[7]*y+m[11]*z+m[15])/c.focal:pose.mpp;
    const drive=options.kind==='navigation';
    // Perspective at the marker matters more than zoom at the view centre.
    // Constrain both its real footprint and its size on a phone. When a
    // lane becomes too narrow for a legible arrow use a whole position fix.
    const road=options.maxWidth/mpp;
    const bead=drive?1-ease(clamp((road-8)/5,0,1)):1;
    this.onRoad=drive&&bead<.5;
    const diameter=drive?Math.min(options.size,15):options.size;
    const round=drive?ease(clamp((12-road)/4,0,1)):1;
    const size=(1-round)*Math.min(options.size,road)+round*diameter;
    const w=Math.max(2.46*options.size,4.4*diameter);
    this.visible=px>-w&&py>-w&&px<width+w&&py<height+w;
    if(!this.visible)return;
    crop.set([2*px/width-1,1-2*py/height,w/width,w/height]);
    const p=pitch*rad,vertical=Math.sin(p);
    const light=scene?.renderer.sceneLight,depth=scene?.renderer.sceneDepth;
    const u=this.model.use();
    gl.uniform4fv(u.crop,crop);
    gl.uniform1f(u.side,tile.w);
    gl.uniform1f(u.night,night);
    gl.uniform1f(u.bead,bead);
    gl.uniform1i(u.direction,+options.showHeading);
    // Contact follows the street as the shape rounds into a position dot.
    // The host handles visibility of the solid at its geographic anchor.
    gl.uniform1f(u.footprint,(1-bead)*Math.min(1,3.8/(size*mpp)));
    gl.uniform1i(u.local,+(!!depth&&this.onRoad));
    gl.uniform1i(u.shadow,+(!!light&&!!c&&c.mpp<5&&night<1&&bead<1));
    gl.uniform3fv(u.sun,light?.sun??[-.496,.387,.777]);
    if(light)gl.uniformMatrix4fv(u.light,false,light.matrix);
    gl.activeTexture(gl.TEXTURE1);gl.bindTexture(gl.TEXTURE_2D,light?.shadow??this.clear);
    gl.activeTexture(gl.TEXTURE0);gl.bindTexture(gl.TEXTURE_2D,depth??this.empty);
    gl.uniform1i(u.shade,1);gl.uniform1i(u.depth,0);
    const yaw=bearing*rad,r=Math.cos(yaw),s=Math.sin(yaw);
    gl.uniform3f(u.tilt,s,r,.57*p);
    const a=heading*rad,cos=Math.cos(a),sin=Math.sin(a);
    gl.uniformMatrix2fv(u.heading,false,[cos,-sin,sin,cos]);
    const lift=1+.17*vertical*vertical;
    if(c){
      gl.uniform3f(u.base,x,y,z);
      const mat=c.matrix;
      gl.uniform1f(u.baseDepth,.5+.5*(mat[2]*x+mat[6]*y+mat[10]*z+mat[14])/(c.focal*mpp));
      gl.uniform3fv(u.eye,c.eye);
      gl.uniformMatrix4fv(u.camera,false,c.matrix);
      gl.uniform2f(u.scale,size*mpp,lift);
    }else{
      // Beyond a surveyed region the host supplies a screen point. Orient
      // the same solid in an orthographic frame with its bearing and pitch.
      const v=Math.cos(p);
      const eye:Vec3=[-s*vertical,-r*vertical,v];
      gl.uniform3f(u.base,0,0,0);
      gl.uniform3f(u.eye,eye[0]*20,eye[1]*20,eye[2]*20);
      const k=2*size/width,h=2*size/height;
      gl.uniformMatrix4fv(u.camera,false,[
        r*k,s*v*h,-eye[0]*.5,0, -s*k,r*v*h,-eye[1]*.5,0,
        0,vertical*h,-eye[2]*.5,0, crop[0],crop[1],0,1
      ]);
      gl.uniform2f(u.scale,1,lift);
    }
    gl.bindFramebuffer(gl.FRAMEBUFFER,tile.draw);
    gl.viewport(0,0,tile.w,tile.h);
    gl.clearColor(0,0,0,0);gl.clear(gl.COLOR_BUFFER_BIT|gl.DEPTH_BUFFER_BIT);
    gl.enable(gl.DEPTH_TEST);
    gl.bindVertexArray(this.vao);
    gl.drawElements(gl.TRIANGLES,this.count,gl.UNSIGNED_SHORT,0);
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
