import type {Camera} from '../camera';
import type {Geometry} from '../mesh';
import type {PageMask} from '../tiles/pages';
import type {MotionKey,Quality,Sun,Vec3} from '../types';

/** What selection, labels and picking need to know about an uploaded mesh. */
export interface Batch extends Pick<Geometry,'clusters'|'groundIndices'|'instances'|'labels'|'water'|'field'> {
  readonly id:number;
  readonly bytes:number;
  readonly count:number;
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
  night:number;
  time:number;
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
  upload(mesh:Geometry):Batch;
  render(frame:Frame):{drawCalls:number;triangles:number};
  destroy():void;
}
/** Blends the city image over the host's map. */
export interface Compositor {
  target(w:number,h:number):Output;
  draw(camera:Camera,opacity:number,ink?:unknown,depth?:unknown):void;
  destroy():void;
}
