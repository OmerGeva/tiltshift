"""Compile day and night globe relief for the web map, entirely offline after fetch.

NASA Earth Observatory provides seasonal surface color and the lights layer.
NOAA ETOPO supplies land and seabed elevations. Natural Earth defines shores.
See docs/sources.md for the source dates, processing notes and attribution.
"""
from concurrent.futures import ThreadPoolExecutor
from hashlib import file_digest
import warnings

import numpy as np
import pyogrio
import rasterio as rio
from rasterio.enums import Resampling
from rasterio.errors import NotGeoreferencedWarning
from rasterio.features import rasterize
from scipy.ndimage import gaussian_filter
import shapely as sh

from common import OUTPUT
from fetch import download

SIZE = 1024
ZOOM = 4
NASA = 'https://assets.science.nasa.gov/content/dam/science/esd/eo/images/'
BLUE = NASA + 'bmng/bmng-base/'
NOAA = 'https://www.ngdc.noaa.gov/mgg/global/relief/ETOPO2022/data/60s/60s_surface_elev_gtif/'
NATURAL = 'https://naturalearth.s3.amazonaws.com/10m_physical/'
SOURCES = {
    'north': (BLUE + 'july/world.200407.3x21600x10800_geo.tif',
              'd62169a964372651791dc7e8d447a2ed8d9dafff703f326faca9ec501ac21a8c'),
    'south': (BLUE + 'january/world.200401.3x21600x10800_geo.tif',
              '6fffa4da8435cb87e1d11221d649aca3951c60beedd547a47a0ace0c2097586f'),
    'lights': (NASA + 'imagerecords/144000/144897/BlackMarble_2016_3km_gray_geo.tif',
               '3c1bc09978fa6a7f2c65453460fbd290b66441389f1135c111d699816b59b926'),
    'height': (NOAA + 'ETOPO_2022_v1_60s_N90W180_surface.tif',
               '9d27d4b8ea8e76977e2988bca667d7c8fa68b927355feffcddd6b4875a7fd08e'),
    'land': (NATURAL + 'ne_10m_land.zip',
             'e547d749445eaa0964aba76738090ec88f5e63c4585122170f98c67a7ea922dc'),
    'shelves': (NATURAL + 'ne_10m_antarctic_ice_shelves_polys.zip',
                '1d421d2487e2721a6e0aee8187e008c9bd8f0adbf4a5297b8503f7bf3c30b04d'),
    'lakes': (NATURAL + 'ne_10m_lakes.zip',
              '0803a06f9c3cb4671d89b68c48b142aad9366ba40f665245e12a913fbc61722a'),
}


def checked(name):
    url, expected = SOURCES[name]
    path = download(url, url.rsplit('/', 1)[-1])
    with path.open('rb') as f:
        if file_digest(f, 'sha256').hexdigest() != expected:
            raise ValueError(f'Unexpected {name} dataset at {path}')
    return path


def smooth(x):
    x = x.clip(0, 1)
    return x*x*(3-2*x)


def latitude(rows, size):
    return np.degrees(np.arctan(np.sinh(np.pi*(1-2*(rows+.5)/size))))


def sample(source, size):
    """Regular longitude grid. Read the minimum required rows around each pole.
    Longitude is filtered by GDAL, latitude is sampled at Mercator pixel centers.
    """
    with rio.open(checked(source)) as ds:
        if not np.allclose(ds.bounds, (-180, -90, 180, 90), rtol=0, atol=1e-5):
            raise ValueError(f'Not a global grid: {source}')
        # The night TIFF stores the same grayscale value in each RGB channel.
        bands = [1, 2, 3] if source in ('north','south') else [1]
        lat = latitude(np.arange(size), size)
        start = np.searchsorted(-lat, -12) if source=='south' else 0
        stop = np.searchsorted(-lat, 12) if source=='north' else size
        src = (.5-lat[start:stop]/180)*ds.height-.5
        row = np.floor(src).astype('int32')
        left = row[0]
        count = row[-1]-left+2
        data = ds.read(bands, window=rio.windows.Window(0,int(left),ds.width,int(count)),
                       out_shape=(len(bands),count,size), resampling=Resampling.bilinear)
        if source=='height' and not (-12000 < data.min() <= data.max() < 9000):
            raise ValueError('Bad elevations in ETOPO')
        dtype = np.int16 if source=='height' else np.uint8
        result = np.empty((len(bands),stop-start,size), dtype=dtype)
        for first in range(0,len(row),96):
            take = slice(first,first+96)
            frac = (src[take]-row[take]).astype('float32')[:,None]
            y = row[take]-left
            for dst,band in zip(result,data):
                dst[take] = np.rint(band[y]*(1-frac)+band[y+1]*frac)
        return result


