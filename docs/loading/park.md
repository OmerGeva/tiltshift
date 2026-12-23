# Central Park motion checks

Run from the repository root after `npm run build`. Use one browser at a time on the same machine for comparisons.

```sh
node tests/loading/held.mjs
node tests/loading/park.mjs
CPU=4 node tests/loading/park.mjs
THEME=night BPS=100000 RTT=220 node tests/loading/park.mjs
BPS=187500 RTT=150 npm run test:mobile
BPS=187500 RTT=150 node tests/sweep.mjs
node tests/world/edge.mjs
BROWSER=webkit node tests/world/edge.mjs
node tests/web/startup.mjs
BROWSER=webkit node tests/web/startup.mjs
```

The touch replay starts on the first local ground frame near Bethesda Terrace, while data is still arriving. It pinches out, pans north, zooms into the upper park and returns south. Chromium emulates touch input and a cold cache. The default connection is 187,500 bytes per second (1.5 Mbps) with 150 ms of added latency. Use `OUT=path.json` to save frames and requests, or `VIEW=440,956,3` for a larger viewport.

- `CPU=4` asks Chromium to slow its main thread by a factor of four. It is useful for finding expensive label and layout work. It does not simulate an iPhone GPU.
- Compare the 95th percentile and longest gaps between rendered updates during continuous touches. The test excludes intentional pauses between gestures. Input timing ends at the map render event, before display scanout.
- Divide `centerDetail` by `frames` for the share of moving frames with a local tile under the camera target. This includes the broad 8 km tile. `centerDistrictOrBetter` counts 2 km, 1 km and street tiles. The citywide overview alone counts toward neither.
- `tileAndModelBytes` measures data reported by Chromium for tile and model responses, including canceled responses. It excludes the SDK, terrain, overview and world map. `settle` is the remaining time to local idle after the last move.
- The held pinch must refine before the fingers lift. The scripted flight in `test:mobile` counts world requests. The standalone sweep checks 171 ground points per frame, skipping points outside the survey. The edge test uses a stub tile service to isolate entry, delayed handoff and exit behavior.

The startup check counts what reaches the server for each city, including a free camera link that points outside the selected city. It also tests a failed early request and a city switch during an unfinished download. The explorer and field test start requests in [startup.js](../../site/ui/startup.js) and hand their response readers to `loadCatalog`. Each reader belongs to a single map startup. Using the SDK normally requires no preload code.

On a machine with a WebGPU adapter, use `RENDERER=webgpu node tests/loading/park.mjs` to check the optional backend. The replay checks which renderer actually ran.

For a real phone, open `/speed.html` in Safari, run the route in both themes, and try the same pinches in Explore. Record device, iOS version, connection and display refresh rate. Simulator and desktop timings cannot establish phone frame rate.
