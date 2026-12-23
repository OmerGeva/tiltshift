import {displacement} from '../camera';
import type {Batch} from '../gl/scene';
import type {MotionKey} from '../types';

/** Prepare each car once when the shared mesh arrives. Only the lead batch
 * owns GPU resources. Each draw has its own path and writable pose. */
export function trailingCars(lead:Batch,[count,interval]:[number,number]):Batch[]{
  const path=lead.motion!;
  const period=path[path.length-1][0];
  const cars:Batch[]=[];
  if(!Number.isInteger(count)||count>16||!(interval>0&&interval*(count-1)<period))return cars;
  for(let i=1;i<count;i++){
    const lag=i*interval;
    const start=displacement(path,period-lag);
    const motion:MotionKey[]=[];
    for(const [t,x,y,z] of path){
      if(t===period)break;
      const at=(t+lag)%period;
      if(at>0)motion.push([at,x,y,z]);
    }
    motion.sort((a,b)=>a[0]-b[0]);
    motion.unshift([0,...start]);
    motion.push([period,...start]);
    const car:Batch=Object.create(lead);
    car.motion=motion;
    car.offset=start;
    cars.push(car);
  }
  return cars;
}
