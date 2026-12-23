import type {Vec3} from '../types';

export function rgb(color:string):Vec3 {
  if(typeof color!=='string'||!/^#([\da-f]{3}|[\da-f]{6})$/i.test(color))
    throw RangeError('Expected a color like #ffbc24');
  const value=parseInt(color.length===4?color.slice(1).replace(/./g,'$&$&'):color.slice(1),16);
  return [(value>>16)/255,((value>>8)&255)/255,(value&255)/255];
}
