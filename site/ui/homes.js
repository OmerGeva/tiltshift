import {lotRegion} from '../../src/lot.ts'
import lots from './lots.json'

// Buildings on their own lots outside the city packs. A release writes
// lots.json, with the address of each one's tiles.
export const homes=()=>lots.map(({lot,tiles})=>lotRegion(lot,tiles))
