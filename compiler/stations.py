"""Select the subway and light rail stops that the explorer names.

Reads the National Transit Map from the US Bureau of Transportation
Statistics and writes one point per station with the colors of its lines. Run from the repository root:

    python compiler/stations.py --catalog tiles/catalog.json
"""
import argparse
from concurrent.futures import ThreadPoolExecutor
import json
import math
from pathlib import Path
import re
from urllib.parse import urlencode
from urllib.request import urlopen

URL = ("https://services.arcgis.com/xOi1kZaI0eWDREZv/ArcGIS/rest/services/"
       "NTAD_National_Transit_Map_{}/FeatureServer/0/query?")
# New York's express trains pass many stations without a stop, so the track
# next to a platform doesn't tell which lines serve it. The MTA lists them.
SERVICE = ("https://data.ny.gov/resource/39hk-dx4f.json?$limit=2000"
           "&$select=gtfs_stop_id,daytime_routes,complex_id")
TRAM, SUBWAY = "0", "1"
MTA = "20008"
# Agency IDs from the National Transit Database. A station record is used
# where the agency has them. Otherwise its platforms are merged by name.
AGENCIES = {
    "new-york": {"20008": "platforms", "20098": "platforms"},  # MTA, PATH
    "boston": {"10003": "stations"},                           # MBTA
    "san-francisco": {"90003": "stations", "90015": "muni"},   # BART, Muni Metro
    "austin": {"60048": "short"},                              # CapMetro
    "washington-dc": {"30030": "stations"},                    # WMATA
}
# How far a station's point can be from the tracks that serve it, in meters.
# A record for a whole station can sit between two of its lines.
REACH = {"platforms": 50, "stations": 100, "muni": 50, "short": 50}


def fetch(layer, **query):
    out = []
    while True:
        page = dict(query, orderByFields="OBJECTID", resultOffset=len(out), f="json")
        with urlopen(URL.format(layer) + urlencode(page), timeout=60) as r:
            page = json.load(r)
        if "error" in page:
            raise RuntimeError(page["error"])
        out += page["features"]
        if not page.get("exceededTransferLimit"):
            return out


def rows(agency, box):
    return [f["attributes"] for f in fetch(
        "Stops", where=f"ntd_id='{agency}'", geometry=",".join(map(str, box)),
        geometryType="esriGeometryEnvelope", inSR=4326, returnGeometry="false",
        outFields="stop_id,stop_name,stop_lat,stop_lon,location_type,stop_type")]


def routes(agency):
    """The color and tracks of each line, by its ID."""
    out = {}
    for f in fetch("Routes", where=f"ntd_id='{agency}' AND route_type IN ('{TRAM}','{SUBWAY}')",
                   outFields="route_id,route_color", outSR=4326, geometryPrecision=6,
                   resultRecordCount=200):
        a = f["attributes"]
        if a["route_color"] and f.get("geometry"):
            out.setdefault(a["route_id"], (a["route_color"].lower(), []))[1].extend(f["geometry"]["paths"])
    return out


def service():
    """The complex and daytime lines of each New York subway stop."""
    with urlopen(SERVICE, timeout=60) as r:
        return {s["gtfs_stop_id"]: (s["complex_id"], s["daytime_routes"].split()) for s in json.load(r)}


def offset(lon, lat, paths):
    """Meters from a point to the nearest track."""
    k, best = math.cos(math.radians(lat)), math.inf
    for path in paths:
        for a, b in zip(path, path[1:]):
            x, y, u, v = (a[0]-lon)*k, a[1]-lat, (b[0]-lon)*k, b[1]-lat
            dx, dy = u-x, v-y
            size = dx*dx+dy*dy
            t = max(0, min(1, -(x*dx+y*dy)/size)) if size else 0
            best = min(best, math.hypot(x+t*dx, y+t*dy))
    return best*111320


def nearby(rule, lon, lat, lines):
    """The colors of the lines at a station where every train stops."""
    return {color for name, (color, paths) in lines.items()
            # The F streetcar runs on the street above the Muni Metro stations.
            if not (rule == "muni" and name == "F") and offset(lon, lat, paths) < REACH[rule]}


def served(stop, lines, table):
    """The complex of a New York platform and the colors of its lines."""
    complex_id, names = table[re.sub("[NS]$", "", stop)]
    # The table calls each of the three shuttles S. They share one color.
    return complex_id, {lines["GS" if name == "S" else name][0] for name in names}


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
    """Join the platforms of one station and collect their colors. Many New
    York stations share a name, some a block apart, so the complex and the
    distance matter as well."""
    groups = []
    for name, lon, lat, hub, colors in sorted(points, key=lambda p: p[:4]):
        for g in groups:
            x, y = (sum(p[k] for p in g[1]) / len(g[1]) for k in (0, 1))
            if g[0] == (name, hub) and away(lon, lat, x, y) < near:
                g[1].append((lon, lat))
                g[2].update(colors)
                break
        else:
            groups.append(((name, hub), [(lon, lat)], set(colors)))
    out = []
    for (name, _), ps, colors in groups:
        # The average of a large station can be inside a building. Use the
        # platform closest to it, which is usually under a street.
        x, y = (sum(p[k] for p in ps) / len(ps) for k in (0, 1))
        lon, lat = min(ps, key=lambda p: away(*p, x, y))
        out.append([name, round(lon, 5), round(lat, 5), colors])
    return out


def main():
    a = argparse.ArgumentParser()
    a.add_argument("--catalog", default="tiles/catalog.json")
    a.add_argument("--out", default="site/ui/stations.json")
    a = a.parse_args()
    agencies = [agency for group in AGENCIES.values() for agency in group]
    with ThreadPoolExecutor(4) as pool:
        tracks = dict(zip(agencies, pool.map(routes, agencies)))
    table = service()
    out = {}
    for city in json.loads(Path(a.catalog).read_text())["cities"]:
        o, s, b = city["origin"], city["scale"], city["bounds"]
        box = [o[0]+b[0]/s[0], o[1]+b[1]/s[1], o[0]+b[2]/s[0], o[1]+b[3]/s[1]]
        found = []
        for agency, rule in AGENCIES.get(city["id"], {}).items():
            points, lines = [], tracks[agency]
            for row in rows(agency, box):
                name = pick(rule, row)
                if name:
                    lon, lat = float(row["stop_lon"]), float(row["stop_lat"])
                    points.append((name, lon, lat, *(served(row["stop_id"], lines, table) if agency == MTA
                                                     else ("", nearby(rule, lon, lat, lines)))))
            order = list(dict.fromkeys(lines[name][0] for name in sorted(lines)))
            # Agencies that share a stop get one name, from the first listed.
            others = list(found)
            for name, lon, lat, colors in merge(points):
                if all(away(lon, lat, *p[1:3]) > 160 for p in others):
                    found.append([name, lon, lat, *sorted(colors, key=order.index)])
        out[city["id"]] = sorted(found)
        print(city["id"], len(out[city["id"]]))
    lines = ",\n".join(json.dumps(k)+":"+json.dumps(v, ensure_ascii=False, separators=(",", ":")) for k, v in out.items())
    Path(a.out).write_text("{"+lines+"}\n")


if __name__ == "__main__":
    main()
