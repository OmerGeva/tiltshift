---
name: boroughkit-model
description: Add or refine a building, landmark, park, bridge, sculpture, vehicle or animated map object in a BoroughKit city. Use for original model geometry, placement, lighting, source records, detail levels and visual checks. For edits to the streaming engine or worldwide style, use the SDK code directly.
---

# Build a BoroughKit object

Work from the root of a BoroughKit checkout. A contribution lives in **one folder** at `cities/<city>/landmarks/<id>/`. Give independent contributors separate checkouts or worktrees and nonoverlapping object IDs. If you have no assigned checkout, run `npm run work -- start object/CITY/ID TASK --install` at the root and move to the printed directory. See [parallel development](../../../docs/parallel.md). Find the existing folder before creating a new one. The name shown on the map is independent of the lowercase slug.

## Establish the site

Identify the city, longitude, latitude, street-facing direction and defining silhouette. For an actual structure, use reliable public records for dimensions and compare several angles. Separate measurements from estimates. Draw new geometry. Photos can inform the design without being included as textures or copied as assets. See [the object guide](../../../docs/objects.md) in the repo for materials, masks and the source format.

For a new object, run the following from the checkout. Use `--moving` only for a translating object. Supply longitude first.

```sh
npm run model -- new CITY ID "Display name" LONGITUDE LATITUDE
```

This creates a small example. Replace its geometry and describe what you actually used in `sources.json`. The MIT grant covers original work. Identify external terms separately. Keep proprietary, share-alike or uncertain geometry outside the first-party packs. Record the URL and purpose of each visual reference. Use only trusted model scripts. They execute Python locally.

## Model in metres

- Put `PLACE` and `build(m)` in `model.py`. +X east, +Y north, +Z up from local ground. `angle` turns the whole object counterclockwise in degrees. Individual box angles take radians.
- Compose the silhouette first. Build twice from the same recipe. Keep large forms in both, gate fine work with `if m.detail`. Favor repeated primitive dimensions, compact profiles, and shared edges. A single face should own each visible surface. Move the camera to detect shimmer.
- Fit masks tightly around duplicate survey geometry. Recheck from above for missing adjacent buildings, trees or roads. Choose a clear default camera in `view=[x,y,z,zoom,pitch,bearing]`.
- For movement, add ordered `motion=[[seconds,dx,dy,dz], ...]` on the object. At least two keys. Make the moving part its own object and keep wires, trees, point lights and draped faces on the stationary part. Use emissive surfaces on the traveler. Samples hold at the endpoints. Check both endpoints and the middle.
- Inspect nearby examples or `compiler/art.py` for the exact calls. Prefer an existing material over an engine edit. For a new city or a survey gap, document the coverage needed separately from the object.

## Validate in isolation

```sh
npm run model -- check CITY ID
npm run model -- shots CITY ID
npm run model -- preview CITY ID
```

`check` reports compressed bytes and triangles. `shots` uses the installed Playwright browser. Inspect the four PNGs in `.cache/models/CITY/ID/shots/`. The preview runs on its own loopback port. Rerun `check` and reload after changes. Check lit windows, nearby occlusion, placement, detail transitions and any motion. Stop the temporary server after use unless the user wants it left up.

On a task branch, run `npm run work -- check` before handoff. Deliver the object folder, source terms, known estimates, compressed sizes and evidence from the views you checked. Shared manifests, city-wide tiles, generated previews and downloaded references stay out of an object-only change. Integration rebuilds shared outputs separately. If the skill was installed globally, use `docs/objects.md` in the active checkout.