def coast(size):
    def project(x,y):
        y = np.deg2rad(np.clip(y,-85.051129,85.051129))
        return x/360+.5, .5-np.arcsinh(np.tan(y))/(2*np.pi)
    shapes = []
    for layer,value in [('land',255),('shelves',255),('lakes',0)]:
        raw = pyogrio.raw.read(checked(layer),columns=[])[2]
        polygons = sh.transform(sh.from_wkb(raw),project,interleaved=False)
        shapes.extend((p,value) for p in polygons)
    return rasterize(shapes,out_shape=(size,size),transform=rio.Affine.scale(1/size,1/size),
                     dtype='uint8')


def color(size):
    north,south = sample('north',size),sample('south',size)
    first,last = size-south.shape[1],north.shape[1]
    weight = smooth((latitude(np.arange(first,last),size)+12)/24).astype('float32')[:,None]
    result = np.empty((3,size,size),dtype=np.uint8)
    result[:,:first] = north[:,:first]
    result[:,last:] = south[:,last-first:]
    for out,n,s in zip(result,north,south):
        out[first:last] = np.rint(n[first:]*weight+s[:last-first]*(1-weight))
    return result


def fields(size):
    with rio.Env(GDAL_CACHEMAX=256*1024*1024):
        yield 'land',coast(size)
        yield 'height',sample('height',size)[0]
        yield 'lights',sample('lights',size)[0]
        yield from zip('rgb', color(size))


