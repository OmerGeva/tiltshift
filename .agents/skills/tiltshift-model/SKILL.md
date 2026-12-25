---
name: tiltshift-model
description: Add, refine or publish a building, landmark, park, bridge, sculpture, vehicle or animated map object in a Tiltshift city. Use for a new model from a name or address, original geometry, placement, lighting, animation, source.json and license review, detail levels, visual checks, uploading a finished model and putting it live on tiltshiftmaps.com and in the SDK. For edits to the streaming engine or worldwide style, use the SDK code directly.
---

# Build a Tiltshift object

Work from the root of a Tiltshift checkout. Aim for **one PR per landmark**. Inside a published pack, a contribution lives in **one folder** at `cities/<city>/landmarks/<id>/`. Give independent contributors separate checkouts or worktrees and nonoverlapping object IDs. For a standalone lot, use the [lot workflow](references/lot.md) from the start. For an in-pack model without an assigned checkout, run `npm run work -- start object/CITY/ID TASK --install` at the root and move to the printed directory. See [parallel development](../../../docs/parallel.md). Find the existing folder before creating a new one. The name shown on the map is independent of the lowercase slug.

A request for a new model means the whole job, through to the live site, unless the user asks to stop earlier. It covers the merge and the release, so do not ask again. Stop and ask only if a check fails in a way you cannot fix, the rights are unclear, or the work grew beyond the request.

