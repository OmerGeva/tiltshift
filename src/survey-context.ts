import type {CityManifest} from './types';
import {unpackTile} from './wire';

type Survey = Pick<CityManifest,'bounds'|'attribution'|'surveyContext'>;

/** Older stadium and campus packs used this fixed survey frame and credited
 * only the elevation provider and Census road grid. New packs can opt in
 * explicitly, or opt out once a complete building survey replaces the infill. */
export function usesSurveyInfill(city?:Survey){
  if(!city)return false;
  if(city.surveyContext!==undefined)return city.surveyContext;
  if(!city.bounds || !city.attribution)return false;
  const [w,s,e,n]=city.bounds;
  const sources=city.attribution.map(a=>a.name);
  return w===-1024&&s===-1024&&e===1024&&n===1024&&sources.length===2&&sources.includes('U.S. Census Bureau')&&
    (sources.includes('USGS 3DEP')||sources.includes('SEWRPC · Ayres Associates via NOAA'));
}

/** Remove only the first lawn command when its four corners exactly cover
 * the tile clipped to the survey extent. Real park and lawn polygons stay. */
export function withoutSurveyLawn(input:ArrayBuffer,bounds:CityManifest['bounds']){
  const raw=unpackTile(input);
  if(raw.byteLength<31)return raw;
  const v=new DataView(raw);
  if(v.getUint32(0)!==0x424b3031||v.getUint8(9)!==1||v.getUint8(10)!==5||
    v.getUint16(11,true)!==1||v.getUint16(13,true)!==4)return raw;
  const level=v.getUint8(4),size=[8192,2048,1024,512][level],unit=[1,4,8,16][level];
  if(!size)return raw;
  const x=v.getInt16(5,true)*size,y=v.getInt16(7,true)*size;
  const west=Math.max(x,bounds[0]),east=Math.min(x+size,bounds[2]);
  const south=Math.max(y,bounds[1]),north=Math.min(y+size,bounds[3]);
  const corners=new Set([`${west}/${south}`,`${east}/${south}`,`${east}/${north}`,`${west}/${north}`]);
  for(let i=15;i<31;i+=4){
    const u=x+size/2+v.getInt16(i,true)/unit,w=y+size/2+v.getInt16(i+2,true)/unit;
    if(!corners.delete(`${u}/${w}`))return raw;
  }
  const result=new Uint8Array(raw.byteLength-22);
  result.set(new Uint8Array(raw,0,9));
  result.set(new Uint8Array(raw,31),9);
  return result.buffer;
}
