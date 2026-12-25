# Connect a lot to the map

A building outside the city packs brings only its own lot. Everything around it comes from the live world map. The SDK joins the two while the map is open:

- It leaves out the map's copy of any building that the model covers by 30% or more. Neighbors stay, including attached ones.
- It lets the neighbors stand in front of the model where they are closer.
- It continues the driveway to the street ahead, up to 45 metres away.
- It fades the lawn and flat paving into the ground around them.

So the model holds **no street and no OpenStreetMap data**. Do not look up the building in OpenStreetMap, trace it, or record its ID. The map changes, and its data cannot go into a model. State the site facts from permitted sources, then let the check compare them with today's map.

## One PR for a standalone landmark

Choose a unique lot ID, such as `tokyo-tower`, so another building in the same city can use its own project. Use the actual city name for display. Search both city packs and existing lots first. Paths under `examples/` belong to `integration`. Start with `npm run work -- start integration LOT --install` or use a separate Git worktree on `ts/integration/LOT` if that area is busy.

Set these variables in the new checkout before `new`, `cite`, checks and PR creation. Replace LOT with the same slug throughout.

```sh
export TILTSHIFT_PROJECT=examples/LOT TILTSHIFT_OUT="$PWD/.cache/LOT-tiles"
```

Create `cities/LOT/city.json` and `cities/LOT/source.json` under that project. For a [Wikidata position](../../../../docs/sources.md#wikidata-positions), put the pinned dataset in that local register and use the verified longitude and latitude as origin and center. Run `npm run model -- new LOT MODEL "Display name" LONGITUDE LATITUDE`, then cite each input. Include both JSON files and the model folder in the same PR. Keep downloaded files and generated tiles out of Git.

## In the recipe

Copy the layout of `examples/somerset`: a project folder with `cities/LOT/city.json`, `cities/LOT/source.json` and one model. Add to `PLACE`:

```python
    replace=[[-7.4, -8.8, 7.55, 3.62]],
    lot=dict(
        ground=[-15, -22, 18, 22],
        driveway=dict(path=[[-4.42, -9], [-4.42, -21.5]], width=6.16, color="484955"),
    ),
```

All points are metres in the model's own frame, with the street on the negative Y side.

- `replace` is the building's outline at ground level. It is required. The live map finds the building under it and leaves out only that one, so no OpenStreetMap ID is needed.
- `ground` is the lot: a west, south, east, north rectangle, or a list of points. Stop at the lot line, short of the road. Its outer third, up to 12 metres, fades into the map.
- `surface="plaza"` suits a city building that stands on the pavement. Keep `ground` about a metre wider than the building and leave `driveway` out.
- `driveway.path` runs down the middle, from the garage to the lot line. `width` and `color` match the paving that the model draws. A front path works too.

In the model, keep paving flat, under 15 cm high. Leave out the public sidewalk, the street and neighboring houses. The site is flat: a steep one needs separate work.

Lots near each other show together, up to 32 in a view. Keep each `ground` to its own lot, so neighbors don't overlap.

## Check it on the live map

```sh
(
  export TILTSHIFT_PROJECT=examples/LOT TILTSHIFT_OUT="$PWD/.cache/LOT-tiles"
  .venv/bin/python compiler/lot.py LOT &&
    npm run model -- shots LOT MODEL
)
```

This writes `lot.json` beside the recipe. Commit it, and never edit it by hand. Mistakes in the lot itself stop the check. It then compares the site with the live map and prints `Fix or explain` when:

- a map building stays and runs through the model
- the lot reaches into the road
- no street lies ahead of the driveway, or it crosses a neighbor

Fix the site facts from your own evidence. Do not nudge the model to fit the map. If the map is wrong or out of date, say so in the handoff. Without a network the live part is skipped, so run it again before handoff.

Open `lot-day.png`, `lot-night.png`, `lot-top.png` and `lot-wide.png`. The driveway should run straight out and meet the street as a real one would. Look for parts of an old building behind the model, a hard lawn edge and a change of color along the driveway.

## Publish

After committing, run `npm run model -- pr --dry-run` and then `npm run model -- pr` with the same `TILTSHIFT_PROJECT` and `TILTSHIFT_OUT` as above. The PR uses the live-map lot views.

A lot goes live like any other model, with the checkbox on its pull request or `npm run release`. See [publish.md](publish.md). The release uploads the tiles and adds the lot to `site/ui/lots.json`, so leave that file out of your pull request. Keep to one model in each project folder, and give its city an ID that no other place has.

Other apps can pass the same `lot.json` to `lotRegion(lot, tiles)` from the SDK and add the result to their catalog's `cities`.
