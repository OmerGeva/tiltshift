// Upload the tiles of a building on its own lot, for a site of your own.
// Build them first with compiler/lot.py, then run:
//   node scripts/lot-upload.mjs FOLDER
// tiltshiftmaps.com gets its lots from a release, which does this by itself.
import {uploadLot} from './lots.mjs'

const [folder,...rest]=process.argv.slice(2)
if(!folder||rest.length)throw Error('Use node scripts/lot-upload.mjs FOLDER')
console.log('Tiles at '+await uploadLot(folder))
