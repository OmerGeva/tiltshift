"""Turn municipal building surveys into footprints with optional 3D roof faces.

All maps use local ground as zero. A face has a perimeter of XYZ triples
and may have further rings for courtyards. Don't ship the survey archives.
"""
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor
import csv
import io
import json
import re
import sqlite3
import zipfile

import numpy as np
import shapely as sh
from pyproj import Transformer

from common import City, RAW, FOOT, city_arg
from store import Index, polygons, project

csv.field_size_limit(80_000_000)


def rows(pattern):
    for path in sorted(RAW.glob(pattern)):
        with path.open(encoding="utf-8-sig") as f:
            yield from csv.DictReader(f)


def pointsets(city, proj, coords, ground):
    lon, lat = proj.transform(coords[:, 0], coords[:, 1])
    coords[:, 0], coords[:, 1] = city.xy(lon, lat)
    coords[:, 2] = (coords[:, 2] - ground) * FOOT
    return coords.round(2)


def gml_members(source):
    # The provider's CityGML uses both namespaced and unqualified wrappers.
    # Split on the actual building end tags and cap temporary memory by block.
    remainder = b""
    while chunk := source.read(4 * 1024 * 1024):
        *items, remainder = (remainder + chunk).split(b"</bldg:Building>")
        yield from items


