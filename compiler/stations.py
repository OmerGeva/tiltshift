"""Select the subway and light rail stops that the explorer names.

Reads the National Transit Map from the US Bureau of Transportation
Statistics and writes one point per station. Run from the repository root:

    python compiler/stations.py --catalog tiles/catalog.json
"""
import argparse
import json
import math
from pathlib import Path
import re
from urllib.parse import urlencode
from urllib.request import urlopen

URL = ("https://services.arcgis.com/xOi1kZaI0eWDREZv/ArcGIS/rest/services/"
       "NTAD_National_Transit_Map_Stops/FeatureServer/0/query?")
TRAM, SUBWAY = "0", "1"
# Agency IDs from the National Transit Database. A station record is used
# where the agency has them. Otherwise its platforms are merged by name.
AGENCIES = {
    "new-york": {"20008": "platforms", "20098": "platforms"},  # MTA, PATH
    "boston": {"10003": "stations"},                           # MBTA
    "san-francisco": {"90003": "stations", "90015": "muni"},   # BART, Muni Metro
    "austin": {"60048": "short"},                              # CapMetro
    "washington-dc": {"30030": "stations"},                    # WMATA
}


def rows(agency, box):
    out = []
    while True:
        query = dict(where=f"ntd_id='{agency}'", geometry=",".join(map(str, box)),
                     geometryType="esriGeometryEnvelope", inSR=4326, returnGeometry="false",
                     outFields="stop_id,stop_name,stop_lat,stop_lon,location_type,stop_type",
                     orderByFields="OBJECTID", resultOffset=len(out), f="json")
        with urlopen(URL + urlencode(query), timeout=60) as r:
            page = json.load(r)
        if "error" in page:
            raise RuntimeError(page["error"])
        out += [f["attributes"] for f in page["features"]]
        if not page.get("exceededTransferLimit"):
            return out


def pick(rule, row):
    """The display name, or None for entrances, bus stops and street stops."""
    kinds = set((row["stop_type"] or "").split(";"))
    name = " ".join(row["stop_name"].split())
    if not kinds & {TRAM, SUBWAY}:
        return None
    if rule == "stations":
        return name if row["location_type"] == "1" else None
    if rule == "muni":
        # Only the underground stations, whose names say so.
        m = re.match(r"(?:Metro )?(.+?) Station(?:$|[ /](?:Outb|Downt|North|South))", name)
        return m and "/Glen Park" not in name and m[1] or None
    if row["location_type"] in ("2", "3"):
        return None
    return re.sub(r" Station$", "", name) if rule == "short" else name


def away(lon, lat, x, y):
    return math.hypot((lon-x)*math.cos(math.radians(lat)), lat-y)*111320


def merge(points, near=300):
    """Average the platforms of one station. Many New York stations share a
    name, so the distance matters as well."""
    groups = []
    for name, lon, lat in sorted(points):
        for g in groups:
            x, y = (sum(p[k] for p in g[1]) / len(g[1]) for k in (0, 1))
            if g[0] == name and away(lon, lat, x, y) < near:
                g[1].append((lon, lat))
                break
        else:
            groups.append((name, [(lon, lat)]))
    return [[name, *(round(sum(p[k] for p in ps)/len(ps), 5) for k in (0, 1))] for name, ps in groups]


def main():
    a = argparse.ArgumentParser()
    a.add_argument("--catalog", default="tiles/catalog.json")
    a.add_argument("--out", default="site/ui/stations.json")
    a = a.parse_args()
    out = {}
    for city in json.loads(Path(a.catalog).read_text())["cities"]:
        o, s, b = city["origin"], city["scale"], city["bounds"]
        box = [o[0]+b[0]/s[0], o[1]+b[1]/s[1], o[0]+b[2]/s[0], o[1]+b[3]/s[1]]
        found = []
        for agency, rule in AGENCIES.get(city["id"], {}).items():
            points = []
            for row in rows(agency, box):
                name = pick(rule, row)
                if name:
                    points.append((name, float(row["stop_lon"]), float(row["stop_lat"])))
            # Agencies that share a stop get one name, from the first listed.
            for name, lon, lat in merge(points):
                if all(away(lon, lat, *p[1:]) > 160 for p in found):
                    found.append([name, lon, lat])
        out[city["id"]] = sorted(found)
        print(city["id"], len(out[city["id"]]))
    lines = ",\n".join(json.dumps(k)+":"+json.dumps(v, ensure_ascii=False, separators=(",", ":")) for k, v in out.items())
    Path(a.out).write_text("{"+lines+"}\n")


if __name__ == "__main__":
    main()
