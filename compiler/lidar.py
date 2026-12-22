"""Sample airborne lidar from a public USGS Entwine Point Tiles octree.

Files are processed in the offline compiler only. Bounds are local east, north
metres. Each 2 km chunk gets an independent cache so roof fitting can be
iterated without going back to the network. Never requests requester-pays data.
"""
from concurrent.futures import ThreadPoolExecutor
import io
import json
import math
import threading
import time

import laspy
import numpy as np
from pyproj import Transformer
import requests
from requests.adapters import HTTPAdapter
from urllib3.util import Retry

from common import RAW, City, city_arg

HOST = 'https://usgs-lidar-public.s3.amazonaws.com'
S = 2048
ROOT = "0-0-0-0"
thread = threading.local()
mercator = Transformer.from_crs(4326,3857,always_xy=True)
geographic = Transformer.from_crs(3857,4326,always_xy=True)


def request(url):
    if not hasattr(thread, 'client'):
        session = requests.Session()
        session.headers['User-Agent'] = "BoroughKit/0.1 offline EPT reader"
        session.mount('https://', HTTPAdapter(max_retries=Retry(
            total=4, backoff_factor=1.3, status_forcelist=(429, 500, 502, 503, 504))))
        thread.client = session
    r = thread.client.get(url, timeout=(12, 50))
    r.raise_for_status()
    return r.content


