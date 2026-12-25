"""Build only the hand-authored layer. No GIS download or tile rebuild required."""
import base64
import gzip
import json
import math
from pathlib import Path
import re
import runpy
import struct

import numpy as np
try:
    from zopfli.gzip import compress as zopfli
except ModuleNotFoundError:
    # Survey and older model environments can still write ordinary gzip.
    zopfli = None

from art import Model, rectangle, color_of
from surfaces import single_skin
from common import City, city_arg
from provenance import provenance, register, write_receipt


def encode(model, rotation):
    if not model.faces or len(model.faces) > 100000:
        raise ValueError("A landmark needs between 1 and 100,000 triangles")
    vertices = np.asarray([tri[:3] for tri in model.faces], dtype=float).reshape(-1, 3)
    if not np.isfinite(vertices).all():
        raise ValueError("Landmark contains invalid coordinates")
    radius = float(np.linalg.norm(vertices[:, :2], axis=1).max())
    height = float(vertices[:, 2].max())
    extent = float(np.abs(vertices).max())
    for x, y, z, h, *_ in model.trees:
        radius = max(radius, math.hypot(x, y) + h*.52)
        height = max(height, z+h)
    for x, y, z, *_ in model.trees + model.lights:
        extent = max(extent, abs(x), abs(y), abs(z))
    for a,b,r,_ in model.wires:
        for x,y,z in (a,b):
            radius=max(radius,math.hypot(x,y)+r)
            height=max(height,z+r)
            extent=max(extent,abs(x),abs(y),abs(z))
    unit = max(5, math.ceil(extent*1000/32760))
    if unit > 1000:
        raise ValueError("Use local coordinates in metres")
    vertices = np.rint(vertices * (1000/unit)).astype("<i2")
    unique, indices, swatches = {}, [], []
    faces,colors=single_skin(vertices.reshape(-1,3,3),np.array([f[-1] for f in model.faces],dtype=np.int64))
    if len(faces)>100000:
        raise ValueError("More than 100,000 triangles after surface cuts")
    for tri, tint in zip(faces,colors):
        a, b, c = [unique.setdefault(p.tobytes(),len(unique)) for p in tri]
        if a != b and b != c and a != c:
            indices.append((a, b, c))
            swatches.append(tint)
    if not indices:
        raise ValueError("No visible triangles after quantizing this model")
    # Separate coordinate, index and material streams. Regular architecture
    # compresses particularly well as differences along the three local axes.
    coords = np.frombuffer(b"".join(unique),dtype="<i2").reshape(-1,3)
    steps = np.diff(coords, axis=0, prepend=0).T.astype("<i2").tobytes()
    faces = np.asarray(indices, dtype=np.int32)
    d = faces - faces[:,:1]
    d[:,0] = np.diff(faces[:,0],prepend=0)
    deltas = bytearray()
    for i in ((d << 1) ^ (d >> 31)).ravel().tolist():
        while i >= 128:
            deltas.append((i & 127) | 128)
            i >>= 7
        deltas.append(i)
    version=b"BM05" if model.wires else b"BM03" if model.trees else b"BM02"
    header = struct.pack("<4sHIIff",version,unit,len(unique),len(indices),*rotation)
    if len(model.lights)>2048:
        raise ValueError("Use at most 2048 lights in one model")
    lights = bytearray(struct.pack("<H",len(model.lights)))
    for x,y,z,r,tint,drape in model.lights:
        p = [round(q*1000/unit) for q in [x,y,z]]
        rgb = (color_of(tint)&0xffffff00) | int(drape)
        lights.extend(struct.pack("<4hI", *p, round(r*10), rgb))
    if model.trees or model.wires:
        if len(model.trees) > 8192:
            raise ValueError("Use at most 8192 trees in one model")
        lights.extend(struct.pack("<H",len(model.trees)))
        for x, y, z, h, kind, form, seed, draped in model.trees:
            p = [round(q*1000/unit) for q in (x,y,z)]
            lights.extend(struct.pack("<3hHBBB",*p,round(h*100),kind | int(draped)<<7,form,seed))
    if model.wires:
        if len(model.wires)>16384:
            raise ValueError("Use at most 16,384 cable segments per model")
        lights.extend(struct.pack("<H",len(model.wires)))
        # Adjacent hangers often share an endpoint, or advance by the same
        # number of metres. Delta-code each axis in its own signed 16-bit
        # stream, wrapping the differences just like the triangle vertices.
        coords=np.array([[round(q*1000/unit) for v in (a,b) for q in v]
                         for a,b,_,_ in model.wires], dtype=np.int32)
        lights.extend(np.diff(coords,axis=0,prepend=0).T.astype("<i2").tobytes())
        for _,_,r,tint in model.wires:
            lights.extend(struct.pack("<HI",round(r*1000),color_of(tint)))
    data = header + steps + np.array(swatches,dtype="<u4").tobytes() + deltas + lights
    return gzip.compress(data, compresslevel=9, mtime=0), radius, height


