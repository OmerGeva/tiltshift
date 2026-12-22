import type {Quality} from './types';

/** Decide once per viewport, independently of a gesture or network state. */
export function compactView(quality:Quality,width:number,height:number) {
  return quality==='low'||(quality==='auto'&&(
    width*height<940000 || globalThis.matchMedia?.('(pointer: coarse)').matches===true
  ));
}

export function sceneScale(quality:Quality,width:number,height:number,ratio:number) {
  const pixels=width*height*ratio*ratio;
  const compact=compactView(quality,width,height);
  const budget=quality==='high'?Infinity:quality==='low'?560000:compact?830000:2100000;
  return Math.min(compact?1.5:ratio,ratio*Math.min(1,Math.sqrt(budget/Math.max(1,pixels))));
}
