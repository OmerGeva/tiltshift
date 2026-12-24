# Tiltshift

A 3D map for the web. Start with the world, then zoom into buildings, gardens and streets in New York, Boston, San Francisco, [Austin](docs/data/austin.md) and [Washington, DC](https://tiltshiftmaps.com/map?city=washington-dc&place=us-capitol).

## Try the Web SDK

From this checkout, use Node.js 22.16 or later. The city files live outside Git. The second command downloads the release pinned in [tiles.json](tiles.json).

```sh
npm ci
npm run tiles
npm start
```

Open the [live examples](http://localhost:4827/#code), change a color or model and choose **Download HTML**. Open the saved file in a browser. The editable example comes first, followed by the bundled SDK, MapLibre and licenses. The file loads its city tiles online.

**[Web SDK guide](docs/host/web-sdk.md)** · [Interactive reference](http://localhost:4827/home/sdk/) · [Explore the map](http://localhost:4827/map) · [Try the drive](http://localhost:4827/navigation.html?play)

## Add it to your app

```sh
npm install @tiltshift-maps/sdk
```

npm installs MapLibre GL JS along with it. Give the container a height. `tiles.json` in the package names the hosted city data that this version was built with. You can also [serve the tiles yourself](docs/host/web-sdk.md#serve-the-tiles). Keep the map’s data credits visible.

```html
<div id="map" style="height: 480px"></div>
```

```js
import { createMap } from '@tiltshift-maps/sdk'
import release from '@tiltshift-maps/sdk/tiles.json'
import 'maplibre-gl/dist/maplibre-gl.css'

const map = await createMap({
  container: 'map',
  place: 'flatiron',
  tiles: `${release.url}p/${release.id}/`,
  world: false
})

map.tiltshift.popover('flatiron')
map.tiltshift.inspectBuildings()
```

Vite leaves MapLibre’s worker out of a production build. Add this before `createMap`. For other bundlers see [bundling](docs/host/web-sdk.md#install-the-package).

```js
import { setWorkerUrl } from 'maplibre-gl'
import worker from 'maplibre-gl/dist/maplibre-gl-worker.mjs?worker&url'

setWorkerUrl(worker)
```

Click a building to see its roof height. The result of `createMap` is a MapLibre map. Use `map.tiltshift` to [highlight buildings](docs/host/web-sdk.md#pick-and-highlight-buildings), [draw routes and neighborhoods](docs/host/web-sdk.md#draw-routes-and-neighborhoods) or [swap the navigation model](docs/host/web-sdk.md#change-the-navigation-model). Omit `world: false` to include the external world basemap.

For a [draggable first view on slow links](docs/loading/instant.md), import `createMap` from `@tiltshift-maps/sdk/instant`. The explorer uses this entry.

For optional US land color, pass `landCover: true` to `createMap` or set `landCover` to your own tile directory URL. See [the layer setup](docs/host/web-sdk.md#us-land-cover) and [CC BY 4.0 attribution](NOTICE.md#us-land-cover).

[Camera and navigation](docs/host/camera.md) · [Labels](docs/labels/README.md) · [Work in parallel](docs/parallel.md) · [Make an object](docs/objects.md) · [Modeling skill](.agents/skills/tiltshift-model/SKILL.md) · [MIT](LICENSE) · [Sources and credits](NOTICE.md)
