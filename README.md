# BoroughKit

A 3D map for the web. Start with a world map, then zoom into buildings, gardens and streets in New York, Boston and San Francisco. You can host the city files yourself.

```sh
npm ci
npm start
```

Open [the map](http://localhost:4827/world.html?place=flatiron). To use the SDK, give the container a height, include MapLibre's CSS and serve the `tiles` folder.

```js
import { createMap } from 'boroughkit'
const map = await createMap({ container: 'map', place: 'flatiron', tiles: '/tiles/' })
map.borough.setTheme('night')
```

The result is a MapLibre map. The world style uses an external tile service by default. Set `world: false` for the included overview and city packs.

[Work in parallel](docs/parallel.md) · [Make an object](docs/objects.md) · [Modeling skill](.agents/skills/boroughkit-model/SKILL.md) · [MIT](LICENSE) · [Sources and credits](NOTICE.md)
