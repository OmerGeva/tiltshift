"""Compile 2 km districts in parallel and emit static gzipped vector tiles."""
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor
import gzip
import json
import math
import os
import re
import time

import numpy as np
import shapely as sh
from scipy.spatial import cKDTree

import buildings
import blocks
import supplement
from intersections import crossings, on_road, Junctions, sidewalk_signals, lamp_location, bench_angle
from common import City, city_arg
from store import Index, polygons, lines
from streets import MAJOR, WALK, Shoreline
from planting import canopy, transport_clearance
from tile import Tile, SIZE, SURFACE

S = SIZE[1]
TOL = (5.2, 1.25, .48, .1)
PARKS = ("wood", "park", "lawn")


def sections(bounds, size):
    a, b, c, d = bounds
    for x in range(math.floor(a/size), math.ceil(c/size)):
        for y in range(math.floor(b/size), math.ceil(d/size)):
            yield x, y


def nearby(cx, x, y, kind=()):
    return cx.nearby((x-72, y-72, x+S+72, y+S+72), kind)


def point_in(p, x, y, size):
    return x <= p[0] < x+size and y <= p[1] < y+size


def trimmed(geom, rect):
    if not geom.is_valid:
        geom = geom.buffer(0)
    if rect.contains(geom):
        return geom
    return geom.intersection(rect)


def setup(id, output, with_lidar=False):
    global city, db, out, include_estimates, decks, cover, shoreline
    include_estimates=with_lidar
    city = City(id)
    data=city.temp/'decks.json'
    decks={int(k):v for k,v in json.loads(data.read_text()).items()} if data.exists() else {}
    out = output
    db = {k: Index(city, k) for k in ("streets", "survey", "curbs", "trees")}
    shoreline = Shoreline(db["streets"])
    if "hudson" in city.config.get("surveys", []):
        import hudson
        db["hudson"] = hudson.opened(city)
    if (city.temp/"fixtures.sqlite").exists():
        db["fixtures"]=Index(city,"fixtures")
    cover = None
    if (city.temp/"cover.json").exists():
        from landcover import Cover
        cover = Cover(city)


def survey_buildings(x, y, references=None):
    """Both the packer and the offline source writer use this ordering."""
    rows = list(nearby(db["streets"], x, y, ("infill", "part")))
    rows.extend(nearby(db["survey"], x, y))
    if "hudson" in db:
        rows.extend(nearby(db["hudson"], x, y, ("building",)))
    return buildings.match(rows, city, references=references)


def load(x, y):
    data = []
    limit = sh.box(x-80, y-80, x+S+80, y+S+80)
    for k, t, p in nearby(db["streets"], x, y):
        if k in ("part", "infill"):
            continue
        if not p.intersects(limit):
            continue
        if k in PARKS:
            p = shoreline.ground(p)
            if p.is_empty:
                continue
        if k in SURFACE and (p.area > 500000 or sh.get_num_coordinates(p) > 500):
            for geom in polygons(trimmed(p, limit)):
                data.append((k, t, geom))
        else:
            data.append((k, t, p))
    data.extend(nearby(db["curbs"], x, y))
    return data, survey_buildings(x, y)


