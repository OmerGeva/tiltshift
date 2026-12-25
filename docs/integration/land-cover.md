# World land color

`hosting/cover` is a Worker that serves land color for the whole world. It draws a tile from [ESA WorldCover](../sources.md#us-land-cover) the first time someone looks at a place, saves it in R2 and serves the saved copy from then on. No world build or bulk upload is needed. US tiles that lie fully inside the border come from the existing release. Border tiles are drawn whole, with both sides.

It runs at `https://cover.tiltshiftmaps.com/`, the default for `landCover: true` in [src/cover.ts](../../src/cover.ts).

## Add a city

The map and the land color already work everywhere. To list a city in the menu, add one entry to [site/cities.json](../../site/cities.json).

```json
{"id": "lima", "name": "Lima", "view": [-77.03, -12.05, 14, 55, 0, 0]}
```

The view is longitude, latitude, zoom, pitch, bearing and altitude, in the same order as the `view` in a shared link. The build stops on a mistake such as a repeated ID. To draw the city's tiles before the first visitor, run the following with the address of the Worker.

```sh
node scripts/cover-world.mjs warm http://127.0.0.1:8791/ lima
```

For its own picture in link previews, build and run `node scripts/share-images.mjs lima`. See [map links](map-shares.md#world-cities).

These cities use the live OpenStreetMap buildings. A detailed city pack is separate work. It also needs a ground texture from `compiler/us_cover.py`, which only covers the US.

## Try it locally

Start the Worker, then build the site against it in a second terminal. Tiles are saved under `.cache/cover-dev`.

```sh
npx wrangler@4.176.0 dev --port 8791 --persist-to .cache/cover-dev --config hosting/cover/wrangler.jsonc
```

```sh
TILTSHIFT_COVER=http://127.0.0.1:8791/ npm run preview
```

## Deploy

This publishes only the Worker. It needs the paid Workers plan.

```sh
npx wrangler@4.176.0 deploy --config hosting/cover/wrangler.jsonc --profile tiltshift
```

On 24 December 2026, new z12 tiles took a median of 38 ms of CPU time and z4 tiles up to 543 ms. Twelve z4 tiles at once stayed within the memory limit.

After raising the tile version, draw the wide views and listed cities once.

```sh
node scripts/cover-world.mjs warm https://cover.tiltshiftmaps.com/
```

The limit of 300 new tiles a minute for each visitor is only a rough brake. Cloudflare counts it approximately and separately in each location, and 792 new tiles in 13 seconds all passed in a test. The set of tiles is finite, so a script could at most fill in the rest of the world. Use a Durable Object if a strict limit is needed. Saved tiles never count.

When the palette or sampling changes, raise the number at the end of `PREFIX` in `worker.js` and the matching line in `credits.txt`.