def nyc_region(i):
    city = City("new-york")
    out = city.temp / f"roofs-{i}.jsonl"
    if out.exists() and out.stat().st_size > 0:
        return out
    proj = Transformer.from_crs(2263, 4326, always_xy=True)
    tmp = out.with_suffix(".part")
    name = f"DA_WISE_GMLs/DA{i}_3D_Buildings_Merged.gml"
    with zipfile.ZipFile(RAW / "nyc.zip") as z, z.open(name) as src, tmp.open("w") as f:
        for data in gml_members(src):
            # A single, flat roof is already represented by today's footprint.
            if data.count(b"<bldg:RoofSurface ") < 2:
                continue
            ident = re.search(rb'name="DOITT_ID">\s*<gen:value>(\d+)<', data)
            ground = re.search(rb'<bldg:GroundSurface [\s\S]*?<gml:posList>\s*\S+\s+\S+\s+([^\s<]+)', data)
            if not ident or not ground:
                continue
            faces, counts, coords = [], [], []
            for surface in re.findall(rb'<bldg:RoofSurface [\s\S]*?</bldg:RoofSurface>', data):
                for poly in re.findall(rb'<gml:Polygon[^>]*>([\s\S]*?)</gml:Polygon>', surface):
                    rings = re.findall(rb'<gml:posList[^>]*>([^<]+)<', poly)
                    if not rings:
                        continue
                    faces.append(len(rings))
                    for ring in rings:
                        counts.append(len(ring.split())//3)
                        coords.append(ring)
            if not faces:
                continue
            vertices = np.fromstring(b" ".join(coords), sep=" ").reshape(-1, 3)
            v = pointsets(city, proj, vertices, float(ground[1])).tolist()
            at, parts = 0, []
            for size in counts:
                parts.append(v[at:at+size-1])
                at += size
            at, group = 0, []
            for size in faces:
                if len(parts[at]) >= 3:
                    group.append(parts[at:at+size])
                at += size
            f.write(ident[1].decode() + " " + json.dumps(group, separators=(",", ":")) + "\n")
    tmp.replace(out)
    print(name, out.stat().st_size, flush=True)
    return out


def nyc(city, jobs):
    with ProcessPoolExecutor(jobs) as pool:
        regions = list(pool.map(nyc_region, [12, 13, 19, 10] + [i for i in range(1, 21) if i not in (12, 13, 19, 10)]))
    db = Index(city, "survey", write=True)
    roofdb = sqlite3.connect(city.temp / "roofs.sqlite")
    roofdb.executescript("PRAGMA synchronous=OFF;DROP TABLE IF EXISTS roofs;CREATE TABLE roofs(id INTEGER PRIMARY KEY,faces TEXT)")
    for region in regions:
        with region.open() as f:
            roofdb.executemany("INSERT OR REPLACE INTO roofs VALUES(?,?)",
                               (line.split(" ", 1) for line in f))
    roofdb.commit()
    lots = {row["bbl"].split(".")[0]: (int(float(row["numfloors"] or 0)), row["bldgclass"],
            int(float(row["yearbuilt"] or 0))) for row in rows("nyc-lots-*.csv") if row["bbl"]}
    n = 0
    previous = set()
    for row in rows("nyc-buildings-*.csv"):
        if not row["the_geom"] or not row["doitt_id"] or row["doitt_id"] in previous:
            continue
        previous.add(row["doitt_id"])
        geom = project(city, sh.from_wkt(row["the_geom"]))
        height = round(float(row["height_roof"] or 0) * FOOT, 2)
        levels, role, lot_year = lots.get(row["mappluto_bbl"], (0, "", 0))
        year = int(row["construction_year"] or lot_year)
        roof = None
        if year <= 2014:
            hit = roofdb.execute("SELECT faces FROM roofs WHERE id=?", (row["doitt_id"],)).fetchone()
            if hit:
                roof = json.loads(hit[0])
        for poly in polygons(geom):
            if poly.area < 3:
                continue
            faces = roof if roof and geom.area <= poly.area * 1.001 else []
            if faces:
                # Don't attach a retired building's roof to a newer footprint.
                ref = np.array([q for face in faces for q in face[0]])
                if (ref[:, 2].max() > 560 or ref[:, 2].min() < -2
                    or np.abs(np.r_[ref.min(0)[:2], ref.max(0)[:2]] - poly.bounds).max() > 3.5
                    or (height > 9 and not 0.56*height < ref[:, 2].max() < 2.1*height)):
                    faces = []
                else:
                    n += 1
            # A BIN can identify several survey footprints or be a borough
            # placeholder. Retain the actual geometry key and any lot match
            # for the offline source record. None of these IDs go on the wire.
            lot = row["mappluto_bbl"]
            ref = [row["bin"], row["doitt_id"], lot if lot in lots else ""]
            db.add("building", poly, [ref, height, year, levels, role, faces])
    print(n, "buildings with matching roof surveys")
    db.close()


def obj_faces(data, city, proj, ground):
    vertices = np.fromstring(b" ".join(re.findall(rb'^v (.+)', data, re.M)), sep=" ").reshape(-1, 3)
    # Bos3D's OBJ coordinates are in the shifted Massachusetts Mainland grid.
    vertices[:, :2] += [731100, 2902900]
    vertices = pointsets(city, proj, vertices, ground)
    triangles = re.findall(rb'^f (\d+)\/\S+\s+(\d+)\/\S+\s+(\d+)\/\S+', data, re.M)
    if not triangles:
        return None
    tris = vertices[np.asarray(triangles, dtype=np.int32)-1]
    cross = np.cross(tris[:, 1]-tris[:, 0], tris[:, 2]-tris[:, 0])
    tris = tris[(cross[:, 2] > .1) & (tris[:, :, 2].max(axis=1) > 1)]
    if not len(tris):
        return None
    slabs = defaultdict(list)
    slopes = []
    for tri in tris:
        low, high = tri[:, 2].min(), tri[:, 2].max()
        if low < 0.2:
            continue
        if high - low <= .18:
            slabs[round(high, 1)].append(tri[:, :2])
        else:
            slopes.append([tri.tolist()])
    faces = slopes
    cover = [sh.Polygon(s[0]) for s in slopes]
    for h, group in slabs.items():
        merged = sh.union_all(sh.polygons(np.asarray(group)), grid_size=.04)
        for p in polygons(merged):
            if p.area < .65:
                continue
            cover.append(p)
            p = p.simplify(.13)
            faces.append([[[x, y, h] for x, y in list(ring.coords)[:-1]]
                          for ring in [p.exterior, *p.interiors]])
    if not cover:
        return None
    base = sh.union_all(cover, grid_size=.08).buffer(.18, join_style=2).buffer(-.18, join_style=2)
    return base.simplify(.18), faces


def campus(roofs):
    """Break a campus model into coherent volumes before reducing detail.

    In Bos3D a single model ID can span multiple towers, the podium, and
    adjoining retail blocks. Extruding its whole footprint to Z_Max_Ft would
    hide the street grid and make a tall wall several hundred metres long.
    """
    tiers = defaultdict(list)
    for face in roofs:
        if len(face[0]) < 3:
            continue
        xyz = np.asarray(face[0])
        shape = sh.Polygon(xyz[:, :2], [[q[:2] for q in loop] for loop in face[1:] if len(loop) >= 3])
        if not shape.is_valid:
            shape = shape.buffer(0)
        if shape.area < .1:
            continue
        tiers[int(xyz[:, 2].mean() // 4)].append((shape, face))
    for _, pieces in sorted(tiers.items()):
        footprints = [p for p, _ in pieces]
        points = sh.STRtree([p.representative_point() for p in footprints])
        merged = sh.union_all(footprints, grid_size=.06)
        for piece in polygons(merged):
            if piece.area < 5:
                continue
            indices = sorted(points.query(piece, predicate="intersects"))
            if not indices:
                continue
            parts = [pieces[i][1] for i in indices]
            # Area weighting keeps a vent or parapet from setting a whole wing's height.
            mean = sum(footprints[i].area * sum(v[2] for v in pieces[i][1][0])/len(pieces[i][1][0])
                       for i in indices) / sum(footprints[i].area for i in indices)
            if mean > 1:
                yield piece.simplify(.18), parts, mean


def boston_parts(base, faces, height):
    complex_model = (base.area > 20000 or len(faces) > 900 or
                     (height > 115 and base.area > 9000) or
                     (base.geom_type != "Polygon" and height > 25 and base.area > 600))
    if complex_model:
        yield from campus(faces)
        return
    for p in polygons(base):
        yield p, faces if p.area >= .98*base.area else [], height


def boston_region(path):
    city = City("boston")
    proj = Transformer.from_crs(2249, 4326, always_xy=True)
    out = city.temp / (path.stem + "-volumes.jsonl")
    if out.exists():
        return out
    tmp = out.with_suffix(".part")
    with zipfile.ZipFile(path) as src, tmp.open("w") as f:
        records = csv.DictReader(io.TextIOWrapper(src.open("catalog.csv"), encoding="utf-8-sig"))
        for row in records:
            if row["Status"] not in ("Current", "Approved Demo", "Complete") or row["StructType"] != "Building":
                continue
            id = row["Model_ID"]
            # The June 2026 catalog's Gnd_El_Ft behaves as metres, whereas the
            # OBJ and Z_Max_Ft are survey feet. Tested against both local terrain
            # meshes and 3DEP. The bottom vertices can extend well below grade.
            if not row["Gnd_El_Ft"]:
                continue
            ground = float(row["Gnd_El_Ft"])
            height = float(row["Z_Max_Ft"]) * FOOT - ground
            if height < 1:
                continue
            with zipfile.ZipFile(io.BytesIO(src.read("objz/" + id + "_OBJ.zip"))) as obj:
                data = obj.read(next(s for s in obj.namelist() if s.lower().endswith(".obj")))
            result = obj_faces(data, city, proj, ground / FOOT)
            if not result:
                continue
            base, faces = result
            if not faces:
                continue
            for p, roof, peak in boston_parts(base, faces, height):
                if p.area < 3:
                    continue
                if len(roof) == 1 and all(q[2] == roof[0][0][0][2] for q in roof[0][0]):
                    roof = []
                props = [id, round(peak, 2), 0, 0, "", roof]
                f.write(json.dumps([p.wkb.hex(), props], separators=(",", ":")) + "\n")
    tmp.replace(out)
    print(path.name, out.stat().st_size, flush=True)
    return out


def boston(city, jobs):
    files = sorted(RAW.glob("BOS_*zip"), key=lambda p: (p.stem not in
                   ["BOS_H_4", "BOS_F_5", "BOS_G_5", "BOS_I_4"], p.name))
    with ProcessPoolExecutor(jobs) as pool:
        regions = list(pool.map(boston_region, files))
    db = Index(city, "survey", write=True)
    for region in regions:
        with region.open() as f:
            for line in f:
                wkb, props = json.loads(line)
                db.add("building", sh.from_wkb(wkb), props)
    db.close()


def sf(city, jobs):
    db = Index(city, "survey", write=True)
    for i, row in enumerate(rows("sf-buildings-*.csv")):
        if not row["shape"]:
            continue
        height = float(row["hgt_median_m"] or 0)
        if height < 1.8:
            height = float(row["peak_1st_m"] or 0) - float(row["gnd_min_m"] or 0)
        for p in polygons(project(city, sh.from_wkt(row["shape"]))):
            db.add("building", p, [str(i), round(height, 2), 0, 0, "", []])
    db.close()


def trees(city):
    db = Index(city, "trees", write=True)
    for row in rows(f"{city.key}-trees*.csv"):
        if city.key == "nyc":
            lon, lat = sh.from_wkt(row["location"]).coords[0]
            species, dbh = row["genusspecies"], row["dbh"]
        elif city.key == "bos":
            if not row["POINT_X"] or not row["POINT_Y"]:
                continue
            lon, lat = float(row["POINT_X"]), float(row["POINT_Y"])
            species, dbh = row["spp_com"], row["dbh"]
        elif city.key == "sf":
            lon, lat = float(row["longitude"]), float(row["latitude"])
            species, dbh = row["species"], row["mapdbh"]
        else:
            continue
        x, y = city.xy(lon, lat)
        if city.contains(x, y):
            db.add("tree", sh.Point(x, y), [int(float(dbh or 0)), species])
    db.close()


def tunnel_lines(city):
    # Right-of-way type 4 identifies NYC's tunnel segments. Keep them
    # available to reject matching submerged pavement from the road layer.
    paths = []
    for row in rows("nyc-centerline-*.csv"):
        if row["rw_type"] == "4" and row["the_geom"]:
            paths.append(project(city, sh.from_wkt(row["the_geom"])))
    return sh.STRtree(paths)


def underground(road, tunnels):
    # A surface road crossing a tunnel is still a road. Require a long
    # run *inside* the polygon, with sustained agreement along its length.
    if road.area < 2500 or road.length < 490:
        return False
    ids = tunnels.query(road, predicate="intersects")
    if not len(ids):
        return False
    lines = sh.union_all(tunnels.geometries[ids])
    return (road.intersection(lines).length > 245 and
            road.intersection(lines.buffer(24)).area > .65 * road.area)


def curbs(city, jobs=4):
    db = Index(city, "curbs", write=True)
    if city.key == "bos":
        import groundplan
        groundplan.boston(db, jobs)
    if city.key == "nyc":
        tunnels = tunnel_lines(city)
        for row in rows("nyc-sidewalk-*.csv"):
            if row["the_geom"]:
                for p in polygons(project(city, sh.from_wkt(row["the_geom"]))):
                    db.add("walkbed", p.simplify(.19), [])
        for row in rows("nyc-roads-*.csv"):
            if row["the_geom"]:
                for p in polygons(project(city, sh.from_wkt(row["the_geom"]))):
                    shape = p.simplify(.15)
                    if not underground(shape, tunnels):
                        db.add("curb", shape, [])
    db.close()


if __name__ == "__main__":
    parser = city_arg(__doc__)
    parser.add_argument("--jobs", type=int, default=4)
    parser.add_argument("--layer", choices=["buildings", "trees", "curbs", "all"], default="all")
    args = parser.parse_args()
    city = City(args.city)
    if args.layer in ("all", "buildings"):
        func = {"nyc": nyc, "bos": boston, "sf": sf}.get(city.key)
        if func:
            func(city, args.jobs)
        else:
            Index(city, "survey", write=True).close()
    if args.layer in ("all", "trees"):
        trees(city)
    if args.layer in ("all", "curbs"):
        curbs(city, args.jobs)
