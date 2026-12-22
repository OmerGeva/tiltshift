"""City-scale footprints. Collapse neighbouring low roofs, preserving the
street gaps. Tall buildings still get their own geometry at this scale.
"""
import numpy as np
from rasterio import features
from rasterio.transform import Affine
from scipy import ndimage
from shapely.geometry import shape
from store import polygons


def fill(tile, x, y, structures, streets):
    step = 4
    border = 8
    size = 2048//step+2*border
    transform = Affine.translation(x-step*border,y-step*border)*Affine.scale(step)
    low = [(p, round(max(3, h))) for p, _, h, *_ in structures if 3<h<43 and 24<p.area<4500]
    if not low:
        return
    heights = features.rasterize(low,out_shape=(size,size),transform=transform,dtype='uint8')
    # A closing followed by a cut along the street network gives a small
    # set of continuous blocks instead of tens of thousands of tiny boxes.
    canopy = ndimage.maximum_filter(heights>0,size=7)
    canopy = ndimage.minimum_filter(canopy,size=5)
    lanes = [g for k,m,g in streets if k=='road' and m[0] in (
        'residential','tertiary','unclassified','motorway','trunk','primary','secondary')]
    if lanes:
        paths = features.rasterize(lanes,out_shape=(size,size),transform=transform,dtype='uint8',all_touched=True)
        canopy &= ndimage.maximum_filter(paths,size=3)==0
    labels,count = ndimage.label(canopy)
    if not count:
        return
    ids = np.arange(count+1)
    total = ndimage.sum_labels(heights,labels,ids)
    weight = ndimage.sum_labels(heights>0,labels,ids)
    h = np.minimum(32, np.maximum(4,np.rint(total/np.maximum(1,weight))))
    labels[:border] = labels[-border:] = 0
    labels[:,:border] = labels[:,-border:] = 0
    for geo, idx in features.shapes(labels, mask=labels>0, transform=transform):
        region = shape(geo)
        if region.area<620 or weight[int(idx)]<6:
            continue
        for polygon in polygons(region.simplify(6.5,preserve_topology=False)):
            if polygon.area>=510:
                tile.cluster(polygon,h[int(idx)])
