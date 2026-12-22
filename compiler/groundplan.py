"""Read the planimetric ground layer of Boston's downloadable Smart Model.

The city's DXF has hundreds of thousands of contour entities per sheet.
Read closed surface rings and the open rail and paint lines.
This is intentionally a reader for the city's export dialect, not a CAD SDK.
"""
import csv
import re
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor
import zipfile

import numpy as np
from pyproj import Transformer
import shapely as sh

from common import City, RAW
from store import polygons

LAYERS = {b"road_poly": "curb", b"Sidewalk": "walkbed",
          b"Pave_Mrk_Line": "stripe", b"Pave_Mrk_Poly": "paint",
          b"rail":"rail", b"Parking":"lot", b"hydro":"water", b"docks":"pier"}
HEADER = re.compile(rb"\n  8\r?\n(road_poly|Sidewalk|Pave_Mrk_Line|Pave_Mrk_Poly|rail|Parking|hydro|docks)\r?\n")
XY = re.compile(rb"\n 1[01]\r?\n([-+.0-9eE]+)\r?\n 2[01]\r?\n([-+.0-9eE]+)")
OFFSET = [731100., 2902900.]


def entities(data):
    start = data.index(b"ENTITIES")
    end = data.index(b"ENDSEC", start)
    newline = b"\n  0\r\n" if b"\r" in data[:500] else b"\n  0\n"
    for hit in HEADER.finditer(data, start, end):
        pos = data.rfind(newline, start, hit.start()) + len(newline)
        if not data.startswith((b"LWPOLYLINE", b"LINE"), pos):
            continue
        stop = data.find(newline, hit.end(), end)
        points = XY.findall(data, hit.end(), stop if stop > 0 else end)
        k = LAYERS[hit[1]]
        if len(points) >= (2 if k in ("stripe", "rail") else 3):
            yield k, points


def surfaces(rings):
    """The nested CCW rings in this export cut courtyards and traffic islands
    out of larger clockwise outer boundaries. An island inside a hole survives."""
    # Adjacent parcels sometimes share an edge. Polygonizing the noded
    # linework would incorrectly fill entire blocks between them.
    ccw = sh.is_ccw(sh.get_exterior_ring(rings))
    values = np.asarray(rings)
    outer = values[~ccw]
    holes = values[ccw]
    tree = sh.STRtree(outer)
    cuts = defaultdict(list)
    for h in holes:
        centre = h.representative_point()
        parents = [i for i in tree.query(centre, predicate="within") if outer[i].area > h.area]
        if parents:
            cuts[min(parents, key=lambda i: outer[i].area)].append(h)
    for i, area in enumerate(outer):
        if i in cuts:
            area = sh.Polygon(area.exterior, [h.exterior for h in cuts[i]])
        if not area.is_valid:
            area = area.buffer(0)
        yield from polygons(area)


def sheet(path):
    city = City("boston")
    project = Transformer.from_crs(2249, 4326, always_xy=True)
    with zipfile.ZipFile(path) as z:
        member = next(f for f in z.namelist() if f.lower().endswith(".dxf"))
        items = list(entities(z.read(member)))
    coords = np.array([p for k, ring in items for p in ring], dtype=float).reshape(-1, 2)
    if not len(coords):
        return []
    coords += OFFSET
    u, v = project.transform(coords[:, 0], coords[:, 1])
    xy = np.column_stack(city.xy(u, v))
    groups = defaultdict(list)
    i = 0
    for k, ring in items:
        section = xy[i:i + len(ring)]
        i += len(ring)
        if k in ("stripe", "rail"):
            line = sh.LineString(section)
            if line.length > .62:
                groups[k].append(line)
        else:
            groups[k].append(sh.Polygon(section))
    features = []
    for name, group in groups.items():
        if name in ("stripe", "rail"):
            for line in group:
                features.append((name, line.simplify(.085).wkb))
        else:
            for part in surfaces(group):
                if part.area > (.09 if name == 'paint' else .7):
                    features.append((name, part.simplify(.075 if name == 'paint' else .133).wkb))
    return features


def boston(db, jobs):
    files = sorted(RAW.glob('plan-BOS_*.zip'))
    if not files:
        raise FileNotFoundError('Fetch Boston ground plans before indexing curbs.')
    with ProcessPoolExecutor(min(jobs, 6)) as pool:
        for records in pool.map(sheet, files):
            for kind, wkb in records:
                shape=sh.from_wkb(wkb)
                if kind=="rail":
                    db.add(kind,shape,["no","0"])
                elif kind=="water":
                    if shape.area<50:continue
                    db.add(kind,shape,["","",0])
                else:
                    db.add(kind,shape,[])
    with (RAW / 'bos-lamps.csv').open(encoding='utf-8-sig') as fp:
        for row in csv.DictReader(fp):
            if row['Lat'] and row['Long']:
                lamp = sh.Point(*db.city.xy(float(row['Long']), float(row['Lat'])))
                db.add('lamp', lamp, [int(row['OBJECTID'])])
