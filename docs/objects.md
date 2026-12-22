# Make an object

One contributor owns one folder. It contains a recipe, a source record and any small original helpers it needs. The ID is the folder name. The compiler discovers folders automatically. You can build an individual object against the shipped city without downloading maps or rebuilding a database.

## Set up once

Use Node 22.16+ and Python 3.13. The following uses an existing Python interpreter, npm and uv. A regular Python environment with the three dependencies in `compiler/model-requirements.txt` also works. Respect your dependency release cooldown.

```sh
npm ci --ignore-scripts
uv venv --python 3.13 --no-python-downloads .venv
uv pip install --exclude-newer '3 days' -r compiler/model-requirements.txt
npm run build
```

The scripts pick up `.venv`, or set `PYTHON` to an existing interpreter. For a browser you already have, try `CHANNEL=chrome npm run model -- shots new-york flatiron` or use `BROWSER=webkit` with Playwright WebKit installed. Preview works in your own browser without installing a test browser.

## A first object

Try a temporary floating light over the Hudson. This is an invented object for testing. Leave it out of a geographic contribution.

```sh
npm run model -- new new-york harbor-light "Harbor Light" -74.01936 40.73884 --moving
npm run model -- check new-york harbor-light
npm run model -- shots new-york harbor-light
npm run model -- preview new-york harbor-light
```

Open either URL printed by the last command. The camera follows the light once. Change `cities/new-york/landmarks/harbor-light/model.py`, run the check command again and reload. Each preview serves a private copy of one manifest from `.cache/models` over the shared city files. Different IDs can be built concurrently. No catalog merge is needed.

## Shape and placement

```python
from art import glass, metal, lit

PLACE = dict(name="Harbor Light", at=[-74.01936, 40.73884], angle=0,
             group="attraction", view=[0, 0, 13, 19.3, 55, -28],
             motion=[[0, 0, 0, 0], [3, 0, 0, 6], [6, 0, 0, 0]])

def build(m):
    m.box(0, 0, 6, 8, 8, 10, glass("417990"), top=False)
    m.box(0, 0, 16, 8.3, 8.3, .38, metal("bbc7c9"))
    m.column(0, 0, 16.38, 1.6, 2.7, lit("ffae72"), 12)
    if m.detail:
        m.box(0, 0, 9, 8.2, 8.2, .2, metal("adb9c4"), top=False, bottom=False)
```

- `at` is WGS84 longitude, latitude. Local metres go east, north, up from the ground at this point. Long structures may need separate heights at each support. `angle` is in degrees counterclockwise. `view` gives local target X, Y, height above ground, Mercator zoom, pitch from overhead and compass bearing clockwise. Keep pitch within 0–70 degrees. Use `anchor=[x,y,z]` for a label and `area=[(x,y),...]` for picking a plaza.
- `m.box(x,y,z,width,depth,height,paint,angle=0)` starts at the bottom center. Local rotation is in radians. `m.prism(ring,z,top,paint,cap=None,roof=None)` takes two absolute elevations and a counterclockwise footprint with no repeated closing vertex. Use `cap=False` under a shared roof. `m.column`, `m.beam`, `m.dome`, `m.quad`, `m.cap` and `m.wall` are in [art.py](../compiler/art.py).
- Paint is a six-digit sRGB color or a material, for example `brick("b87a61")`, `ashlar("e4d9c1")`, `curtain("60859c")`, `clear_glass("91cfeb")`, `lit("ffcb89")`. Keep transparent sheets thin and sparse. A `wire` is a thin screen-filtered segment. Give surfaces a real gap if they should overlap.
- `replace=[[x,y,width,depth]]` removes survey buildings by their representative position. Use tight local polygon rings for odd shapes. `clear` similarly removes furniture and trees. Use `buildingCut` with convex rings to clip just part of a structure. `pavement(color)` accepts map lines on walkable and drivable surfaces. A lamp with `m.light(x,y,z,radius,"ffbf84",True)` emits a warm pool and visible bulb.
- A rigid motion track has 2–256 strictly increasing keys of time in seconds and X/Y/Z translation in local metres. The GPU reuses one mesh. In a scene use `map.setTime(seconds)` or `map.follow(id)`. Use a separate object for a stationary base. A repeated position at a later time creates a stop. This format carries translation, without skeletal deformation.
- A valid near and far model has 1–100,000 triangles. Keep silhouettes and major lights at both scales. `detail` is the screen-size threshold. Author fine parts under `m.detail`. Coordinates are quantized and delta-coded before gzip. A lighter version ships separately if it saves over 17%. The compiler rejects a full object above 450,000 compressed bytes. Most buildings can be far smaller.

## Sources and review

A `sources.json` file travels with the recipe. Use `kind: data` for a dataset used to construct geometry, including its actual permission or public-domain designation. Use `kind: reference` for facts and visual checks. Record the source and the use even if no asset is copied. Replace the teaching description. Keep original work and third-party rights separate.

```json
{
  "license": "MIT",
  "description": "I drew this demonstration object from primitives. Its proportions are invented.",
  "sources": []
}
```

For a real record see [200 Clarendon](../cities/boston/landmarks/200-clarendon/sources.json). Add only original work or material cleared for inclusion under the project's [source policy](../NOTICE.md). The validation command checks structure. A human still needs to check permissions, alignment and appearance. Before executing a contributed Python recipe, read its code and helper imports. Review untrusted work in an isolated environment without credentials.

Commit your object folder alone. For a batch integration, maintainers rebuild the city with `python compiler/landmarks.py CITY` and refresh the place catalog. A developer can invoke `$boroughkit-model` in a compatible agent or share [the skill instructions](../.agents/skills/boroughkit-model/SKILL.md).
