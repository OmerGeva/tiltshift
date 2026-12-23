"""USGS 3DEP (1/3 arc second) subsampled in the same local metric frame."""
import gzip
import math
import struct

import numpy as np
import rasterio
from rasterio.windows import from_bounds
from scipy.ndimage import gaussian_filter, map_coordinates

from common import City, RAW, city_arg
from fetch import download


def elevation_file(tile):
    """Fetch a source raster without changing a compiled terrain grid."""
    url = ("https://prd-tnm.s3.amazonaws.com/StagedProducts/Elevation/13/TIFF/"
           f"current/{tile}/USGS_13_{tile}.tif")
    return download(url, tile + ".tif")


def interpolate(city, xx, yy):
    lon, lat = city.ll(xx, yy)
    heights = np.zeros_like(xx, dtype=float)
    for tile in city.config.get("elevation", []):
        with rasterio.open(elevation_file(tile)) as src:
            left, low, right, high = src.bounds
            use = (lon >= left) & (lon < right) & (lat >= low) & (lat < high)
            if not np.any(use):
                continue
            x, y = lon[use], lat[use]
            m = .002
            window = from_bounds(max(x.min()-m,left), max(y.min()-m,low),
                                 min(x.max()+m,right), min(y.max()+m,high),
                                 src.transform).round_offsets().round_lengths()
            pixels = src.read(1, window=window)
            pixels[pixels < -5] = 0
            i, j = ~src.window_transform(window)*(x,y)
            heights[use] = map_coordinates(pixels,[j-.5,i-.5],order=1,mode="nearest")
    return heights


def generate(c,local=False):
    x, y, east, north=c.bounds
    step=c.config.get("terrainStep",128)
    # Average neighbouring samples to retain relief without roof and bridge spikes.
    yy,xx=np.mgrid[y:north+1:step//4,x:east+1:step//4]
    raw=interpolate(c,xx,yy)
    heights=gaussian_filter(raw,1.12)[::4,::4]
    heights=np.maximum(0,heights)
    values=np.rint(heights*4).astype("<i2")
    rows,cols=values.shape
    # Horizontal differences, one signed byte with an escape for steep slopes.
    diffs=np.diff(values.astype(int),axis=1,prepend=0).ravel()
    buf=bytearray(struct.pack("<4sHHHii",b"BH01",step,cols,rows,x,y))
    for value in diffs:
        if -127<=value<=127:
            buf.append(int(value)&255)
        else:
            buf.extend(struct.pack("<bh",-128,value))
    if local and 'relief' in c.config:
        from relief import detail
        buf.extend(detail(c,step,values.astype(float)*.25))
    data=gzip.compress(buf,compresslevel=9,mtime=0)
    (c.out/"terrain.bkh").write_bytes(data)
    print(f"{c.id}: {cols} × {rows}, max {heights.max():.1f} m, {len(data):,} bytes")


if __name__=="__main__":
    parser=city_arg(__doc__)
    parser.add_argument('--local',action='store_true',help='Sample configured high-resolution areas')
    args=parser.parse_args()
    generate(City(args.city),args.local)