def flora(x, y, features, structures, extra=(), tally=None):
    populated = []
    inventory = []
    obstacles = sh.STRtree([b[0] for b in structures])
    # Original tree positions first. Keep a park tree from a second inventory when it isn't
    # already in the city register. A street tree's DBH is not a measured height.
    def add(px, py, height, species=""):
        if not point_in((px, py), x, y, S):
            if cover is not None and canopy(species):
                inventory.append((px,py))
            return
        if obstacles.query(sh.Point(px, py), predicate="intersects").size:
            return
        kind = canopy(species)
        if not kind:
            return
        name, form = kind
        key = buildings.seed(px, py)
        populated.append((px, py, name, min(18, max(3.1, height)), key, form))

    for _, (diameter, species), p in nearby(db["trees"], x, y):
        px, py = p.coords[0]
        key = buildings.seed(px, py)
        h = (3.9 + min(diameter, 36)*.32) if diameter else 7.6
        add(px, py, h*(.91+key*.0008), species)
    city_count=len(populated)
    existing = cKDTree([[a, b] for a, b, *_ in populated]) if populated else None
    for k, t, p in features:
        if k == "tree":
            px, py = p.coords[0]
            if existing is None or existing.query([px, py])[0] > 3.5:
                add(px, py, t[0] or 7.3 + (buildings.seed(px, py)%70)/10, t[1])

    mapped=len(populated)
    # Airborne surveys take priority over a procedural woodland fill.
    woods = [p for k, t, p in features if k == "wood"]
    reserve = transport_clearance(features) if extra or woods or cover is not None else []
    if extra:
        keep = np.ones(len(extra),dtype=bool)
        if reserve:
            pts=sh.points(np.asarray(extra)[:,:2])
            occupied,_=sh.STRtree(reserve).query(pts, predicate="intersects")
            keep[occupied]=False
        for (px, py, h), ok in zip(extra,keep):
            if ok:add(px,py,h)
    sampled=len(populated)
    if cover is not None:
        from landcover import open_ground
        inventory.extend((p[0],p[1]) for p in populated)
        inferred=open_ground(cover.trees(x,y,S),inventory,[b[0] for b in structures],features,reserve)
        for px,py,h in inferred:
            if not point_in((px,py), x, y, S):
                continue
            seed=buildings.seed(px,py)
            # Approximate a mixed crown silhouette. Species information is
            # available only for the original inventory above.
            form=(0,0,0,1,1,1,2,2,2,5)[seed%10]
            populated.append((px,py,"tree",h,seed,form))
    estimated=len(populated)
    if woods:
        paths = sh.STRtree(reserve + [p for k, t, p in features if k in ("road", "water", "court", "curb")])
        existing = cKDTree([[a, b] for a, b, *_ in populated]) if populated else None
        for forest in woods:
            a, b, c, d = forest.bounds
            if a >= x+S or b >= y+S or c <= x or d <= y:
                continue
            step = 13
            xs, ys = np.mgrid[math.floor(max(x, a)/step)*step:min(x+S, c)+step:step,
                              math.floor(max(y, b)/step)*step:min(y+S, d)+step:step]
            if not xs.size:
                continue
            xs, ys = xs.flatten().astype(int), ys.flatten().astype(int)
            rx = (xs*8179 ^ ys*8599) % 1009
            ry = (ys*9371 ^ xs*3389) % 1009
            xs, ys = xs + rx*.010, ys + ry*.010
            keep = sh.contains_xy(forest, xs, ys)
            if cover is not None:
                keep &= ~cover.mapped(xs,ys)
            if existing:
                keep &= existing.query(np.column_stack((xs, ys)))[0] > 6
            for px, py in zip(xs[keep], ys[keep]):
                if not paths.query(sh.Point(px, py), predicate="dwithin", distance=3).size:
                    key = buildings.seed(px, py)
                    add(px, py, 8+key%7, "pine " if key%10 == 2 else "")
    if tally is not None:
        tally.update(inventory=city_count,other=mapped-city_count,
                     lidar=sampled-mapped,cover=estimated-sampled,woodland=len(populated)-estimated)
    return populated


