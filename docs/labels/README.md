# Labels on a 3D map

At city scale, use districts and large parks to orient the reader. As the camera moves closer, major streets, stations and distinctive landmarks take the lead. Most custom buildings stay unnamed until the viewer is near them. A model remains visible when its caption is hidden.

```js
import { createMap } from '@tiltshift-maps/sdk'

const labelOptions = {
  priorities: { park: 1.3, landmark: 0.7 },
  preferredLandmarks: ['grand-central'],
  destination: 'flatiron'
}

const map = await createMap({ container: 'map', place: 'flatiron', labelOptions })
map.tiltshift.setLabels(false)
map.tiltshift.setLabels(true) // Keeps the policy.
```

Use the same options with `@tiltshift-maps/sdk/instant`, `TiltshiftLayer` or `TiltshiftMap` from `@tiltshift-maps/sdk/scene`. Changes to the preview's `setLabelOptions` carry over to the host map. Calling `setLabelOptions(options)` replaces the policy. Omit the argument to restore defaults. This controls Tiltshift's 3D captions. The stock map draws world names above the blended ground and reserves space for the city captions in MapLibre's collision layout. A custom style retains its own symbol layers and placement rules.

## Leave room for a sheet

Give the map rectangles in CSS pixels from the container's top left. Recalculate them when the UI changes. A sheet that slides without changing size needs an update from its position handler as well.

```js
const container = map.getContainer()
const sheet = document.querySelector('#results')
function sync() {
  const m = container.getBoundingClientRect()
  const r = sheet.getBoundingClientRect()
  map.tiltshift.setLabelOptions({
    ...labelOptions,
    safeAreas: [{ x: r.left - m.left, y: r.top - m.top, width: r.width, height: r.height }]
  })
}
const observer = new ResizeObserver(sync)
observer.observe(container)
observer.observe(sheet)
map.once('remove', () => observer.disconnect())
sync()
```

The [explorer](../../site/explore.js) measures controls and attribution with [one observer](../../site/ui/label-areas.js). The renderer works from the saved rectangles. It checks the full rotated name and its padding, including during fades. A position marker added through `map.tiltshift.positionMarker` gets its own space automatically.

## Priorities

- `priorities` accepts `district`, `park`, `transit`, `landmark`, `majorRoad` and `street`. Values range from 0 (hide) through 1 (default) to 2 (favor). The explicit destination and navigation instructions take priority.
- `preferredLandmarks` promotes model IDs. Keep this list short. The default hierarchy uses the model group and the first nine order values in a city's catalog to identify featured models. Ordinary buildings start fading in around apparent zoom 15.35. The camera's angle and distance to each building matter.
- `places` accepts extra area anchors such as `{ kind: 'district', name: 'Midtown', center: [-73.98365, 40.75849] }`. Give a large park multiple anchors with the same name and `kind: 'park'`. Only one is shown. The explorer's [hand-placed names](../../site/ui/places.js) use the project's own New York and Boston maps. They describe text positions only.
- `kind: 'station'` marks a subway or light rail stop with a dot. Give `colors` to draw one dot for each line, such as `['#d82233','#0062cf']`. The dot is blue without them. Stops start to appear around zoom 16, belong to the `transit` category and take only part of the space, so a dense network does not crowd out the streets. A stop within 150 m of a modeled station leaves the name to the model. Stops are hidden during navigation. The explorer loads [its stops](../../site/ui/stations.json) after the first view. The city packs don't include them, so an app supplies its own list. Around the detailed cities, the world map names subway stops from OpenStreetMap, with a blue dot since its tiles don't tell the lines.
- `destination` accepts a model ID or `{ name, center }` with coordinates in longitude, latitude order. A name can still be hidden when offscreen, obstructed or too large for the available space.

## Navigation

Supply the local part of a route from your routing provider. Each street covers an inclusive range of indices in the same coordinate array. Keep the geometry fixed during a maneuver. Change the street ranges when the next street becomes the current one.

```js
function guide(coordinates, turnIndex) {
  map.tiltshift.setLabelOptions({
    navigation: {
      coordinates,
      current: { name: '5th Ave', from: 0, to: turnIndex },
      next: { name: 'E 22nd St', from: turnIndex, to: coordinates.length - 1 },
      lineWidth: 18
    },
    destination: { name: 'Destination', center: coordinates.at(-1) }
  })
}
```

`lineWidth` includes the casing, in CSS pixels. Use the largest visible width of your line. A callout can sit on either side of the street. The line and position marker stay clear as the camera turns. The [demo](../../site/navigation.js) still draws its route with MapLibre and moves the pointer with `RouteFollower`.

## Check a change

After `npm run tiles` and `npm run build`, run the checks below. Use `BROWSER=webkit` for WebKit. The benchmark reports real 3D frame submissions at a phone viewport on the host computer. For device timing open `/speed.html` on the phone and repeat with `?hide=1`. Compare equally warmed runs.

```sh
node --test tests/labels.test.mjs
node tests/labels/sdk.mjs
node tests/labels/motion.mjs
node tests/navigation/labels.mjs
node tests/labels/bench.mjs
CPU=4 node tests/labels/bench.mjs
```
