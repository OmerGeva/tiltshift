# Jackson Hole Aerial Tram

This standalone lot models the lower terminal at Jackson Hole Mountain Resort in Teton Village, Wyoming. A red cabin hangs just outside the uphill doors. The car is stationary and the four short cable spans stop beyond the station. Snow covers the curved roof, east wing, tower and entrance canopy.

## Local preview

Run `npm run setup` once from the repository root. Then build the lot and capture the isolated and live map views.

```sh
(
  export TILTSHIFT_PROJECT=examples/jackson-hole
  export TILTSHIFT_OUT="$PWD/.cache/jackson-hole-tiles"
  npm run model -- sources &&
    .venv/bin/python compiler/lot.py jackson-hole &&
    npm run model -- check jackson-hole tram-base &&
    npm run model -- shots jackson-hole tram-base
)
```

Open `.cache/models/jackson-hole/tram-base/shots/` for the images. Replace `shots` with `preview` in the last command to orbit the terminal. The live surroundings require a network connection.

It is live at [tiltshiftmaps.com](https://tiltshiftmaps.com/map?view=-110.8279,43.58754,18.4,62,58,0).

## Site and sources

USGS lidar informed the position, roof profile and footprint. The model uses [one-metre ground samples](cities/jackson-hole/landmarks/tram-base/foundation.json) relative to the station origin. Each ring begins at its southwest corner in the model frame and proceeds counterclockwise. Each side includes its first corner and excludes the next. The deck stays level. The default lot preview has flat paving and surrounding terrain.

The [model record](cities/jackson-hole/landmarks/tram-base/source.json) documents survey selections, estimates and visual references. The [site register](cities/jackson-hole/source.json) records the datasets and terms. Map services and data available from U.S. Geological Survey, National Geospatial Program. The [MIT license](../../LICENSE) covers the original recipe and artwork.