def roads(features, x, y):
    junctions = Junctions(features)
    curbs = sh.STRtree([p for k, t, p in features if k == "curb"])
    boston = city.key == "bos"
    boxes = sh.STRtree([p for k, _, p in features if k == "walkbed"])
    paint = sh.STRtree([p for k, _, p in features if k == "paint"])
    lamps = sh.STRtree([p for k, _, p in features if k == "lamp"])
    footways = None
    local = sh.box(x-30,y-30,x+S+30,y+S+30)
    result = []
    for k, t, g in features:
        if k == "object" and t[0] == "bench":
            if footways is None:
                footways = sh.STRtree([p for kind, attrs, p in features
                    if kind == "road" and attrs[0] in WALK and attrs[4] != "crossing"])
            result.append(("bench", [t[3], bench_angle(g, t[2], footways)], g))
            continue
        if k == "object" and t[0] == "street_lamp" and lamps.query(
                g, predicate="dwithin", distance=6).size:
            continue
        if k == "object" and t[0] == "traffic_signals":
            for point,angle in sidewalk_signals(g,boxes,curbs):
                result.append(("signal", [t[3],angle],point))
            continue
        if k != "road":
            result.append((k, t, g))
            continue
        hw, width, lanes, name, foot, bridge, layer, way, one = t
        if hw in ("footway", "path") and foot in ("sidewalk", "crossing"):
            hw = foot
        if hw == "crossing":
            width = min(5, max(width, 3.5))
        isstreet = hw not in WALK and hw not in ("sidewalk", "crossing", "cycleway")
        segment = g.intersection(local) if boston and g.length > 155 else g
        if segment.is_empty or segment.length == 0:
            continue
        mid = segment.interpolate(.5, normalized=True)
        if hw == "sidewalk" and not bridge and boxes.query(mid, predicate="dwithin", distance=1.5).size:
            continue
        if boston and not bridge:
            if hw == "crossing" and paint.query(mid, predicate="dwithin", distance=5).size:
                continue
        oncurb = isstreet and not bridge and curbs.query(mid, predicate="intersects").size
        flags = int(bridge) | (int(bool(oncurb)) << 1) | (int(one in ("1", "yes", "-1")) << 2)
        if oncurb and boston:
            flags |= 8
        if not oncurb and boston and isstreet:
            width = min(width, max(lanes*3.2+3.5, 13 if hw in MAJOR else 9.5))
        if hw == "crossing":
            for leg in crossings(g,width):
                for piece in on_road(leg,curbs):
                    result.append(("road", [hw,width,lanes,name,flags,way],piece))
            continue
        if oncurb and not boston and (lanes > 1 or not lanes and hw in MAJOR):
            for segment in junctions.lanes(g):
                result.append(("lane", [hw,width,lanes,"",flags,way],segment))
            flags |= 16
        result.append(("road", [hw, width, lanes, name, flags, way], g))
        if isstreet and hw not in ("service", "track", "motorway") and not bridge and g.length >= 20:
            # Regular low lamps for stretches lacking tagged lamp positions.
            for d in np.arange(17, g.length - 4, 38):
                a = g.interpolate(d)
                b = g.interpolate(d+1)
                angle = math.atan2(b.y-a.y, b.x-a.x)
                side = -1 if (way + round(d / 38)) % 2 else 1
                off = side * (.55*width + .7)
                p = sh.Point(a.x-math.sin(angle)*off, a.y+math.cos(angle)*off)
                if lamps.query(p, predicate="dwithin", distance=24).size == 0:
                    pole = lamp_location(p,a,boxes,curbs)
                    if pole is not None:
                        result.append(("light", [angle], pole))
    return result


def draw_surface(t, k, m, p, rect, scale, owner):
    d = t.level
    if k in ("walkbed","paint","island","grass","mark"):
        if d != 3 or p.area < .12:
            return
        for q in polygons(trimmed(p, rect).simplify(.055 if k=="paint" else .105)):
            if q.area > .07:
                t.surface(k, q)
        return
    if k == "curb" and d <= 1:
        return
    if d == 0 and k not in ("sea", "water", "park", "wood", "pier", "beach", "lawn"):
        return
    if d == 1 and k in ("pool", "track", "play", "lot"):
        return
    if k != "sea" and p.area < (5500, 200, 10, 1.5)[d]:
        return
    if k == "court" and m[1] in ("baseball", "softball", "tennis"):
        k = "tennis" if m[1] == "tennis" else "diamond"
    # Distinguish sheltered lakes from open channels. Classify with the
    # source name, never by the size of the fragment inside a map tile.
    if k == "water" and re.search(r"\b(pond|lake|lagoon|reservoir|mere|loch|pool)\b", m[0], re.I):
        k = "pond"
    geom = trimmed(p, rect)
    for q in polygons(geom.simplify(scale)):
        if q.area >= scale:
            t.surface(k, q)
    if k == "park" and m[0] and p.area > 1100:
        label = p.centroid
        if not p.contains(label):
            label = p.representative_point()
        if owner(label.coords[0]):
            t.label(m[0], *label.coords[0], 1, 0, math.log(p.area)*10)


