# World land color

`hosting/cover` is a Worker that serves land color for the whole world. It draws a tile from [ESA WorldCover](../sources.md#us-land-cover) the first time someone looks at a place, saves it in R2 and serves the saved copy from then on. No world build or bulk upload is needed. US tiles that lie fully inside the border come from the existing release. Border tiles are drawn whole, with both sides.

This is a prototype. It has not been deployed, and the site still uses the US tiles.

## Add a city

The map and the land color already work everywhere. To list a city in the menu, add one entry to [site/cities.json](../../site/cities.json).

```json
{"id": "lima", "name": "Lima", "view": [-77.03, -12.05, 14, 55, 0, 0]}
```

The view is longitude, latitude, zoom, pitch, bearing and altitude, in the same order as the `view` in a shared link. The build stops on a mistake such as a repeated ID. To draw the city's tiles before the first visitor, run the following with the address of the Worker.

```sh
node scripts/cover-world.mjs warm http://127.0.0.1:8791/ lima
```

These cities use the live OpenStreetMap buildings. A detailed city pack is separate work. It also needs a ground texture from `compiler/us_cover.py`, which only covers the US.

## Try it locally

Start the Worker, then build the site against it in a second terminal. Tiles are saved under `.cache/cover-dev`.

```sh
npx wrangler@4.176.0 dev --port 8791 --persist-to .cache/cover-dev --config hosting/cover/wrangler.jsonc
```

```sh
TILTSHIFT_COVER=http://127.0.0.1:8791/ npm run preview
```

## Before going live

1. Give the Worker an address, such as a route on `cover.tiltshiftmaps.com`, in `hosting/cover/wrangler.jsonc`. It needs the paid Workers plan.
2. Deploy it, then run `node scripts/cover-world.mjs warm URL` once to draw the wide views and listed cities.
3. Set that address as `hosted` in [src/cover.ts](../../src/cover.ts), and drop `usOnly` and `nearUS`.

Each visitor can request 300 new tiles a minute. Saved tiles do not count. When the palette or sampling changes, raise the number at the end of `PREFIX` in `worker.js` and the matching line in `credits.txt`.
