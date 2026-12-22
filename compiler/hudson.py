"""Infer Hudson County roof volumes and tree crowns from USGS 3DEP.

Only the offline compiler needs the LAZ files. Work in the survey's two-foot
grid until extracting polygons so adjoining sheets share exactly one seam.
"""
from concurrent.futures import ProcessPoolExecutor
import hashlib
import json
import re

import laspy
import numpy as np
from pyproj import Transformer
from rasterio.features import shapes
from rasterio.transform import Affine
from scipy import ndimage as nd
import shapely as sh

from common import City, FOOT, RAW, city_arg
from store import Index, polygons

BASE = ("https://rockyweb.usgs.gov/vdelivery/Datasets/Staged/Elevation/LPC/Projects/"
        "NJ_NE6County_B23/NJ_NE6Co_2_B23/LAZ/")
PREFIX = "USGS_LPC_NJ_NE6County_B23_"
FEET = 2
SIDE = 5000 // FEET
VOID = -32768
# The city register pins exactly one survey per grid square. Contributor
# cache contents must never silently change the data selected for release.


def file(sheet):
    return PREFIX + sheet + ".laz"


def scan(task):
    directory, sheet = task
    source = RAW / file(sheet)
    target = directory / (sheet + ".npz")
    if target.is_file() and target.stat().st_mtime_ns >= source.stat().st_mtime_ns:
        return target
    with source.open("rb") as stream:
        digest = hashlib.file_digest(stream, "sha256").hexdigest()
    # Decimetres AMSL. Class 6 roofs, class 2 ground, and unclassified,
    # multi-return pulses as candidates for foliage. Ignore noise and water.
    selection = laspy.DecompressionSelection.base().decompress_z().decompress_classification()
    with laspy.open(source, decompression_selection=selection) as lidar:
        h = lidar.header
        if h.parse_crs().sub_crs_list[0].to_epsg() != 6527 or h.point_format.id != 6:
            raise ValueError(f"Unexpected spatial reference or point format in {source}")
        west, south = np.floor((h.mins[:2] + h.maxs[:2]) / 10000).astype(int) * 5000
        if np.any(h.mins[:2] < [west-.01,south-.01]) or np.any(h.maxs[:2] > [west+5000.01,south+5000.01]):
            raise ValueError(f"Sheet crosses a grid boundary in {source}")
        roof = np.full(SIDE*SIDE, VOID, np.int16)
        foliage = np.full_like(roof, VOID)
        g = SIDE // 5
        ground = np.full(g*g, 32767, np.int16)
        for pts in lidar.chunk_iterator(1_000_000):
            x = ((np.asarray(pts.x)-west)/FEET).astype('int32').clip(0,SIDE-1)
            y = ((np.asarray(pts.y)-south)/FEET).astype('int32').clip(0,SIDE-1)
            z = np.rint(np.asarray(pts.z) * (10*FOOT)).astype('int16')
            index = y*SIDE + x
            k = pts.classification
            mask = k==6
            np.maximum.at(roof, index[mask], z[mask])
            mask = k==2
            np.minimum.at(ground, (y[mask]//5)*g + x[mask]//5, z[mask])
            mask = ((k==1) | ((k>=3) & (k<=5))) & (pts.number_of_returns > 1) & (pts.return_number == 1)
            np.maximum.at(foliage, index[mask], z[mask])
    tmp = target.with_suffix(".partial")
    with tmp.open("wb") as f:
        np.savez_compressed(f, roof=roof.reshape(SIDE,SIDE), ground=ground.reshape(g,g),
                            foliage=foliage.reshape(SIDE,SIDE), west=west, south=south,
                            sha256=digest)
    tmp.replace(target)
    print(f"{sheet} · {np.sum(roof!=VOID)} roof cells · {np.sum(foliage!=VOID)} possible crowns", flush=True)
    return target

def mosaic(paths, current, pad=80):
    """Pad the raw measurements, not the final geometry. An adjoining sheet
    then uses the same ground, density and roof breaks along the seam.
    """
    w, s = current
    side = SIDE + 2 * pad
    roof = np.full((side, side), VOID, np.int16)
    leaves = np.full_like(roof, VOID)
    ground = np.full((side//5, side//5), 32767, np.int16)
    for (x, y), p in paths.items():
        if max(abs(x-w),abs(y-s)) > 5000:
            continue
        with np.load(p) as src:
            for key, dst, scale in (('roof',roof,1), ('foliage',leaves,1), ('ground',ground,5)):
                a, b = (pad+(x-w)//FEET)//scale, (pad+(y-s)//FEET)//scale
                width, length = SIDE//scale, side//scale
                dst[max(b,0):min(b+width,length),max(a,0):min(a+width,length)] = (
                    src[key][max(-b,0):min(width,length-b),max(-a,0):min(width,length-a)])
    # Interpolate grade under roofs using the surrounding ground returns.
    if (ground==32767).all():
        # A harbor sheet may contain only unclassified echoes off the
        # water surface. It has no grade and no roof above the datum.
        if (roof[pad:pad+SIDE,pad:pad+SIDE] >= 24).any():
            raise ValueError("No ground samples around " + str(current))
        return np.zeros_like(roof), np.zeros_like(leaves)
    iy, ix = nd.distance_transform_edt(ground==32767,return_distances=False,return_indices=True)
    surface = nd.gaussian_filter(nd.median_filter(ground[iy,ix], size=3).astype('f'),1.3)
    surface = nd.zoom(surface, 5, order=1, mode="nearest", grid_mode=True).round().astype('int16')
    roof = np.where(roof!=VOID, roof-surface, 0)
    leaves = np.where(leaves!=VOID, leaves-surface, 0)
    return roof, leaves


def plateaus(samples):
    """Separate roof tiers at abrupt changes in height. Inward seeds
    prevent partial hits on a tall facade from forming sliver buildings.
    """
    valid = (samples >= 24) & (samples <= 3600)
    count = nd.uniform_filter(valid.astype('f'), size=3)
    cover = nd.binary_closing(count > .38, iterations=1)
    cover &= nd.uniform_filter(valid.astype('f'), size=7) >= .22
    # Interpolate a few sub-metre sampling gaps. Do not spread a tall
    # return above adjacent streets.
    z = np.where(valid, samples, 0)
    top = nd.maximum_filter(z, size=3)
    smoothed = nd.median_filter(np.where(valid, z, top), size=3)
    floor = nd.minimum_filter(np.where(cover, smoothed, 32767), size=3)
    peak = nd.maximum_filter(np.where(cover, smoothed, 0), size=3)
    interior = cover & (peak - floor <= 34)
    label, _ = nd.label(interior)
    sizes = np.bincount(label.ravel())
    label[sizes[label]<18] = 0
    if not label.any():
        return label
    # Advance from the stable plateaus only where the point is close
    # enough in height. A terrace can therefore touch its tower.
    for _ in range(4):
        y, x = np.nonzero(cover & (label==0))
        if len(y)==0:
            break
        best = np.full(len(y), 46, dtype='i')
        choice = np.zeros_like(best)
        for dy,dx in ((0,1),(1,0),(0,-1),(-1,0)):
            neighbor = label[y+dy, x+dx]
            delta = abs(smoothed[y,x]-smoothed[y+dy,x+dx])
            take = (neighbor>0) & (delta<best)
            best[take],choice[take] = delta[take], neighbor[take]
        label[y,x] = choice
    return label


def crowns(leaves, roof):
    """Prefer groups of first echoes clear of building returns. Use one
    local maximum per crown, with deterministic ties in survey space.
    """
    valid = (leaves>=33) & (leaves<=295)
    dense = nd.uniform_filter(valid.astype('f'), size=7) > .21
    clear = nd.maximum_filter(roof>27, size=7)==0
    z = np.where(valid & clear & dense, leaves, 0)
    smoothed = nd.gaussian_filter(z.astype('f'),1.55)
    # A two-foot sampling cell is much smaller than a tree crown.
    y, x = np.nonzero((smoothed>15) & (smoothed==nd.maximum_filter(smoothed,size=11)))
    h = nd.maximum_filter(z,size=5)[y,x]
    return x,y,h


def regions(task):
    paths, current = task
    path = paths[current]
    pad = 80
    roof, leaves = mosaic(paths,current,pad)
    labels = plateaus(roof)
    keep = slice(pad,-pad)
    labels = labels[keep,keep].copy()
    z = roof[keep,keep]
    w, s = current
    heights = {}
    for i, box in enumerate(nd.find_objects(labels),1):
        if box is None:
            continue
        cells = z[box][labels[box]==i]
        cells = cells[cells>=24]
        if cells.size:
            # Give a low roof a representative eave line. Ignore mechanical
            # plant, parapets and spires at this scale.
            k = int(.57*(cells.size-1))
            heights[i] = int(np.partition(cells, k)[k])
    result = []
    name = ("2014:" if path.parent.name == "historic" else "") + path.stem
    affine = Affine(FEET,0,w,0,FEET,s)
    for geom, value in shapes(labels,mask=labels>0,transform=affine):
        if value not in heights:
            continue
        outline = sh.geometry.shape(geom)
        edge = any(a==b for a,b in zip(outline.bounds,(w,s,w+5000,s+5000)))
        if not edge and outline.area<146:
            continue
        result.append((outline, heights[value], name, edge))
    x,y,h = crowns(leaves,roof)
    inner = (x>=pad) & (x<pad+SIDE) & (y>=pad) & (y<pad+SIDE)
    trees = np.stack((w+(x[inner]-pad+.5)*FEET,s+(y[inner]-pad+.5)*FEET,h[inner]/10), axis=1)
    print(f"{path.stem} · {len(result)} roof patches · {len(trees)} crown peaks",flush=True)
    return result, trees


def stitch(fragments):
    """Merge like-height roofs meeting across a grid cut. Do not extend
    the footprint across a gap or use one sheet's height for a taller tier.
    """
    if not fragments:
        return
    parts = [p if p.is_valid else p.buffer(0) for p,*_ in fragments]
    tree = sh.STRtree(parts)
    parent = list(range(len(parts)))

    def root(i):
        while parent[i]!=i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    for i,(p,h,sheet,_) in enumerate(fragments):
        for j in tree.query(p):
            if j>=i or fragments[j][2]==sheet or abs(fragments[j][1]-h)>25:
                continue
            if parts[i].intersection(parts[j]).length >= 4:
                parent[root(j)] = root(i)
    groups = {}
    for i in range(len(parts)):
        groups.setdefault(root(i),[]).append(i)
    for indices in groups.values():
        outline = sh.union_all([parts[i] for i in indices])
        height = fragments[max(indices, key=lambda i:parts[i].area)][1]
        sheets = '+'.join(sorted({fragments[i][2] for i in indices}))
        for p in polygons(outline):
            if p.area>=146:
                yield p, height, sheets

def wall(p):
    """Remove scan stair-steps and tiny voids without filling courtyards."""
    if not p.is_valid:
        p = p.buffer(0)
    for shape in polygons(p):
        q = sh.Polygon(shape.exterior,[r for r in shape.interiors if sh.Polygon(r).area>=186])
        # One foot of possible facade noise, plus the cell width.
        q = q.simplify(2.8)
        if not q.is_valid or q.area < 146 or q.area < 3.0*q.length:
            continue
        rectangle = q.minimum_rotated_rectangle
        if rectangle.area and q.area > .91*rectangle.area and not q.interiors:
            # Keep roughly the same plan area under regularisation.
            from shapely.affinity import scale
            ratio = (q.area/rectangle.area)**.5
            q = scale(rectangle, ratio, ratio, origin='centroid')
        yield q


def blockers(city, paths, local):
    from streets import WALK
    x0, y0 = np.min(list(paths),axis=0) - 150
    x1, y1 = np.max(list(paths),axis=0) + 5150
    xx, yy = local([x0,x0,x1,x1],[y0,y1,y0,y1])
    bounds = (min(xx),min(yy),max(xx),max(yy))
    occupied = []
    roads = Index(city,'streets')
    for kind,tags,p in roads.nearby(bounds,('road','rail','sea','water')):
        if kind=='road':
            if tags[0] in WALK:
                continue
            p = p.buffer(max(2.8,tags[1]*.48),quad_segs=1)
        elif kind=='rail':
            p = p.buffer(3,quad_segs=1)
        occupied.append(p)
    return sh.STRtree(occupied)


def on_transport(poly, barriers):
    """The older survey includes viaducts in its unclassified returns.
    Test overlap, leaving room for a projecting cornice at the curb."""
    found = barriers.query(poly, predicate="intersects")
    if not len(found):
        return False
    overlap = sh.union_all(sh.intersection(barriers.geometries[found], poly))
    return overlap.area > poly.area*.32


def index(city, paths, jobs):
    from streets import land
    if city.key != 'nyc':
        raise ValueError("Hudson County belongs to the New York metro pack")
    # A survey sheet can contain the opposite shore. Preserve first-party
    # NYC footprints on Manhattan, Staten Island and the harbor islands.
    exclude = land(city).buffer(16,quad_segs=2)
    sh.prepare(exclude)
    transformer = Transformer.from_crs(6527,4326,always_xy=True)

    def local(x,y):
        return city.xy(*transformer.transform(np.asarray(x),np.asarray(y)))

    barriers = blockers(city, paths, local)
    db = Index(city, 'hudson-partial', write=True)
    counts = {}
    fragments = []
    trees = []

    def add(geom, height, sheets):
        for p in wall(geom):
            if p.area < 290 and height>480:
                continue
            poly = sh.transform(p,local,interleaved=False)
            if exclude.intersects(poly) or on_transport(poly, barriers):
                continue
            if "2014:" in sheets:
                envelope = poly.minimum_rotated_rectangle
                if poly.area < 22 or (poly.area > 450 and poly.area < .26*envelope.area):
                    continue
                if poly.length**2 > poly.area*65 and poly.length>110:
                    continue
            # Keep one deterministic source key for each interpreted tier.
            i = counts[sheets] = counts.get(sheets,0)+1
            db.add("building",poly,[f"3DEP/{sheets}/{i}",height/10,0,0,"",[]])

    with ProcessPoolExecutor(jobs) as pool:
        for roofs, peaks in pool.map(regions,[(paths,k) for k in sorted(paths)]):
            for p,z,name,edge in roofs:
                if edge:
                    fragments.append((p,z,name,edge))
                else:
                    add(p,z,name)
            trees.append(peaks)
    for p,z,names in stitch(fragments):
        add(p,z,names)
    # Suppress peaks from lamp posts, cranes, the middle of a carriageway
    # and the river. Avoid conflating this layer with a street-tree survey.
    from scipy.spatial import cKDTree
    tree = np.concatenate(trees)
    tree = tree[np.argsort(-tree[:,2],kind='stable')]
    x,y = local(tree[:,0],tree[:,1])
    coords = np.column_stack((x,y))
    if len(coords):
        points = sh.points(coords)
        occupied,_ = barriers.query(points,predicate="intersects")
        blocked = sh.intersects(exclude,points)
        blocked[occupied] = True
        nearby = cKDTree(coords)
        for i,h in enumerate(tree[:,2]):
            if blocked[i]:
                continue
            blocked[nearby.query_ball_point(coords[i],max(4.6,min(8.2,h*.49)))] = True
            db.add('crown',points[i],[round(float(h),1)])
    db.close()
    (city.temp/'hudson-partial.sqlite').replace(city.temp/'hudson.sqlite')


def signature(datasets):
    sources = {k:datasets[k] for k in ("hudson","hudson-2014","tiger","nyc-boro","nyc-water")
               if k in datasets}
    return hashlib.sha256(json.dumps(sources,sort_keys=True).encode()).hexdigest()


def opened(city):
    """Fail explicitly if a requested survey is absent or out of date."""
    from provenance import register
    path = city.temp/"hudson"/"input.sha256"
    if (not path.exists() or not (city.temp/"hudson.sqlite").exists()
            or path.read_text().strip() != signature(register(city.path))):
        raise ValueError("Rebuild the Hudson survey with compiler/hudson.py new-york")
    return Index(city,"hudson")


def run(city, jobs, fetch=False):
    from fetch import download
    import hudson_2014 as old
    from provenance import register
    if city.key != "nyc":
        raise ValueError("Use the New York city pack")
    directory = city.temp / "hudson"
    directory.mkdir(exist_ok=True)
    inputs, legacy = directory/"post-sandy", directory/"historic"
    inputs.mkdir(exist_ok=True)
    legacy.mkdir(exist_ok=True)
    datasets = register(city.path)
    actual = datasets["hudson"]["sha256"]
    other = datasets.get("hudson-2014", {})
    older = other.get("sha256", {})
    # Restrict both the filenames and the grid to known survey conventions.
    modern = sorted(n[len(PREFIX):-4] for n in actual if n.startswith(PREFIX))
    historic = other.get("sheets", {})
    names = sorted({name for v in historic.values() for name in v["sources"]})
    if (not modern or any(not re.fullmatch(r"K[67][A-D]([1-9]|1[0-6])",s) for s in [*modern,*historic])
            or set(modern).intersection(historic)
            or any(not re.fullmatch(r"2014[0-9]{4}_usgsnj_18tw[kl][0-9]{6}\.copc\.laz",n) for n in names)):
        raise ValueError("Unexpected or conflicting sheet selection in the city register")
    for name in [*map(file, modern), *names]:
        if fetch:
            download((BASE if name.startswith(PREFIX) else old.ARCHIVE)+name, name)
        if not (RAW/name).is_file():
            raise ValueError(f"Missing {name}. Fetch the published inputs with --fetch.")
    paths = {}
    with ProcessPoolExecutor(jobs) as pool:
        for path in pool.map(scan, [(directory,s) for s in modern]):
            with np.load(path) as f:
                key = int(f["west"]), int(f["south"])
                if str(f['sha256']) != actual[file(path.stem)] or key in paths:
                    raise ValueError(f"Wrong survey or grid collision at {path}")
                paths[key] = path
        for path in pool.map(old.scan, [(inputs,n) for n in names]):
            with np.load(path) as f:
                if str(f['sha256']) != older[path.stem]:
                    raise ValueError(f"Wrong survey at {path}")
    for sheet, spec in sorted(historic.items()):
        origin = tuple(spec["origin"])
        if origin in paths or not spec["sources"] or len(origin)!=2 or any(i%5000 for i in origin):
            raise ValueError(f"Invalid grid at {sheet}")
        paths[origin], _ = old.assemble(directory,sheet,origin,spec["sources"])
    index(city,paths,jobs)
    (directory/'input.sha256').write_text(signature(datasets)+'\n')


if __name__ == "__main__":
    parser = city_arg(__doc__)
    parser.add_argument("--fetch",action="store_true")
    parser.add_argument("--jobs",type=int,default=3)
    args = parser.parse_args()
    run(City(args.city),args.jobs,args.fetch)
