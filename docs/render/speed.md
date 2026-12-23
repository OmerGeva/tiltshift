# Frame time

Both renderers leave out what cannot be seen, and draw the rest as before.

* **Trees and street furniture** (`src/gl/grove.ts`): each tile keeps them in runs of 64 neighbours with a box. A run outside the view is skipped, and one inside at a single level of detail is copied whole. Only runs at an edge are looked at one by one. WebGPU makes the same selection in a compute shader.
* **Closed crowns**: the far side of a conical tree, or of a broad one past the first level of detail, is culled in the main view. Everything else is drawn from both sides, as it has open parts. That includes trees in a mirror, which the water cuts open, and shadows.
* **Water** (`src/gl/pools.ts`): records are kept in runs like the trees. A mirrored view leaves out tiles under the water or behind the glass. Lamps stay, as their light reaches past them.
* **Mirrored views** on WebGL use a shader specialized for day or night, as the main view does.

## Measure

Build the version to compare with in another checkout, then:

```sh
node tests/render/compare.mjs /path/to/before/dist dist
node tests/render/parity.mjs /path/to/before/dist dist
```

`compare.mjs` draws the same tiles from the same poses with both builds, in short turns, and waits for the GPU after each frame. `RENDERER=webgpu` picks the renderer, and `RENDERER=webgl2,webgpu` one for each build. Compare a build with itself first to see the noise. Phone sizes are emulated on the local GPU.

`parity.mjs` counts the pixels that differ. Both take `SCENES` and `SCREENS`. `node --test tests/render/*.test.mjs` checks the selection against the rule for a single tree or a single patch of water.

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