def halve(a):
    """Box filter the underlying measurements, never a previous lossy tile."""
    wide = np.int32 if a.dtype==np.int16 else np.uint16
    s = np.add(a[0::2,0::2],a[1::2,0::2],dtype=wide)
    s += a[0::2,1::2]
    s += a[1::2,1::2]
    return ((s+2)//4).astype(a.dtype)


def shade(height, scale):
    """Directional relief from broad ranges down to individual ridges.

    Differentiate in projected metres with light from the northwest. Compress
    the steepest faces so even the highest ranges retain detail.
    """
    def lit(terrain):
        dy,dx = np.gradient(terrain)
        return .78*dx+.63*dy
    broad = gaussian_filter(height,2.1)
    slope = lit(gaussian_filter(height,.55))+.85*lit(broad)
    return np.tanh(slope*scale/490), np.tanh((height-broad)*scale/780)


def paint(fields, x, y, size):
    """Compute one Mercator tile with enough overlap to filter across all edges."""
    n = len(fields['height'])
    margin = 18
    rows = np.arange(y*size-margin, (y+1)*size+margin).clip(0,n-1)
    cols = np.arange(x*size-margin, (x+1)*size+margin)%n
    def band(key):
        return fields[key][np.ix_(rows,cols)].astype('float32')
    def blend(a,b,t):
        return [lo+(hi-lo)*t for lo,hi in zip(a,b)]
    def pixels(rgb,north,south):
        # The globe stretches the outermost Mercator rows over the remaining
        # polar caps. Ease to a common ocean / ice value before the cutoff.
        rgb = blend(rgb,north,smooth((lat-83.75)/1.05))
        rgb = blend(rgb,south,smooth((-lat-83.95)/.91))
        crop = np.s_[margin:-margin,margin:-margin]
        return np.array([np.rint(c[crop]).clip(0,255) for c in rgb],dtype='uint8')

    lat = latitude(rows,n).astype('float32')[:,None]
    altitude = band('height')
    land = band('land')/255
    # Height differences get smaller as detail increases and towards the poles.
    scale = ((n/4096)/np.maximum(.38,np.cos(np.deg2rad(lat))))**.41
    # Shade a painted terrain surface. Favor broad planes over individual
    # survey ridges so the relief remains legible on a small globe.
    mountain,detail = shade(altitude.clip(min=0),scale)
    plane = .8*mountain + .2*gaussian_filter(mountain,1.3)
    bright = .83*plane + .17*detail
    light,shadow = bright.clip(min=0),(-bright).clip(min=0)
    depth = np.maximum(-altitude,0)
    shelf = np.exp(-depth/480)
    shallow = np.exp(-depth/75)
    warm = smooth((46-np.abs(lat))/24)
    basin = np.exp(-depth/3400)
    rim = gaussian_filter(land,2.2)
    # The shallow shelf meets the blue of the vector map. A little extra
    # turquoise at low latitudes keeps reefs distinct from open water.
    sea = [62+26*basin+10*shelf+9*shallow+32*rim,
           146+33*basin+9*shelf+(9+26*warm)*shallow+42*rim,
           201+22*basin+5*shelf+(4-7*warm)*shallow+34*rim]

    # Remove the very dark Blue Marble water component at the shoreline.
    # Smooth only within land. Directly blurring the photograph would
    # produce a forest-green fringe around every bright desert island.
    weight = gaussian_filter(land,.96).clip(min=.14)
    r,g,b = [gaussian_filter((band(k)-v*(1-land)).clip(0,255*land),.96)/weight
             for k,v in zip('rgb',(2,5,20))]
    # Map spectral differences to the grass, woodland, sand and ice family
    # of the regional map. Actual vegetation and snow vary within each range.
    green = g-r+.18*(68-r)
    trees = smooth((green+8)/26)
    desert = 1-smooth((green+26)/24)
    red = smooth((r-g-18)/51)
    snow = smooth((b-118)/91)*(1-smooth((r-b-9)/50))
    peak = smooth((altitude-2250)/2700)
    lights = band('lights')
    city = smooth((gaussian_filter(lights,1.1)-48)/170)
    landcolor = blend((189,213,136),(102,183,125),trees)
    landcolor = blend(landcolor,(231,203,147),desert)
    landcolor = blend(landcolor,(229,169,115),red*.76)
    landcolor = blend(landcolor,(206,182,159),peak*.68)
    landcolor = blend(landcolor,(249,233,200),city*.64)
    landcolor = blend(landcolor,(247,250,246),snow)
    landcolor = [c+light*s-shadow*d for c,s,d in zip(landcolor,(56,46,43),(73,64,32))]
    day = pixels(blend(sea,landcolor,land),(73,159,210),(247,250,246))

    # Blue-violet evening hills and small, golden pools of city light. The
    # basemap can now bring its own night palette in without turning gray.
    sea = [11+5*basin+5*rim,28+12*basin+9*shelf+16*rim,59+18*basin+10*shelf+20*rim]
    ground = blend((46,70,99),(33,79,84),trees)
    ground = blend(ground,(73,76,107),desert)
    ground = blend(ground,(115,146,179),snow)
    night = blend(sea,[c+bright*s for c,s in zip(ground,(21,24,24))],land)
    strength = (8192/n)**.31
    core = 1-np.exp(-strength*lights/115)
    glow = 1-np.exp(-strength*gaussian_filter(lights,1.4)/88)
    aura = 1-np.exp(-strength*gaussian_filter(lights,3.8)/110)
    night = [c+core*t+glow*u+aura*v for c,t,u,v in zip(night,(209,149,68),(80,46,21),(38,19,7))]
    return day,pixels(night,(13,33,66),(115,146,179))


def produce(z, grids, out, jobs=4):
    count = 2**z
    size = len(grids['height'])//count
    for theme in ('day','night'):
        for x in range(count):
            (out/theme/str(z)/str(x)).mkdir(parents=True,exist_ok=True)

    def tile(pair):
        x,y = pair
        images = paint(grids,x,y,size)
        for theme,rgb in zip(('day','night'),images):
            path = out/theme/str(z)/str(x)/f'{y}.webp'
            with rio.open(path,'w',driver='WEBP',width=size,height=size,count=3,
                          dtype='uint8',quality=80,lossless=False) as f:
                f.write(rgb)
    with ThreadPoolExecutor(jobs) as pool:
        list(pool.map(tile,((x,y) for y in range(count) for x in range(count))))
    print('Globe',z,count*count,'tiles per theme',flush=True)


if __name__=='__main__':
    warnings.filterwarnings('ignore',category=NotGeoreferencedWarning)
    grids = dict(fields(SIZE*2**ZOOM))
    for z in range(ZOOM,-1,-1):
        produce(z,grids,OUTPUT/'earth')
        if z:
            grids = {k:halve(a) for k,a in grids.items()}
    print('Globe tiles',sum(p.stat().st_size for p in (OUTPUT/'earth').rglob('*.webp')))
