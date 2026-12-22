"""Join footprints to 3DEP returns, reconstruct roofs and propose tree positions.

Run after lidar.py and survey.py, before pack.py. Everything here is offline.
Existing multi-face survey models and mapped parts take precedence.
"""
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
import gzip
import json
import math
import time
from supplement import key

import numpy as np
from rasterio import features
from rasterio.transform import Affine
from scipy import ndimage
from scipy.spatial import cKDTree
import shapely as sh

from common import City, city_arg
import pack
from roofshape import estimate

S = pack.S
BORDER=48


def raster(items, x, y, resolution=1, dtype='uint8', touched=False):
    size = round((S+2*BORDER)/resolution)
    offset=Affine.translation(x-BORDER,y-BORDER)*Affine.scale(resolution)
    if not items: return np.zeros((size,size),dtype=dtype)
    return features.rasterize(items,out_shape=(size,size), transform=offset,
                              all_touched=touched,dtype=dtype)


class Cloud:
    def __init__(self,data,x,y):
        self.x=x-BORDER
        self.y=y-BORDER
        self.data=data
        self.code=data[:,3]
        self.px=data[:,0]-self.x*100
        self.py=data[:,1]-self.y*100

    def ground(self):
        """Height grid in metres. Only use LAS class 2 for the ground datum."""
        size=(S+2*BORDER)//4
        ground=self.code==2
        if ground.sum()<150:return False
        ij=(self.py[ground]//400)*size+self.px[ground]//400
        count=np.bincount(ij,minlength=size*size)
        total=np.bincount(ij,weights=self.data[ground,2],minlength=size*size)
        cells=(.01*total/np.maximum(1,count)).reshape(size,size)
        distance, where = ndimage.distance_transform_edt(
            (count==0).reshape(size,size),return_indices=True)
        filled=cells[tuple(where)]
        self.level=ndimage.gaussian_filter(ndimage.median_filter(filled,size=3),1.12)
        self.distance=distance*4
        return True

    def group(self,buildings):
        """Bucket returns by roof outline in one raster pass."""
        valid=(self.code==1)|(self.code==6)
        if (self.code==6).sum()>200:
            valid=self.code==6
        indices=np.flatnonzero(valid)
        shape=raster([(p,j+1) for j,p in enumerate(buildings)],self.x+BORDER,self.y+BORDER,.5,'int32')
        owner=shape[self.py[indices]//50,self.px[indices]//50]
        interior=owner>0
        ids=owner[interior]
        offsets=np.cumsum(np.bincount(ids,minlength=len(buildings)+1))
        points=self.data[indices[interior][np.argsort(ids,kind='stable')],:3].astype(np.float64)*.01
        for i in range(1,len(buildings)+1):
            yield points[offsets[i-1]:offsets[i]]

    def canopies(self,buildings,features,existing):
        # High vegetation only. Conservative spacing converts local maxima to
        # individual crowns without populating ball fields or parking lots.
        use=self.code==5
        if use.sum()<120:return []
        x=self.px[use]//100
        y=self.py[use]//100
        z=self.data[use,2]*.01-self.level[y//4,x//4]
        good=(z>3.7)&(z<34)
        if not good.any():return []
        x,y,z=x[good],y[good],z[good]
        size=S+2*BORDER
        peak=np.zeros((size,size),dtype='float32')
        np.maximum.at(peak,(y,x),z.astype('float32'))
        area=ndimage.uniform_filter((peak>0).astype('float32'),7)
        peak=ndimage.maximum_filter(peak,size=2)
        peak=ndimage.gaussian_filter(peak,.8)
        maxima=(ndimage.maximum_filter(peak,size=9)==peak)&(peak>4)&(area>.185)
        maxima[:BORDER]=maxima[-BORDER:]=False
        maxima[:,:BORDER]=maxima[:,-BORDER:]=False
        # Keep out of the space occupied by building roofs, streets and water.
        roofs=raster(buildings,self.x+BORDER,self.y+BORDER,touched=True)
        maxima &= ndimage.maximum_filter(roofs,size=5)==0
        wet=[p for k,_,p in features if k in ('curb','court','water','pool','play','sea','lot','road','walkbed')]
        if wet:
            occupied=raster(wet,self.x+BORDER,self.y+BORDER,touched=True)
            maxima &= ndimage.maximum_filter(occupied,size=3)==0
        j,i=np.where(maxima)
        xy=np.stack((i+self.x,j+self.y),axis=1).astype(float)
        if not len(xy):return []
        heights=peak[j,i]
        if existing:
            closest=cKDTree(existing).query(xy,distance_upper_bound=10.)[0]
            use=closest>np.minimum(8.3,3.4+.23*heights)
            xy,heights=xy[use],heights[use]
        # Peak ties should only nominate one crown.
        candidates=cKDTree(xy)
        used=np.zeros(len(xy),dtype=bool)
        result=[]
        for idx in np.argsort(-heights):
            if used[idx]:continue
            h=float(heights[idx])
            used[candidates.query_ball_point(xy[idx],min(9,3+.23*h))]=True
            a,b=xy[idx]
            result.append([int(a),int(b),round(min(19,h*1.026),1)])
        return result


def refine(x,y):
    city=pack.city
    features,items=pack.load(x,y)
    path=city.temp/f'lidar/{x//S}_{y//S}.bin'
    counts=Counter()
    changes={}
    trees=[]
    if not path.is_file():
        raise FileNotFoundError(f'{path} missing. Run lidar.py for this district first.')
    cloud=Cloud(np.fromfile(path,dtype='<i4').reshape(-1,4),x,y)
    if not cloud.ground():return changes,trees,counts
    raw=[]
    for item in items:
        p,ctr,h,style,variant,levels,faces,source,municipal=item
        if faces or source in ('newer','hudson') or not pack.point_in(ctr,x,y,S) or p.area<23 or p.area>23500:continue
        west,south,east,north=p.bounds
        if west<x-BORDER or south<y-BORDER or east>=x+S+BORDER or north>=y+S+BORDER:continue
        raw.append(item)
    counts['eligible']=len(raw)
    for entry,points in zip(raw,cloud.group([r[0] for r in raw])):
        if len(points)<26:continue
        p,ctr,h,style,variant,levels,faces,source,municipal=entry
        i,j=int((ctr[0]-cloud.x)/4),int((ctr[1]-cloud.y)/4)
        if cloud.distance[j,i]>79:continue
        grade=float(cloud.level[j,i])
        # Trim stray returns just over the property line.
        inside=sh.contains_xy(p,points[:,0],points[:,1])
        pts=points[inside]
        if len(pts)<max(26,p.area*.11):continue
        counts['sampled']+=1
        result=estimate(p,pts,grade,h,source=='assumed')
        if not result:continue
        counts[result.kind]+=1
        kind=result.kind
        changes[key(entry)]=[kind,result.height,result.faces]
        scored='height' if kind=='height' else 'shape'
        counts[scored+'_validation_points']+=result.withheld
        counts[scored+'_error_cm']+=round(result.model_loss*result.withheld*100)
        counts[scored+'_baseline_cm']+=round(result.flat_loss*result.withheld*100)
    if city.key=='bos':
        mapped=[p.coords[0] for k,_,p in features if k=='tree']
        mapped.extend(p.coords[0] for _,_,p in pack.nearby(pack.db['trees'],x,y))
        trees=cloud.canopies([r[0] for r in items],features,mapped)
        counts['estimated_canopies']=len(trees)
    return changes, trees, counts


def run(args):
    i,j,resume=args
    target=pack.city.temp/f'estimates/{i}_{j}.json.gz'
    if resume and target.is_file():
        return Counter(json.loads(gzip.decompress(target.read_bytes()))[2])
    fixes,trees,counts=refine(i*S,j*S)
    payload=json.dumps([fixes,trees,counts],separators=(',',':')).encode()
    tmp=target.with_suffix('.tmp')
    tmp.write_bytes(gzip.compress(payload,compresslevel=3,mtime=0))
    tmp.replace(target)
    return counts


if __name__=='__main__':
    parser=city_arg(__doc__)
    parser.add_argument('--bounds',nargs=4,type=int)
    parser.add_argument('--jobs',type=int,default=4)
    parser.add_argument('--resume',action='store_true')
    args=parser.parse_args()
    city=City(args.city)
    (city.temp/'estimates').mkdir(exist_ok=True)
    jobs=sorted(pack.sections(args.bounds or city.bounds,S),key=lambda t:t[0]**2+t[1]**2)
    start=time.monotonic()
    stats=Counter()
    with ProcessPoolExecutor(args.jobs,initializer=pack.setup,initargs=(city.id,city.out)) as pool:
        tasks=[(*j,args.resume) for j in jobs]
        for n,counts in enumerate(pool.map(run,tasks),1):
            stats+=counts
            if n%10==0 or n==len(tasks):
                print(f'{n}/{len(tasks)} in {time.monotonic()-start:.1f}s',dict(stats),flush=True)
    if args.bounds is None:
        (city.temp/'estimates/stats.json').write_text(json.dumps(stats,indent=2)+'\n')
