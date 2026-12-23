import type {BuildingPaint} from './buildings';
import type {Map as Host,GeoJSONSource,ExpressionSpecification as Expr,LineLayerSpecification,FillLayerSpecification} from 'maplibre-gl';
import type {LngLat} from '../types';
import {rgb} from '../gl/color';

export type Path=readonly (readonly number[])[];
/** A single outer ring, or GeoJSON polygon coordinates (outer ring, then holes). */
export type Boundary=Path|readonly Path[];
export interface PolylineOptions {
  /** One hex color, or evenly spaced colors from start to finish. */
  color?:string|readonly string[];
  /** Stroke width in CSS pixels, excluding the casing. Default 6. */
  width?:number;
  opacity?:number;
  casingColor?:string;
  /** Casing on each side, in CSS pixels. Set 0 for none. */
  casingWidth?:number;
  /** Fraction of the distance to paint in color. Default 1. */
  progress?:number;
  /** Color ahead of progress. */
  remainingColor?:string;
}
export interface AreaOptions {
  /** Fill and default outline color. */
  color?:string;
  /** Fill opacity from 0 to 1. Default 0.18. */
  opacity?:number;
  /** Tint each building whose anchor lies inside the boundary. Default 0. */
  buildingOpacity?:number;
  outlineColor?:string;
  /** CSS pixels. Set 0 to remove the edge and halo. */
  outlineWidth?:number;
  outlineOpacity?:number;
}
export interface Overlay<T> {
  /** Change just the supplied properties. */
  update(options:T):void;
  /** Release owned resources. Repeated calls are safe. */
  remove():void;
}
export type Polyline=Overlay<PolylineOptions&{coordinates?:Path}>;
export type Area=Overlay<AreaOptions&{coordinates?:Boundary}>;

export function range(value:number,min:number,max:number,name:string){
  if(!Number.isFinite(value)||value<min||value>max)throw RangeError(name+' must be '+min+'..'+max);
  return value;
}
function color(value:string){rgb(value);return value;}
function path(input:Path,ring=false){
  if(!Array.isArray(input))throw RangeError('Expected an array of coordinates');
  const result:LngLat[]=[];
  for(const p of input){
    if(!Array.isArray(p))throw RangeError('Expected [longitude, latitude]');
    const lon=range(p[0],-180,180,'Longitude'),lat=range(p[1],-85.051129,85.051129,'Latitude');
    const last=result.at(-1);
    if(last?.[0]!==lon||last[1]!==lat)result.push([lon,lat]);
  }
  if(result.length<2)throw RangeError('A line needs two distinct points');
  if(ring){
    const [x,y]=result[0],last=result.at(-1)!;
    if(last[0]!==x||last[1]!==y)result.push([x,y]);
    if(result.length<4||!result.some(([u,v],i)=>i>0&&(u-x)*(result[i-1][1]-y)!==(v-y)*(result[i-1][0]-x)))
      throw RangeError('An area needs three non-collinear points');
  }
  return result;
}
function polygon(input:Boundary):GeoJSON.Polygon {
  if(!Array.isArray(input)||!input.length)throw RangeError('Expected an area boundary');
  const rings=Array.isArray(input[0]?.[0])?input as readonly Path[]:[input as Path];
  return {type:'Polygon',coordinates:rings.map(r=>path(r,true))};
}
type Layer=LineLayerSpecification|FillLayerSpecification;
type Geometry=GeoJSON.LineString|GeoJSON.Polygon;
type Drawing={geometry:Geometry;layers:Layer[]};
const line=(source:string,suffix:string,paint:LineLayerSpecification['paint']):LineLayerSpecification=>({
  id:source+suffix,type:'line',source,layout:{'line-cap':'round','line-join':'round'},paint
});

