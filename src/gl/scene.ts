import type {Camera} from '../camera';
import type {Geometry} from '../mesh';
import type {Site} from '../neighbors';
import type {PageMask} from '../tiles/pages';
import type {Pose,Scene} from './pointer/pose';
import type {MotionKey,Quality,Sun,Vec3} from '../types';

/** What selection, labels and picking need to know about an uploaded mesh. */
export interface Batch extends Pick<Geometry,'clusters'|'groundIndices'|'labels'|'water'|'field'> {
  readonly id:number;
  readonly bytes:number;
  readonly count:number;
  readonly vertexCount:number;
  /** Optional RGBA8 stream. Unselected tiles never allocate it. */
  tint(data?:Uint8Array<ArrayBuffer>):void;
  cover?:PageMask;
  landmark?:string;
  motion?:MotionKey[];
  offset?:Vec3;
  destroy():void;
}
export interface Output {readonly w:number;readonly h:number}
export interface Frame {
  camera:Camera;
  batches:Batch[];
  /** A cold tile contains both streets and buildings. Show its surface first. */
  groundOnly?:boolean;
  /** Standalone lots leave gaps to the host map. */
  lots?:boolean;
  /** Invalidate a settled image when its material overrides change. */
  paintRevision?:number;
  /** Replace the projected land texture once, or clear it when changing city.
   * The caller closes the bitmap after render returns. */
  landCover?:ImageBitmap|null;
  night:number;
  time:number;
  /** Seconds on the independent clock for looping details. */
  ambientTime?:number;
  sun?:Sun;
  aperture:number;
  focus:number;
  output?:Output;
}
/** Draws the city into an image. One implementation per graphics API. */
export interface Engine {
  readonly quality:Quality;
  /** False while shaders compile in the background. */
  readonly ready?:boolean;
  readonly refining:boolean;
  readonly sceneDepth:unknown;
  /** The sun and its shadow map. Borrow them for the current frame only. */
  readonly sceneLight:{sun:Vec3;matrix:Float32Array;shadow:unknown};
  upload(mesh:Geometry):Batch;
  render(frame:Frame):{drawCalls:number;triangles:number};
  destroy():void;
}
/** The host's depth at z metres from the camera is the first value minus the
 * second over z. */
export type HostDepth=[number,number];
/** Blends the city image over the host's map. */
export interface Compositor {
  /** The lots in the scene. A city pack has none. */
  place(sites:Site[]):void;
  target(w:number,h:number):Output;
  ripple(canvas:HTMLCanvasElement,seconds:number,dx:number,dy:number,night:number):void;
  draw(camera:Camera,opacity:number,ink?:unknown,depth?:unknown,host?:HostDepth):void;
  destroy():void;
}
/** The solid that stands in for a marker, in a small image of its own. */
export interface PositionModel {
  /** Only a road-scale solid can be hidden behind local geometry. */
  readonly onRoad:boolean;
  prepare(width:number,height:number,pose:Pose,scene?:Scene):void;
  draw():void;
  destroy():void;
}

/** Ambient clips opt in by ID. Manual scene renders still use setTime. */
export function clipTime(frame:Frame, batch:Batch, keys:MotionKey[]) {
  if(frame.ambientTime===undefined||!batch.landmark?.startsWith('ambient-'))return frame.time;
  const duration=keys[keys.length-1][0];
  return duration>0?frame.ambientTime%duration:0;
}
