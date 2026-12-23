"""Extract local canopy maxima from the selected USGS Austin sheets.

The 2017 returns fill gaps in the public inventory. Do not fit roofs here.
Newer municipal footprints and published landmark recipes take precedence.
"""
from collections import defaultdict
import gzip
import json

import laspy
import numpy as np
from pyproj import Transformer

from austin_inputs import SHEETS, laser
from common import City, compact_json
from pack import sections
from samples import Cloud, BORDER, S
from store import Index


def partition(city, key):
    source = laser(key)
    directory = city.temp/'leaves'/key
    directory.mkdir(exist_ok=True,parents=True)
    saved = directory/'cells.json'
    if saved.exists() and source.stat().st_mtime_ns < saved.stat().st_mtime_ns:
        return [directory/k for k in json.loads(saved.read_text())]
    fields = laspy.DecompressionSelection.base().decompress_z().decompress_classification()
    buckets = defaultdict(list)
    with laspy.open(source, decompression_selection=fields) as f:
        transform = Transformer.from_crs(f.header.parse_crs().to_2d(),4326,always_xy=True)
        for chunk in f.chunk_iterator(1_000_000):
            codes=np.asarray(chunk.classification)
            take=(codes==2)|(codes==5)
            lon,lat=transform.transform(np.asarray(chunk.x)[take],np.asarray(chunk.y)[take])
            x,y=city.xy(lon,lat)
            data=np.column_stack((np.rint(x*100),np.rint(y*100),
                                  np.rint(np.asarray(chunk.z)[take]*100),codes[take])).astype('int32')
            if not len(data):
                continue
            a,b=data[:,:2].min(axis=0)/100
            c,d=data[:,:2].max(axis=0)/100
            for i,j in sections((a-BORDER,b-BORDER,c+BORDER,d+BORDER),S):
                left=(i*S-BORDER)*100
                top=(j*S-BORDER)*100
                size=(S+2*BORDER)*100
                inside=((data[:,0]>=left)&(data[:,1]>=top)&
                        (data[:,0]<left+size)&(data[:,1]<top+size))
                if np.any(inside):
                    buckets[f'{i}_{j}.npy'].append(data[inside])
    for name,parts in buckets.items():
        np.save(directory/name,np.concatenate(parts))
    saved.write_text(json.dumps(sorted(buckets)))
    return [directory/k for k in sorted(buckets)]


def extract(city, sheets=SHEETS):
    cells = defaultdict(list)
    for key in sheets:
        for file in partition(city,key):
            cells[file.stem].append(file)
    out = city.temp/'estimates'
    out.mkdir(exist_ok=True)
    survey,streets,existing=(Index(city,k) for k in ('survey','streets','trees'))
    total=0
    for i,j in sections(city.bounds,S):
        name=f'{i}_{j}'
        found=[]
        if name in cells:
            x,y=i*S,j*S
            bounds=(x-BORDER,y-BORDER,x+S+BORDER,y+S+BORDER)
            samples=Cloud(np.concatenate([np.load(f) for f in cells[name]]),x,y)
            if samples.ground():
                buildings=[p for _,_,p in survey.nearby(bounds)]
                features=list(streets.nearby(bounds))
                mapped=[p.coords[0] for _,_,p in existing.nearby(bounds)]
                found=samples.canopies(buildings,features,mapped)
            del samples
        data=compact_json([{},found,{}])
        (out/(name+'.json.gz')).write_bytes(gzip.compress(data,mtime=0))
        total+=len(found)
    print(len(sheets),'sheets,',total,'candidate crowns')


if __name__=='__main__':
    extract(City('austin'))
