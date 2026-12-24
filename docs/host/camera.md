# Camera and navigation

[Explore the map](http://localhost:4827/map) or [take the Fifth Avenue drive](http://localhost:4827/navigation.html?play) after `npm start`. Switch to night, drag away from the car, then tap **Recenter**. Tap the route icon to see the whole trip or [open directly in overview](http://localhost:4827/navigation.html?overview).

## Zoom

Look at a region and the camera levels out so north and the street grid are easy to read. As blocks come into view, it tilts to show the skyline. Close to a doorway, it rises again to show the pavement. A narrow phone gets a slightly flatter view. The curve depends on geographic scale, latitude and viewport size. Network activity, render resolution and the time between wheel events never set the pitch.

A pinch follows the midpoint of the two fingers. When they land on a modeled landmark, the host uses the same height field that checks label visibility. It solves for the ground target behind the visible point on the building. This happens once per new pivot and needs no GPU readback. Ordinary street gestures use the map's ground plane. A two-finger tilt sets a new preference. Reverse a zoom to retrace the curve.

`createMap` keeps the MapLibre camera and controls. A caller's `transformCameraUpdate`, `adaptivePitch: false`, reduced motion, terrain on the host or nonzero roll leaves interactive pitch to the host. Explicit camera calls such as `jumpTo` keep their values. Use `map.tiltshift.show('fenway-park', {city: 'boston'})` for a landmark flight. The separate city-only `@tiltshift-maps/sdk/scene` entry offers `zoomBy(delta, {around: [x, y]})` in CSS pixels.

## Rotate and tilt

Hold Command or Control and drag, or drag with the right button. Sideways turns the map and up or down tilts it. On a trackpad, swipe sideways with two fingers to turn, or hold Command and swipe up or down to tilt. A swipe keeps its first direction, so a slightly diagonal scroll does not turn and zoom at once.

Safari also turns the map with a two-finger twist. Chrome and Firefox on a Mac do not report trackpad twists to web pages. Maps with `cooperativeGestures` leave swipes to the page, and `dragRotate: false` turns all of this off.

## Show the route while the map loads

Use `@tiltshift-maps/sdk/route` on its own for a first view. It needs only your coordinates and the size of the map in CSS pixels. It works on a server and in a browser without a canvas, tile server or map library.

```js
import {RouteCamera, routeProjector} from '@tiltshift-maps/sdk/route'

function preview(coordinates, width, height, metres) {
  const route = new RouteCamera(coordinates)
  const frame = {width, height, padding: {top: 112, bottom: 116}}
  const view = route.viewAt(metres, frame)
  const project = routeProjector(frame, view)
  return {route, view, line: coordinates.map(project), fix: project(route.pointAt(metres))}
}
```

Draw `line` and `fix` in SVG or on a canvas. Recompute the view and projection after a resize. For an overview use `route.overview(frame)`. The preview assumes a flat surface. Terrain, buildings and shadows arrive with the full map.

Load `const {createMap, RouteFollower} = await import('@tiltshift-maps/sdk')` when ready. Start `createMap` with the same centre, zoom, pitch and bearing as `view`. Reuse `route` with the follower and use the same padding and distance. See [the drive](../navigation/replay.md) for the handoff, data sources and slow-connection test.

## Follow a route

Supply a longitude/latitude polyline from your router. Each update takes distance along that polyline in metres and speed in metres per second. Map matching, rerouting and instructions stay with the provider.

```js
import {Marker} from 'maplibre-gl'
import {RouteCamera, RouteFollower} from '@tiltshift-maps/sdk'

function guide(map, coordinates) {
  const route = new RouteCamera(coordinates)
  const driver = new RouteFollower(map, route, {
    padding: {top: 112, left: 24, right: 24, bottom: 116}
  })
  const marker = new Marker({anchor: 'center', subpixelPositioning: true})
    .setLngLat(route.pointAt(0)).addTo(map)
  const shape = map.tiltshift.positionMarker(marker, {follow: driver, maxWidth: 6.1})
  return {
    fix(metres, timestamp, speed) { driver.track(metres, {timestamp, speed}) },
    seek(metres) { driver.update(metres) },
    resize(insets, overviewInsets) { driver.setPadding(insets, overviewInsets) },
    limit(maxWidth) { shape.update({maxWidth}) },
    overview() { driver.overview() },
    recenter() { driver.follow() },
    destroy() {
      driver.destroy()
      marker.remove()
    }
  }
}
```

### Live fixes or a replay

A [one-second feed](http://localhost:4827/navigation.html?fixes=1&from=56&play) simulates a provider without requesting device location. `track` takes forward progress in metres. Supply one consistent, increasing timestamp in milliseconds, or omit it to use arrival time. The first fix sets the position directly. Later fixes interpolate along the polyline over one sample interval, bounded to 60–1,100 ms. This trades up to one interval of delay for staying behind the last confirmed point. A missing fix stops the arrow. Old and duplicate timestamps are ignored. Earlier distances hold position. Speed is optional and only affects the motion and camera. With reduced motion, each fix is immediate.

Use `update(metres, {speed})` to seek, reset the fix clock, move backwards, or run a replay that already has a position for every frame. Use a new follower for a new route. Read `driver.position` on `progress` to synchronize an instruction or a route stroke. The bound marker moves and turns even when the camera is released. `setPadding` adjusts insets without restarting the clock. `driver.destroy()` removes its listeners and restores the original marker. Call `marker.remove()` to remove that too.

### Framing and route lines

- `RouteCamera` is the geometry only. Use `distanceAt(index)` for an original vertex, `pointAt` and `bearingAt` for the arrow, and `viewAt` or `overview` for a camera pose. Input coordinates should trace the road. Consecutive duplicate points are fine.
- `RouteFollower` looks further ahead at speed. It opens up a bend before the car turns and leaves space for the exit. At arrival the car moves towards the centre. It emits `modechange` on entry into `follow`, `free` or `overview`. A drag or scroll releases the camera. Keep sending progress in every mode. Recentring tracks the moving car during the transition. When the car is on screen, the camera levels out before rotating and keeps the car on a direct screen path. `overview({duration: 0})` skips the flight. Read `transitioning` while a flight is in progress.
- For a colored route, call `const line = map.tiltshift.addPolyline(coordinates, {color: ['#00a3ff', '#603cff', '#ff2368']})`. Advance it with `line.update({progress: 0.65})`. See [lines and neighborhoods](web-sdk.md#draw-routes-and-neighborhoods) for styling and cleanup.
- Add the usual GeoJSON source and line layers to MapLibre. Pass their IDs in paint order to `map.tiltshift.drape(['rim', 'edge', 'path'])` to place them below buildings. See [the replay](../../site/navigation.js) for line progress, themes and a complete example.

## Position and width

Pass `model: 'taxi'` when binding a navigation marker, or call `shape.update({model: 'taxi'})` to swap the arrow in place. See the [custom triangle mesh example](web-sdk.md#change-the-navigation-model) for axes, winding, colors and limits.

A map supports one active position model and any number of regular `map.tiltshift.anchor(marker)` pins. The 3D arrow borrows the city's light and depth. Its short rounded outline fits both a maximum width in metres and a maximum size in CSS pixels (31 by default). Choose a safe maximum for the vehicle at the centre of your route. It defaults to 4.4 m. Call `shape.update({maxWidth})` when the provider reports a different limit.

Where local pavement is available, the layer checks the rotated outline against sidewalks and traffic islands. It reuses the meshes as they arrive and requests no extra tiles. The follower samples the adjacent 28 m in both directions to ease through a narrow stretch. The current position is checked separately on each draw. A tighter limit applies immediately. Extra space revealed by a late tile opens over 240 ms. While waiting for pavement the model is capped at 4.4 m or the supplied maximum, whichever is smaller.

An unsurveyed area uses your maximum. This visual fit relies on the supplied route and available geometry. It cannot infer lane boundaries, correct a route through a building or guarantee physical clearance. For a manually controlled arrow, pass `{kind: 'navigation'}` and update the marker's position and rotation together.

When the street gets too small for an arrow, its mesh rounds into a 15 px position dot. The whole dot stays readable even if a roof would cover part of its circle. The street-level model and route still respect depth. The dot is a screen symbol and no longer represents a physical vehicle width.

For a current fix, use `positionMarker(marker, {kind: 'location'})`. Pass `showHeading: true` only for known headings and set rotation in degrees clockwise from north. Call `update({showHeading: false})` when heading is unavailable. The [explorer](../../site/ui/location.js) requests location on a button press, draws the reported accuracy radius in metres and keeps the fix out of shared links.

## Checks

Run `npm test`, `npm run test:camera` and `npm run test:drive`. Set `BROWSER=webkit` to repeat browser checks in WebKit. Coverage includes moving pinch centres, roof projection, a curb sweep at 25 cm intervals, rendered marker silhouettes in both themes, route interruption, WebGL context restoration, mock location permissions and phone layouts. Browser emulation does not establish a device frame rate.

## Reading

The host uses MapLibre's [camera transform hook](https://maplibre.org/maplibre-gl-js/docs/API/type-aliases/CameraUpdateTransformFunction/). The distance and visible span calculation for a flight draws on van Wijk and Nuij's [Smooth and efficient zooming and panning](https://vanwijk.win.tue.nl/zptvcg.pdf). The marker is original procedural geometry and adds no external model files.