def stored(blob):
    """Spend extra time only on files that will be distributed."""
    if zopfli is None:
        return blob
    raw = gzip.decompress(blob)
    small = zopfli(raw, numiterations=5)
    if len(small) >= len(blob):
        return blob
    if gzip.decompress(small) != raw:
        raise ValueError("Compressed model failed its round trip")
    return small


def horizontal_frame(m, city, meta):
    """Projected width in CSS px at the reference view, including safe margins."""
    x,y,z,zoom,pitch,bearing = meta["view"]
    yaw = math.radians(bearing+meta.get("angle",0))
    tilt = math.radians(pitch)
    focal = 1.58 * 700
    distance = focal*40075016.68558*math.cos(math.radians(city.origin[1]))/(512*2**zoom)
    points = np.array([t[:3] for t in m.faces]).reshape(-1,3)-[x,y,z]
    w = points @ [math.sin(yaw)*math.sin(tilt), math.cos(yaw)*math.sin(tilt), -math.cos(tilt)]
    dx = points @ [math.cos(yaw),-math.sin(yaw),0]
    span = np.max(np.abs(dx*focal/np.maximum(1,distance+w)))
    return meta.get("frame",round(max(365,min(840,2.48*span))))


def motion_keys(path,cs,sn,*levels):
    """Convert local timed offsets into the city's east/north/up frame.
    A moving object owns one rigid triangle mesh. Keep stationary fixtures
    like streetlights and tracks in another recipe.
    """
    if any(m.wires or m.lights or m.trees or any(s & 128 for *_,s in m.faces) for m in levels):
        raise ValueError("Only rigid triangles can follow a path")
    if not 2<=len(path)<=256:
        raise ValueError("A motion path needs 2–256 samples")
    times=[]
    for t,x,y,z in path:
        if not all(math.isfinite(v) for v in [t,x,y,z]) or (times and t<=times[-1][0]):
            raise ValueError("Motion samples must be finite with increasing time")
        times.append([t,round(x*cs-y*sn,4),round(x*sn+y*cs,4),round(z,4)])
    return times


def recipes(city):
    """Discover objects by directory. Each contribution owns exactly one id."""
    folder=city.path/"landmarks"
    for d in sorted(folder.glob("*")):
        if not d.is_dir() or d.name.startswith(("_",".")):
            continue
        yield recipe(d)


def recipe(directory):
    paths=[directory/name for name in ("model.py","model.json") if (directory/name).is_file()]
    if len(paths)!=1:
        raise ValueError(f"Expected one model.py or model.json in {directory}")
    return paths[0]


