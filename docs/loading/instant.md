# The first view

`@tiltshift-maps/sdk/instant` exports a `createMap` with the same options and result as
`@tiltshift-maps/sdk`. It draws the city with Tiltshift's own renderer first, then
downloads MapLibre and hands over. The promise resolves after the handover.

```js
import {createMap} from '@tiltshift-maps/sdk/instant'
const map=await createMap({container:'map',city:'new-york',
  onFirstView(view){
    spinner.remove()
    if(view)zoomIn.onclick=()=>view.zoomBy(1)
  }})
zoomIn.onclick=()=>map.zoomIn()
```

- **One download of each file.** Both renderers share the city manifest, the
  elevations, the overview and every compressed tile. Each decodes its own copy.
- **Land color in two sizes.** On a large screen the preview uses the small image
  where that is less than half of the transfer, as in New York and Austin. The
  full map starts with it, too, and then downloads the full size. Phones, stills
  and maps without a preview make one request, as before.
- **WebGPU next to MapLibre.** Where the map will use WebGPU, its renderer
  starts downloading together with the host and not after it.
- **A handover that nobody has to wait for.** MapLibre follows the preview in
  the gaps between touches. It takes over at rest with a short fade. If the
  city still glides, the next touch goes straight to MapLibre. It never
  replaces the image under a finger.
- **A slow link.** If no tile has arrived after five seconds, MapLibre starts
  next to the preview and shares its downloads.
- **No preview** below zoom 12, for a custom `style`, or any host
  option the preview does not know. The view must fit inside the survey.
  A steep named shot with its own camera can let the houses in the top
  quarter of the screen wait for world tiles. It then hands over once they
  arrive, or after 2.5 seconds. Other views near the boundary start with
  `@tiltshift-maps/sdk`.
  So does a preview that fails.
  `onFirstView` then runs without a controller right before the promise resolves.
- **Cost.** There are two graphics contexts until the handover, and the complete
  MapLibre map is ready somewhat later than without a preview on a quick link.
  Location and custom host controls wait for the returned map.

When a preview is available the callback receives a temporary controller. It can read the camera
with `getView()`, follow it with `onMove(fn)`, change zoom with `zoomBy(delta)`,
reset north, change the theme or labels and fly to another landmark in the
same city with `show(id)`. Use `resetNorth()`, `setTheme('night')` and
`setLabels(false)` the same way as in the explorer. Rebind controls to the
returned map when the promise resolves. Use the returned map for navigation
layers, sources, cross-city trips and location requests.

## Loading the opening scene

The explorer starts its catalog, entry modules and the files for the
default camera together. The build uses the scene camera to estimate which
blocks cover the most screen space. Once the first block arrives, the renderer
gives adjacent streets up to 200 ms to join it. It can draw land, rivers,
roads and street lighting while the landmark is still downloading. Terrain
and buildings share a mesh, so the first pass skips the building materials.
On the next frame, available buildings start fading in. Neighbouring tiles,
pavement markings and vegetation continue loading independently. The
preview and host share the vegetation download.

Near a survey edge the stock street map stays visible while the city fills in.
The extra zoom-13 building grid waits for the first streets and rivers. Run
`node tests/loading/ground-first.mjs` to check the rendered colors and drawing
order, including a stalled vegetation download.

For large surveys the build writes pairs of compressed elevation grids into
`dist/start/`. There is a window for the home scene, up to twelve more for
districts with three or more landmarks and a wider fallback for shared links.
A map downloads at most one pair. The first has local heights. The second
has the remaining samples. The build drops pairs that would add more than
4% to the survey transfer size. Both use the existing file format.
The worker holds only jobs that
touch an unknown height, then retries those jobs from memory. The full map
starts with the original elevations. A missing, damaged or stalled part
falls back to the ordinary city file.

To use these optional files in another app, serve `dist/start/` at `/start/`
from the **same build as the city data**. Include the contents of
`dist/start/windows.json` as the `terrainWindows` option at build time.
If the files are elsewhere, adjust the `core` and `rest` URLs. Omit the
option for independent tile releases or a custom decoder. Ordinary openings
and the npm package do not require generated grids.

The local server uses precompressed Brotli for common text files and gzip
as a fallback. For a static host enable Brotli or gzip for HTML, JavaScript,
CSS and JSON. Leave the binary packs alone. The hashed elevation files can
be cached immutably. Keep unversioned manifests and models revalidatable.

## Reproduce the cold start

Run `npm run build` and `node tests/web/cold.mjs`. Chromium uses a new
browser context per view, disables its HTTP cache and shares 1.5 Mbps
across requests with 150 ms latency. Use `BPS=62500 RTT=300` for 500 kbps.
Set `ORIGIN` to a second checkout's preview URL for comparison. WebKit
runs with the network you supply.

Times are milliseconds from navigation. `first` is the first frame with a
draggable preview or visible host ground. `model` is the end of the selected
model download. `host` records when the full map API becomes available.
`idle` requires ground with no queued local refinement. The byte fields
sum completed encoded response bodies and exclude partial transfers.
`map.tiltshift.getStats()` counts logical binary data across the handover,
including bytes served out of HTTP cache. These answer different questions.

`node tests/web/opening.mjs` exercises early controls, delayed models and
a trip across a partial grid. `node tests/web/startup.mjs` counts requests
at the server, including a world-only camera and a retry. Switching cities
before the renderer arrives cancels outstanding hints for the previous city
and reuses the catalog.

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
