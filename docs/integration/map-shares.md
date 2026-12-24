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
has no lab binding. Before releasing both paths, replace the experimental
renderer with a production WebGL service and provision a separate bucket,
expiry rule and rate limit. Check cold latency on real messaging clients.

Run `node --test tests/integration/share.test.mjs` and, after the build,
`node tests/web/share.mjs`. For a live check, compare the same custom view
copied from the address bar and the share icon. The image response header
`X-Map-Source` distinguishes capture, render and cache.
