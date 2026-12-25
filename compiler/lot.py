"""A building on its own lot, joined to the live map around it.

PLACE holds the site facts, all measured from permitted sources:

    replace=[...]   the building's outline, as for any other model
    lot=dict(
        ground=[west, south, east, north],   or an outline of three or more points
        surface="lawn",   or "plaza" for a building on the pavement
        driveway=dict(path=[[x, y], ...], width=metres, color="hex"),   optional
    )

Everything is in the model's own frame, with the street on the negative Y side.
"""
import json
import math
import re
import runpy


def rectangle(w, s, e, n):
    return [(w, s), (e, s), (e, n), (w, n)]


def ring(shape):
    if len(shape) == 4 and all(isinstance(v, (int, float)) for v in shape):
        return rectangle(*shape)
    if len(shape) < 3:
        raise ValueError("A lot outline needs a rectangle or at least three points")
    return [tuple(p) for p in shape]


def inside(outline, x, y):
    hit = False
    for (a, b), (c, d) in zip(outline, outline[-1:]+outline[:-1]):
        if (b > y) != (d > y) and x < (c-a)*(y-b)/(d-b)+a:
            hit = not hit
    return hit


def describe(city, path):
    """The lot of one recipe, or None for a model inside a city pack."""
    if path.suffix != ".py":
        return None
    meta = runpy.run_path(str(path))["PLACE"]
    if "lot" not in meta:
        return None
    lot, name = meta["lot"], f"{city.id}/{path.parent.name}"
    ground = ring(lot["ground"])
    if lot.get("surface", "lawn") not in ("lawn", "plaza"):
        raise ValueError(f"{name}: use a lawn or plaza surface")
    footprints = [ring(p) for p in meta.get("replace", [])]
    if not footprints:
        raise ValueError(f"{name}: set `replace` to the building's outline, so the map leaves out its own copy")
    if not all(inside(ground, *p) for f in footprints for p in f):
        raise ValueError(f"{name}: the building reaches outside `ground`")
    # libm can round the geodetic scale one ULP differently on macOS and Linux.
    # Reuse the reviewed frame only for the same origin and equivalent scale.
    record = path.with_name("lot.json")
    if record.is_file():
        previous = json.loads(record.read_text())
        scale = previous.get("scale")
        if (previous.get("origin") == list(city.origin) and isinstance(scale, list) and len(scale) == 2
                and all(type(v) in (float, int) and abs(v - computed) <= 2 * math.ulp(computed)
                        for v, computed in zip(scale, city.scale))):
            city.scale = tuple(scale)
    ox, oy = city.xy(*meta["at"])
    a = math.radians(meta.get("angle", 0))

    def world(p):
        x, y = p
        return [round(ox+x*math.cos(a)-y*math.sin(a), 3), round(oy+x*math.sin(a)+y*math.cos(a), 3)]

    if max(math.hypot(*world(p)) for p in ground) > 500:
        raise ValueError(f"{name}: a lot reaches at most 500 metres from the origin")
    drive = lot.get("driveway")
    if drive:
        color = drive["color"].lower()
        if not re.fullmatch("[0-9a-f]{6}", color):
            raise ValueError(f"{name}: give the driveway color as six hex digits")
        if path.read_text().lower().count(color) < 2:
            raise ValueError(f"{name}: no part of the model uses the driveway color {color}")
        if len(drive["path"]) < 2 or not .8 <= drive["width"] <= 15:
            raise ValueError(f"{name}: a driveway needs two points and a width of 0.8 to 15 metres")
        x, y = drive["path"][-1]
        if not inside(ground, x, y):
            raise ValueError(f"{name}: end the driveway at the edge of `ground`, not past it")
        drive = dict(path=[world(p) for p in drive["path"]], width=drive["width"], color="#"+color)
    dx, dy, z, zoom, pitch, bearing = meta["view"]
    center = [round(v, 8) for v in city.ll(*world((dx, dy)))]
    return dict(id=city.id, name=city.config["name"], origin=list(city.origin), scale=list(city.scale),
                attribution=city.config.get("sources", []),
                place=dict(id=path.parent.name, name=meta["name"], center=center, zoom=zoom, pitch=pitch,
                           bearing=bearing, altitude=z),
                ground=[world(p) for p in ground], replace=[[world(p) for p in f] for f in footprints],
                **({"driveway": drive} if drive else {}))


def text(lot):
    return json.dumps(lot, ensure_ascii=False, indent=2)+"\n"


def save(city, path):
    lot = describe(city, path)
    if lot:
        (path.parent/"lot.json").write_text(text(lot))
    return lot


def build(id):
    """Compile a standalone project: its model and one flat piece of ground."""
    from shapely.geometry import Polygon, box
    from common import City
    from landmarks import recipes, run
    from provenance import audit
    from tile import SIZE, Tile
    audit()
    city = City(id)
    paths = list(recipes(city))
    lots = [save(city, path) for path in paths]
    if len(lots) != 1 or not lots[0]:
        raise SystemExit("A standalone project has one model, with `lot` in its PLACE")
    run(city)
    ground = Polygon(lots[0]["ground"])
    surface = runpy.run_path(str(paths[0]))["PLACE"]["lot"].get("surface", "lawn")
    # Clip the ground at each level so tiles share the same edges.
    for level, width in enumerate(SIZE):
        for i in (-1, 0):
            for j in (-1, 0):
                tile = Tile(level, i, j)
                clipped = ground.intersection(box(i*width, j*width, (i+1)*width, (j+1)*width))
                parts = getattr(clipped, "geoms", [clipped])
                for part in parts:
                    if part.geom_type == "Polygon" and not part.is_empty:
                        tile.surface(surface, part)
                tile.save(city.out/str(level)/f"{i}_{j}.bkt")


if __name__ == "__main__":
    from common import city_arg
    build(city_arg(__doc__).parse_args().city)
