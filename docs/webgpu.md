# WebGPU

WebGL 2 is the default. The WebGPU renderer is experimental and optional. It draws the city and the host map on one GPU device.

```js
const map = await createMap({container: 'map', renderer: 'webgpu'})
map.tiltshift.backend // 'webgpu' or 'webgl2'
```

It needs the MapLibre build in [vendor/maplibre-webgpu](../vendor/maplibre-webgpu/README.md), since upstream has no WebGPU backend yet. Point the import map or bundler at `dist/maplibre-webgpu/maplibre-gl.mjs`. With the npm package, without a suitable GPU, when the shaders fail to load or compile and after a lost device the map uses WebGL 2.

A bundler needs an alias and the worker of the same build. With Vite:

```js
// vite.config.js
export default {resolve: {alias: [{find: /^maplibre-gl$/, replacement: 'tiltshift/maplibre-webgpu/maplibre-gl.mjs'}]}}

// Before the first map
import {setWorkerUrl} from 'maplibre-gl'
import worker from 'tiltshift/maplibre-webgpu/maplibre-gl-worker.mjs?worker&url'
setWorkerUrl(worker)
```

The CSS still comes from the `maplibre-gl` package.

Try it with `npm start` and `/world.html?renderer=webgpu`. The same parameter works on `/navigation.html` and `/speed.html`. The standalone scene (`TiltshiftMap`) has no WebGPU path.

## Structure

* `src/gl/scene.ts` has the interface that both renderers implement.
* `src/gpu` has the WebGPU renderer. It ships as `dist/webgpu.js`, which only a WebGPU map downloads.
* `src/gpu/shading.ts` is generated. Edit the GLSL in `src/gl` and run `node scripts/wgsl.mjs`. `npm test` fails while the two differ.
* `src/gpu/programs.ts` compiles variants for day, night and views without a mirror, in the background. The general pipeline draws until a variant is ready.
* Trees, street furniture and lights are selected in a compute shader (`src/gpu/crowd.ts`). Its limits match `src/gl/instances.ts`. Change both together.
* The position arrow and dot are in `src/gpu/pointer.ts`. `src/gl/pointer/pose.ts` works out their size, place and light for both renderers.

## Limits

The MapLibre build skips these with a console warning: terrain, hillshade, color relief, heatmaps, patterns, dashed gradients, layer opacity groups and blend modes, and debug views. It also skips a layer that needs more vertex buffers than the device allows, usually 8. Most data-driven paint properties take one each, so a dashed line can have about five. Tiltshift's own styles stay clear of all this. `getStats().triangles` leaves out instanced objects on WebGPU, because only the GPU knows their number.

`npm run test:webgpu` compares both renderers on the same views and on the drive, and then takes the GPU device away. It also covers host labels, a jump between cities, broken shaders and a crash of the GPU process. It needs a real GPU and a network connection. Other browser tests run on this renderer with `RENDERER=webgpu`, for example `RENDERER=webgpu node tests/drive.mjs`.
