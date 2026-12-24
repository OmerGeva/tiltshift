import {lotRegion} from '../../src/lot.ts'
import somerset from '../../examples/somerset/cities/somerset/landmarks/colonial/lot.json'

// Buildings on their own lots outside the city packs. `npm run model --
// check` writes each lot.json from its recipe. The address holds its tiles.
export const homes=()=>[
  lotRegion(somerset,'https://tiles.tiltshiftmaps.com/examples/56fc24ab/')
]
