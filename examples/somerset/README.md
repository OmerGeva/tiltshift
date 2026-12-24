# Somerset Colonial

This standalone Tiltshift scene sits outside the New York survey area. From the repository root with the [model prerequisites](../../docs/objects.md) installed, run the following in a subshell.

```sh
(
  export TILTSHIFT_PROJECT=examples/somerset TILTSHIFT_OUT="$PWD/.cache/somerset-tiles"
  .venv/bin/python compiler/lot.py somerset &&
    npm run model -- check somerset colonial &&
    npm run model -- preview somerset colonial
)
```

The builder checks the source records before compiling the house and a flat lawn. Open the printed day or night link. The check also sets the house on the live map and reports a buried model, a driveway that reaches no street and similar problems. Substitute `shots` for `preview` to capture four views of the model and four on the live map.

[MIT](../../LICENSE) covers the original recipe and artwork. Preserve the [source record and derivative credits](cities/somerset/landmarks/colonial/source.json) with the scene. Tiltshift contributors simplified NJ Office of Information Technology, Office of GIS 2025 orthophotography into the site layout and combined it with USGS 3DEP elevations. Frame 3012 was a visual reference. All surfaces are procedural.