def one(city, path):
    sources = provenance(path.parent)
    id = path.parent.name
    if not re.fullmatch("[a-z0-9-]+", id):
        raise ValueError(f"Use a lowercase id with dashes: {id}")
    if path.suffix == ".py":
        declarations = runpy.run_path(str(path))
        meta, build = declarations["PLACE"], declarations["build"]
    else:
        declarations = json.loads(path.read_text())
        meta = declarations["place"]
        def build(m):
            from art import Paint
            for item in declarations["parts"]:
                kind = item[0]
                if kind == "tree":
                    m.tree(*item[1:])
                    continue
                if kind not in ("box", "column", "dome", "beam", "prism", "light"):
                    raise ValueError(f"Unknown primitive {kind}")
                color = item[-1]
                getattr(m, kind)(*item[1:-1], Paint(*color) if isinstance(color,list) else color)
    lon, lat = meta["at"]
    ox, oy = city.xy(lon,lat)
    if not city.contains(ox,oy):
        raise ValueError(f"{id}: location outside {city.id}")
    a = math.radians(meta.get("angle",0))
    cs, sn = math.cos(a), math.sin(a)
    def world(x,y):
        return (round(ox+x*cs-y*sn,3),round(oy+x*sn+y*cs,3))
    def mask(shape, layers):
        if len(shape)==4 and isinstance(shape[0], (int,float)):
            shape=rectangle(*shape)
        if len(shape)<3:
            raise ValueError("A replacement mask needs at least three corners")
        if set(layers) & {"cut", "road", "shell", "overpass", "outline", "rail", "water", "pier"}:
            # The decoder clips triangles against these half planes. This
            # lets us cut one wing out of a much larger survey mesh.
            pts=list(shape)
            cross=[]
            for i,(x1,y1) in enumerate(pts):
                x2,y2=pts[(i+1)%len(pts)]
                x3,y3=pts[(i+2)%len(pts)]
                cross.append((x2-x1)*(y3-y2)-(x3-x2)*(y2-y1))
            if max(cross)<0:pts.reverse()
            elif min(cross)<=0:raise ValueError("Cuts must be convex")
            shape=pts
        return dict(ring=[world(x,y) for x,y in shape],layers=layers)

    masks=[mask(p,["building"]) for p in meta.get("replace",[])]
    masks += [mask(p,["tree","furniture"]) for p in meta.get("clear",[])]
    masks += [mask(p,["cut"]) for p in meta.get("cut",[])]
    masks += [mask(p,["road"]) for p in meta.get("roadCut",[])]
    masks += [mask(p,["pier"]) for p in meta.get("pierCut",[])]
    masks += [mask(p,["water"]) for p in meta.get("waterCut",[])]
    masks += [mask(p,["rail"]) for p in meta.get("railCut",[])]
    masks += [mask(p,["shell"]) for p in meta.get("buildingCut",[])]
    masks += [mask(p,["overpass"]) for p in meta.get("overpassCut",[])]
    masks += [mask(p,["outline"]) for p in meta.get("outlineCut",[])]
    main, far = Model(), Model(detail=False)
    build(main)
    build(far)
    blob,r,h = encode(main,(cs,sn))
    preview,_,_ = encode(far,(cs,sn))
    if len(blob)>450000:
        raise ValueError(f"{id} exceeds the 450 KB model limit")
    out = city.out/"landmarks"
    out.mkdir(exist_ok=True)
    # Keep detail selection and acceptance independent of the compressor.
    use_preview = len(preview) < len(blob)*.83
    blob = stored(blob)
    (out/f"{id}.bkm").write_bytes(blob)
    dx,dy,z,zoom,pitch,bearing = meta["view"]
    entry = dict(id=id, name=meta["name"], group=meta.get("group","building"),
        center=[round(x,8) for x in city.ll(*world(dx,dy))], zoom=zoom, altitude=z,
        pitch=pitch,bearing=bearing,position=[round(ox,3),round(oy,3),meta.get("offset",0)],
        radius=round(r+.2,1),height=round(h,2),file=f"landmarks/{id}.bkm",
        order=meta.get("order",99),frame=horizontal_frame(main,city,meta),masks=masks)
    if meta.get("anchor"):
        x,y,z=meta["anchor"]
        entry["anchor"]=[*world(x,y),z]
    if "consist" in meta:
        count, interval = meta["consist"]
        route = meta.get("motion", [])
        if (not id.startswith("ambient-") or not route or route[0][0] != 0 or
                route[0][1:] != route[-1][1:] or not isinstance(count, int) or
                not 2 <= count <= 16 or not 0 < interval*(count-1) < route[-1][0]):
            raise ValueError("A consist needs 2–16 cars spaced within one closed ambient loop")
        entry["consist"] = [count, interval]
    if "motion" in meta:
        keys=motion_keys(meta["motion"],cs,sn,main,far)
        entry["motion"]=keys
        entry["radius"]+=round(max(math.hypot(x,y) for _,x,y,z in keys),2)
        entry["height"]+=max(0,max(z for *_,z in keys))
    if meta.get("replaceWays"):
        entry["replaceWays"]=meta["replaceWays"]
    if meta.get("area"):
        # A park is tappable along its paths as well as on named features.
        area=[world(*a) for a in meta["area"]]
        if len(area)<3:
            raise ValueError(f"{id}: selection area needs at least three points")
        entry["area"]=area
    if meta.get("reflect"):
        entry["reflect"]=[[world(*a),world(*b)] for a,b in meta["reflect"]]
        if meta.get("reflectRange"):
            entry["reflectRange"]=meta["reflectRange"]
    if use_preview:
        preview = stored(preview)
        (out/f"{id}-small.bkm").write_bytes(preview)
        entry["overview"]=f"landmarks/{id}-small.bkm"
        entry["detail"]=meta.get("detail",65)
    print(f"{id:27} {struct.unpack_from("<I",gzip.decompress(blob),10)[0]:6} tris  {len(blob):7} bytes · far {len(preview):6}")
    for line in oversize(blob, preview):
        print(f"Warning: {id} has {line}. Reduce it or say why in source.json's description.")
    write_receipt(path, sources, city.out, entry)
    return entry


