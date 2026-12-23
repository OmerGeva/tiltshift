"""USGS Post-Sandy survey via NOAA Digital Coast, project 4921.

Some inland sheets use this older survey. It predates the class-6
building pass. Retain last echoes and canopy candidates separately
until the neighborhood can be checked against ground and local relief.
"""
import hashlib

import laspy
import numpy as np
from pyproj import Transformer
from scipy import ndimage as nd

from common import RAW

ARCHIVE = "https://noaa-nos-coastal-lidar-pds.s3.amazonaws.com/laz/geoid18/4921/"
INDEX = "tileindex_nj2014_usgs_cmgp_sandy_m4921.gpkg"
VOID = -32768
STEP = 2


def scan(task):
    """Reproject one UTM sheet once. Align its origin on a 10-foot post
    so that all three arrays have the same origin in both surveys.
    """
    directory, filename = task
    path = RAW/filename
    out = directory/(filename+".npz")
    if out.is_file() and out.stat().st_mtime_ns >= path.stat().st_mtime_ns:
        return out
    transformer = Transformer.from_crs(6347, 6527, always_xy=True)
    selection = laspy.DecompressionSelection.base().decompress_z().decompress_classification()
    with path.open("rb") as f:
        checksum = hashlib.file_digest(f, "sha256").hexdigest()
    with laspy.open(path, decompression_selection=selection) as cloud:
        h = cloud.header
        if h.parse_crs().sub_crs_list[0].to_epsg() != 6347 or h.point_format.id != 6:
            raise ValueError("Unexpected UTM reference or point format in "+filename)
        left, bottom, right, top = transformer.transform_bounds(*h.mins[:2], *h.maxs[:2])
        west, south = np.floor([left/10,bottom/10]).astype(int)*10
        nx, ny = (1+np.floor([(right-west)/10,(top-south)/10])).astype(int)
        if max(nx,ny) > 540:
            raise ValueError("Unexpected source extent in "+filename)
        ground = np.full((ny,nx), 32767, np.int16)
        last = np.full((ny*5,nx*5), VOID, np.int16)
        foliage = np.full_like(last, VOID)
        for points in cloud.chunk_iterator(500_000):
            x, y = transformer.transform(np.asarray(points.x),np.asarray(points.y))
            x = ((x-west)/STEP).astype("int32")
            y = ((y-south)/STEP).astype("int32")
            z = np.rint(np.asarray(points.z)*10).astype("int16")
            kind = points.classification
            # These *specific* overlap classes differ from current ASPRS.
            earth = (kind == 2) | (kind == 18)
            np.minimum.at(ground, (y[earth]//5,x[earth]//5), z[earth])
            other = (kind == 1) | (kind == 17)
            one = other & (points.number_of_returns == points.return_number)
            np.maximum.at(last, (y[one],x[one]), z[one])
            first = other & (points.number_of_returns > 1) & (points.return_number == 1)
            np.maximum.at(foliage, (y[first],x[first]), z[first])
    tmp = out.with_suffix(".partial")
    with tmp.open("wb") as f:
        np.savez_compressed(f, last=last, ground=ground, foliage=foliage,
                            west=west, south=south, sha256=checksum)
    tmp.replace(out)
    print("2014", filename, flush=True)
    return out


def planar(last, foliage):
    """Use stable, connected last-return surfaces as candidate roofs.
    Tall isolated pulses, foliage and unobserved cells have no footprint.
    """
    present = last != VOID
    z = np.where(present,last,0).astype("f")
    density = nd.uniform_filter(present.astype("f"), size=5)
    weight = np.maximum(density,.01)
    mean = nd.uniform_filter(z,size=5)/weight
    variance = nd.uniform_filter(z*z,size=5)/weight - mean*mean
    seed = (density >= .37) & (variance < 115)
    seed &= nd.uniform_filter((foliage != VOID).astype("f"),size=5)<.18
    near = nd.binary_dilation(nd.binary_opening(seed),iterations=2)
    return np.where(present & near, last, VOID)


def assemble(directory, sheet, origin, names):
    """Only the part in the requested state-plane grid cell survives."""
    out = directory/"historic"/(sheet+".npz")
    west, south = origin
    roof = np.full((2500,2500), VOID, np.int16)
    foliage = np.full_like(roof,VOID)
    ground = np.full((500,500),32767,np.int16)
    checks = {}
    for name in sorted(names):
        with np.load(directory/"post-sandy"/(name+".npz")) as a:
            checks[name] = str(a["sha256"])
            x, y = int(a["west"])-west, int(a["south"])-south
            for key, dest, scale in (("last",roof,2), ("ground",ground,10), ("foliage",foliage,2)):
                src = a[key]
                i, j = x//scale, y//scale
                left, bottom = max(i,0), max(j,0)
                right, top = min(i+src.shape[1],len(dest)), min(j+src.shape[0],len(dest))
                if left>=right or bottom>=top:
                    continue
                part = dest[bottom:top,left:right]
                take = np.minimum if key=="ground" else np.maximum
                take(part,src[bottom-j:top-j,left-i:right-i],out=part)
    # Deliberately defer height thresholds to the padded terrain mosaic.
    roof = planar(roof,foliage)
    tmp = out.with_suffix(".partial")
    with tmp.open("wb") as f:
        np.savez_compressed(f, west=west, south=south, roof=roof, foliage=foliage, ground=ground)
    tmp.replace(out)
    return out,checks
