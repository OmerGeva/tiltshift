"""Optional patches of fine terrain fitted to survey returns.

A patch adds a local offset to the broad, citywide surface. Its edges
match the adjacent patch or taper to zero at the edge of coverage.
"""
from concurrent.futures import ThreadPoolExecutor
import gzip
import struct
import time

import laspy
import numpy as np
from pyproj import Transformer
from scipy.ndimage import gaussian_filter
from scipy.spatial import cKDTree
import shapely as sh

from store import Index
from coastal import BASE, tile_index


def coastal_points(city, region, jobs):
    """Use only ground and water samples in the first two COPC levels."""
    polys,names=tile_index()
    forward=Transformer.from_crs(4326,6347,always_xy=True)
    reverse=Transformer.from_crs(6347,4326,always_xy=True)
    area=sh.transform(region,lambda x,y:forward.transform(*city.ll(x,y)),interleaved=False)
    wanted=np.flatnonzero(sh.dwithin(polys,area,12))
    print(f"Local relief · {len(wanted)} survey tiles",flush=True)
    cache=city.temp/'surface'
    cache.mkdir(exist_ok=True)
    def sample(j):
        name=names[j]
        path=cache/(name+'.npy')
        if path.is_file():return np.load(path)
        if not name.endswith('.copc.laz') or '/' in name:
            raise ValueError("Unexpected coastal lidar filename")
        for trial in range(4):
            try:
                with laspy.CopcReader.open(BASE+name,http_num_threads=2) as reader:
                    p=reader.query(level=range(2))
                break
            except (OSError,ValueError,laspy.errors.LaspyException):
                if trial==3:raise
                time.sleep(1+2*trial)
        code=np.asarray(p.classification)
        keep=((code==2)|(code==9)) & (np.array(p.withheld)==0)
        x,y=city.xy(*reverse.transform(np.asarray(p.x)[keep],np.asarray(p.y)[keep]))
        data=np.column_stack((x,y,np.asarray(p.z)[keep],code[keep])).astype('f4')
        with path.with_suffix('.tmp').open('wb') as f:np.save(f,data)
        path.with_suffix('.tmp').replace(path)
        print(name,len(data),flush=True)
        return data
    with ThreadPoolExecutor(jobs) as pool:
        return np.concatenate(list(pool.map(sample,wanted)))


def region_for(city):
    config=city.config['relief']
    ids=set(config['parks'])
    shapes=[g for kind,p,g in Index(city,'streets').nearby(city.bounds,['park']) if p[2] in ids]
    if not shapes:raise ValueError('No matching park found in the streets index')
    return sh.union_all(shapes)


def plane(grid, u, v):
    """Interpolate along the NW to SE diagonal used by the renderer."""
    h,w=grid.shape
    i,j=np.minimum(w-2,u.astype(int)),np.minimum(h-2,v.astype(int))
    a,b=u-i,v-j
    return np.where(a+b<=1,(1-a-b)*grid[j,i]+a*grid[j,i+1]+b*grid[j+1,i],
                    (a+b-1)*grid[j+1,i+1]+(1-a)*grid[j+1,i]+(1-b)*grid[j,i+1])


def encode(base, fine, scale):
    """base and fine have aligned origins. Each cell stores a difference
    field in 1/(4*scale) metres so even a flat lake has an exact shoreline
    against a sloping base plane. Heights fit signed 16 bits per sample.
    """
    h,w=base.shape
    if fine.shape!=((h-1)*scale+1,(w-1)*scale+1):
        raise ValueError("Fine terrain must align with the base grid")
    yy,xx=np.indices(fine.shape)
    coarse=plane(base,xx/scale,yy/scale)
    delta=np.rint((fine-coarse)*(4*scale)).astype(np.int32)
    for j in range(h-1):
        for i in range(w-1):
            section=delta[j*scale:j*scale+scale+1,i*scale:i*scale+scale+1]
            if not np.any(section):
                continue
            data=np.diff(section,axis=1,prepend=0)
            if np.max(np.abs(data))>=32768:raise ValueError("Terrain offset out of bounds")
            yield i,j,data.astype('<i2').tobytes()


