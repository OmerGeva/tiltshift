# City trees

![The same trees in Jersey City, before and after](trees.webp)

## What the map knows

The existing tiles supply positions, heights, rotations, ground elevations and, when available, broad families. The renderer keeps all seven floats per instance. It replaces the variation key with a profile once, when a tile is uploaded. Profiles are deterministic illustrations. An individual tree's species cannot be inferred from its height or a crown peak.

[species.ts](../../src/gl/species.ts) lists the first 50 profiles by frequency in [McCoy et al.'s 63 US city inventories](https://elifesciences.org/articles/77891). To reproduce the order, combine the 63 city files with `_Final_` in their names from the [archived data](https://doi.org/10.5061/dryad.2jm63xsrf). Count each exact `scientific_name` containing a space once per row, excluding genus-only and missing entries. Sort by descending count. These 50 account for 3,162,919 of 5,660,237 records. Large inventories have more weight. This measures urban plantings in the sample, with no claim about nationwide forest abundance. No inventory is shipped to clients.

The additional profiles cover flowering cherry, willow, columnar poplar, dogwood and 13 trees for the Northeast. The family, city, height class and existing seed choose among suitable profiles. Bryant Park's plane trees and the National Mall's elms follow their landmark recipes.

The Hudson County [survey importer](../../compiler/hudson.py) records the heights of unclassified crown peaks. On the two detailed levels, a conservative window in the New York grid picks up those crowns west of the Hudson. A fixed one-in-eight seed rule puts evergreens into the existing conifer group when it is empty. This proportion is an artistic choice. The remaining crowns draw from regional broadleaves. The overview stays coarse. The New Jersey set draws on [Freehold Township](https://www.twp.freehold.nj.us/DocumentCenter/View/2867), the [D&R Canal Commission](https://nj.gov/dep/drcc/pdf/Native%20Vegetation%20Lists/DRCC%20Current%20Tree%20List%207-1-21.pdf), [Glen Rock](https://glenrocknj.net/media/attachments/2024/08/15/stac-recommended-trees-2024.pdf) and the [Pinelands Commission](https://nj.gov/pinelands/infor/educational/curriculum/pinecur/pnjp.htm). It includes native trees and planted ornamentals.

All shared profiles use [shades of green](foliage.webp), including those for flowering species. The tile data cannot establish that an individual tree is in bloom. A landmark can depict a specific flowering scene in its own model, as the [Tidal Basin Cherry Walk](../../cities/washington-dc/landmarks/tidal-basin/model.py) does.

## Shape and lighting

* [trees.ts](../../src/gl/trees.ts) builds each shared mesh once. Seven shallow, overlapping caps sit on separate branches of a broadleaf. Their centres stay in world space. Each cap faces the viewer or light and has a raised centre to ease intersections as the camera turns.
* A conifer has six staggered tiers of folded, double-sided boughs and one upright shoot. The centre vein sits above the outer edges. Joint height, taper and droop distinguish a high, open pitch pine from a full spruce. At a distance, four pointed tiers keep the silhouette. Palm fronds turn around the axis from stem to tip.
* [foliage.ts](../../src/gl/foliage.ts) holds five original brushes in one 128 × 128 R8 texture. A 16 × 32 pine fits in the space left by the curved palm frond. Tiny conifers and broadleaves share the two-triangle mesh. Space is transparent. The other characters encode a dark-to-light ramp. Five mip levels occupy 21,824 bytes before driver padding. No asset request or runtime drawing of leaf textures is needed.
* Width, lift, flare, branch rise, hue, value and brush occupy 5, 4, 4, 3, 4, 3 and 1 bits respectively. The sign identifies conifers in the two shared meshes. This signed integer fits exactly in a float. Both renderers use the same profiles, level thresholds and lighting. Foliage samples one blocker depth for a soft shadow. The shadow pass uses the branch or cap silhouette without sampling the brush.
* Both renderers group the camera-facing trees, then draw double-sided conifers, so changing detail needs no pipeline change. Each species reuses an existing draw group. A regional mix can activate the conifer group in a view that previously contained only broadleaves. Species selection adds no per-frame traversal, network service, tile data or extra render pass.

| Mesh | Previous vertices / triangles | New vertices / triangles |
| --- | ---: | ---: |
| Broadleaf, near | 319 / 370 | 154 / 191 |
| Broadleaf, middle | 94 / 88 | 55 / 48 |
| Broadleaf, far | 20 / 20 | 9 / 8 |
| Broadleaf, tiny | 4 / 2 | 4 / 2 |
| Broadleaf, shadow proxy | 11 / 10 | 11 / 10 |
| Conifer, near | 184 / 204 | 178 / 156 |
| Conifer, middle | 30 / 36 | 30 / 26 |
| Conifer, tiny | 30 / 36 | 4 / 2 |
| Conifer, shadow proxy | 30 / 36 | 11 / 10 |
| Palm, near | 78 / 30 | 54 / 30 |
| Palm, distant | 78 / 30 | 42 / 24 |

## Verify

Use the same tile release for both builds. Keep the reference SDK's built `dist` directory outside the new build. Regenerate WGSL from GLSL with `node scripts/wgsl.mjs` after changing the shader.

```sh
npm run build
node scripts/wgsl.mjs --check
node --test tests/render/*.test.mjs
OUT=frames.json node tests/render/trees.mjs /path/to/reference/dist
VIEW=1440,900,1 node tests/render/trees.mjs /path/to/reference/dist
SCENES=park,street,night node tests/render/compare.mjs /path/to/reference/dist dist
RENDERER=webgpu SCENES=park,street,night node tests/render/compare.mjs /path/to/reference/dist dist
```

The tree benchmark replays seven camera paths over resident tiles in one tab. It alternates which build runs first each lap. Both builds must draw the same number of trees at the same canvas size, with no increase in tree triangles for any sampled pose. It reports reference then candidate, including frame rate, 95th-percentile frame interval, frames over 25 ms, synchronous CPU submission time, and a separate median time per frame for 12-frame bursts followed by a GPU readback. The final row pools all frame intervals and averages the seven burst medians. Times are milliseconds. The readback measures available rendering headroom. It is outside the frame-rate samples.

Use `ONLY=jersey,river` for both New Jersey scales or `SIMULATOR_ID=<booted simulator UUID>` for Safari on an iOS simulator with Xcode installed. The default phone viewport is 390 × 844 at 3× on the host GPU. Compare the reference against itself to estimate noise. Check the idle frame intervals in the raw output if both builds miss refresh. Neither an emulated viewport nor Simulator measures a physical phone.
