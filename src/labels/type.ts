import {clamp,ease,mix} from '../camera';

export const ramp=(lo:number,hi:number,value:number)=>ease(clamp((value-lo)/(hi-lo),0,1));

// Both renderers measure depth along the view axis, with the map center at 1.
export const labelDepthLimit=1.4;

// The local canvas and the world's symbols share the same ink and halos.
export const darkLabels=(night:number)=>night>.53;
export const labelInk={
  road:['#ffffff','#eef3ff'],roadHalo:['#445268cb','#101c37ea'],
  district:['#445371','#fff5e6'],park:['#1b693e','#acf5cf'],
  landmark:['#23344b','#fff5e6'],transit:['#124885','#b5deff'],halo:['#fffffff3','#101b37eb']
} as const;

function ordinal(_match:string,value:string) {
  const n=+value;
  const suffix=n%100>=11&&n%100<=13?'th':({1:'st',2:'nd',3:'rd'} as Record<number,string>)[n%10]||'th';
  return n+suffix;
}

const abbrev:Record<string,string>={
  Street:'St', Avenue:'Ave', Road:'Rd', Boulevard:'Blvd', Parkway:'Pkwy',
  Drive:'Dr', Highway:'Hwy', Place:'Pl', Terrace:'Ter', Court:'Ct', Lane:'Ln',
  West:'W', East:'E', North:'N', South:'S'
};
export function street(text:string,city:string) {
  if(!['new-york','boston','san-francisco'].includes(city))return text;
  const short=text.replace(/\b(Street|Avenue|Road|Boulevard|Parkway|Drive|Highway|Place|Terrace|Court|Lane)\b/g,s=>abbrev[s])
    .replace(/^(West|East|North|South) (?=\d)/,(_,d)=>abbrev[d]+' ');
  return short.replace(/\b(\d{1,3})(?:st|nd|rd|th)?\b(?= (?:St|Ave)\b)/g,ordinal);
}

export function roadStart(rank:number) {
  return rank>=178?12.68:rank>=150?13.36:15.61;
}

/** Type grows with the apparent zoom at its anchor, including depth at
 * high pitch. No threshold switches the point size or the font weight. */
export function roadType(rank:number,zoom:number) {
  const major=rank>=150;
  const start=roadStart(rank);
  const size=mix(major?11.5:11,major?17.4:16.5,ramp(13.8,20.2,zoom));
  return {size,opacity:ramp(start,start+1.02,zoom),repeat:mix(485,320,ramp(14,18,zoom))};
}

export function upright(angle:number,last?:number) {
  const pi=Math.PI;
  let a=Math.atan2(Math.sin(angle),Math.cos(angle));
  if(a>pi/2)a-=pi;
  if(a< -pi/2)a+=pi;
  // Prefer northward reading for vertical streets. Around the crossing,
  // hold the previous direction to avoid flips when a finger wobbles.
  if(Math.abs(a)>pi*.448){
    if((last===undefined || Math.abs(last)<1) ? a>0 : last*a<0)
      a+=a>0?-pi:pi;
  }
  return a;
}
export function face(role:number) {
  const weight=role===3?570:role===2?670:role===1?630:600;
  return weight+' 16px system-ui, -apple-system, "Helvetica Neue", Arial, sans-serif';
}
