# Visit counts

tiltshiftmaps.com counts visits with PostHog. `npm run site` adds [one script](../../hosting/analytics.js) to the finished pages. The SDK, `npm run preview` and self-hosted copies never have it, and it does nothing on any other host.

The project token and region are in [analytics.json](../../hosting/analytics.json). The token can only send events, so it is safe to commit. Leave it empty to build the site without counts.

Events go to `/hello/` on our own domain. The [Worker](../../hosting/worker.js) passes them on without cookies. It adds the visitor's IP address, which PostHog needs to look up a country. The script is served as `/hello.js`, since blockers drop files called analytics. Each batch counts as one Worker request.

| Event | When |
| --- | --- |
| `$pageview`, `$pageleave` | A page opens or closes. These give visitors, sources, countries and time on page |
| `$autocapture`, `$rageclick` | Somebody clicks a link or a control, such as Copy or Download |
| `place_viewed` | The map goes to a place. Has `city` and `place` |
| `map_loaded` | The map shows its first view. Has `seconds`, unless that was before the script ran |
| `map_failed` | The map could not open |

Session recording, heatmaps, surveys and feature flags are off.

The map keeps the exact camera position in its address. [scrub.js](../../hosting/scrub.js) removes it, and everything else that is not on a short list, from each address before an event is sent.

## Consent

PostHog keeps a random visitor ID in a cookie and in local storage. In the EU, the rest of the EEA, the UK and Switzerland, and where the country is unknown, [a small question](../../hosting/consent.js) comes first. Nothing is counted or stored for PostHog before a yes. The answer is kept in `bk-visits` in local storage. A Cookie settings link in the footer changes it, and a later no removes the ID. The Worker answers `/hello/region` from the country that Cloudflare sees.

## Check it

Run `node tests/integration/analytics.mjs` after `npm run build` to check what the pages send. It never contacts PostHog.
