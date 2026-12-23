# The first view

`boroughkit/instant` exports a `createMap` with the same options and result as
`boroughkit/map`. It draws the city with BoroughKit's own renderer first, then
downloads MapLibre and hands over. The promise resolves after the handover.

```js
import {createMap} from 'boroughkit/instant'
const map=await createMap({container:'map',city:'new-york',
  onFirstView(){spinner.remove()}}) // draggable from here on
```

- **One download of each file.** Both renderers share the city manifest, the
  elevations, the overview and every compressed tile. Each decodes its own copy.
- **A handover that nobody has to wait for.** MapLibre follows the preview in
  the gaps between touches. It takes over at rest with a short fade. If the
  city still glides, the next touch goes straight to MapLibre. It never
  replaces the image under a finger.
- **A slow link.** If no tile has arrived after five seconds, MapLibre starts
  next to the preview and shares its downloads.
- **No preview** for a view near the edge of a city or below zoom 12, a custom
  `style`, WebGPU, or any host option the preview does not know. These start
  exactly like `boroughkit/map`. So does a preview that fails.
  `onFirstView` then runs right before the promise resolves.
- **Cost.** There are two WebGL contexts until the handover, and the complete
  MapLibre map is ready somewhat later than without a preview on a quick link.
  Controls that need the returned map have to wait for it. The explorer repeats
  the buttons that were pressed early.

`/world.html?instant` compares the two paths. `node tests/world/instant.mjs`
and `handover.mjs` next to it cover the handover.

## Cheaper frames in a drag

- The search for street and place names spreads over several frames while the
  map moves. The current names follow the camera in every frame. The first frame
  at rest, or a finger that holds still for 100 ms, runs the complete search.
- WebGL compiles a second city shader for full day or full night, 1.5 s after
  the first frame that could use it. Tiles that are partly replaced, mirrors,
  free cameras and the change of light keep the general shader.
  `node tests/world/phases.mjs` compares the images.
