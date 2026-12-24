import {lotRegion} from '../../src/lot.ts'
import jacksonHole from '../../examples/jackson-hole/cities/jackson-hole/landmarks/tram-base/lot.json'
import somerset from '../../examples/somerset/cities/somerset/landmarks/colonial/lot.json'

// Buildings on their own lots outside the city packs. `npm run model --
// check` writes each lot.json from its recipe. The address holds its tiles.
export const homes=()=>[
  lotRegion(somerset,'https://tiles.tiltshiftmaps.com/examples/56fc24ab/'),
  lotRegion(jacksonHole,'https://tiles.tiltshiftmaps.com/examples/e1bab59c/')
]
