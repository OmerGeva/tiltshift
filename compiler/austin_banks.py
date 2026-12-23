"""Refine only the surveyed banks of the Colorado River near the models.

Class 9 returns are a positive observation of water. Their absence can mean
a shadow, a bridge deck or a flight seam. Only class 2 can shrink the river.
"""
import laspy
import numpy as np
from pyproj import Transformer
from rasterio.features import rasterize, shapes
from rasterio.transform import Affine
from scipy import ndimage
import shapely as sh

from austin_inputs import laser
from provenance import digest, register, require
from store import polygons

RIVER = '110486153696'
# Local windows, water level limits in the 2017 survey datum, sheet suffixes.
# Lake Austin, Laguna Gloria, Lady Bird Lake and the reach at Longhorn Dam.
REACHES = [
    ((-6560, 8540, -3910, 9930), (149.7, 150.55), '422a3 422a4'),
    ((-3640, 3970, -2560, 6430), (149.6, 150.6), '422d3 424b1'),
    ((-3050, -1440, 790, 770), (130.2, 131.2), '424d1 424d2 424d3 424d4 433c3'),
    ((2390, -2530, 3710, -1390), (123.6, 131.25), '433d3 511b1'),
]
CELL = 2


def samples(city, hashes, suffixes, limits, bounds):
    x0, y0, x1, y1 = bounds
    size = (y1-y0)//CELL, (x1-x0)//CELL
    layers = np.zeros((2,*size), dtype=bool)
    select = laspy.DecompressionSelection.base().decompress_z().decompress_classification()
    for suffix in suffixes.split():
        path = laser('3097'+suffix)
        require(digest(path) == hashes.get('laser/'+path.name), 'Unexpected USGS sheet: '+suffix)
        with laspy.open(path, decompression_selection=select) as f:
            proj = Transformer.from_crs(f.header.parse_crs().to_2d(),4326,always_xy=True)
            for part in f.chunk_iterator(1_000_000):
                code, z = np.asarray(part.classification), np.asarray(part.z)
                use = (code==2) | ((code==9) & (z>=limits[0]) & (z<=limits[1]))
                lon, lat = proj.transform(np.asarray(part.x)[use], np.asarray(part.y)[use])
                x, y = city.xy(lon,lat)
                keep = (x>=x0) & (x<x1) & (y>=y0) & (y<y1)
                ix = ((x[keep]-x0)/CELL).astype('int32')
                iy = ((y[keep]-y0)/CELL).astype('int32')
                layers[(code[use][keep]==9).astype('int32'), iy, ix] = True
    return layers


def outlines(mask, transform):
    # Remove isolated pixels and keep the projected shore smoother than a
    # hard two-metre staircase. Work on the evidence, never on the whole lake.
    for g, _ in shapes(mask.astype('uint8'), mask=mask, transform=transform):
        patch = sh.geometry.shape(g)
        if patch.area > 80:
            yield patch.buffer(3, quad_segs=2).buffer(-5, quad_segs=2).buffer(
                2, quad_segs=2).simplify(1.1)


def refine(water, bounds, layers):
    dry, wet = (ndimage.gaussian_filter(a.astype('f'), 1.55) for a in layers)
    if wet.max()<.15 or dry.max()<.15:
        return water
    trans = Affine.translation(*bounds[:2]) @ Affine.scale(CELL)
    before = rasterize([water], out_shape=wet.shape, transform=trans).astype(bool)
    # Require nearby channel and a clear winner at each changed bank.
    inside = ndimage.distance_transform_edt(before)
    outside = ndimage.distance_transform_edt(~before)
    dry_area = (dry>.19) & (dry>wet*1.2) & (inside<=48) & (outside<=8)
    wet_area = (wet>.10) & (wet>dry*1.2) & (outside<=100) & (inside<=8)
    edge = water.boundary
    for mask, grow in ((dry_area,False),(wet_area,True)):
        patches = [p for p in outlines(mask,trans) if p.intersects(edge)]
        if patches:
            change = sh.union_all(patches)
            water = water.union(change) if grow else water.difference(change)
    return water


def refine_river(city, river):
    hashes = register(city.path)['usgs-lidar']['sha256']
    for bounds, limits, keys in REACHES:
        layers = samples(city, hashes, keys, limits, bounds)
        river = refine(river, bounds, layers)
    # Do not turn tiny registration slivers into new islands or ponds.
    return sh.union_all([sh.Polygon(p.exterior, [r for r in p.interiors if sh.Polygon(r).area>=100])
                         for p in polygons(river) if p.area>=100])
