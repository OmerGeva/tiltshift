# BoroughKit

A 3D map for the web. Start with a world map, then zoom into buildings, gardens and streets in New York, Boston and San Francisco. You can host the city files yourself.

```sh
npm ci
npm start
```

Open [the map](http://localhost:4827/map) or [try the drive](http://localhost:4827/navigation.html?play). To use the SDK, give the container a height, include MapLibre's CSS and serve the `tiles` folder.

```js
import { createMap } from 'boroughkit'
const map = await createMap({ container: 'map', place: 'flatiron', tiles: '/tiles/' })
map.borough.setTheme('night')
```

For a [draggable first view on slow links](docs/loading/instant.md), import `createMap` from `boroughkit/instant`. The explorer uses this entry.

Serve `dist/mesh.bin` beside the SDK for the faster tile decoder. A strict CSP also needs `'wasm-unsafe-eval'` for it. The map works without either, though the browser may log an error.

The result is a MapLibre map. The world style uses an external tile service by default. Set `world: false` for the included overview and city packs.

[Camera and navigation](docs/host/camera.md) · [Work in parallel](docs/parallel.md) · [Make an object](docs/objects.md) · [Modeling skill](.agents/skills/boroughkit-model/SKILL.md) · [MIT](LICENSE) · [Sources and credits](NOTICE.md)
