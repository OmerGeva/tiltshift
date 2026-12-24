import type {Map as Host,Marker} from 'maplibre-gl';
import type {Batch} from './gl/scene';
import {Camera,toLocal} from './camera';
import {groundAt} from './terrain';
import type {LngLat,Point,Vec3} from './types';
import {hit} from './visibility';

/** Altitude relative to the ground. Set occlude=false for a persistent pin. */
export interface AnchorOptions {altitude?:number;occlude?:boolean}
interface Entry {
  marker:Marker;
  options:AnchorOptions;
  translate:string;
  visibility:string;
  observer:MutationObserver;
}

export function behind(camera:Camera,visible:Batch[],point:LngLat,altitude=0){
  const [x,y]=toLocal(camera.city,point);
  const terrain=camera.city.relief;
  const end:Vec3=[x,y,groundAt(terrain,x,y)+altitude+.65];
  const scale=camera.framing?.scale??[1,1];
  const eye:Vec3=[camera.target[0]+(camera.eye[0]-camera.target[0])/scale[0],
    camera.target[1]+(camera.eye[1]-camera.target[1])/scale[1],camera.eye[2]];
  // A coarse height grid rejects entire blocks before ray marching.
  if(visible.some(b=>b.field&&hit(b.field,eye,end,.65,b.offset)<.9995))return true;
  if(terrain&&camera.view.pitch>25){
    for(let d=.018;d<.99;d*=1.61){
      if(groundAt(terrain,x+d*(eye[0]-x),y+d*(eye[1]-y))>end[2]+d*(eye[2]-end[2])+.55)return true;
    }
  }
  return false;
}

export class Anchors {
  private entries=new Set<Entry>();
  constructor(private map:Host){}
  add(marker:Marker,options:AnchorOptions={}) {
    const el=marker.getElement();
    const {translate,visibility}=el.style;
    let transform=el.style.transform;
    const observer=new MutationObserver(()=>{
      if(el.style.transform!==transform){
        transform=el.style.transform;
        if(!this.map.isMoving())this.map.triggerRepaint();
      }
    });
    observer.observe(el,{attributes:true,attributeFilter:['style']});
    const entry={marker,options,translate,visibility,observer};
    this.entries.add(entry);
    this.map.triggerRepaint();
    return ()=>this.remove(entry);
  }
  private remove(e:Entry) {
    if(!this.entries.delete(e))return;
    e.observer.disconnect();
    const el=e.marker.getElement();
    el.style.translate=e.translate;el.style.visibility=e.visibility;
  }
  draw(c:Camera|undefined,visible:Batch[],inside:(p:LngLat)=>boolean) {
    for(const e of this.entries){
      const el=e.marker.getElement();
      if(!el.isConnected){this.remove(e);continue;}
      const ll=e.marker.getLngLat(),point=ll.wrap().toArray();
      const flat=this.map.project(ll);
      let hidden=false,delta:Point=[0,0];
      if(c&&inside(point)){
        const z=e.options.altitude??.18;
        const xy=toLocal(c.city,point);
        const p=c.project(...xy,z);
        if(!p.every(Number.isFinite))hidden=true;
        else {
          delta=[p[0]-flat.x,p[1]-flat.y];
          if(e.options.occlude!==false&&p[0]>-80&&p[0]<c.width+80&&p[1]>-80&&p[1]<c.height+80)
            hidden=behind(c,visible,point,z);
        }
      } else if(e.options.occlude!==false&&this.map.getZoom()>=13.5&&this.map.getPitch()>10&&
        this.map.getLayer('bk-houses')&&this.map.getLayoutProperty('bk-houses','visibility')!=='none') {
        hidden=this.map.queryRenderedFeatures(flat,{
          layers:this.map.getLayersOrder().filter(id=>id.startsWith('bk-houses'))}).length>0;
      }
      const translate=delta[0]||delta[1]?delta[0].toFixed(2)+'px '+delta[1].toFixed(2)+'px':e.translate;
      const visibility=hidden?'hidden':e.visibility;
      if(el.style.translate!==translate)el.style.translate=translate;
      if(el.style.visibility!==visibility)el.style.visibility=visibility;
    }
  }
  destroy(){for(const e of this.entries)this.remove(e);}
}
