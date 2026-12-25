import type {LabelOptions} from './labels/policy';
export type {LabelArea,LabelCategory,LabelNavigation,LabelOptions,LabelPoint} from './labels/policy';

/** Geographic coordinates are always longitude first, in degrees. */
export type LngLat = [longitude: number, latitude: number];
export type Point = [x: number, y: number];
export type Vec3 = [x: number, y: number, z: number];
/** Seconds and translation in metres along the east, north and up axes. */
export type MotionKey = [time: number, east: number, north: number, up: number];
/** Direction toward the key light. Both angles are in degrees. */
export type Sun = [bearing:number, elevation:number];
/** A photographic viewpoint. Coordinates are [longitude, latitude, height in metres].
 * Both heights are above local ground unless the city datum is requested. */
export interface Shot {
  eye: Vec3;
  target: Vec3;
  datum?: 'ground' | 'city';
  /** Vertical angle in degrees, from 4 to 110. Defaults to 35. */
  fieldOfView?: number;
  /** Atmospheric range in metres, from 100 to 30000. Longer views stream more tiles. */
  visibility?: number;
}
export interface Lighting {
  /** Clockwise from north, then degrees above the horizon. */
  sun?:Sun;
  /** Seconds used by ripples, fountains and other procedural materials. */
  time?:number;
  /** Blur strength at 1080p. Zero keeps all distances sharp. */
  aperture?:number;
  /** Focal distance as a multiple of camera-to-target distance. */
  focus?:number;
}
export type Theme = 'day' | 'night';
export type Quality = 'auto' | 'low' | 'high';
export interface View {
  center: LngLat;
  /** Web Mercator zoom convention with 512px tiles. */
  zoom: number;
  /** Clockwise degrees from north. */
  bearing: number;
  /** Degrees from overhead. */
  pitch: number;
  /** Camera target above the street, in metres. */
  altitude: number;
}
export interface Landmark extends View {
  id: string;
  name: string;
  group: string;
  position: Vec3;
  /** Optional time-keyed translation for a rigid model. */
  motion?: MotionKey[];
  /** Reuse one car mesh along a closed path at fixed time intervals. */
  consist?: [cars:number, intervalSeconds:number];
  radius: number;
  height: number;
  file: string;
  masks: Mask[];
  /** Optional ground selection polygon in city metres. */
  area?: Point[];
  /** Optional label anchor. The default is above the model origin. */
  anchor?: Vec3;
  /** Survey road segments whose decks are supplied by this model. */
  replaceWays?: number[];
  reflect?: [Point,Point][];
  /** Height range of the part of the facade which acts as a mirror. */
  reflectRange?: [number,number];
  frame?: number;
  overview?: string;
  detail?: number;
  /** A lower value is shown first in the sample explorer. */
  order?: number;
}
/** Lightweight cuts are applied by the worker to selected triangle materials. */
export const cutLayers = ['cut','road','shell','overpass','outline','rail','water','pier'] as const;
export type CutLayer = typeof cutLayers[number];
export interface Mask {
  ring: Point[];
  layers: ('building' | 'tree' | 'furniture' | CutLayer)[];
}
export interface CityManifest {
  /** Supplement a partial building survey with world footprints. */
  surveyContext?:boolean;
  version: number;
  /** Two bytes per finest tile, in row-major order. */
  ceilings?: string;
  /** Presence and terrain ceiling of optional street overlays. */
  pavement?: string;
  terrain?: string;
  /** Small permanent 3D underlay used during navigation. */
  overview?: string;
  relief?: import('./terrain').Relief;
  id: string;
  name: string;
  origin: LngLat;
  scale: Point;
  bounds: [number, number, number, number];
  home: View;
  landmarks: Landmark[];
  attribution: {name: string; href: string}[];
  /** Where a published release keeps the files it shares with older ones. */
  store?: import('./tiles/store').Store;
  /** @internal Ground of several lots in one scene, in place of tiles. */
  grounds?: {file:string; at:Point; level:number}[];
}
export interface Animation {
  /** Milliseconds. Zero jumps immediately. */
  duration?: number;
  /** Preserve motion even when the OS requests reduced motion. */
  essential?: boolean;
}
export interface Destination extends Partial<View> {
  /** Frame a landmark for the size of the container, before any camera overrides. */
  place?: string;
}
export interface MapOptions extends Destination {
  container: HTMLElement | string;
  /** Folder name inside the tile root. */
  city?: string;
  /** Base URL, e.g. "/tiles/". No service token is needed. */
  tiles?: string;
  /** As in loadCatalog, one-use readers for the manifest, terrain and
   * overview, keyed by absolute URL. Return undefined to use the network. */
  initialFiles?: Map<string,(signal:AbortSignal)=>Promise<Response|undefined>>;
  theme?: Theme;
  quality?: Quality;
  /** Time for a newly arrived tile to resolve in milliseconds. Default 190.
   * Set 0 for deterministic captures. Disabled with reduced motion and by default on high. */
  detailFade?:number;
  sun?: Sun;
  labels?: boolean;
  /** Placement and priorities for Tiltshift's 3D captions. */
  labelOptions?: LabelOptions;
  terrain?: boolean;
  /** Fetch measured sidewalk and lane markings at street scale. */
  streetDetail?: boolean;
  interactive?: boolean;
  /** Adjust pitch to the visible ground span while zooming. Enabled by default. */
  adaptivePitch?: boolean;
  /** Maximum render scale. Defaults to 2 on high-density screens. */
  pixelRatio?: number;
  /** Use a same-origin worker instead of a blob on strict CSP sites. */
  workerURL?: string | URL;
  /** Supply a custom accessible name for the interactive surface. */
  ariaLabel?: string;
}
export interface Stats {
  city: string;
  frames: number;
  activeTiles: number;
  /** Visible base tiles, excluding models and street overlays. */
  groundTiles: number;
  /** Whether the resident overview was needed to cover pending tiles. */
  overview:boolean;
  /** Regions of the current view waiting for a detailed or parent tile. */
  refining:number;
  triangles: number;
  drawCalls: number;
  /** Binary payloads read for this city, including any served by HTTP
   * cache. Excludes the SDK, manifests and the host's own map sources. */
  bytes: number;
  modelBytes:number;
  tileBytes:number;
  terrainBytes:number;
  /** Bytes retained for re-decoding on a return pan. */
  cacheBytes:number;
  cacheHits:number;
  pending: number;
  errors: number;
  residentBytes: number;
  renderScale: number;
}
export type Events = {
  load: CityManifest;
  move: View;
  moveend: View;
  theme: Theme;
  idle: Stats;
  error: Error;
  click: { point: Point; lngLat: LngLat; landmark?: Landmark };
};
