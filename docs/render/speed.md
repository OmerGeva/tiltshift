# Frame time

Both renderers leave out what cannot be seen, and draw the rest as before.

* **Trees and street furniture** (`src/gl/grove.ts`): each tile keeps them in runs of 64 neighbours with a box. A run outside the view is skipped, and one inside at a single level of detail is copied whole. Only runs at an edge are looked at one by one. WebGPU makes the same selection in a compute shader.
* **Closed crowns**: the far side of a broad or conical tree is culled. A mirror turns triangles around, so it culls the other side. Palms, distant tree cards, poles, city tiles and landmark models are drawn from both sides, as they have open parts. Shadows are too.
* **Water** (`src/gl/pools.ts`): records are kept in runs like the trees. The mirrored view covers only the part of the screen with water at its level, and leaves out tiles under the water.
* **Mirrored views** on WebGL use a shader specialized for day or night, as the main view does.

## Measure

Build the version to compare with in another checkout, then:

```sh
node tests/render/compare.mjs /path/to/before/dist dist
node tests/render/parity.mjs /path/to/before/dist dist
```

`compare.mjs` draws the same tiles from the same poses with both builds, in short turns, and waits for the GPU after each frame. `RENDERER=webgpu` picks the renderer, and `RENDERER=webgl2,webgpu` one for each build. Compare a build with itself first to see the noise. Phone sizes are emulated on the local GPU.

`parity.mjs` counts the pixels that differ. Both take `SCENES` and `SCREENS`. `node --test tests/render/*.test.mjs` checks the selection against the rule for a single tree or a single patch of water.

## Tried without success

Measured on an Apple M3 Max: occlusion culling, joining more draw ranges, drawing near tiles first, ordering vertices by first use, and a shader without `discard` earned nothing. Culling city tiles made walls vanish, as their winding varies. Half the resolution in motion earned under 20% on a desktop, where triangles are the limit.
