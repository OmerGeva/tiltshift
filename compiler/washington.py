"""Prepare Washington's survey indices and local preview pack."""

import argparse
from concurrent.futures import ThreadPoolExecutor
import json

from common import RAW, City, compact_json
from dc_sources import HEIGHTS, LICENSE, SURVEYS
from fetch import download
from sources import COUNTIES, tiger


def context_files():
    """Use the existing regional cartography for the Virginia approaches."""
    counties = COUNTIES["dc"].split()
    for county in counties:
        yield tiger(county, "edges")
    for state in sorted({county[:2] for county in counties}):
        yield tiger(state, "arealm")


def fetch_heights():
    """Retain only public summary attributes. Geometry is never requested."""
    filename = RAW / "dc-heights.json"
    if filename.is_file() and filename.stat().st_size:
        return filename
    query = dict(f="json", where="1=1", returnGeometry="false",
                 outFields="OBJECTID,OID_ORIG,GIS_ID,FEATURECODE,CAPTUREYEAR,MEDIAN_Z,MEAN_Z,MAX_Z",
                 orderByFields="OBJECTID", resultRecordCount=2000)
    rows = {}
    while True:
        page = download(HEIGHTS + "/query", f"dc-z-{len(rows):06d}.json", {**query, "resultOffset":len(rows)})
        data = json.loads(page.read_bytes())
        if "features" not in data:
            raise ValueError(data.get('error', 'Invalid height page'))
        for f in data['features']:
            record = f['attributes']
            key = record["OID_ORIG"]
            if key in rows or record["GIS_ID"] != f"BldgPly_{key}":
                raise ValueError(f"Ambiguous height identifier at {key}")
            rows[key] = record
        if not data.get("exceededTransferLimit"):
            break
        if not data["features"]:
            raise ValueError("Empty height page")
    tmp = filename.with_suffix(".json.part")
    tmp.write_bytes(compact_json(rows))
    tmp.replace(filename)
    return filename


def fetch(key):
    if key == 'dc-heights':
        return fetch_heights()
    return download(SURVEYS[key].download, key + ".geojson")


def fetch_all(city):
    from elevation import elevation_file

    for tile in city.config["elevation"]:
        elevation_file(tile)
    for url, filename in context_files():
        download(url, filename)
    with ThreadPoolExecutor(3) as pool:
        for item in pool.map(fetch, SURVEYS):
            print(item.name, item.stat().st_size, flush=True)


def seal(city):
    """Register the checked snapshots. Refreshing an input requires reviewing its item terms again."""
    from datetime import date
    import requests
    from provenance import digest, GOV, GRANTS

    datasets = {}
    for key, layer in SURVEYS.items():
        response = requests.get(layer.metadata, timeout=30)
        response.raise_for_status()
        layer.check_metadata(response.json())
        source = RAW / ("dc-heights.json" if key == "dc-heights" else key+".geojson")
        datasets[key] = dict(name=layer.name, url=layer.url, terms="CC-BY-4.0", termsUrl=LICENSE,
                             credit=layer.credit, use=layer.use, sha256={source.name:digest(source)})
    datasets["tiger"] = dict(
        name="U.S. Census Bureau TIGER/Line 2025",
        url="https://www.census.gov/geographies/mapping-files/2025/geo/tiger-line-file.html",
        terms="US-Public-Domain", termsUrl=GRANTS["US-Public-Domain"]["www.census.gov"],
        use="Arlington County roads, rail and park context for the Virginia ends of the Potomac crossings.",
        sha256={name:digest(RAW/name) for _, name in context_files()})
    datasets["usgs-dem"] = dict(
        name="USGS 3DEP one third arc second DEM",
        url="https://data.usgs.gov/datacatalog/data/USGS%3A3a81321b-c153-416f-98b7-cc8e5f0e17c3",
        terms="US-Public-Domain", termsUrl=GOV, use="Resampled topography at a 32 m spacing.",
        sha256={t+".tif":digest(RAW / (t+".tif")) for t in city.config["elevation"]})
    record = dict(version=1, city=city.id, checked=date.today().isoformat(),
                  scope="Open Data DC vector surveys and numeric heights, filtered, projected and generalized by "
                        "Tiltshift. Keep the District's credits and CC BY 4.0 terms with copies. Data available "
                        "from U.S. Geological Survey, National Geospatial Program. Original models and code are MIT. "
                        "This illustration includes estimates and historical observations. Unsuitable for critical use.",
                  datasets=datasets)
    (city.path / "source.json").write_text(json.dumps(record, indent=2, ensure_ascii=False)+"\n")


