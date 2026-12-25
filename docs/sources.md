# Geographic inputs

The compiler reads the following public sources. The [credits and terms](../NOTICE.md) cover survey files, elevation, Natural Earth, external maps and rendering libraries. Only the named fields needed by the build are selected. Individual original models document additional references in their own folders.

## Model records

Each city has a machine-readable register with links to the publisher, permission evidence, uses and SHA-256 fingerprints of the retained inputs. Open [New York](../cities/new-york/source.json), [Boston](../cities/boston/source.json), [San Francisco](../cities/san-francisco/source.json), [Austin](../cities/austin/source.json) or [Washington, DC](../cities/washington-dc/source.json). Table fingerprints identify the filtered exports used in this build. Where a compiler streams selected point returns the fingerprint covers the index or metadata indicated by its file name. It does not cover every remote point.

Each named model has `cities/CITY/landmarks/ID/source.json`. A record distinguishes geographic data from factual checks and original design. The companion `tiles/CITY/landmarks/ID/source.json` binds those details to the recipe and both available levels of detail. A hash confirms a match to recorded bytes. Check the cited publisher terms separately. The map loads no source records while rendering.

```sh
npm run model -- sources
npm run model -- sources --release
```

The first command reads the register and source records without executing model code. The second also checks local place links, recipe hashes, published models and the survey archive index. See [how to add a model](objects.md#sources-and-review).

### Wikidata positions

A standalone lot anywhere in the world can use a [Wikidata CC0](https://www.wikidata.org/wiki/Wikidata:Licensing) coordinate in the same PR as its model. Use only the Earth position (P625). Check the statement's references, rank, precision and actual location. Reject imported coordinates from restricted maps, ambiguous locations and points too coarse for the site. A position gives no rights to linked images, outlines or other geometry.

Open the item's [revision-specific JSON](https://www.wikidata.org/wiki/Wikidata:Data_access#Linked_Data_interface_(URI)) and verify the item ID and `lastrevid`. Hash the downloaded bytes before reformatting. For example, to reproduce the Eiffel Tower snapshot:

```sh
mkdir -p .cache
curl -fsSL 'https://www.wikidata.org/wiki/Special:EntityData/Q243.json?revision=2582517712' -o .cache/Q243.json
shasum -a 256 .cache/Q243.json
```

Put an entry like this in the lot register's `datasets`. Substitute the actual item, revision, digest and use. Keep the snapshot outside Git.

```json
{
  "tower-position": {
    "name": "Wikidata contributors, Eiffel Tower (Q243)",
    "url": "https://www.wikidata.org/wiki/Special:EntityData/Q243.json?revision=2582517712",
    "terms": "CC0-1.0",
    "termsUrl": "https://www.wikidata.org/wiki/Wikidata:Licensing",
    "use": "WGS84 center from P625 only, citing IGN.",
    "sha256": {"Q243.json": "47db25da2fd469a29890a2798e0ad581ab357ff0edcf8be11e590e8221276470"}
  }
}
```

Credit Wikidata contributors in the lot's `city.json` sources. With the lot environment set, pass the UUID after the dollar sign in the chosen `claims.P625[].id` to `cite` after creating the model.

```sh
npm run model -- cite paris-eiffel-tower eiffel-tower tower-position \
  "Q243 revision 2582517712, P625 statement 9FC2F889-8A5B-47C7-B4DA-90C6A6562137" \
  "WGS84 center of tower and plaza"
```

The offline check matches the item and revision in the citation to the pinned URL and checks the statement ID and digest formats. Reviewers verify the snapshot, position and upstream evidence.

## Verify a shared preview

From the checkout that built the release, replace the example address with the HTTP or HTTPS root that serves `tiles/`.

```sh
npm run model -- sources --preview http://127.0.0.1:4827/
```

This runs the release checks first. It then requests the catalog, city manifests, city registers, model receipts and every listed mesh at both detail levels. A missing, redirected or changed file fails the check. Requests use the audited local paths and ask for the stored bytes without extra HTTP compression. Pass the final base URL without a query, credentials or a fragment. No external source sites are contacted.

The preview comparison covers the named model layer. It skips the basemap tiles, offline survey archives, application bundle and unrelated files. Check the map visually in both themes as well.

## Generated buildings

Source records also cover the buildings generated from regional surveys. To look up the first building command in Boston tile `3/0_0.bkt`, run this from the repository root.

```sh
npm run model -- lookup boston 0 0 0
```

The last three values are tile X, tile Y and a zero-based building number. Count only building commands in the decoded full-detail tile. A multi-tier site can have several entries. These numbers belong to one pack version and can change on rebuild.

Each entry is a `3/X_Y/NUMBER/source.json` file inside a compressed district archive under `sources/CITY/`. The city's index binds the archives to the source register, exact tile bytes and building counts. The compiler writes a record only when it reconstructs the same building command byte for byte. The map has no dependency on these archives at runtime.

## US land cover

The optional web layer uses the [ESA WorldCover 10 m 2021 v200 classification](https://doi.org/10.5281/zenodo.7254221), by Zanaga et al. (2022). [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) permits commercial use, adaptation and redistribution with credit. Retain the [attribution and changes](../compiler/us_cover_credits.txt), including the license link, and indicate further changes. See [ESA’s instructions](https://esa-worldcover.org/en/data-access).

© ESA WorldCover project 2021 / Contains modified Copernicus Sentinel data (2021) processed by ESA WorldCover consortium

The compiler reads 205 [public source grids](https://registry.opendata.aws/esa-worldcover-vito/) with [recorded SHA-256 checksums](../compiler/us_cover_sources.json). It clips to the 50 states and Washington, DC using the [2025 Census TIGER/Line® state boundaries](https://www.census.gov/geographies/mapping-files/2025/geo/tiger-line-file.html). Alaska includes both sides of the date line. Eight source cells touching waters or small outlying islands in northwestern Hawaii are absent from the source archive and retain the underlying map. The boundaries are for visualization and land cover reflects 2021, so small shoreline features or recent development may differ.

The [compiler](../compiler/us_cover.py) samples at pixel centers in Web Mercator, assigns a custom palette, and leaves built-up areas, permanent water and missing data transparent. Lower zooms use the most common class in each group of four pixels. The 3D renderer uses small versions projected into each local survey, with separate sizes for compact displays. A single palette supplies both themes.

With the pinned compiler dependencies and a current city catalog, run the following from the repository root. Start with an empty output directory when inputs or the palette change. Running again with the same inputs resumes completed blocks.

```sh
python compiler/us_cover.py .cache/cover --fetch --catalog tiles/catalog.json --jobs 6
PYTHONPATH=compiler python tests/test_us_cover.py
PYTHONPATH=compiler python tests/data/verify_cover.py .cache/cover
node scripts/land-cover.mjs .cache/cover
```

Only publish the contents of `.cache/cover/tiles/` with the attribution intact. The source rasters, intermediate files and build records stay offline. The web layer has its own release path, independent of the normal city packs.

For the Tiltshift bucket, choose a fresh release name, update the credit file and use `node scripts/land-cover.mjs .cache/cover --publish cover/us-2021-v200/RELEASE`. The publisher uploads only the indexed PNGs, city images, credit file and manifests. It writes the national index last. Leave existing releases immutable.

For a complete readback check, export the release prefix with S3 ListObjectsV2 and the query `Contents[].[Key,Size,ETag]` to a JSON array. Run `node scripts/land-cover.mjs .cache/cover --verify cover/us-2021-v200/RELEASE listing.json`. The verifier compares file sizes and single-part ETags against the checked local files and rejects missing or extra keys. Run `PYTHONPATH=compiler python tests/data/verify_cover.py .cache/cover --public https://tiles.tiltshiftmaps.com/cover/us-2021-v200/RELEASE/` to check sample PNGs and browser access for each state and DC. Point the SDK and notices at that release only after verification.

## Austin

See the [Austin survey guide](data/austin.md) for geographic coverage, input review and the local rebuild sequence.

## Jersey City and nearby Hudson County

The [New York register](../cities/new-york/source.json) identifies the [USGS northeast New Jersey](https://rockyweb.usgs.gov/vdelivery/Datasets/Staged/Elevation/LPC/Projects/NJ_NE6County_B23/NJ_NE6Co_2_B23/LAZ/) survey files and a separate set of [2014 Post-Sandy sheets](https://www.fisheries.noaa.gov/inport/item/49867). See [USGS terms](https://www.usgs.gov/faqs/what-are-terms-uselicensing-map-services-and-data-national-map). Each grid square selects one survey. The compiler uses classified building returns where available and estimates planar roofs from the older survey elsewhere. References starting with `3DEP/2014:` include an older sheet. A plus sign identifies adjoining sheets in one volume. The result represents visible roof shapes. It can split a building or join neighboring roofs and may miss more recent construction.

## Subway and light rail stops

The explorer's stop names come from [National Transit Map Stops](https://doi.org/10.21949/1529049) by the Bureau of Transportation Statistics, checked on December 23, 2026. The [layer's record](https://services.arcgis.com/xOi1kZaI0eWDREZv/ArcGIS/rest/services/NTAD_National_Transit_Map_Stops/FeatureServer) states CC BY 3.0 US. [compiler/stations.py](../compiler/stations.py) lists the agencies and writes [one point per station](../site/ui/stations.json). It leaves out entrances, buses, commuter rail and Muni's street stops. The colors of the dots come from [National Transit Map Routes](https://doi.org/10.21949/1529048), under the same license, for the lines whose tracks pass each station. New York's express trains pass stations without a stop, so there the lines and transfers come from [MTA Subway Stations](https://data.ny.gov/d/39hk-dx4f) under the [OPEN-NY terms](https://data.ny.gov/download/77gx-ii52/application%2Fpdf), also checked on December 23, 2026. The file is part of the website, independent of the city packs.

```sh
python compiler/stations.py --catalog tiles/catalog.json
```

## Rebuild the records

For a New York survey rebuild, prepare the standard municipal, street, elevation and laser inputs first. Rebuild the municipal building index with the current compiler to retain DOITT, BIN and lot identifiers. Run `python compiler/hudson.py new-york --fetch` after the streets index is available and before packing. Omit `--fetch` if the registered files are in the raw cache. This is a large, offline operation.

After finalizing the full-detail tiles, coverage counts and compression, rebuild and check the records against the same survey cache. Use the same `--with-lidar` setting used when packing the city.

```sh
python compiler/records.py new-york --with-lidar --jobs 3
python compiler/records.py new-york --verify
npm run model -- sources --release
```

The deep check decodes all building commands and validates every archive entry. The regular release check verifies archive, tile and source hashes and reconciles totals. A change to the register requires refreshing the affected city's index. An object-only contribution leaves the regional pack alone.

## NYC Open Data

[City terms](https://www.nyc.gov/home/terms-of-use.page) and [open data FAQ](https://www.nyc.gov/opendata/get-started/FAQs).

| Use | Dataset |
| --- | --- |
| centerline | [inkn-q76z](https://data.cityofnewyork.us/d/inkn-q76z) |
| water | [pjs3-c3z5](https://data.cityofnewyork.us/d/pjs3-c3z5) |
| shore | [59xk-wagz](https://data.cityofnewyork.us/d/59xk-wagz) |
| park | [enfh-gkve](https://data.cityofnewyork.us/d/enfh-gkve) |
| play | [j55h-3upk](https://data.cityofnewyork.us/d/j55h-3upk) |
| fields | [weh8-3ujf](https://data.cityofnewyork.us/d/weh8-3ujf) |
| green | [mk9u-qu7i](https://data.cityofnewyork.us/d/mk9u-qu7i) |
| trail | [vjbm-hsyr](https://data.cityofnewyork.us/d/vjbm-hsyr) |
| boro | [gthc-hcne](https://data.cityofnewyork.us/d/gthc-hcne) |
| pier | [6hbv-tek4](https://data.cityofnewyork.us/d/6hbv-tek4) |
| bike | [mzxg-pwib](https://data.cityofnewyork.us/d/mzxg-pwib) |
| seat | [esmy-s8q5](https://data.cityofnewyork.us/d/esmy-s8q5) |
| pool | [6uj9-35vn](https://data.cityofnewyork.us/d/6uj9-35vn) |
| plaza | [k5k6-6jex](https://data.cityofnewyork.us/d/k5k6-6jex) |
| rail | [anc7-97cy](https://data.cityofnewyork.us/d/anc7-97cy) |
| station | [dwer-xbgx](https://data.cityofnewyork.us/d/dwer-xbgx) |
| signal | [de3m-c5p4](https://data.cityofnewyork.us/d/de3m-c5p4) |

## DataSF

[San Francisco open data](https://data.sf.gov/). Check the license on each linked table.

| Use | Dataset |
| --- | --- |
| centerline | [3psu-pn9h](https://data.sf.gov/d/3psu-pn9h) |
| curb | [emxt-b6yg](https://data.sf.gov/d/emxt-b6yg) |
| park | [3nje-yn2u](https://data.sf.gov/d/3nje-yn2u) |
| fields | [38b7-6db3](https://data.sf.gov/d/38b7-6db3) |
| trail | [rny7-88gk](https://data.sf.gov/d/rny7-88gk) |
| signal | [ybh5-27n2](https://data.sf.gov/d/ybh5-27n2) |
| land | [txuc-3kzm](https://data.sf.gov/d/txuc-3kzm) |
| water | [xgse-mjer](https://data.sf.gov/d/xgse-mjer) |
| row | [h8n7-e4ns](https://data.sf.gov/d/h8n7-e4ns) |

## Washington, DC

The [District register](../cities/washington-dc/source.json) lists the 19 [Open Data DC](https://opendata.dc.gov/) layers, their publishers, the fields and selections used, and the fingerprints of the reviewed inputs. Each District record carries [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) attribution. Keep the credits in the map, the register and the individual source records. The original recipes and code are MIT. The District data retains its own terms.

This pack covers a 16.384 by 14.336 km frame around central Washington. Building coverage stops at the District survey. The Census edges and landmarks add context in Arlington at the west ends of the crossings. Two USGS 3DEP tiles supply the 32 m terrain grid. The [layer definitions](../compiler/dc_sources.py) identify the exact Open Data DC items and ArcGIS layers.

* **Buildings.** The compiler checks the feature class and capture date when joining the 2023 roof polygons to the 2024 summary table by `OBJECTID` and `OID_ORIG`. It uses the normalized median height when available. Only attributes are requested from the 3D service. The illustrated landmarks replace selected background buildings. Each replacement cites a full-detail tile and command number.
* **Streets and water.** Road polygons, walkways, functional classes, bridge entrances, rail and waterbodies supply the street and shoreline detail. Continuous dock outlines are closed at the landward end. Incomplete and self-crossing fragments are excluded.
* **Grounds and trees.** Park and federal reservation polygons, Capitol grounds, recreation fields and ten selected estate and campus parcels provide ground cover. The forest layer uses spaced peaks from the 2022 tree survey, with separate municipal street tree records. Extra plantings in the landmark recipes are illustrative.
* **Landmarks.** The landmarks include visitor attractions, civic architecture, historic sites, parks, venues and bridges. Some campuses are represented by one building. Heights, ornament, plantings and lighting vary in precision. The White House follows the 2023 survey, including the East Wing as it stood then. The scene combines several survey years.

The model of the [National Capitol Columns](../cities/washington-dc/landmarks/capitol-columns/source.json) depicts the surviving stones of the 1828 portico on a plain base. It omits the later stairway and water features. The [Sculpture Garden](../cities/washington-dc/landmarks/sculpture-garden/source.json) scene shows the fountain and café without the art collection. The [African American History and Culture museum](../cities/washington-dc/landmarks/african-american-history/model.py) uses an original crossed lattice in place of the decorative panel designs. Venue names identify places on the map. The models omit sponsor marks and sign lettering.

### Build the District pack locally

Use the repository's Python 3.13 environment with [cartography dependencies](../compiler/requirements.txt). Start with the other packs and catalog in `tiles/` for a full local source check. The first fetch needs several GB of cache space. It reuses files in the raw cache. The prepare step checks the fingerprints before indexing. If an upstream file changes, compare the new survey and terms to the reviewed inputs before updating the register. The separate `python compiler/washington.py register` command replaces the register after a source review.

```sh
python compiler/washington.py fetch
python compiler/washington.py prepare
python compiler/pack.py washington-dc --jobs 3
python compiler/atlas.py washington-dc
python compiler/counts.py washington-dc
python compiler/optimize.py washington-dc --jobs 3
python compiler/bounds.py washington-dc
python compiler/records.py washington-dc --jobs 3
python compiler/records.py washington-dc --verify
npm run model -- sources
python compiler/landmarks.py washington-dc
python compiler/washington.py catalog
npm run model -- sources --release
CITIES=washington-dc npm run test:tiles
```

For a model-only change with the pack already in place, use the [object workflow](objects.md). For example, `npm run model -- shots washington-dc us-capitol` renders four angles and lighting conditions. `npm run model -- preview washington-dc us-capitol` serves a temporary interactive preview on loopback.

## Analyze Boston

[PDDL 1.0](https://opendatacommons.org/licenses/pddl/1-0/).

* [park](https://data.boston.gov/dataset/66a3324e-066f-4caf-897b-a2b4dcb8bc42/resource/ccc038ce-5602-42d0-b4c6-87f60c116ea3/download/open_space.geojson)
* [centerline](https://data.boston.gov/dataset/b9b8b634-f28a-410f-9727-b53d0d006308/resource/e850cfd2-2c6e-4af6-9ac4-e03019412d1e/download/boston_street_segments_sam_system.geojson)
* [furniture](https://data.boston.gov/dataset/0ab7eb75-f3f3-4aea-8bf1-ae11dbfe1e32/resource/0826fc19-4ff8-44a5-b9c4-916960d8cfb3/download/park_features.geojson)
* [land](https://data.boston.gov/dataset/a70595d2-fd38-4bcb-8a81-6f7807621d38/resource/dade0744-a486-44c7-be7d-07240a89dca4/download/city_of_boston_outline_boundary_water_excluded.geojson)

## U.S. Census Bureau

[2025 TIGER/Line](https://www.census.gov/geographies/mapping-files/2025/geo/tiger-line-file.html) county edges, area water and state landmarks. County FIPS codes by pack.

* NYC · 36005 36047 36061 36081 36085 36119 36059 34003 34017 34013 34039 34031 34023 34025
* BOS · 25025 25021 25017 25009
* SF · 06075 06041 06001 06081 06013
* DC · 51013 (Arlington County approaches, edges and state landmarks)

## World at low zoom

The illustrated globe uses the same greens, sand colors and coastal blues as the regional map. Its source imagery shows a warmer season in each hemisphere. Snow, weather and city lights are not live observations.

* **Surface color** · NASA Earth Observatory. [Blue Marble Next Generation](https://science.nasa.gov/earth/earth-observatory/blue-marble-next-generation/base-map/) by Reto Stöckli, NASA Goddard Space Flight Center. Tiltshift blends July 2004 in the north with January 2004 in the south between 12° S and 12° N. Local differences in color guide the painted terrain palette. We use elevation to shade the land and lighten high peaks.
* **Lights** · NASA Earth Observatory. [Black Marble 2016](https://science.nasa.gov/earth/earth-observatory/earth-at-night/maps/), 3 km grayscale, by Joshua Stevens with Suomi NPP VIIRS data from Miguel Román, NASA Goddard Space Flight Center. We tint the lights and add a soft glow. Retain the NASA Earth Observatory credit for these two sources. See the [NASA guidelines](https://science.nasa.gov/earth/faq/). No endorsement is implied.
* **Land and ocean elevations** · NOAA National Centers for Environmental Information. 2022. [ETOPO 2022 15 Arc-Second Global Relief Model](https://doi.org/10.25921/fd45-gt74). NOAA National Centers for Environmental Information. Accessed 23 December 2026. We use the 60 arc-second surface grid to shade slopes and color ocean depths. See the [dataset citation and CC0 dedication](https://www.ncei.noaa.gov/metadata/geoportal/rest/metadata/item/gov.noaa.ngdc.mgg.dem%3Aetopo_2022/html).
* **Shorelines and context** · [Natural Earth](https://www.naturalearthdata.com/about/terms-of-use/), public domain. Land, lakes and Antarctic ice shelves at 1:10 million mask the raster. Country boundaries, rivers, places and fallback land and lake polygons use 1:110 million data.

[globe.py](../compiler/globe.py) checks the source files against SHA-256 digests, reprojects them and writes WebP tiles for zoom levels 0 through 4. Each 1024-pixel image covers one 512-pixel map tile. [world.py](../compiler/world.py) builds the accompanying vector layer. The runtime reads both from the same tile store. The atmosphere and directional lighting are simulated.

To rebuild just the overview, run the following from the project root in the compiler environment. Set `TILTSHIFT_OUT` to stage both outputs outside the active tile tree. The first run fetches the sources. Later runs can reuse the local cache.

```sh
python compiler/globe.py
PYTHONPATH=compiler python -c 'from world import earth; earth()'
```

### World terrain

The explorer reads [Mapzen Terrain Tiles](https://registry.opendata.aws/terrain-tiles/) directly from AWS Open Data (accessed 24 December 2026). The SDK and tile packages contain no elevation files from that service. The browser requests Terrarium PNGs at up to zoom 15. Detail varies by country. Much of the world uses data of about 30 m or coarser.

The tiles combine these sources. The map credit links to the [full terms](https://github.com/tilezen/joerd/blob/master/docs/attribution.md).

* United States 3DEP (formerly NED) and global GMTED2010 and SRTM terrain data courtesy of the U.S. Geological Survey
* Global ETOPO1 terrain data, U.S. National Oceanic and Atmospheric Administration
* ArcticDEM terrain data. DEM(s) were created from DigitalGlobe, Inc., imagery and funded under National Science Foundation awards 1043681, 1559691, and 1542736
* Australia terrain data © Commonwealth of Australia (Geoscience Australia) 2017
* Austria terrain data © offene Daten Österreichs – Digitales Geländemodell (DGM) Österreich
* Canada terrain data contains information licensed under the Open Government Licence – Canada
* Europe terrain data produced using Copernicus data and information funded by the European Union - EU-DEM layers
* Mexico terrain data source: INEGI, Continental relief, 2016
* New Zealand terrain data Copyright 2011 Crown copyright (c) Land Information New Zealand and the New Zealand Government (All rights reserved)
* Norway terrain data © Kartverket
* United Kingdom terrain data © Environment Agency copyright and/or database right 2015. All rights reserved

Keep the source attribution visible when using custom controls.
