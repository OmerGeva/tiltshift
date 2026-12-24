# Search engines

`npm run site` writes `robots.txt` and `sitemap.xml` next to the pages. The
sitemap comes from the same catalog as the map, so a released building appears
in it with its portrait. Nothing needs an edit for a new building in a city.

* `hosting/search.js` holds the sitemap, descriptions and structured data.
  `hosting/share.js` adds them to `/map` for each place. All cameras, themes and
  sizes of a place share one canonical address.
* `/buildings/CITY/ID` is a readable page for each building. `hosting/building.js`
  is the one template. It fills in the record from `site/home/license/records/`
  and the description from the model's `source.json`. The header, footer and
  styles come from the gallery page when the site is built. The map for a
  building names this page as its canonical address. A place without a record
  keeps its map page. Only the Worker serves the route, so `npm run site --
  serve` does not have it. After `npm run site`, use `npx wrangler@4.176.0 dev
  --config hosting/wrangler.jsonc`.
* Each place page names its 3D model and its license. The license comes from the
  model's own `source.json`, so a page never says MIT for a model that does not.
* A lot outside the city packs may be somebody's home. It gets `noindex` and
  stays out of the sitemap until its ID is added to `publicLots` in
  `hosting/search.js`. The map itself still opens for anyone with the link.
* World cities without a pack, views of the open world, uploaded captures, test
  pages and every `workers.dev` address also get `noindex`.
* Titles, descriptions and structured data must match what a visitor sees. Do
  not add building heights or dates from the records without checking them. Some
  describe a later alteration or only a part of the site.

Run `node --test tests/integration/search.test.mjs`. After a deploy, submit
`https://tiltshiftmaps.com/sitemap.xml` in Google Search Console and Bing
Webmaster Tools, and check one place with Google's Rich Results Test.