def draw_line(t, k, m, g, rect, scale, owner):
    d = t.level
    if k == "stripe":
        if d != 3:return
        hw, width, lanes, name, flags = "stripe", .2, 0, "", 0
    elif k in ("road","lane"):
        if k=="lane" and d!=3:return
        hw, width, lanes, name, flags, way = m
        if flags&1 and hw in ("motorway","trunk") and lanes:
            # Some paired one-way decks both carry the width of the entire road.
            width=min(width,lanes*3.71+1.61)
        if d == 0 and hw not in ("motorway", "trunk", "primary", "secondary"):
            return
        if d == 1 and hw not in MAJOR and hw not in ("unclassified", "residential", "pedestrian"):
            return
        if d <= 2 and hw in ("sidewalk", "steps", "crossing"):
            return
        if d == 1:
            width = max(width, 9.0)
            flags &= ~2
        elif d == 0:
            width = max(width, 19)
        elif d == 2 and hw in WALK and g.length < 5:
            return
    elif k in ("rail", "pierline", "stream"):
        if d <= 1:
            return
        hw, width, lanes, name, flags = k, (m[0] if k != "rail" else 2.1), 0, "", 0
    else:
        return
    # The geometry is extended just beyond the cell so wide roads meet cleanly.
    for line in lines(g.intersection(rect).simplify(scale)):
        if line.length < .5:
            continue
        if flags&1:
            profile=decks.get(way)
            coords=line.coords
            if profile:
                # Interpolate along the original way so a tile crossing or a
                # change in zoom doesn't restart the grade at either boundary.
                pts=sh.get_coordinates(sh.segmentize(line,(57,31,19,12)[d]))
                pos=sh.line_locate_point(g,sh.points(pts),normalized=True)
                clearance=np.interp(pos,np.linspace(0.,1.,len(profile)),profile)*.1
                coords=np.column_stack((pts,clearance))
            t.bridge(hw,coords,width,lanes,flags,way,bool(profile))
        elif not (d==3 and flags&24):
            t.path(hw, line, width, lanes, flags)
        if name and hw not in WALK and hw not in ("sidewalk", "crossing", "cycleway", "service") and d >= 1:
            step = 190 if d == 3 else 320
            if line.length < min(120, 2.6*len(name)):
                continue
            count = max(1, round(line.length/step))
            for i in range(count):
                mid = (i+.5)*line.length/count
                p = line.interpolate(mid)
                if owner((p.x, p.y)):
                    a = line.interpolate(mid-5)
                    b = line.interpolate(mid+5)
                    t.label(name, p.x, p.y, 0, math.atan2(b.y-a.y, b.x-a.x), min(210, (150 if hw in MAJOR else 50) + width*2))


def draw_block(tile, x, y, size, features, structures, trees, index, paint):
    d = tile.level
    scale = TOL[d]
    rect = sh.box(x, y, x+size, y+size)
    margin = 28 if d else 40
    outer = sh.box(x-margin, y-margin, x+size+margin, y+size+margin)
    def owner(p):
        return point_in(p, x, y, size)
    for i in sorted(index.query(outer)):
        k, m, p = features[i]
        if k in ("fan","estimated tank","survey tank"):
            if paint is not None and owner(p.coords[0]):
                paint.fixture(m[8:10], m[:8])
        elif k == "parkpath":
            if d > 0:
                for q in polygons(trimmed(p,rect).simplify((0,1.02,.386,.137)[d])):
                    if q.area > (0,26,4,.45)[d]:
                        tile.surface("walkbed",q)
        elif k in ("paint", "walkbed", "stripe","grass","island","mark"):
            # Keep hundreds of pavement records off the critical path.
            if paint is not None:
                if k == "stripe":
                    draw_line(paint, k, m, p, rect, scale, owner)
                else:
                    draw_surface(paint, k, m, p, rect, scale, owner)
        elif k in SURFACE:
            draw_surface(tile, k, m, p, rect, scale, owner)
        elif k == "place" and owner(p.coords[0]):
            rank = {"borough": 250, "city": 230, "suburb": 170, "quarter": 125}.get(m[0], 90)
            tile.label(m[1], p.x, p.y, 2, 0, rank)
        elif d == 3 and k == "object" and owner(p.coords[0]):
            item, name, direction, id = m
            if item == "street_lamp":
                tile.point("lamp", p.x, p.y, 4.5, id)
        elif d == 3 and k == "bench" and owner(p.coords[0]):
            tile.point("bench", p.x, p.y, 1.8, m[0], m[1])
        elif d == 3 and k == "signal" and owner(p.coords[0]):
            tile.point("signal",p.x,p.y,4.86,m[0],m[1])
        elif d == 3 and k == "lamp" and owner(p.coords[0]):
            tile.point("lamp", p.x, p.y, 5.1, m[0])
        elif d == 3 and k == "light" and owner(p.coords[0]):
            tile.point("lamp", p.x, p.y, 5.2, 12, m[0])
        else:
            draw_line(tile, k, m, p, outer, scale, owner)
    municipal = roofs = refined = recovered = fitted = hudson = 0
    for b in structures:
        if owner(b[1]) and buildings.write(tile, b):
            municipal += int(b[-1] and b[-2] != 'hudson')
            hudson += int(b[-2] == 'hudson')
            roofs += int(b[-2] == 'survey')
            refined += int(b[-2] == 'parts')
            recovered += int(b[-2] in supplement.SHAPES)
            fitted += int(b[-2] == 'height')
    if d >= 2:
        for px, py, name, h, key, form in trees:
            if owner((px, py)) and (d == 3 or (h >= 7 and key % 5)):
                tile.point(name, px, py, h, key, form=form)
    elif d == 1:
        tile.canopies(trees)
    return [municipal, roofs, refined, recovered, fitted, hudson]