1. **Model** · the sections below. Ends with one checked object folder and inspected light and dark views.
2. **Release** · `npm run release`. One command uploads the tiles, adds the model to [the buildings page](https://tiltshiftmaps.com/home/license/), merges the pull request, deploys the site and checks the live result. It should take under 3 minutes. **It makes the model public.**

For a PR-only request, stop after `npm run model -- pr`. Respect any requested approval before publishing screenshots or pushing. Without release access, stop there too. A maintainer reads the recipe and takes the PR live with the **Release to tiltshiftmaps.com** checkbox in its comments. See [release from GitHub](references/publish.md#from-github).

## Start in a sandbox or fresh clone

```sh
npm run setup
```

This installs everything and downloads the current tiles (about 214 MB). Run it in the background while you research the site. It needs Node 22.16 or later and Python 3.13 or `uv`.

Modelling and `npm run model -- pr --dry-run` need no key. To open a PR, sign in to GitHub with `gh` or `GH_TOKEN`. You need permission to push the model and `previews` branches to your origin and open or edit the PR. A full release also needs the following access.

- **GitHub:** `gh` signed in, or `GH_TOKEN`, with permission to push a branch and merge
- **Cloudflare:** `CLOUDFLARE_API_TOKEN`. See [the keys](references/publish.md#the-keys)

If Cloudflare access is missing, finish the model and open the PR. If GitHub access is missing, leave a local dry run and report the missing access. Never ask for a key in chat.

In a disposable clone, skip the worktree and use a plain branch named `ts/object/CITY/ID/model` for an in-pack object or `ts/integration/LOT` for a standalone lot. If the sandbox sets its own branch name, keep it and run `npm run work -- check object/CITY/ID` for an in-pack object or `npm run work -- check integration` for a lot. If it blocks the browser download, set `CHANNEL=chrome` to use an installed Chrome.

## Establish the site

Find the matching map pack and check its `cities/CITY/source.json` register before measuring. Jersey City, Williamsburg and Downtown Brooklyn share the New York metro pack (`new-york`). Identify longitude, latitude, frontage, height and silhouette. Compare several angles and separate measured dimensions from estimates. For existing work, trace the actual inputs including locations, parts, masks and movement paths. An old model with unknown sources needs fresh measurements or must stay out of the release.

**Top-down reference photos are required when available.** Before building or refining a real site, look for a clear overhead photograph. Start with the local government's aerial imagery or orthophoto archive. Check [licensing](references/licensing.md) and the publisher's terms before use. Open and inspect a permitted photo that shows the site in the period being modeled. A roof survey, lidar, an oblique photo or a top-down model render alone does not satisfy this step.

Compare the roof layout, setbacks, skylights, rooftop equipment and connections to nearby structures. Record the photo URL, provider, capture date if known, and specific observations in `source.json` as `kind: reference`, `terms: reference-only`. Never trace the photo, measure pixels or use it as a texture. Use approved survey data for dimensions and coordinates. If no usable, permitted overhead photo is available, note where you looked and why in `description`, identify any resulting estimates and continue with permitted evidence.

When replacing a generated building, look up its existing evidence with `npm run model -- lookup CITY TILE_X TILE_Y NUMBER`. Use the full-detail tile and its zero-based building command number. Confirm the footprint in the original dataset and cite each input in the new object's own record. A generated building can span several records. For Jersey City, distinguish classified USGS returns from 2014 estimates and check for newer construction. See [survey records](../../../docs/sources.md#generated-buildings). Do not edit the archives for an object-only change.

Before starting a new object, search `cities/*/landmarks` and `examples/*/cities/*/landmarks` for its name, address and neighbors. It may exist under another name or as part of a larger model. The site must be inside a published city pack, or stand on [its own lot](#a-building-on-its-own-lot). `new` rejects a place outside the city's frame. A whole neighborhood without ground detail needs a new pack first. That is separate work.

**Look again before you open the PR and before a release.** Others add models while you work. Run `git fetch`, then search `origin/main` for the same name, address and neighbors. If the object is already there, stop and ask whether to refine that one. Do not add a second model or replace the first without approval.

For a new object, run the following from the checkout. Use `--moving` only for a translating object. Supply longitude first.

```sh
npm run model -- new CITY ID "Display name" LONGITUDE LATITUDE
```

This creates a draft recipe and **one singular `source.json` beside it**. Use `--invented` solely for an entirely invented object with no external inputs. A moving part in another folder needs its own record.

### A campus, square or other group

Model a group as one object only when its buildings share grounds and read as one place, such as Harvard Yard. Give a building that people would search for by name its own object.

- List every building in the group and check each one against `origin/main`. Leave out any that has its own model, along with its mask. Keep the greens, walks and remaining buildings.
- Put one small mask on each building you replace, so that neighbors stay. Never cover the whole group with one mask.
- The [size targets](#validate-in-isolation) still apply to the whole group. Simplify the plain buildings first and keep the distant version under 4,000 triangles. If the close view stays over, say why in `description`. Split the group if it is far over.
- In `description`, say which buildings the model supplies and which keep their own models. Check from above that each building appears once.

## Record rights and evidence

Models are MIT, so only inputs that allow that may shape them. Read [licensing](references/licensing.md) before choosing sources. In short: public domain and open government data with credit may shape geometry. Photos and articles are for facts only. Nothing from OpenStreetMap, Google, Mapbox or a model library goes into a model, and neither does share-alike, noncommercial or GPL material.

- For every dataset actually used, open the publisher's terms. Check modification, commercial use, redistribution and source-specific exceptions. Use the register's dataset key and the exact record, survey sheet, or reproducible selection. Run `npm run model -- cite CITY ID KEY "Record" "Specific use"` once for each. This copies the source URL, grant and evidence link. Verify the result. For a standalone lot, add supported inputs to its own register in the model PR. A new item, country or revision from a supported source needs no compiler change. New publishers and shared pack register changes still need data review.
- For every factual or visual reference record the URL, the specific facts checked, `kind: reference` and `terms: reference-only`. Draw original geometry. Do not import or trace protected plans, photos, textures, logos, meshes or artwork. Keep proprietary, share-alike, noncommercial and uncertain data out of these packs, including copied map coordinates and way IDs. Independent verification does not clear geometry derived from a restricted input. Rebuild it from permitted measurements.
- Complete `origin`, `checked` and `description` with the real basis, date and estimates. Use `survey` for a real site. MIT covers the original contribution. Preserve the actual upstream terms. Read [the object guide](../../../docs/objects.md) for examples, masks and materials. A passing check verifies the record, leaving rights review to a person. Read contributed Python and imports before executing them.

## Buildings, photos and artwork

This is how the project chooses to work. It accepts some risk and is not legal clearance.

- **Buildings of any age can be modelled**, including recent landmarks. Do not hold a model back, or ask for an owner's permission first, only because the building is new or well known.
- **Make our own rendering.** It gets the point across in the map's style and need not be photorealistic. Use simple shapes and only as much detail as recognition needs.
- **Public photos are for understanding.** Count floors and bays, note materials, colours and roof features, and judge proportions by eye. A public photo is still copyrighted: do not trace it, use it as a texture or convert it into geometry. Do not model from a service whose terms forbid it, such as Google Maps or Street View.
- **No logos or sign lettering.** Use real names only to label the place.
- **Sculpture and public art are different.** Simplifying does not clear them. Model one only if it was published before 1931 or you have permission.
- **If an owner objects**, remove the model from releases while the maintainers look into it.

The data rules below still apply to every coordinate, outline and height.

## Model in metres

- Put `PLACE` and `build(m)` in `model.py`. +X east, +Y north, +Z up from local ground. `angle` turns the whole object counterclockwise in degrees. Individual box angles take radians.
- Compose the silhouette first. Build twice from the same recipe. Keep large forms in both, gate fine work with `if m.detail`. Favor repeated primitive dimensions, compact profiles, and shared edges. A single face should own each visible surface. Move the camera to detect shimmer.
- Fit masks tightly around duplicate survey geometry. Recheck from above for missing adjacent buildings, trees or roads. Choose a clear default camera in `view=[x,y,z,zoom,pitch,bearing]`.
- For movement, add ordered `motion=[[seconds,dx,dy,dz], ...]` on the object. At least two keys. Make the moving part its own object and keep wires, trees, point lights and draped faces on the stationary part. Use emissive surfaces on the traveler. Samples hold at the endpoints. Check both endpoints and the middle.
- Inspect nearby examples or `compiler/art.py` for the exact calls. Prefer an existing material over an engine edit. For a new city or a survey gap, document the coverage needed separately from the object.

## A building on its own lot

A single home or building outside every city pack stands on the live world map. Include the lot register, city metadata, recipe, source record and generated `lot.json` together in one PR. For international landmarks, check for a usable [Wikidata P625 position](../../../docs/sources.md#wikidata-positions) before seeking a new publisher. Pin the revision and cite the statement. Use permitted measurements for dimensions and disclose estimates. Keep the compiler unchanged for each new Wikidata item.

Follow [the Somerset example](../../../examples/somerset/README.md) and read [connect a lot to the map](references/lot.md). Do this step for every such building:

- Add `replace` and `lot` to `PLACE`: the building's outline, the lot, and the line, width and color of the driveway or front path. Measure them from permitted sources, never from OpenStreetMap.
- The map does the rest with live data. It leaves out its own copy of the building, continues the driveway to the street and fades the lawn. **Never model the public street or sidewalk, or stretch a driveway to reach the road.**
- Run the model check and `shots`. They set the model on the live map, report what does not fit and save four views. Fix or explain each finding, and look at all four.

## Night windows at both detail levels

- Treat `window()` and `warm()` as lights. Both illuminate the entire face, even with a dark daytime tint. Use `glass()` for dark panes. Keep most bays dark and vary the occupied rooms by floor, bay and facade with a deterministic pattern.
- Keep the same occupied bays when `m.detail` is false. To save triangles, merge dark panes and retain small individual lit panels, or use `curtain()` for procedural room lighting. Never replace a row of rooms with a full-width emissive strip or wrap a whole occupied floor in a glowing box. Reserve continuous lighting for intentional features such as signs or architectural accents.
- Check the night and wide shots against neighboring buildings. In preview, orbit to see the broad faces and zoom through the detail switch at night. If a facade turns into bright horizontal stripes, a solid glowing wall or a sudden jump in brightness, fix it and repeat the check before release.

## Validate in isolation

```sh
npm run model -- sources
npm run model -- check CITY ID
npm run model -- shots CITY ID
npm run model -- preview CITY ID
```

`check` reports compressed bytes and triangles. It warns above 20,000 triangles up close, 4,000 at a distance or 17,000 compressed bytes. Stay under, or say why in `description`. `shots` uses the installed Playwright browser. Inspect the four PNGs in `.cache/models/CITY/ID/shots/`. The preview runs on its own loopback port. Rerun `check` and reload after changes. Check lit windows, nearby occlusion, placement, detail transitions and any motion. Stop the temporary server after use unless the user wants it left up.

When an overhead photo was available, compare a straight-down preview with it at the same orientation before handoff. Check roof features and neighboring structures, investigate discrepancies against permitted evidence, and report the comparison or the reason no photo was available.

On a task branch, run `npm run work -- check` before handoff. Deliver the object folder including `source.json`, upstream terms, known estimates, compressed sizes and evidence from the views you checked. Shared manifests, city-wide tiles, `tiles.json`, generated previews and downloaded references stay out of an object-only change. `npm run release` updates them. If the skill was installed globally, use `docs/objects.md` in the active checkout.

## Required model PR format

Every model PR starts with **Light mode** and **Dark mode** side by side, at the same angle and zoom. Keep the images first. Follow them with the model and city, a one-sentence change summary, measured near and far triangle counts and compressed sizes, sources and accuracy, and validation. Never commit screenshots to the model branch.

1. Inspect the final shots. Write the actual measurements and estimates in `source.json`’s `description`. Commit the object folder or complete standalone lot with a specific one-line summary. Include `Visual-review` and `Overhead` trailers with your actual findings or the reason an overhead comparison was unavailable. See the [commit example](references/publish.md#prepare-the-review).
2. Use `npm run model -- pr --dry-run` for a local draft in `.cache/model-pr.md`. Check that the correct model, estimates and inspection notes appear. For standalone lots, keep the same project and output variables as for [shots](references/lot.md).
3. For PR-only work run `npm run model -- pr`. For a full city release run `npm run release` directly. Both create or update the same review. Verify both images on GitHub and report the PR link. Keep extra notes below the generated section.

## Release

Production records [authorship](../../../docs/integration/authorship.md) automatically from GitHub after the public deployment is verified. Keep the original PR for each contribution. A shared agent can ask the owner to supply optional user IDs, provider, model and reasoning level for that PR. Never add identity overrides or private account details to recipes, screenshots or PR text. Leave unknown agent fields empty.

After the review above, a full release merges and deploys automatically. See [publishing](references/publish.md) for how to recover from errors.

## Verify a shared preview

For an integration or shared preview, run `npm run model -- sources --preview URL` from the matching release checkout. Use the root serving `tiles/`. This checks local release records and compares the served catalog, city metadata, model receipts and meshes, including detail-only objects. Investigate a mismatch before sharing the link. A single-object development overlay can intentionally differ. See [preview verification](../../../docs/sources.md#verify-a-shared-preview).
