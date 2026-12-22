"""Build the global overview and a small directory of detailed coverage.

The low zoom data comes from the public-domain Natural Earth 1:110m
release. No OpenStreetMap data or third-party vector tiles are copied.
"""
import base64
import gzip
import json

import numpy as np
import pyogrio
from rasterio import Affine
from rasterio.features import rasterize
from scipy.ndimage import distance_transform_edt
import shapely as sh

from common import City, OUTPUT, ROOT
from fetch import download
from streets import land

EARTH={
    'admin_0_countries':('cultural',['NAME','LABEL_X','LABEL_Y','LABELRANK']),
    'lakes':('physical',[]),
    'rivers_lake_centerlines':('physical',[]),
    'populated_places_simple':('cultural',['name','pop_max']),
}


def features(layer):
    source,fields=EARTH[layer]
    file=f'ne_110m_{layer}.zip'
    path=download(f'https://naturalearth.s3.amazonaws.com/110m_{source}/{file}',file)
    info,_,shapes,columns=pyogrio.raw.read(path,columns=fields)
    for geom,*attrs in zip(sh.from_wkb(shapes),*[col.tolist() for col in columns]):
        yield geom,dict(zip(info['fields'],attrs))


def save(filename,data):
    path=OUTPUT/filename
    content=json.dumps(data,ensure_ascii=False,allow_nan=False,separators=(',',':')).encode()
    path.write_bytes(content+b'\n')
    print(path.name,len(content),len(gzip.compress(content)),'gzip')


def earth():
    atlas=[]
    def add(kind,geom,**fields):
        if geom.is_empty:return
        geometry=json.loads(sh.to_geojson(sh.set_precision(geom,.001,mode='pointwise')))
        atlas.append(dict(type='Feature',properties=dict(k=kind,**fields),geometry=geometry))
    for p,fields in features('admin_0_countries'):
        add('land',p)
        if fields['LABEL_Y'] is None:continue
        add('country',sh.Point(fields['LABEL_X'],fields['LABEL_Y']),
            name=fields['NAME'],rank=fields['LABELRANK'])
    for p,_ in features('lakes'):add('lake',p)
    for p,_ in features('rivers_lake_centerlines'):add('river',p)
    for p,fields in features('populated_places_simple'):
        add('city',p,name=fields['name'],rank=-fields['pop_max'])
    save('earth.geojson',dict(type='FeatureCollection',features=atlas))


def territory(city):
    """A metre-space blend field. It fades into the world at the survey
    boundary rather than cutting the imagery off at an axis-aligned box.
    A row contains a small number of constant runs, so it travels well.
    """
    west,south,east,north=city.bounds
    step=256
    width=(east-west)//step
    height=(north-south)//step
    areas=[land(city)]
    for outline in city.config.get('extraCoverage',[]):
        areas.append(sh.Polygon([city.xy(*p)for p in outline]))
    inside=rasterize(areas,out_shape=(height,width),transform=Affine(step,0,west,0,step,south))
    inside=distance_transform_edt(1-inside)*step < city.config.get('coastBuffer',1700)
    depth=distance_transform_edt(np.pad(inside,1))[1:-1,1:-1]*step
    # 0..255 denotes the first 1.5 km of coverage. The sentinel full
    # value also lets the explorer keep its world source asleep downtown.
    field=(np.clip(depth/1536,0,1)*255).round().astype('uint8')
    return dict(width=width,height=height,values=base64.b64encode(field).decode())


def catalog():
    result=[]
    for path in sorted((ROOT/'cities').glob('*/city.json')):
        city=City(path.parent.name)
        doc=json.loads((city.out/'city.json').read_text())
        item={k:doc[k]for k in ('id','name','origin','bounds','scale','home','attribution')}
        item['coverage']=territory(city)
        for k in ['overview','terrain']:
            if k in doc:item[k]=doc[k]
        # Include unlisted detail objects for direct URLs and viewFor().
        # The explorer filters these from the normal place picker.
        item['places']=[{k:p[k]for k in ('id','name','center','zoom','pitch','bearing','altitude','group','frame','order')}
                        for p in sorted(doc['landmarks'],key=lambda p:p['group']=='detail')]
        result.append(item)
    save('catalog.json',dict(version=1,cities=result))


if __name__=='__main__':
    OUTPUT.mkdir(parents=True,exist_ok=True)
    earth()
    catalog()
