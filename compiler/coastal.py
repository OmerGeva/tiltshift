"""Return only bridge deck points near NYC ways from NOAA's 2017 COPC tiles."""
from concurrent.futures import ThreadPoolExecutor
import sqlite3
import time

import laspy
import numpy as np
from pyproj import Transformer
import shapely as sh

from fetch import download
from store import Index

BASE='https://noaa-nos-coastal-lidar-pds.s3.amazonaws.com/laz/geoid18/9306/'
NAME='tileindex_2017_nyc_topobathy_m9306'


def tile_index():
    # The public GeoPackage is indexed in UTM zone 18N. Skip lidar tiles
    # that do not intersect a road bridge or an elevated railway.
    source=download(BASE+NAME+'.gpkg','noaa-9306.gpkg')
    with sqlite3.connect(f'file:{source}?mode=ro',uri=True) as cx:
        rows=cx.execute(f'select geom,filename from {NAME}').fetchall()
    def wkb(b):
        if b[:2]!=b'GP':raise ValueError("Invalid GeoPackage header")
        return b[8+(0,32,48,48,64)[(b[3]>>1)&7]:]
    polys=sh.from_wkb([wkb(b) for b,_ in rows])
    return polys,[name for _,name in rows]


def tile_urls(city):
    polys,names=tile_index()
    tree=sh.STRtree(polys)
    proj=Transformer.from_crs(4326,6347,always_xy=True)
    def to(x,y):
        return proj.transform(*city.ll(x,y))
    query="""SELECT shape FROM features WHERE
          (kind='road' AND json_extract(data,'$[5]')=1)
       OR (kind='rail' AND json_extract(data,'$[0]')!='no')"""
    ways=sh.from_wkb([p[0] for p in Index(city,'streets').cx.execute(query)])
    ways=sh.transform(ways,to,interleaved=False)
    hits=np.unique(tree.query(ways,predicate='dwithin',distance=25)[1])
    for j in hits:
        yield names[j]


def sample(city,jobs=5):
    proj=Transformer.from_crs(6347,4326,always_xy=True)
    cache=city.temp/'noaa-decks'
    cache.mkdir(exist_ok=True)
    def fetch(filename):
        path=cache/(filename+'.npy')
        if path.exists():return np.load(path)
        if not filename.endswith('.copc.laz') or '/' in filename:
            raise ValueError("Unexpected coastal lidar filename")
        # Access the low-resolution root, never the complete cloud.
        for trial in range(3):
            try:
                with laspy.CopcReader.open(BASE+filename,http_num_threads=2) as reader:
                    p=reader.query(level=0)
                break
            except (OSError,ValueError,laspy.errors.LaspyException):
                if trial>=2:raise
                time.sleep(1+trial*2)
        keep=(np.array(p.classification)==17)&(np.array(p.withheld)==0)
        x,y=city.xy(*proj.transform(np.array(p.x)[keep],np.array(p.y)[keep]))
        pts=np.column_stack((x,y,np.array(p.z)[keep]))
        coords=np.rint(pts*100).astype('<i4')
        tmp=path.with_suffix('.tmp')
        with tmp.open('wb') as f:np.save(f,coords)
        tmp.replace(path)
        return coords
    filenames=list(tile_urls(city))
    print(f'Coastal lidar, {len(filenames)} tiles',flush=True)
    data=[]
    start=time.monotonic()
    with ThreadPoolExecutor(jobs) as pool:
        for i,a in enumerate(pool.map(fetch,filenames),1):
            data.append(a)
            if i%100==0 or i==len(filenames):
                print(f'{i} tiles · {sum(len(p) for p in data):,} samples · {time.monotonic()-start:.1f}s',flush=True)
    pts=np.vstack(data)
    np.save(city.temp/'coastal-samples.npy',pts)
    return pts


if __name__=='__main__':
    from common import City
    sample(City('new-york'))
