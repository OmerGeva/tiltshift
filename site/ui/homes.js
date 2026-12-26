import {lotRegion} from '../../src/lot.ts'
import lots from './lots.json'

// Buildings on their own lots outside the city packs. A release writes
// lots.json, with the address of each one's tiles.
const regions=items=>items.map(({lot,tiles})=>lotRegion(lot,tiles))

export const homes=()=>regions(lots)

// The release already serves this file next to the map. Keep the static
// import for build tools out of the explorer's critical path.
export async function loadHomes(priority='auto'){
  for(let attempt=0;attempt<2;attempt++){
    try{
      const r=await fetch('./ui/lots.json',{priority,signal:AbortSignal.timeout(10000)})
      if(!r.ok)throw Error('Building directory returned '+r.status)
      return regions(await r.json())
    }catch(error){
      if(attempt)console.warn('Unable to load standalone buildings.',error)
    }
  }
}