def verify(city):
    from provenance import digest, register
    for layer in register(city.path).values():
        for name, expected in layer["sha256"].items():
            if digest(RAW/name) != expected:
                raise ValueError(f"Snapshot changed at {name}. Review changes before rebuilding.")


def rows(city, name, fields):
    from streets import shape_file
    return shape_file(city, f"dc-{name}.geojson", fields.split())


def structures(city):
    from datetime import datetime, timezone
    from store import Index
    from streets import parts

    heights = json.loads((RAW/"dc-heights.json").read_bytes())
    buildings = Index(city, "survey", write=True)
    for g, r in rows(city, "footprints", "OBJECTID FEATURECODE DESCRIPTION CAPTUREYEAR"):
        key = str(r["OBJECTID"])
        stats = heights[key]
        epoch = stats["CAPTUREYEAR"]
        if stats["FEATURECODE"] != r["FEATURECODE"] or (
                epoch and datetime.fromtimestamp(epoch / 1000, timezone.utc).date() != r["CAPTUREYEAR"].date()):
            raise ValueError(f"Footprint does not match height record {key}")
        if r["DESCRIPTION"] in ("Fountain", "Bleacher", "Canopy Structure"):
            continue
        h = stats["MEDIAN_Z"] or 0
        role = "garage" if r["DESCRIPTION"] == "Parking Garage" else ""
        if r["DESCRIPTION"] == "Memorial" and h < 2:
            continue
        for poly in parts(g):
            if poly.area >= 5 and city.contains(*poly.centroid.coords[0]):
                buildings.add("building", poly, [key, round(h, 2), 0, 0, role, []])
    buildings.close()


def plant(city):
    from store import Index

    trees = Index(city, "trees", write=True)
    for g, item in rows(city, "trees", "TBOX_STAT CONDITION DBH SCI_NM"):
        if item["TBOX_STAT"] != "Plant" or item["CONDITION"] in ("Dead", "Stump", "Vacant"):
            continue
        trees.add("tree", g, [max(0., item["DBH"] or 0), item["SCI_NM"] or ""])
    trees.close()


def pier_decks(geom):
    """Close a surveyed pier at its landward end, skipping incomplete fragments."""
    from math import dist
    import shapely as sh
    from store import lines

    # A single feature can follow a dock in several connected pieces.
    for line in lines(sh.line_merge(geom)):
        if len(line.coords) < 3 or dist(line.coords[0], line.coords[-1]) > .45 * line.length:
            continue
        deck = sh.Polygon(line)
        if deck.is_valid and deck.area > 2:
            yield deck


# Normalized square, suffix and lot identifiers from Existing Land Use.
# Only use the parcel as a backdrop. Walks, buildings and driveways have
# their own geometry and these grounds need not be open to the public.
GROUNDS = {
    "1944 0025": "National Cathedral",
    "3821 0040": "Basilica",
    "1321 0833": "Georgetown University",
    "1281 0835": "Tudor Place",
    "2155 0812": "Dumbarton Oaks",
    "2245 0001": "Hillwood",
    "PAR 01210028": "Soldiers’ Home",
    "0173S 0800": "Pan American Union",
    "PAR 01460072": "Franciscan Monastery",
    "3593 0004": "Gallaudet University",
}