def oversize(blob, preview):
    """About nine in ten models shipped in December 2026 were under these."""
    near, far = (struct.unpack_from("<I", gzip.decompress(data), 10)[0] for data in (blob, preview))
    sizes = (("triangles up close", near, 20_000),
             ("triangles at a distance", far, 4_000),
             ("compressed bytes", len(blob), 17_000))
    return [f"{n:,} {what}, over {limit:,}" for what, n, limit in sizes if n > limit]


def run(city):
    datasets=register(city.path)
    paths=list(recipes(city))
    # Validate every record before running the first recipe or touching outputs.
    for path in paths:
        provenance(path.parent,datasets)
    models=[one(city,p) for p in paths]
    (city.out/"source.json").write_bytes((city.path/"source.json").read_bytes())
    if len({m['id'] for m in models})!=len(models):
        raise ValueError("Duplicate landmark id")
    models.sort(key=lambda m:(m["order"],m["id"]))
    home = dict(center=city.config["center"],zoom=16,pitch=50,bearing=0,altitude=0)
    if models:
        home={k:models[0][k] for k in home}
    credits=list(city.config.get("sources",[]))
    if "credit" in city.config:
        credits.append(city.config["credit"])
    manifest=dict(version=1,id=city.id,name=city.config["name"],origin=city.origin,scale=city.scale,
                  bounds=city.bounds,home=home,landmarks=models,attribution=credits)
    if (city.out/"bounds.bki").exists():
        manifest["ceilings"]=base64.b64encode((city.out/"bounds.bki").read_bytes()).decode()
    if (city.out/"paint.bki").exists():
        manifest["pavement"]=base64.b64encode((city.out/"paint.bki").read_bytes()).decode()
    if (city.out/"overview.bka").exists():
        manifest["overview"]="overview.bka"
    if (city.out/"terrain.bkh").exists():
        manifest["terrain"]="terrain.bkh"
    (city.out/"city.json").write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+"\n")


if __name__ == "__main__":
    run(City(city_arg(__doc__).parse_args().city))
