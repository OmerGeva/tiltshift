# The first few seconds of a drive

The [Fifth Avenue example](http://localhost:4827/navigation.html?fixes=1&from=56&play) starts with the route, its current turn and a flat map. The first draw and the 3D map use the same [camera](../host/camera.md), insets, turn distance and route geometry. Rotate the phone while it loads and both use the new screen size. A retry keeps the starting position and theme. Motion begins after the handoff. With reduced motion enabled, press Play to begin.

## Where the map comes from

The example follows New York City street centerlines. At build time [drive-ground](../../scripts/drive-ground.mjs) extracts simple outlines, parks and streets from the existing [New York tiles](../../cities/new-york/source.json) and formats names with the SDK’s street label rules. See [sources](../sources.md) and [credits](../../NOTICE.md). The build compiles the camera and extract into the first HTML response so the route can appear before the map library or its stylesheet. The demo and its intermediate `dist/drive-route.js` stay outside the npm package. If the local tiles are absent the preview draws the route alone. The replay simulates fixes without requesting anyone’s location.

## Reproduce a cold start

Run one browser at a time, from the repository root.

```sh
npm run build
node tests/navigation/bench.mjs
BPS=187500 RTT=150 THEME=night node tests/navigation/bench.mjs
```

Chromium starts with its network cache disabled and a 390 × 765 CSS pixel viewport at 3× density. The first command after the build tests both themes at 4 Mbps and 80 ms latency. The second uses 1.5 Mbps and 150 ms. WebKit runs without throttling. The CPU and GPU belong to the machine running the test.

- `plan` and `ui` mark the first animation frames that see the street sketch and interactive 3D view, in milliseconds from navigation.
- `planBytes`, `firstBytes` and `fullBytes` sum same-origin Resource Timing transfers completed by each stage. The final sample follows 11 seconds of playback and waits for pending detail. Partially received responses are absent until they finish. `models` is the SDK’s landmark payload within that traffic. The arrow is drawn from geometry in the SDK.
- `movingFps`, `p95` and `max` describe the cadence of rendered position changes. The interval between changes includes stalls. The first second waiting for a second location is outside that window. `slip` measures the largest difference in CSS pixels between the model centre and the projected route fix.

Use `npm run test:camera` for simulated outages, rotation, recovery and road clearance. Check a real device before drawing conclusions about phone frame rates or battery life.
