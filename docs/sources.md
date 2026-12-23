# Geographic inputs

The compiler reads the following public sources. The [credits and terms](../NOTICE.md) cover survey files, elevation, Natural Earth, external maps and rendering libraries. Only the named fields needed by the build are selected. Individual original models document additional references in their own folders.

## Model records

Each city has a machine-readable register with links to the publisher, permission evidence, uses and SHA-256 fingerprints of the retained inputs. Open [New York](../cities/new-york/source.json), [Boston](../cities/boston/source.json), [San Francisco](../cities/san-francisco/source.json) or [Austin](../cities/austin/source.json). Table fingerprints identify the filtered exports used in this build. Where a compiler streams selected point returns the fingerprint covers the index or metadata indicated by its file name. It does not cover every remote point.

Each named model has `cities/CITY/landmarks/ID/source.json`. A record distinguishes geographic data from factual checks and original design. The companion `tiles/CITY/landmarks/ID/source.json` binds those details to the recipe and both available levels of detail. A hash confirms a match to recorded bytes. Check the cited publisher terms separately. The map loads no source records while rendering.

```sh
npm run model -- sources
npm run model -- sources --release
```

The first command reads the register and source records without executing model code. The second also checks local place links, recipe hashes, published models and the survey archive index. See [how to add a model](objects.md#sources-and-review).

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

## Austin

See the [Austin survey guide](data/austin.md) for geographic coverage, input review and the local rebuild sequence.

## Jersey City and nearby Hudson County

The [New York register](../cities/new-york/source.json) identifies the [USGS northeast New Jersey](https://rockyweb.usgs.gov/vdelivery/Datasets/Staged/Elevation/LPC/Projects/NJ_NE6County_B23/NJ_NE6Co_2_B23/LAZ/) survey files and a separate set of [2014 Post-Sandy sheets](https://www.fisheries.noaa.gov/inport/item/49867). See [USGS terms](https://www.usgs.gov/faqs/what-are-terms-uselicensing-map-services-and-data-national-map). Each grid square selects one survey. The compiler uses classified building returns where available and estimates planar roofs from the older survey elsewhere. References starting with `3DEP/2014:` include an older sheet. A plus sign identifies adjoining sheets in one volume. The result represents visible roof shapes. It can split a building or join neighboring roofs and may miss more recent construction.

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

## World at low zoom

[Natural Earth](https://www.naturalearthdata.com/about/terms-of-use/) land, countries, rivers, lakes, populated places and shaded relief. The color ramps, simulated city lights and atmosphere are original. See [world.py](../compiler/world.py) and [globe.py](../compiler/globe.py).
