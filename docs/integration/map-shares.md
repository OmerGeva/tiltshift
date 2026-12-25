# Map link preview branch

Run `npm run site`, then deploy with the existing Tiltshift Wrangler profile
and `--config hosting/wrangler.preview.json`. This config binds a separate
Worker and private R2 bucket. The bucket has a lifecycle rule expiring objects
after 30 days. Keep the render origin fixed to the preview host.

* Without a camera, a known place uses its catalog portrait. Night is the
  default and `&light` selects day.
* A camera link includes `view` and the map's CSS size. Previous links
  without dimensions use 1200 × 630. The receiving map still fills its own
  window. The dimensions describe the preview.
* Copy map link composites the map and label canvases on the next render.
  A successful upload returns a random ID. The ID only works for that
  camera, size and style. A user upload never populates the renderer cache.
  Treat captured images as user content. Anyone with the link can see it.
* Without a saved capture, fetching the image starts a headless browser on
  cache miss. A fully covered city draws its visible tiles and shadow
  contributors without handing off to MapLibre. Mixed/world views use the
  full map. Expired captures follow the same path. Fonts, level of detail,
  animation and label placement can differ from the sender's device.
  A cold request can take several seconds or time out. Never store a failed
  render as the image for that camera.

Cloudflare's [lab sessions](https://developers.cloudflare.com/browser-run/features/lab/)
provide software WebGL for testing only. The production config deliberately
has no lab binding. Production stores explicit captures in the separate
`tiltshift-map-shares` bucket with 30-day expiry on `capture/` and its own
rate limit. An expired capture or a camera URL without an image uses
a nearby static view in production. The original camera still opens in
the interactive map. Use a supported renderer before enabling automatic
camera rendering on the production route.

Run `node --test tests/integration/share.test.mjs` and, after the build,
`node tests/web/share.mjs`. For a live check, compare the same custom view
copied from the address bar and the share icon. The image response header
`X-Map-Source` distinguishes capture, render and cache.

## Updating a building

A release compares the model hashes in the pinned tile manifest with
`hosting/still-models.json`. This is a record of which model each map still
shows. It contains no links or user data. No screenshots are made during a
release. A stale still uses the current catalog portrait, and an old JPEG
request redirects to that portrait. Only the featured model is checked,
so a change to a background building may not affect a preview.

Where the on-demand renderer is enabled, the Worker uses the featured
model revision in the image URL and the render cache key. Only a GET for
an uncached image starts a render. Saved Share-button captures remain
snapshots of the original view until they expire.

For a manual replacement of a specific pair of fallback stills, run
`node scripts/share-images.mjs city/place` after building with matching
tiles. The script requires explicit targets and records the model hashes.

## World cities

A city in `site/cities.json` has no pack, so its card uses one picture of its
opening view. The same picture stands in for a map link nearby and for a
building there that has no picture of its own. Until it exists, the card shows
the city's name with the world image. After a build, make both themes with

```sh
node scripts/share-images.mjs paris
```