def promenades(features):
    """Wide park paths must survive city-block zooms. Promote surveyed
    sidewalk rings in parks out of the optional street-paint download.
    """
    parks=sh.STRtree([p for k,_,p in features if k in PARKS and p.area>1250])
    if not len(parks):
        return
    for i,(k,m,p) in enumerate(features):
        if k!='walkbed' or p.area<8:
            continue
        if parks.query(p.representative_point(),predicate='within').size or (
                p.area>244 and parks.query(p.centroid,predicate='within').size):
            features[i]=("parkpath",m,p)


def district(xy):
    i, j = xy
    x, y = i*S, j*S
    manifest = {}
    features, structures = load(x, y)
    extra = []
    if include_estimates:
        structures, extra = supplement.read(city, i, j, structures)
    if "hudson" in db:
        extra.extend((*p.coords[0],h) for _,(h,),p in nearby(db["hudson"], x,y, ("crown",)))
    if "fixtures" in db:
        import fixtures
        features.extend(fixtures.placed(nearby(db["fixtures"],x,y),structures))
    manifest['trees']={}
    trees = flora(x, y, features, structures, extra, manifest['trees'])
    if cover is not None:
        features.extend(cover.gardens(x,y,S,features))
    features = roads(features, x, y)
    promenades(features)
    index = sh.STRtree([p for _, _, p in features])
    for d in range(4):
        size = min(S, SIZE[d])
        for a, b in sections((x, y, x+S, y+S), size):
            tile = Tile(d, a if d else a//4, b if d else b//4)
            paint = Tile(d, a, b, markings=True) if d == 3 else None
            measured = draw_block(tile, a*size, b*size, size, features, structures, trees, index, paint)
            if paint is not None:
                path = out / f"paint/{a}_{b}.bkt"
                if len(paint.data) > 9:
                    paint.save(path)
                elif path.exists():
                    path.unlink()
            if d:
                key = f"{d}/{a}_{b}"
                result = tile.save(out / (key+".bkt"))
                manifest[key] = result + measured
            else:
                blocks.fill(tile, x, y, structures, features)
                tile.save(city.temp / f"far/{i}_{j}.bkt")
    return manifest


def join_far(c, bounds):
    for a, b in sections(bounds, SIZE[0]):
        t = Tile(0, a, b)
        for i in range(a*4, a*4+4):
            for j in range(b*4, b*4+4):
                p = c.temp / f"far/{i}_{j}.bkt"
                if p.exists():
                    t.data.extend(gzip.decompress(p.read_bytes())[9:])
        t.save(c.out / f"0/{a}_{b}.bkt")


def main():
    parser = city_arg(__doc__)
    parser.add_argument("--around", nargs=3, type=float, metavar=("LON", "LAT", "RADIUS_M"))
    parser.add_argument("--jobs", type=int, default=4)
    parser.add_argument("--with-lidar", action="store_true", help="Include samples.py results")
    parser.add_argument("--resume", action="store_true")
    args = parser.parse_args()
    c = City(args.city)
    bounds = c.bounds
    if args.around:
        lon, lat, r = args.around
        x, y = c.xy(lon, lat)
        bounds = (x-r, y-r, x+r, y+r)
    tasks = list(sections(bounds, S))
    stats = c.temp / "stats"
    stats.mkdir(exist_ok=True)
    if args.resume:
        tasks = [(i, j) for i, j in tasks if not ((stats/f"{i}_{j}.json").exists() and
                 (c.out/f"1/{i}_{j}.bkt").exists())]
    tasks.sort(key=lambda q: q[0]**2+q[1]**2)
    start = time.perf_counter()
    with ProcessPoolExecutor(args.jobs, initializer=setup, initargs=(c.id, c.out, args.with_lidar)) as pool:
        for n, ((i, j), result) in enumerate(zip(tasks, pool.map(district, tasks))):
            (stats / f"{i}_{j}.json").write_text(json.dumps(result))
            if n%10 == 0 or len(tasks) < 20:
                print(f"{n+1}/{len(tasks)} {time.perf_counter()-start:.1f}s {i},{j}", flush=True)
    join_far(c, bounds)
    print(f"{c.id} finished in {time.perf_counter()-start:.1f}s")


if __name__ == "__main__":
    main()
