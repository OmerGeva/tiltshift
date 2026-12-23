"""Sample the release against the original classifications in all 50 states and DC.

PYTHONPATH=compiler python tests/data/verify_cover.py .cache/cover
Optionally add --public https://host/path/ to check a public tile per jurisdiction.
"""
import argparse
from concurrent.futures import ThreadPoolExecutor
from functools import lru_cache
import json
from pathlib import Path

import numpy as np
import pyogrio
import requests
import shapely as sh

import us_cover as c


def check(cover,abbr,geom):
    # Pick random interior points on the largest part. Alaska straddles 180°.
    parts=sh.get_parts(geom)
    island=parts[sh.area(parts).argmax()]
    w,s,e,n=island.bounds
    rng=np.random.default_rng(sum((i+1)*ord(ch) for i,ch in enumerate(abbr)))
    xs,ys=rng.uniform(w,e,512),rng.uniform(s,n,512)
    inside=sh.contains_xy(island,xs,ys)
    side=1<<c.MAX
    points=c.mercator(np.column_stack([xs[inside],ys[inside]]))
    hits=sampled=0
    first=None
    for a,b in (points*side*c.SIZE).astype(int):
        x,i=divmod(int(a),c.SIZE)
        y,j=divmod(int(b),c.SIZE)
        ll=c.project_axis(c.MAX,x,y)
        lon,lat=ll[0][i],ll[1][j]
        if not sh.contains_xy(geom,lon,lat):
            continue
        name=c.source_name(int(lon//3)*3,int(lat//3)*3)
        if name not in cover.files:
            continue
        raw=next(cover.dataset(name).sample([(lon,lat)]))[0]
        file=f'{c.MAX}/{x}/{y}.png'
        local=cover.root/'tiles'/file
        value=read(local)[j,i] if local.exists() else 0
        if value!=c.LUT[raw]:
            raise ValueError(f'{abbr} at {lon},{lat} got {value}, expected {c.LUT[raw]} from {name}')
        if value:
            hits+=1
            first=first or file
        sampled+=1
        if sampled>=24 and first:
            break
    if not hits or sampled<24:
        raise ValueError('Insufficient coverage for '+abbr)
    return dict(state=abbr,points=sampled,painted=hits,example=first)


@lru_cache(maxsize=8)
def read(path):
    return c.indices(path)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('root',type=Path)
    p.add_argument('--public',help='compare one map PNG per jurisdiction on the CDN')
    p.add_argument('--report',type=Path)
    args=p.parse_args()
    cover=c.Cover(args.root)
    info,_,wkbs,cols=pyogrio.raw.read(args.root/'states.zip')
    fields=dict(zip(info['fields'],cols))
    rows=[check(cover,abbr,sh.from_wkb(wkb)) for abbr,num,wkb in
          zip(fields['STUSPS'],fields['STATEFP'],wkbs) if int(num)<60]
    if len({r['state'] for r in rows})!=51:
        raise ValueError('Wrong jurisdiction count')
    if args.public:
        def remote(row):
            url=args.public.rstrip('/')+'/'+row['example']
            response=requests.get(url,timeout=30,headers={'Origin':'https://tiltshiftmaps.com'})
            response.raise_for_status()
            if (response.headers.get('Access-Control-Allow-Origin')!='*' or
                    response.headers.get('Content-Type')!='image/png' or
                    response.content!=(args.root/'tiles'/row['example']).read_bytes()):
                raise ValueError('Unexpected published tile for '+row['state'])
            row['url']=url
        with ThreadPoolExecutor(6) as pool:
            list(pool.map(remote,rows))
    report=sorted(rows,key=lambda r:r['state'])
    if args.report:
        args.report.write_text(json.dumps(report,indent=2)+'\n')
    print(len(report),'jurisdictions,',sum(r['points'] for r in rows),'source pixels match,',
          sum('url' in r for r in rows),'public PNGs checked')


if __name__=='__main__':
    main()
