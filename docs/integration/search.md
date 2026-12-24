# Address search

The bar on the map finds landmarks and street addresses in the five cities.

Landmarks come from the catalog that the page already has, so they answer every key press without a request. Addresses come from `/search`. The [Worker](../../hosting/search.js) asks [Geoapify](https://www.geoapify.com/address-autocomplete/) with a key that never reaches the browser. [query.js](../../site/ui/query.js) has the rules that both sides share, such as when a text is worth a request.

## Turn it off

```sh
npm run site -- search off
npm run site -- search on
```

This sets or removes the secret `SEARCH_OFF`. It needs no build and survives later deploys. The Worker then answers without contacting Geoapify, even for searches it has kept. An open page stops asking after its next search, and landmarks still work. Removing `GEOAPIFY_API_KEY` has the same effect.

## Set it up

```sh
npx wrangler@4.176.0 secret put GEOAPIFY_API_KEY --config hosting/wrangler.jsonc --profile tiltshift
```

For a local preview, put `GEOAPIFY_API_KEY=` and the key in `.env.local`, which Git ignores. Without a key the preview only finds landmarks.

## What a search costs

The free plan has 3,000 credits a day and up to 5 requests per second. One request is one credit.

- The page waits for a number and part of a street, then for a pause of 140 to 320 ms that follows the pace of the typist. It keeps recent answers in memory.
- The Worker keeps answers for an hour at each Cloudflare location. That uses no credit.
- It looks in the city on the map, or the one at the end of the text. Only if that finds nothing does it use a second credit to look in the others. A street without a number first looks for streets, then for anything in the same city.
- One visitor gets 60 requests a minute, and one Cloudflare location 240. These limits are approximate and there is no daily cap. After an error the page rests for 10 to 60 seconds.

## Privacy and credit

Geoapify receives the text and the city. It does not get the visitor's IP address, cookies or browser. The Worker logs a failure without the text. Clicks inside the bar are left out of [visit counts](analytics.md). As with any other view, the camera position after a search is part of the page address.

The free plan requires the Geoapify credit, and the data requires the one for OpenStreetMap. Both show below the suggestions. Keep them.

## Check it

```sh
node --test tests/integration/search.test.mjs
npm run build && node tests/web/search.mjs
```

Neither contacts Geoapify.
