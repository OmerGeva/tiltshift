# Frame time

Both renderers leave out what cannot be seen, and draw the rest as before.

* **Trees and street furniture** (`src/gl/grove.ts`): each tile keeps them in runs of 64 neighbours with a box. A run outside the view is skipped, and one inside at a single level of detail is copied whole. Only runs at an edge are looked at one by one. WebGPU makes the same selection in a compute shader.
* **[Tree crowns](trees.md)** use one set of instanced meshes for all cities. Broadleaf clusters and palm fronds face the camera. Folded conifer branches, reflections and the shadow pass keep both sides.
* **Water** (`src/gl/pools.ts`): records are kept in runs like the trees. A mirrored view leaves out tiles under the water or behind the glass. Lamps stay, as their light reaches past them.
* **Mirrored views** on WebGL use a shader specialized for day or night, as the main view does.
* **Static shadows** can retain the nearest depth at each sample as more models load. The shadow clock reports the indices of new batches only when the previous sequence survives in order under the same camera and light. A removal, movement or partial page mask needs a fresh pass. Run `node tests/render/shadows.mjs` to compare WebGL pixels against a full redraw, including after a removal.

## Measure

Build both checkouts against the same tiles. Run the comparisons from the newer checkout.

```sh
node tests/render/compare.mjs /path/to/before/dist dist
node tests/render/parity.mjs /path/to/before/dist dist
CHANNEL=chrome RENDERER=webgpu ROUNDS=4 CPU=1,4 OUT=/tmp/pan.json \
  node tests/render/cadence.mjs /path/to/before/dist dist
```

`compare.mjs` draws the same tiles from the same poses with both builds, in short turns, and waits for the GPU after each frame. `RENDERER=webgpu` picks the renderer, and `RENDERER=webgl2,webgpu` one for each build. Compare a build with itself first to see the noise. Phone sizes are emulated on the local GPU.

`parity.mjs` counts the pixels that differ. Both take `SCENES` and `SCREENS`. `node --test tests/render/*.test.mjs` checks the selection against the rule for a single tree or a single patch of water.

`cadence.mjs` runs a warm pan with normal repaints. It uses Chrome trace events to count unique presentation timestamps from the page process. Each move lasts 3.2 seconds. The first and last 100 ms are excluded. It alternates direction and build order. Use a multiple of four rounds to balance both.

* `fps` counts animation frame presentations per second. `completeFPS` separately counts complete compositor reports where available. A browser trace cannot verify physical scanout.
* `p95` is the 95th percentile gap in milliseconds and `late` counts gaps over 25 ms. `cpu` and `cpu95` measure median and 95th percentile time in the host map render call. These clocks can move independently, especially near the refresh limit.
* `OUT` saves per-run samples. `CPU=1,4` runs at native speed and with simulated 4× CPU slowdown. Try `SCREENS=phone` with `RENDERER=webgl2`, or `SCENES=midtownWide,grand,skyline,union,queens`. Chrome tracing has overhead. Its event names can change between releases.

The fixed-pose test freezes time, suspends automatic repaints during the measured burst and requires one nonempty submission per pose. It also reports the median and 95th percentile over all samples. Earlier versions could read counts from a later, cached draw while waiting for WebGPU.

## Results

Apple M3 Max, Chromium on Metal, December 2026. Mean over eight day and night scenes, before and after the change that added this page.

| | Frame | Script |
| --- | ---: | ---: |
| WebGL 2, 1440 × 900 at 2x | 1.08x | 1.27x |
| WebGL 2, emulated phone | 1.03x | 1.26x |
| WebGPU, 1440 × 900 at 2x | 1.02x | 1.12x |
| WebGPU, emulated phone | no change | no change |

Central Park on a WebGL 2 desktop gained the most, from 8.9 to 7.1 ms. A scene moves by up to 5% between runs of the same build, and small phone scenes by more. Most of what remains is triangles on the screen, and 1 to 3 ms that the host map, the resolve and the last pass take.

## Tried without success

Measured on an Apple M3 Max: occlusion culling, joining more draw ranges, drawing near tiles first, ordering vertices by first use, and a shader without `discard` earned nothing. Culling city tiles made walls vanish, as their winding varies. Limiting the mirror to the part of the screen with water gained 1%, and pools outside it lost their reflection. Half the resolution in motion earned under 20% on a desktop, where triangles are the limit.
