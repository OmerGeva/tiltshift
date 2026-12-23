import {clamp,ease,rad,toLocal,type Camera} from '../../camera';
import {groundAt} from '../../terrain';
import type {LngLat,Point,Vec3} from '../../types';
import type {Engine} from '../scene';
import type {Artwork} from './vehicle';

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
export type MarkerStyle=Required<PositionMarkerOptions>&{art?:Artwork};
export type Pose={ll:LngLat;pixel:Point;heading:number;bearing:number;pitch:number;night:number;mpp:number};
export type Scene={camera:Camera;renderer:Engine};

export function drawRange({art}:MarkerStyle,count:number,onRoad:boolean) {
  if(!art)return {first:0,count};
  return onRoad?{first:art.split,count:count-art.split}:{first:0,count:art.split};
}

/** Pixels along the edge of the marker's own image. */
export const tileSide=(size:number)=>Math.min(256,Math.max(160,Math.ceil(size*5.5)));

/** Work out the uniforms of src/gl/pointer/shaders.ts, for both renderers. */
export function place(options:MarkerStyle,width:number,height:number,pose:Pose,scene?:Scene) {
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
  // A vehicle has no arrow-to-dot correspondence. Change the draw range
  // at the crossover instead of deforming arbitrary geometry.
  const bead=options.art?+(road<10.5):drive?1-ease(clamp((road-8)/5,0,1)):1;
  const onRoad=drive&&bead<.5;
  const diameter=drive?Math.min(options.size,15):options.size;
  const round=options.art?bead:drive?ease(clamp((12-road)/4,0,1)):1;
  const size=(1-round)*Math.min(options.size,road)+round*diameter;
  const w=Math.max((options.art?3.25:2.46)*options.size,4.4*diameter);
  if(!(px>-w&&py>-w&&px<width+w&&py<height+w))return {onRoad};
  const crop=[2*px/width-1,1-2*py/height,w/width,w/height];
  const p=pitch*rad,vertical=Math.sin(p);
  const light=scene?.renderer.sceneLight,depth=scene?.renderer.sceneDepth;
  const yaw=bearing*rad,r=Math.cos(yaw),s=Math.sin(yaw);
  const a=heading*rad,cos=Math.cos(a),sin=Math.sin(a);
  const lift=options.art?1:1+.17*vertical*vertical;
  const uniforms={crop,night,bead,direction:options.showHeading,
    // Contact follows the street as the shape rounds into a position dot.
    // The host handles visibility of the solid at its geographic anchor.
    footprint:(1-bead)*Math.min(1,3.8/(size*mpp)),
    local:!!depth&&onRoad,
    shadow:!!light&&!!c&&c.mpp<5&&night<1&&bead<1,
    sun:light?.sun??[-.496,.387,.777] as Vec3,
    light:light?.matrix,
    tilt:[s,r,.57*p],heading:[cos,-sin,sin,cos],
    base:[x,y,z],baseDepth:0,eye:c?.eye as ArrayLike<number>,camera:c?.matrix as ArrayLike<number>,scale:[size*mpp,lift]};
  if(c){
    const mat=c.matrix;
    uniforms.baseDepth=.5+.5*(mat[2]*x+mat[6]*y+mat[10]*z+mat[14])/(c.focal*mpp);
  }else{
    // Beyond a surveyed region the host supplies a screen point. Orient
    // the same solid in an orthographic frame with its bearing and pitch.
    const v=Math.cos(p);
    const eye:Vec3=[-s*vertical,-r*vertical,v];
    const k=2*size/width,h=2*size/height;
    uniforms.base=[0,0,0];
    uniforms.eye=[eye[0]*20,eye[1]*20,eye[2]*20];
    uniforms.camera=[
      r*k,s*v*h,-eye[0]*.5,0, -s*k,r*v*h,-eye[1]*.5,0,
      0,vertical*h,-eye[2]*.5,0, crop[0],crop[1],0,1
    ];
    uniforms.scale=[1,lift];
  }
  return {onRoad,crop,uniforms,depth,shade:light?.shadow};
}