def surface(city,region,xx,yy,points,rough,step):
    """Interpolate across unmeasured areas, with a short fade at the edge.
    Water returns flatten mapped lakes. Ignore tree and building returns.
    """
    from scipy.ndimage import distance_transform_edt
    inside=sh.contains_xy(region,xx,yy)
    shore=distance_transform_edt(inside)*step
    base=np.array(rough)
    use=np.where(inside)
    samples=points[(points[:,3]==2)|(points[:,3]==9)]
    w,s,e,n=region.bounds
    mask=(samples[:,0]>w-40)&(samples[:,0]<e+40)&(samples[:,1]>s-40)&(samples[:,1]<n+40)
    samples=samples[mask]
    kd=cKDTree(samples[:,:2])
    distance,near=kd.query(np.column_stack((xx[use],yy[use])),k=14)
    weight=1/(1+distance*distance)
    base[use]=np.sum(samples[near,2]*weight,axis=1)/weight.sum(axis=1)
    base=gaussian_filter(base,.45)
    for kind,t,water in Index(city,'streets').nearby(region.bounds,['water']):
        if water.area<1000 or not region.covers(water.centroid):
            continue
        pts=samples[samples[:,3]==9]
        if not len(pts):continue
        measured=pts[sh.contains_xy(water,pts[:,0],pts[:,1]),2]
        if len(measured)<12:continue
        elev=float(np.median(measured))
        field=sh.contains_xy(water.buffer(step*.84),xx,yy)
        base[field]=elev
    # Ease across the park edge so arterial roads do not acquire a step.
    t=np.minimum(1.,shore/44)
    target=base*t*t*(3-2*t)+rough*(1-t*t*(3-2*t))
    return np.where(inside,np.rint(target*8)/8,rough)


def detail(city,step,grid,jobs=4):
    region=region_for(city)
    points=coastal_points(city,region,jobs)
    fine=city.config['relief']['step']
    if step%fine or not 2<=step//fine<=32:
        raise ValueError("Refinement step must divide the base terrain interval")
    scale=step//fine
    x,y,_,_=city.bounds
    w,s,e,n=region.bounds
    i,j=np.floor([(w-x)/step,(s-y)/step]).astype(int)
    a,b=np.ceil([(e-x)/step,(n-y)/step]).astype(int)
    if i<0 or j<0 or a>=grid.shape[1] or b>=grid.shape[0]:
        raise ValueError("Region outside coverage")
    sub=grid[j:b+1,i:a+1]
    yy,xx=np.mgrid[0:(b-j)*scale+1,0:(a-i)*scale+1]
    rough=plane(sub,xx/scale,yy/scale)
    target=surface(city,region,xx*fine+x+i*step,yy*fine+y+j*step,points,rough,fine)
    cells=list(encode(sub,target,scale))
    raw=bytearray(struct.pack('<4sHH',b'BR01',scale,len(cells)))
    for dx,dy,payload in cells:
        raw.extend(struct.pack('<HH',i+dx,j+dy))
        raw.extend(payload)
    print('Detailed cells',len(cells),'resolution',fine,'extra bytes',len(gzip.compress(raw)))
    return raw


def read_offsets(data,offset):
    if offset==len(data):
        return 1,{}
    magic,n,count=struct.unpack_from('<4sHH',data,offset)
    if magic!=b'BR01' or not 2<=n<=32:
        raise ValueError("Invalid detail grid")
    offset+=8
    cells={}
    for _ in range(count):
        i,j=struct.unpack_from('<HH',data,offset)
        offset+=4
        size=(n+1)**2
        cell=np.frombuffer(data,dtype='<i2',count=size,offset=offset).reshape(n+1,n+1)
        if (i,j) in cells:raise ValueError("Duplicate terrain patch")
        cells[i,j]=np.cumsum(cell,axis=1)*(.25/n)
        offset+=size*2
    if offset!=len(data):
        raise ValueError("Unexpected terrain data")
    return n,cells


def read_grid(path):
    data=gzip.decompress(path.read_bytes())
    magic,step,w,h,x,y=struct.unpack_from('<4sHHHii',data)
    if magic!=b'BH01' or step<8 or min(w,h)<2 or w*h>4_000_000:
        raise ValueError("Invalid terrain grid")
    grid=np.zeros((h,w),dtype=float)
    pos=18
    for k in range(h):
        z=0
        for j in range(w):
            d=data[pos]
            pos+=1
            if d==128:
                d,=struct.unpack_from('<h',data,pos)
                pos+=2
            elif d>128:d-=256
            z+=d
            grid[k,j]=.25*z
    scale,cells=read_offsets(data,pos)
    if step%scale or any(i>=w-1 or j>=h-1 for i,j in cells):
        raise ValueError("Invalid terrain patch location")
    return step,x,y,grid,scale,cells