function route(source:string,options:PolylineOptions):Layer[] {
  const {width=6,opacity=1,progress=1,casingWidth=1.5,casingColor='#fff',remainingColor='#899bb5'}=options;
  range(width,.1,256,'Width');range(casingWidth,0,64,'Casing width');
  range(opacity,0,1,'Opacity');range(progress,0,1,'Progress');
  color(remainingColor);
  const colors=options.color??'#146eff';
  const stops=typeof colors==='string'?[colors]:colors;
  if(!Array.isArray(stops)||!stops.length)throw RangeError('Provide at least one line color');
  const ramp:Expr=['interpolate',['linear'],['line-progress']];
  stops.forEach((c,i)=>ramp.push(i/Math.max(1,stops.length-1),color(c)));
  // Keep one expression type so changing a solid to a gradient (or animating
  // a progress cut) only replaces paint. No tile rebuild or new GeoJSON.
  const full=stops.length>1?ramp:stops[0];
  const gradient:Expr=['case',['<',['line-progress'],progress],full,progress===1?stops.at(-1)!:remainingColor];
  return [
    line(source,'-casing',{'line-color':color(casingColor),'line-width':width+2*casingWidth,
      'line-opacity':casingWidth?opacity:0}),
    line(source,'-line',{'line-gradient':gradient,'line-width':width,'line-opacity':opacity})
  ];
}
function area(source:string,options:AreaOptions):Layer[]{
  const {color:fill='#008d87',opacity=.18,outlineColor=fill,outlineWidth=2,outlineOpacity=.82}=options;
  range(options.buildingOpacity??0,0,1,'Building opacity');
  range(opacity,0,1,'Opacity');range(outlineOpacity,0,1,'Outline opacity');range(outlineWidth,0,64,'Outline width');
  return [
    {id:source+'-fill',type:'fill',source,paint:{'fill-color':color(fill),'fill-opacity':opacity,'fill-antialias':false}},
    line(source,'-halo',{'line-color':color(outlineColor),'line-opacity':outlineOpacity*.37,
      'line-width':outlineWidth*4,'line-blur':outlineWidth*3}),
    line(source,'-line',{'line-color':outlineColor,'line-opacity':outlineOpacity,'line-width':outlineWidth})
  ];
}

/** All SDK drawings share the host's one drape pass, with areas below routes.
 * Keep ordinary MapLibre sources and layers so pan, zoom and pitch are native. */
export class GroundOverlays {
  private serial=0;
  private drawings=new Set<Drawing>();
  constructor(private map:Host,private prefix:string,private reorder:()=>void,private buildings:BuildingPaint){}
  get ids(){
    const all=[...this.drawings];
    return ['Polygon','LineString'].flatMap(type=>all.filter(d=>d.geometry.type===type).flatMap(d=>d.layers.map(l=>l.id)));
  }
  private name(){
    let id:string;
    do{id=this.prefix+'-overlay-'+ ++this.serial;}
    while(this.map.getSource(id)||['-fill','-halo','-line','-casing'].some(k=>this.map.getLayer(id+k)));
    return id;
  }
  private install({geometry,layers}:Drawing){
    const id=layers[0].source;
    if(!this.map.getSource(id))this.map.addSource(id,{type:'geojson',data:geometry,tolerance:0,lineMetrics:geometry.type==='LineString'});
    for(const layer of layers)if(!this.map.getLayer(layer.id))this.map.addLayer(layer);
  }
  restore(){for(const drawing of this.drawings)this.install(drawing);}
  private clear({layers}:Drawing){
    for(const {id} of layers)if(this.map.getLayer(id))this.map.removeLayer(id);
    const source=layers[0].source;
    if(this.map.getSource(source))this.map.removeSource(source);
  }
  destroy(){
    if(this.map.style)for(const d of this.drawings)this.clear(d);
    this.drawings.clear();
  }
  polyline(coordinates:Path,options:PolylineOptions):Polyline {
    return this.add(coordinates,options,points=>({type:'LineString',coordinates:path(points)}),route);
  }
  area(coordinates:Boundary,options:AreaOptions):Area {
    return this.add(coordinates,options,polygon,area,(key,shape,style)=>this.buildings.zone(key,shape,style));
  }
  private add<C,T extends object,G extends Geometry>(coordinates:C,options:T,shape:(coords:C)=>G,
    paint:(id:string,style:T)=>Layer[],zone?:(key:object,polygon?:G,style?:T)=>void){
    const id=this.name();
    let style={...options};
    const d={geometry:shape(coordinates),layers:paint(id,style)};
    this.drawings.add(d);
    try{this.install(d);this.reorder();}
    catch(error){this.drawings.delete(d);this.clear(d);throw error;}
    zone?.(d,d.geometry,style);
    return {
      update:(patch:T&{coordinates?:C})=>{
        if(!this.drawings.has(d))return;
        const {coordinates,...rest}=patch;
        const next={...style,...rest},layers=paint(id,next);
        if(coordinates!==undefined){
          d.geometry=shape(coordinates);
          this.map.getSource<GeoJSONSource>(id)?.setData(d.geometry);
        }
        layers.forEach(({id,paint},i)=>{
          const current=d.layers[i].paint as Record<string,unknown>;
          for(const [key,value] of Object.entries(paint!)){
            if(current[key]!==value)this.map.setPaintProperty(id,key as Parameters<Host['setPaintProperty']>[1],value);
          }
        });
        d.layers=layers;style=next;
        zone?.(d,d.geometry,style);
      },
      remove:()=>{
        if(!this.drawings.delete(d))return;
        zone?.(d);
        this.clear(d);this.reorder();
      }
    };
  }
}
