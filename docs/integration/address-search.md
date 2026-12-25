# Address search

The bar at the top left has the city and, after a divider, a search. It finds landmarks in the detailed cities, and addresses, streets and places anywhere in the world.

Landmarks come from the catalog that the page already has, so they answer every key press without a request. Addresses come from `/search`. The [Worker](../../hosting/addresses.js) asks [Geoapify](https://www.geoapify.com/address-autocomplete/) with a key that never reaches the browser. [query.js](../../site/ui/query.js) has the rules that both sides share, such as when a text is worth a request.

## The city menu

The menu lists cities with at least ten landmarks, set by `enough` in [explore.js](../../site/explore.js). Smaller places open from the search or a link, and join the menu while they are on the map.

## Where the map goes

A result keeps the whole building in view, below the bar. `framing` in [found.js](../../site/ui/found.js) moves back as far as its height needs. A height is only known once the building has loaded, so a tall one far away takes a second, short move, unless the visitor has moved the map. An ordinary building gets a pin. A landmark has its own label instead.

On phones the city shrinks to an icon while the search has text.

## iPhone Duo

When the phone is closed, Safari puts its controls in a column beside the page. [strip.js](../../site/ui/strip.js) spots it and lets the map run on below it. Upright, share, compass, zoom and location sit in that column, in the gap between Safari's own buttons. The gap was measured on a Duo with the back, bookmarks and tab buttons showing. Turned, they stay on the page. The other buttons and the labels always do. If Safari doesn't draw the map there, it shows the map's background color.

In-app browsers such as X's have the column too, but don't show the page there, so the map and buttons keep to the page. X also reports an 82px margin at the top, although the clock is in the column. The page ignores the top margin whenever there is a column, and any top margin of 75px or more, since X doesn't always let the page tell that it is on a Duo.

This follows [WebKit's notes](https://webkit.org/blog/18486/webkit-features-for-safari-27-1/) and published tests. It has only been tried at these screen sizes in Chromium, so check it on a Duo or in the Xcode 27.1 simulator.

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
- An address, street or ZIP code is one request. It prefers what is near the middle of the map, or one of our cities if the text ends with it. A street without a number asks for streets only, and looks it up as a name if there is none.
- A name is two requests at once, one near the map and one worldwide. The nearest Starbucks is the likely one, but the nearest Eiffel Tower to New York is in Virginia. `blend` puts the two together. If one is slow or fails, the other shows after 1.5 seconds and the Worker does not keep it.
- One visitor gets 60 requests a minute, and one Cloudflare location 240. These limits are approximate and there is no daily cap. After an error the page rests for a few seconds, and Enter tries again.

## Privacy and credit

Geoapify receives the text and the middle of the map, rounded to about 1 km, or 10 km from further out. While the map shows the visitor's own location, it gets the city at most. It does not get the visitor's IP address, cookies or browser. The Worker logs a failure without the text. Clicks inside the bar are left out of [visit counts](analytics.md). As with any other view, the camera position after a search is part of the page address.

The free plan requires the Geoapify credit, and the data requires the one for OpenStreetMap. Both show below the suggestions. Keep them.

## Check it

```sh
node --test tests/integration/addresses.test.mjs
npm run build && node tests/web/search.mjs
```

Neither contacts Geoapify.
