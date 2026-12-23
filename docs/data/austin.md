# Austin survey pack

This local build covers central Austin, the university, the airport, Q2 Stadium,
Circuit of the Americas and the Wildflower Center. It uses the standard Tiltshift
tile and model formats. Compiling the pack does not publish it.

## Data and limitations

The [register](../../cities/austin/source.json) links each input to its selection,
fingerprint and terms. [Credits](../../NOTICE.md) travel with the map. The five
reviewed City of Austin datasets use the [City open data terms](https://datahub.austintexas.gov/stories/s/ranj-cccq).
Check each dataset for exceptions at refresh time. The City and contributing
departments provide these features for geographic reference without a warranty.
The register restricts the grant to those particular datasets and URLs.

- The Watershed Protection Department's early 2023 planimetrics supply the
  background buildings. The compiler takes `MAX_HEIGHT` in feet above local
  grade. Heights can describe a whole complex or one high point on a roof.
  Small survey features, courtyards and later construction may be absent.
  Each generated volume has a [lookup record](../sources.md#generated-buildings)
  keyed by full-detail tile and ordinal.
- The second planimetry layer supplies paths, courts, large pools, airfield
  pavement and docks. Central districts have additional sidewalk, roadbed and
  parking detail. For a few landmarks, individual surface records identify
  open-sided structures missing from the building table. The circuit asphalt
  joins court IDs 453154, 514670, 532050, 553197 and 736439 to deck IDs
  524731, 695031, 579121, 689724 and 681503. White edge lines, the green
  infield and the 15 m verge are illustrative. Austin Technology
  Services address points help identify sites. A street address may fall at
  an entry or inside a much larger property.
- Austin Parks and Recreation supplies park boundaries. Austin Climate Action
  and Resilience supplies public tree points where available. Trees well
  inside mapped water are filtered. The position of each bank is approximate.
- The U.S. Census Bureau supplies 2025 TIGER/Line® edges and inland water for
  Travis County, plus area landmarks for Texas. Only the airport, state
  grounds and campus selections contribute additional green areas. Street
  widths and crossing levels are estimates. No sea-level plane is drawn.
  At four reaches of the Colorado River (HYDROID 110486153696), the
  [bank pass](../../compiler/austin_banks.py) compares two-metre cells of
  USGS classified ground and water against the Census outline. Only nearby
  patches connected to the existing shoreline are used. The water surface
  follows the relief grid. Banks, lake levels and the channel below the dam
  are estimates, especially in the gaps between survey returns.
- U.S. Geological Survey 3DEP terrain is sampled at 32 m. Named models use
  selected 2017 TX Central B1 survey sheets where indicated in their own
  records. The same sheets supply high-vegetation maxima missing from the
  tree inventory and a ground tint under dense stands. Tree types, lighting
  and planting are illustrative. Surveyed park preserves may have additional
  procedural trees. Vegetation coverage varies by district.
- Factual references inform the identity, style and materials of the named
  models. Each original recipe documents its own measurements and estimates.
  No image textures, third-party meshes or traced artwork are required.

## Local rebuild

Use the project environment from the root of a checkout with the base catalog
and other cities' tiles already installed. Keep the raw snapshot if it is
available. A fresh export from a dynamic service may differ even when the
query parameters are unchanged. The input check stops on a missing or changed
snapshot. Review the data and rights before updating the register or the
associated records.

```sh
py=.venv/bin/python
$py compiler/austin.py fetch
$py compiler/austin.py index
$py compiler/elevation.py austin
$py compiler/austin_canopy.py
$py compiler/pack.py austin --with-lidar --jobs 4
$py compiler/counts.py austin
$py compiler/atlas.py austin
$py compiler/optimize.py austin --jobs 4
$py compiler/bounds.py austin
$py compiler/records.py austin --with-lidar --jobs 4
$py compiler/records.py austin --verify
npm run model -- sources
$py compiler/landmarks.py austin
$py compiler/austin.py catalog
npm run model -- sources --release
```

The fetcher pages the municipal exports in fixed windows, deduplicates building
features by OBJECTID during indexing, and checks the USGS file list. The canopy
and bank stages download the selected compressed point clouds on demand and verify
their individual fingerprints. The catalog step replaces only the Austin entry.
For recipe-only edits, use the object workflow in [the model guide](../objects.md).
Keep generated tiles, point clouds and screenshot caches out of the source tree's
tracked files. See [preview verification](../sources.md#verify-a-shared-preview)
for the loopback check.
