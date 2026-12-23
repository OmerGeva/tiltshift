import {toGeo,toLocal} from '../camera';
import {rgb} from '../gl/color';
import type {Stream} from '../stream';
import type {Batch} from '../gl/scene';
import {inside} from '../visibility';
import type {CityManifest,Landmark,LngLat,Point} from '../types';
import {range,type AreaOptions,type Overlay} from './ground';

/** A hit on the current city. Only catalog landmarks have persistent IDs.
 * Keep this object to select an ordinary building while navigating. */
export interface Building {
  city:string;
  center:LngLat;
  /** Approximate roof height above the local ground, in metres. */
  height:number;
  id?:string;
  name?:string;
  /** @internal Distinguish coincident survey anchors. */
  seed?:number;
}
export type BuildingTarget=string|Building;
export interface HighlightOptions {
  /** Opaque #rgb or #rrggbb. Default #ff6038. */
  color?:string;
  /** How strongly to tint the original material. Default 0.82. */
  opacity?:number;
}
export type Highlight=Overlay<HighlightOptions>;

export function landmarkBuilding(city:CityManifest,m:Landmark):Building {
  return {city:city.id,id:m.id,name:m.name,center:toGeo(city,[m.position[0],m.position[1]]),height:m.height};
}

function ink({color='#ff6038',opacity=.82}:HighlightOptions){
  const [r,g,b]=rgb(color);
  range(opacity,0,1,'Highlight opacity');
  const bytes=Uint8Array.of(Math.round(r*255),Math.round(g*255),Math.round(b*255),Math.round(opacity*255));
  return new Uint32Array(bytes.buffer)[0];
}
type Zone={polygon:GeoJSON.Polygon;paint:number};
type Selection={target:BuildingTarget;paint:number};
type Local={minX:number;minY:number;maxX:number;maxY:number;rings:Point[][];paint:number};
function project(city:CityManifest,{polygon,paint}:Zone):Local {
  let minX=Infinity,minY=Infinity,maxX=-Infinity,maxY=-Infinity;
  const rings=polygon.coordinates.map(ring=>ring.map(p=>{
    const [x,y]=toLocal(city,[p[0],p[1]]);
    minX=Math.min(minX,x);minY=Math.min(minY,y);maxX=Math.max(maxX,x);maxY=Math.max(maxY,y);
    return [x,y] as Point;
  }));
  return {minX,minY,maxX,maxY,rings,paint};
}

/** A single color per building, with individual selections above districts.
 * Work is per changed selection or incoming mesh, never per camera move. */
export class BuildingPaint {
  private selections=new Set<Selection>();
  private zones=new Map<object,Zone>();
  private version=0;
  private local?:ReturnType<BuildingPaint['resolve']>;
  private applied=new WeakMap<Batch,number>();
  constructor(private invalidate:()=>void){}
  private change(){this.local=undefined;this.version++;this.invalidate();}
  select(target:BuildingTarget,options:HighlightOptions):Highlight {
    let style={...options};
    const selection={target,paint:ink(style)};
    this.selections.add(selection);this.change();
    return {
      update:patch=>{
        if(!this.selections.has(selection))return;
        const next={...style,...patch};
        selection.paint=ink(next);style=next;this.change();
      },
      remove:()=>{if(this.selections.delete(selection))this.change();}
    };
  }
  zone(key:object,polygon?:GeoJSON.Polygon,style?:AreaOptions){
    if(polygon&&style?.buildingOpacity)
      this.zones.set(key,{polygon,paint:ink({color:style.color??'#008d87',opacity:style.buildingOpacity})});
    else if(!this.zones.delete(key))return;
    this.change();
  }
  private resolve(city:CityManifest){
    const models=new Map<string,number>();
    const structures:{x:number;y:number;seed?:number;paint:number}[]=[];
    for(const {target,paint} of this.selections){
      if(typeof target==='string')models.set(target,paint);
      else if(target.city===city.id){
        if(target.id)models.set(target.id,paint);
        else {
          const [x,y]=toLocal(city,target.center);
          structures.push({x,y,seed:target.seed,paint});
        }
      }
    }
    const areas=Array.from(this.zones.values(),zone=>project(city,zone));
    function district(x:number,y:number){
      for(let i=areas.length-1;i>=0;i--){
        const {minX,minY,maxX,maxY,rings,paint}=areas[i];
        if(x>=minX&&x<=maxX&&y>=minY&&y<=maxY&&inside(x,y,rings[0])&&
          !rings.some((ring,k)=>k>0&&inside(x,y,ring)))return paint;
      }
      return 0;
    }
    if(areas.length)for(const m of city.landmarks){
      if(!models.has(m.id))models.set(m.id,district(m.position[0],m.position[1]));
    }
    return {city,models,structures,areas,district};
  }
  apply(stream:Stream,batches:Batch[]){
    if(!this.version)return 0;
    const {city}=stream;
    if(this.local?.city!==city)this.local=this.resolve(city);
    const {models,structures,areas,district}=this.local;
    for(const batch of batches){
      const spans=batch.field?.spans;
      if(!batch.landmark&&!spans)continue;
      const previous=this.applied.get(batch);
      if(previous===this.version)continue;
      let colors:Uint32Array<ArrayBuffer>|undefined;
      if(batch.landmark){
        const paint=models.get(batch.landmark);
        if(paint)colors=new Uint32Array(batch.vertexCount).fill(paint);
      }else if(spans&&(structures.length||areas.length)){
        for(let i=0;i<spans.length;i+=6){
          const x=spans[i],y=spans[i+1];
          // Adjacent detail levels independently quantize the same anchor.
          let paint=district(x,y);
          for(const s of structures)if((s.seed===undefined||s.seed===spans[i+2])&&
            Math.abs(s.x-x)<.2&&Math.abs(s.y-y)<.2)paint=s.paint;
          if(!paint)continue;
          colors??=new Uint32Array(batch.vertexCount);
          colors.fill(paint,spans[i+4],spans[i+5]);
        }
      }
      stream.tint(batch,colors&&new Uint8Array(colors.buffer));
      this.applied.set(batch,this.version);
    }
    return this.version;
  }
  clear(){this.selections.clear();this.zones.clear();this.local=undefined;}
}
