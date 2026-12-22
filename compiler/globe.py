"""Generate the small offline relief pyramid for globe and continent scales.

Geographic inputs are all public-domain Natural Earth releases. Raster
values describe relief and regional climate. Coastlines, lakes and the
stylized light distribution come from the physical and populated-place
tables. No imagery services or network basemap tiles are used.
"""
import math
from concurrent.futures import ThreadPoolExecutor
import warnings

import numpy as np
import pyogrio
import rasterio as rio
from rasterio.features import rasterize
from rasterio.errors import NotGeoreferencedWarning
import shapely as sh
from scipy.ndimage import gaussian_filter, uniform_filter, map_coordinates

from common import OUTPUT
from fetch import download

SIZE=512
ZOOM=4


def source(name):
    return download('https://naturalearth.s3.amazonaws.com/'+name+'.zip',name.split('/')[-1]+'.zip')


def project(x,y):
    return x/360+.5, .5-np.arcsinh(np.tan(np.deg2rad(np.clip(y,-85.051129,85.051129))))/(2*np.pi)


def shapes(name):
    _,_,raw,_=pyogrio.raw.read(source('10m_physical/ne_10m_'+name),columns=[])
    return sh.transform(sh.from_wkb(raw),project,interleaved=False)


def coast():
    n=SIZE*2**(ZOOM+1)
    areas=[(p,k)for k,layer in [(1,'land'),(0,'lakes')] for p in shapes(layer)]
    with rio.Env(GDAL_CACHEMAX=512*1024*1024):
        return rasterize(areas,out_shape=(n,n),transform=rio.Affine.scale(1/n,1/n),dtype='uint8')


def population():
    _,_,raw,columns=pyogrio.raw.read(source('10m_cultural/ne_10m_populated_places_simple'),columns=['pop_max'])
    return (*project(*sh.get_coordinates(sh.from_wkb(raw)).T),columns[0])


def bulbs(cities,size):
    x,y,p=cities
    light=np.zeros((size,size),dtype='float32')
    j=np.minimum(size-1,np.int32(x*size))
    i=np.minimum(size-1,np.int32(y*size))
    np.add.at(light,(i,j),(np.maximum(0,p)*1e-6)**.72)
    # Small, sharp lights in the dense core. A softer pool extends to
    # surrounding towns. Both are cartographic symbols, not observations.
    scale=(size/2048)**.42
    def gleam(width,weight):
        sigma=max(.41,width*scale)
        field=gaussian_filter(light,sigma,mode=('nearest','wrap'))*(sigma*sigma*2*np.pi)
        return weight*(1-np.exp(-field*.61))
    return np.minimum(1.,gleam(.68,.68)+gleam(2.2,.26)+gleam(5.2,.11))


def produce(depth,grid,climate,cities):
    n=SIZE*2**depth
    s=len(grid)//n
    mask=grid.reshape(n,s,n,s).mean(axis=(1,3),dtype='float32')
    coast=gaussian_filter(mask,.8,mode=('nearest','wrap'))
    banks=uniform_filter(mask,9,mode=('nearest','wrap'))
    gulf=uniform_filter(mask,43,mode=('nearest','wrap'))
    glow=bulbs(cities,n)
    resolution=max(1,int(8400/n))
    data=uniform_filter(climate,(1,resolution,resolution)) if resolution>1 else climate
    longitude=((np.arange(n)+.5)*data.shape[2]/n-.5).astype('float32')
    latitude=np.rad2deg(np.arctan(np.sinh(np.pi*(1-2*(np.arange(n)+.5)/n))))
    meridian=((.5-latitude/180)*data.shape[1]-.5).astype('float32')
    for theme in ['day','night']:
        for col in range(2**depth):
            (OUTPUT/'earth'/theme/str(depth)/str(col)).mkdir(parents=True,exist_ok=True)

    def render(ij):
        i,j=ij
        y,x=i*SIZE,j*SIZE
        fringe=12
        rows=np.arange(max(0,y-fringe),min(n,y+SIZE+fringe))
        cols=np.arange(x-fringe,x+SIZE+fringe)%n
        sample=np.broadcast_arrays(meridian[rows,None],longitude[None,cols])
        r,g,b=[map_coordinates(a,sample,order=1,mode='nearest',output='float32') for a in data]
        use=np.s_[y-rows[0]:y-rows[0]+SIZE,fringe:-fringe]
        window=np.s_[y:y+SIZE,x:x+SIZE]
        mask1=mask[window]
        def blur(v,sigma):
            return gaussian_filter(v,sigma)[use]
        def ramp(v):
            a=v.clip(0,1)
            return a*a*(3-2*a)
        h=(r+g+b)/3
        crags=blur(h,.47)-blur(h,3.4)
        slope=(crags*.92).clip(-61,57)
        dry=ramp((blur(r-g,1.6)+25)/38)
        frost=ramp((blur(h,1.9)-191)/40+blur(b-r,2.)/125)
        high=ramp((blur(h,2.9)-175)/34)
        facet=blur(g,1.4)-171
        shelf=np.minimum(1.,1.25*coast[window]+.91*banks[window]+.65*gulf[window])
        edge=(1-coast[window])*mask1
        sea=np.cos(np.deg2rad(latitude[y:y+SIZE,None])).astype('float32')
        light=glow[window]
        def tint(a,b,f):
            return [i+(j-i)*f for i,j in zip(a,b)]
        for night in [False,True]:
            if night:
                land=tint((24,54,69),(47,53,76),dry)
                land=tint(land,(75,102,134),frost)
                land=[v+slope*.43+high*4+facet*.14 for v in land]
                ocean=[7+8*shelf+sea*1.7,17+22*shelf+sea*4,41+23*shelf+sea*7]
                terrain=tint(ocean,land,mask1)
                rgb=[terrain[k]+edge*v+light*w for k,(v,w) in enumerate([(10,309),(26,201),(27,94)])]
            else:
                land=tint((157,201,146),(244,201,145),dry)
                land=tint(land,(230,201,159),high*.34)
                land=tint(land,(226,241,249),frost)
                land=[v+slope+facet*.48 for v in land]
                ocean=[61+sea*13+shelf*62,135+sea*29+shelf*47,195+sea*14+shelf*19]
                terrain=tint(ocean,land,mask1)
                rgb=[v+edge*26 for v in terrain]
            name='night' if night else 'day'
            # GDAL writes web tiles directly from the numerical bands.
            path=OUTPUT/'earth'/name/str(depth)/str(j)/(str(i)+'.webp')
            with rio.open(path,'w',driver='WEBP',width=SIZE,height=SIZE,count=3,
                          dtype='uint8',quality=90,lossless=False) as dest:
                dest.write(np.clip(rgb,0,255).astype('uint8'))
    with ThreadPoolExecutor(5) as pool:
        list(pool.map(render,[(i,j) for i in range(2**depth)for j in range(2**depth)]))
    print(depth,n,'pixels on a side',flush=True)


if __name__=='__main__':
    warnings.filterwarnings('ignore',category=NotGeoreferencedWarning)
    with rio.open('zip://'+str(source('50m_raster/HYP_50M_SR'))+'!HYP_50M_SR.tif') as f:
        climate=f.read()
    grid=coast()
    cities=population()
    for z in range(ZOOM+1):
        produce(z,grid,climate,cities)
    print('Globe tiles',sum(p.stat().st_size for p in (OUTPUT/'earth').rglob('*.webp')))