def lawns(city):
    seen = set()
    for geom, row in rows(city, "land-use", "SSL"):
        lot = " ".join((row["SSL"] or "").split())
        if lot in GROUNDS:
            if lot in seen:
                raise ValueError(f"Ambiguous District lot for {GROUNDS[lot]}")
            seen.add(lot)
            yield geom
    missing = [name for lot, name in GROUNDS.items() if lot not in seen]
    if missing:
        raise ValueError(f"Missing District lots for {missing}")


def landscape(city, db):
    from streets import area
    import re

    for g, r in rows(city, 'water', "DESCRIPTION OBJECTID"):
        main = r['DESCRIPTION'] == 'River' and g.area > 1_000_000
        area(db, 'sea' if main else 'water', g, r['DESCRIPTION'])
    for g, r in rows(city, "hydro", "DESCRIPTION OBJECTID"):
        if r["DESCRIPTION"] == "Dock or Pier":
            for deck in pier_decks(g):
                area(db, "pier", deck, identifier=r["OBJECTID"], tol=.09)
    for g, r in rows(city, "capitol", "GIS_ID"):
        area(db, "park", g)
    for g, r in rows(city, "parks", "NAME ACTIVE WOODLAND"):
        if r['ACTIVE'] != "N":
            area(db, 'wood' if r['WOODLAND'] == "Y" else 'park', g, r['NAME'])
    for g, r in rows(city, 'nps', 'NAME LABEL'):
        label = r['LABEL'] or ""
        woodland = re.search(r"rock creek|glover parkway|fort dupont|fort circle|palisades parkway|archbold|whitehaven",
                             r['NAME'] or "", re.I)
        if not label or label in ('Triangle','Center Parking','Curb Parking','Park') or g.area < 6000:
            label = ""
        area(db, "wood" if woodland else "park", g, label)
    for g in lawns(city):
        area(db, "lawn", g)
    for g, r in rows(city, 'fields', 'DESCRIPTION'):
        name = r['DESCRIPTION'].lower().split()[0]
        if name != "other":
            area(db, 'track' if name == 'track' else 'court', g, '', name)


def transport(city, db):
    import shapely as sh
    from store import Index, lines
    from streets import area, road, surroundings

    boundary = sh.union_all([g for g, _ in rows(city, "boundary", "OBJECTID")])
    surroundings(db, boundary)
    curbs = Index(city, 'curbs', write=True)
    for g, r in rows(city, 'roads', 'DESCRIPTION'):
        label = r["DESCRIPTION"]
        if label.startswith("Hidden"):
            continue
        if "Island" in label:
            kind = "grass" if label.startswith("Unpaved") else "island"
        else:
            kind = "lot" if label in ("Parking Lot", "Paved Drive") else "curb"
        area(curbs, kind, g, tol=.12)
    for g, r in rows(city, 'walks', 'DESCRIPTION'):
        label = r['DESCRIPTION'].strip()
        if label in ("Stairs", "Sidewalk", "Crosswalk"):
            area(curbs, "paint" if label == "Crosswalk" else "walkbed", g, tol=.09)
    curbs.close()
    for g, r in rows(city, "rail", "DESCRIPTION"):
        if "Hidden" not in r["DESCRIPTION"]:
            for line in lines(g):
                db.add("rail", line, [2.1])
    bridges = sh.STRtree([g for g, r in rows(city, 'bridges', 'DESCRIPTION') if r['DESCRIPTION'] == 'Bridge'])
    roads = {1:"motorway", 2:"trunk", 3:"primary", 4:"secondary", 5:"tertiary", 6:"unclassified"}
    fields = "OBJECTID ROUTENAME TOTALTRAVELLANES TOTALTRAVELLANEWIDTH FHWAFUNCTIONALCLASS SUMMARYDIRECTION"
    for g, r in rows(city, "centerlines", fields):
        name = r["ROUTENAME"] or ""
        role = roads.get(r['FHWAFUNCTIONALCLASS'], 'residential')
        width = (r['TOTALTRAVELLANEWIDTH'] or 0) * .3048
        one = "yes" if r['SUMMARYDIRECTION'] in ("IB", "OB") else "no"
        for line in lines(g):
            mid = line.interpolate(.5, normalized=True)
            bridge = bool(bridges.query(mid, predicate="within").size)
            road(db, line, role, r["OBJECTID"], name, width, r["TOTALTRAVELLANES"] or 0, bridge, one=one)


