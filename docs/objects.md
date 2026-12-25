# Make an object

One contributor owns one folder. It contains a recipe, a source record and any small original helpers it needs. The ID is the folder name. The compiler discovers folders automatically. You can build an individual object against the shipped city without downloading maps or rebuilding a database.

## Set up once

Use Node 22.16+ and Python 3.13. The following uses an existing Python interpreter, npm and uv. A regular Python environment with the dependencies in `compiler/model-requirements.txt` also works. Respect your dependency release cooldown.

```sh
npm ci --ignore-scripts
uv venv --python 3.13 --no-python-downloads .venv
uv pip install --exclude-newer '3 days' -r compiler/model-requirements.txt
npm run build
```

The scripts pick up `.venv`, or set `PYTHON` to an existing interpreter. For a browser you already have, try `CHANNEL=chrome npm run model -- shots new-york flatiron` or use `BROWSER=webkit` with Playwright WebKit installed. Preview works in your own browser without installing a test browser.

Model builds use Zopfli to make smaller gzip files. It can take a little longer to build each model. The map reads the same bytes after decompression. Environments without Zopfli keep the original gzip output. Run the install command above to update an existing environment. Only newly built models change, and the choice of near and far files stays the same.

## A first object

Try a temporary floating light over the Hudson. This is an invented object for testing. Leave it out of a geographic contribution.

```sh
npm run model -- new new-york harbor-light "Harbor Light" -74.01936 40.73884 --moving --invented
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
- `replace=[[x,y,width,depth]]` removes survey buildings by their representative position. Use tight local polygon rings for odd shapes. `clear` similarly removes furniture and trees. Use `buildingCut` with convex rings to clip just part of a structure. If a bridge includes its own tracks, `railCut=[[x,y,width,depth]]` clips only the survey rail strokes. Keep the mask within the modeled part of the span so other tracks stay connected. For a replacement pond, `waterCut` removes inland water from the survey while preserving roads, lawn and ocean. Draw the replacement water at both detail levels. `pierCut` removes just the survey pier deck, for example when a new crossing replaces a historic landing. Use `clear` separately for obsolete lamps. `pavement(color)` accepts map lines on walkable and drivable surfaces. A lamp with `m.light(x,y,z,radius,"ffbf84",True)` emits a warm pool and visible bulb.
- A rigid motion track has 2–256 strictly increasing keys of time in seconds and X/Y/Z translation in local metres. The GPU reuses one mesh. In a scene use `map.setTime(seconds)` or `map.follow(id)`. Use a separate object for a stationary base. A repeated position at a later time creates a stop. This format carries translation, without skeletal deformation.
- A valid near and far model has 1–100,000 triangles. Keep silhouettes and major lights at both scales. `detail` is the screen-size threshold. Author fine parts under `m.detail`. Coordinates are quantized and delta-coded before gzip. A lighter version ships separately if it saves over 17%. The compiler rejects a full object above 450,000 compressed bytes. Most buildings can be far smaller.

## Sources and review

To find the evidence behind a generated building, use `npm run model -- lookup CITY TILE_X TILE_Y NUMBER`. The number counts building commands from zero in a level-3 tile. See [the archive guide](sources.md#generated-buildings). When a new landmark replaces it, check every source and keep a dedicated record in the new folder.

Every object, including a moving part, has one `source.json` next to its `model.py` or `model.json`. Use the [Flatiron record](../cities/new-york/landmarks/flatiron/source.json) as an example. New real-world objects start as drafts.

1. Find the publisher and permissions in `cities/CITY/source.json`. New York's pack includes Jersey City, Williamsburg and Downtown Brooklyn. Use public records for placement, measurements, masks and tracks. Check each grant at its source, including modification, commercial use and redistribution. For a standalone lot, include supported inputs such as [Wikidata positions](sources.md#wikidata-positions) in its local register in the same PR. New publishers and changes to shared city registers require separate data review.
2. Add each dataset with the `cite` command. Give a record key such as a BIN or survey sheet and a specific purpose. The command reads the dataset URL and terms from the reviewed city file. It leaves the review decision to you.
3. Add every factual or visual check as a reference. Record `kind` as `reference`, `terms` as `reference-only`, the direct HTTPS `url` and the specific `use`. Never move a data input into this category to bypass the rights check. Keep protected artwork, logos, textures and plans out of contributions.
4. Set `origin` to `survey`, explain what you measured, designed and estimated in `description`, and set `checked` to the review date in YYYY-MM-DD. MIT covers your own work. Keep all upstream rights and credits separate. For a wholly invented object with no outside inputs, use `origin` of `invented` and an empty sources array.
5. When revisiting earlier work, replace any derived coordinates, outlines, heights, tracks or identifiers with independently measured data if the original input lacks suitable rights. Leave unresolved models outside release folders. See [source policy](../NOTICE.md).

For example, after creating a model on the Flatiron site you can attach the footprint record and run the source checks.

```sh
npm run model -- cite new-york my-id nyc-footprints "BIN 1016278" "Site and outline"
npm run model -- sources
```

The source check reads JSON without executing recipes. It verifies the record and its match to the city register. Human review establishes what the contributor actually used. Inspect Python recipes and their imports in an isolated environment before running them.

Commit your object folder alone for an existing pack. For a [standalone lot](../.agents/skills/tiltshift-model/references/lot.md), include its city and source JSON files in the same PR. Follow the [model PR format](../.agents/skills/tiltshift-model/references/publish.md#prepare-the-review) and run `npm run model -- pr --dry-run` to inspect the local draft. Run `npm run model -- pr` to open or refresh a PR with matching light and dark screenshots at the top. This leaves the PR open for review. A maintainer or their agent runs `npm run release` or the Release workflow on GitHub, which merges it and publishes it to tiltshiftmaps.com, as described in [the publishing steps](../.agents/skills/tiltshift-model/references/publish.md).