class Octree:
    def __init__(self, city, bounds, depth):
        self.city = city
        self.name = city.config['lidar']['survey']
        self.directory = RAW/'ept'/self.name
        self.directory.mkdir(exist_ok=True, parents=True)
        meta = self.json('ept')
        if meta['dataType'] != 'laszip' or str(meta['srs']['horizontal']) != '3857':
            raise ValueError('Only Web Mercator LASzip EPT sources are supported')
        self.depth = depth
        self.points = meta['points']
        self.root = np.array(meta['bounds'][:3])
        self.width = meta['bounds'][3] - self.root[0]
        self.spacing = self.width / meta['span'] / 2**depth * math.cos(math.radians(city.origin[1]))
        x0,y0,x1,y1 = bounds
        self.start = np.array([*mercator.transform(*city.ll(x0-48,y0-48)), -80])
        self.stop = np.array([*mercator.transform(*city.ll(x1+48,y1+48)), 650])
        # Cache node contents for the entire city. A subsequent district
        # selection can then reuse overlapping parents at any depth.
        w,s,e,n = city.bounds
        self.crop_lo = (*mercator.transform(*city.ll(w-48,s-48)),-80)
        self.crop_hi = (*mercator.transform(*city.ll(e+48,n+48)),650)
        self.cache = city.temp/'point-nodes'
        self.cache.mkdir(exist_ok=True)
        self.bounds = bounds

    def json(self, kind):
        file = self.directory/f"{kind.split('/')[-1]}.json"
        if not file.is_file():
            data = request(f'{HOST}/{self.name}/{kind}.json')
            json.loads(data)
            tmp = file.with_suffix('.tmp')
            tmp.write_bytes(data)
            tmp.replace(file)
        return json.loads(file.read_text())

    def hierarchy(self,key):
        return self.json(f'ept-hierarchy/{key}')

    def plan(self, workers):
        todo = [ROOT]
        plan = []
        while todo:
            next_keys = []
            for page in workers.map(self.hierarchy,todo):
                for key, count in page.items():
                    d, x, y, z = map(int,key.split('-'))
                    if d > self.depth:
                        continue
                    size = self.width / (1<<d)
                    lo = self.root + np.array([x,y,z])*size
                    if (lo >= self.stop).any() or (lo+size <= self.start).any():
                        continue
                    if count < 0:
                        next_keys.append(key)
                    elif count:
                        plan.append((key, count))
            todo = next_keys
        return sorted(plan)

    def read(self, key, count, decks=False):
        url = f'{HOST}/{self.name}/ept-data/{key}.laz'
        for trial in range(3):
            try:
                raw = request(url)
                p = laspy.read(io.BytesIO(raw),laz_backend=laspy.LazBackend.Lazrs)
                if len(p.points) != count:
                    raise ValueError(f'Incomplete LAZ node {key}')
                break
            except (requests.RequestException,ValueError):
                if trial==2:raise
                time.sleep(1 + trial*3)
        # 1–6 unclassified, bare earth, vegetation and buildings for roof
        # fitting. A separate lower density pass takes class 17 only.
        code = np.array(p.classification)
        ok = ((code == 17) if decks else (code <= 6)) & (np.array(p.withheld) == 0)
        x,y,z = np.array(p.x),np.array(p.y),np.array(p.z)
        for axis, a, b in zip((x,y,z), self.crop_lo, self.crop_hi):
            ok &= (axis>=a) & (axis<b)
        lon,lat = geographic.transform(x[ok],y[ok])
        px,py = self.city.xy(lon,lat)
        out = np.empty((ok.sum(),4),dtype='<i4')
        for i, arr in enumerate([px,py,z[ok]]):
            out[:,i] = np.rint(arr*100.)
        out[:,3] = code[ok]
        return len(raw),out

    def chunk(self, item):
        key,count = item
        result = self.cache/f'{key}.bin'
        if result.is_file():
            return 0,result.stat().st_size//16
        length,data = self.read(key,count)
        part = result.with_suffix('.tmp')
        data.tofile(part)
        part.replace(result)
        return length,len(data)

    def distribute(self, plan):
        path = self.city.temp / 'lidar'
        path.mkdir(exist_ok=True)
        touched = set()
        cells = set()
        a,b,c,d=self.bounds
        for x in range(a//S,c//S):
            for y in range(b//S,d//S):
                cells.add((x,y))
        for key,_ in plan:
            data = np.fromfile(self.cache/f'{key}.bin',dtype='<i4').reshape(-1,4)
            if not len(data):continue
            ix,iy = (data[:,:2].T-4800)//(S*100)
            # Duplicate a 48 m rim for grade interpolation near district edges.
            for dy in (-48,48):
                ys = (data[:,1]+dy*100)//(S*100)
                for dx in (-48,48):
                    xs = (data[:,0]+dx*100)//(S*100)
                    use = ((ix!=xs) | (dx==-48)) & ((iy!=ys) | (dy==-48))
                    if not use.any():continue
                    ids = xs[use]*1000+ys[use]
                    batch = data[use]
                    order = ids.argsort()
                    starts = np.r_[0, np.flatnonzero(np.diff(ids[order]))+1, len(ids)]
                    for lo,hi in zip(starts[:-1],starts[1:]):
                        code = ids[order[lo]]
                        x=round(code/1000)
                        y=code-x*1000
                        if (x,y) not in cells:continue
                        file=path/f'{x}_{y}.tmp'
                        with file.open('ab' if (x,y) in touched else 'wb') as f:
                            f.write(batch[order[lo:hi]].tobytes())
                        touched.add((x,y))
        for x,y in cells:
            file = path/f'{x}_{y}.tmp'
            if (x,y) in touched:
                file.replace(file.with_suffix('.bin'))
            else:
                file.with_suffix('.bin').write_bytes(b'')


def sample(city, bounds, depth, jobs=6, dry_run=False):
    if not all(n%S==0 for n in bounds):
        raise ValueError(f'Bounds must be aligned to {S} m districts')
    street = Octree(city, bounds, depth)
    with ThreadPoolExecutor(jobs) as workers:
        plan = street.plan(workers)
        count = sum(n for _,n in plan)
        print(f'{street.name}, d{depth}, {street.spacing:.2f} m grid, {len(plan):,} nodes, '
              f'{count:,} points before clipping, about {12*count/1e9:.2f} GB',flush=True)
        if dry_run:return
        start=time.monotonic()
        total=used=0
        for i,(size,n) in enumerate(workers.map(street.chunk,plan),1):
            total+=size
            used+=n
            if not i%200 or i==len(plan):
                print(f'{i}/{len(plan)}, {total/1e6:.1f} MB, {used:,} returns, {time.monotonic()-start:.1f}s',flush=True)
        street.distribute(plan)


if __name__=='__main__':
    p = city_arg(__doc__)
    p.add_argument('--bounds',type=int,nargs=4)
    p.add_argument('--depth',type=int)
    p.add_argument('--jobs',type=int,default=6)
    p.add_argument('--dry-run',action='store_true')
    args=p.parse_args()
    c=City(args.city)
    sample(c,args.bounds or c.bounds,args.depth or c.config['lidar']['depth'],args.jobs,args.dry_run)