def canopy(city, streets):
    """Keep the taller, spaced peaks of the 2022 survey, omitting known street trees.

    The input is a large GeoJSON collection with a single feature per line.
    Read only the estimated positions and heights. Species on these rows
    are statistically inferred, so the display uses a mixed canopy.
    """
    import numpy as np
    import shapely as sh
    from scipy.spatial import cKDTree

    points = []
    with (RAW/"dc-canopy.geojson").open("rb") as stream:
        for raw in stream:
            if b'"estimated"' not in raw:
                continue
            feature = json.loads(raw.rstrip().rstrip(b","))
            height = (feature["properties"]["HEIGHT"] or 0) * .3048
            if height < 4.8 or not feature["geometry"]:
                continue
            x, y = city.xy(*feature["geometry"]["coordinates"][:2])
            if city.contains(x, y):
                points.append((x, y, min(height, 18)))
    if not points:
        raise ValueError("No estimated trees in the DC Trees export")
    cloud = np.asarray(points)
    tree = cKDTree(cloud[:, :2])
    rejected = np.zeros(len(points), dtype=bool)
    keep = []
    for i in np.argsort(-cloud[:, 2], kind="stable"):
        if rejected[i]:
            continue
        x, y, height = points[i]
        keep.append(i)
        rejected[tree.query_ball_point((x, y), 5.4 + height*.115)] = True
    for i in sorted(keep):
        x, y, height = points[i]
        streets.add("tree", sh.Point(x, y), [round(height, 1), ""])


def prepare(city):
    from elevation import generate
    from store import Index

    verify(city)
    generate(city)
    structures(city)
    streets = Index(city, 'streets', write=True)
    landscape(city, streets)
    transport(city, streets)
    canopy(city, streets)
    streets.close()
    plant(city)


def catalog(city):
    """Preserve other local packs, including their coverage and release identifiers."""
    import numpy as np
    import base64
    import shapely as sh
    from common import place_links
    from rasterio import Affine
    from rasterio.features import rasterize
    from scipy.ndimage import distance_transform_edt

    path = city.out.parent / "catalog.json"
    data = json.loads(path.read_bytes()) if path.exists() else {"version": 1, "cities": []}
    manifest = json.loads((city.out / "city.json").read_bytes())
    entry = {k:manifest[k] for k in ("id","name","origin","bounds","scale","home","attribution","overview","terrain")}
    west, south, east, north = city.bounds
    step = 256
    width, height = (east-west)//step, (north-south)//step
    geom = sh.union_all([p for p, _ in rows(city, "boundary", "OBJECTID")])
    inside = rasterize([geom], out_shape=(height, width), transform=Affine(step, 0, west, 0, step, south))
    extent = distance_transform_edt(1-inside)*step < city.config["coastBuffer"]
    depth = distance_transform_edt(np.pad(extent, 1))[1:-1, 1:-1]*step
    field = (np.clip(depth/1536, 0, 1)*255).round().astype("uint8")
    entry["coverage"] = dict(width=width, height=height, values=base64.b64encode(field).decode())
    entry["places"] = place_links(manifest["landmarks"])
    data["cities"] = [row for row in data["cities"] if row["id"] != city.id] + [entry]
    tmp = path.with_suffix(".json.part")
    tmp.write_bytes(compact_json(data) + b"\n")
    tmp.replace(path)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('stage', choices=['fetch', 'register', 'prepare', 'catalog'])
    args = parser.parse_args()
    dc = City('washington-dc')
    if args.stage == 'fetch':
        fetch_all(dc)
    elif args.stage == 'register':
        seal(dc)
    elif args.stage == 'prepare':
        prepare(dc)
    else:
        catalog(dc)
