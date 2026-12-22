"""Cache source releases. Delete individual cached files to refresh them."""
import csv
import time
from concurrent.futures import ThreadPoolExecutor

import requests

from common import City, RAW, city_arg
csv.field_size_limit(80_000_000)

NYC = "https://data.cityofnewyork.us/resource/"
SF = "https://data.sf.gov/resource/"
BOS = "https://maps.bostonplans.org/3d/Bos3d_BldgModels_20260624_OBJ/"
BOSTON_PLAN = "https://maps.bostonplans.org/3d/Bos3d_Groundplan_DXF/"
GRID = ("https://services.arcgis.com/sFnw0xNflSi8J0uh/arcgis/rest/services/"
        "Bos3D_TileGrid_PopUps_20260624/FeatureServer/70/query")


def download(url, name, params=None):
    file = RAW / name
    if file.is_file() and file.stat().st_size:
        return file
    tmp = file.with_name(file.name + ".part")
    for attempt in range(5):
        try:
            with requests.get(url, params=params, stream=True, timeout=(20, 240),
                              headers={"User-Agent": "BoroughKit/0.1 open city compiler"}) as r:
                if r.status_code == 404 and name.startswith(("BOS_", "plan-BOS_")):
                    print(f"{name}: no survey file for grid cell, using state footprints", flush=True)
                    return None
                r.raise_for_status()
                with tmp.open("wb") as out:
                    for buf in r.iter_content(256 * 1024):
                        out.write(buf)
            if not tmp.stat().st_size:
                raise ValueError("Empty response")
            tmp.replace(file)
            print(f"{name}: {file.stat().st_size:,} bytes", flush=True)
            return file
        except requests.RequestException as e:
            if attempt == 4:
                raise
            print(f"{name}: {e}. Retrying", flush=True)
            time.sleep(4 * (attempt + 1))


def table(server, id, name, fields, order, where="1=1"):
    # Socrata datasets here are paginated. Use a stable, unique tie-breaker.
    size = 50000
    for page in range(1000):
        file = download(server + id + ".csv", f"{name}-{page:03}.csv",
                        {"$select": fields, "$where": where, "$order": order + ",:id",
                         "$limit": size, "$offset": size*page})
        with file.open() as f:
            if sum(1 for _ in csv.reader(f)) <= size:
                break


def boston(city):
    grid = download(GRID, "tiles.json",
                    {"where": "1=1", "outFields": "*", "outSR": 4326, "f": "geojson"})
    import json
    cells = [f["properties"]["tile_id"] for f in json.loads(grid.read_text())["features"]
             if city.contains(*city.xy(f["properties"]["Lon"], f["properties"]["Lat"]), 1100)]
    with ThreadPoolExecutor(3) as workers:
        list(workers.map(lambda t: download(BOS + t + "_BldgModels_OBJ.zip", t + ".zip"), cells))
        list(workers.map(lambda t: download(BOSTON_PLAN + t + "_Groundplan_DXF.zip", "plan-" + t + ".zip"), cells))


def fetch(city):
    from sources import requests_for
    tasks = list(requests_for(city.key))
    if city.key == "nyc":
        tasks.extend([
            (download, "https://s-media.nyc.gov/agencies/oti/DA_WISE_GML.zip", "nyc.zip"),
            (table, NYC, "5zhs-2jue", "nyc-buildings",
             "the_geom,doitt_id,bin,construction_year,height_roof,mappluto_bbl", "bin"),
            (table, NYC, "hn5i-inap", "nyc-trees", "location,dbh,genusspecies", "objectid",
             "tpstructure='Full' AND location IS NOT NULL"),
            (table, NYC, "52n9-sdep", "nyc-sidewalk", "the_geom,feat_code", "source_id"),
            (table, NYC, "i36f-5ih7", "nyc-roads", "the_geom,feat_code", "source_id"),
            (table, NYC, "x748-37q7", "nyc-cooling", "the_geom,source_id,bin", "source_id"),
            (table, NYC, "gjm4-k24g", "nyc-tanks", "bin,tank_num", "bin", "reporting_year='2025'"),
            (table, NYC, "ees7-4ufv", "nyc-medians", "the_geom,source_id,sub_code", "source_id"),
            (table, NYC, "64uk-42ks", "nyc-lots", "bbl,yearbuilt,numfloors,bldgclass", "bbl",
             "borough='MN'"),
        ])
    elif city.key == "bos":
        tasks.extend([
            (boston, city),
            (download, "https://data.boston.gov/dataset/52b0fdad-4037-460c-9c92-290f5774ab2b/"
             "resource/c2fcc1e3-c38f-44ad-a0cf-e5ea2a6585b5/download/streetlight-locations.csv", "bos-lamps.csv"),
            (download, "https://data.boston.gov/dataset/e4c76e72-dcf1-40a0-b426-97c52214a9fe/"
             "resource/995cd80f-2489-41bf-b16b-113dba4f2797/download/bprd_trees.csv", "bos-trees.csv")
        ])
    elif city.key == "sf":
        tasks.extend([
            (table, SF, "ynuv-fyni", "sf-buildings", "shape,hgt_median_m,peak_1st_m,gnd_min_m", "sf16_bldgid"),
            (table, SF, "tkzw-k3nq", "sf-trees", "longitude,latitude,mapdbh,species", "treeid",
             "longitude IS NOT NULL AND latitude IS NOT NULL"),
        ])
    with ThreadPoolExecutor(3) as workers:
        list(workers.map(lambda t: t[0](*t[1:]), tasks))


if __name__ == "__main__":
    fetch(City(city_arg(__doc__).parse_args().city))
