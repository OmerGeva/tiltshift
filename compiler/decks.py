"""Find usable road profiles in public USGS class 17 (bridge deck) returns.

A separate, coarse pass keeps bridge measurements out of roof fitting.
Only roads mapped as bridges are eligible. Uncertain profiles keep the
ordinary surface stroke. No lidar processing runs on the map client.
"""
from concurrent.futures import ThreadPoolExecutor
import math
from heapq import heapify, heappop, heappush
from collections import defaultdict
import time
import json

import numpy as np
import shapely as sh
from scipy.spatial import cKDTree
from scipy.ndimage import median_filter, gaussian_filter1d

from common import City, city_arg
from store import Index
from lidar import Octree


def sample(city,depth,jobs):
    tree=Octree(city,city.bounds,depth)
    # Only retain LAS class 17. Disjoint cache names prevent reusing roof
    # returns as decks, even if a run is interrupted between nodes.
    cache=city.temp/"deck-nodes"
    cache.mkdir(exist_ok=True)
    def read(node):
        key,count=node
        path=cache/(key+".bin")
        if path.is_file():
            return path,0
        n,data=tree.read(key,count,decks=True)
        temp=path.with_suffix(".tmp")
        data[:,:3].tofile(temp)
        temp.replace(path)
        return path,n
    total=0
    start=time.monotonic()
    with ThreadPoolExecutor(jobs) as pool:
        plan=tree.plan(pool)
        print(f'{city.id}, grid {tree.spacing:.1f} m, {len(plan)} files',flush=True)
        for i,(path,size) in enumerate(pool.map(read,plan),1):
            total+=size
            if i%200==0 or i==len(plan):
                print(f'{i}/{len(plan)} {total/1e6:.1f} MB {time.monotonic()-start:.1f}s',flush=True)
    data=np.concatenate([np.fromfile(cache/(key+'.bin'),dtype='<i4').reshape(-1,3) for key,_ in plan])
    path=city.temp/f'deck-samples-{depth}.npy'
    np.save(path,data)
    print(f'{len(data):,} returns',flush=True)
    return data


def relief(path):
    """Match the two planar triangles per cell in src/terrain.ts."""
    from relief import read_grid, plane
    step,x,y,grid,scale,cells=read_grid(path)
    h,w=grid.shape
    def level(xy):
        u,v=np.clip((xy-[x,y])/step,[0,0],[w-1,h-1]).T
        i,j=np.minimum(w-2,u.astype(int)),np.minimum(h-2,v.astype(int))
        a,b=u-i,v-j
        heights=plane(grid,u,v)
        if cells:
            for key in set(zip(i,j)) & cells.keys():
                k=(i==key[0]) & (j==key[1])
                heights[k]+=plane(cells[key],a[k]*scale,b[k]*scale)
        return heights
    return level


def profile(samples,distance):
    """Smooth isolated survey echoes. Don't invent unsupported long spans."""
    obs=np.flatnonzero(np.isfinite(samples))
    if len(obs)<2:return
    knots=np.r_[0,distance[obs],distance[-1]]
    if np.diff(knots).max()>73 or len(obs)<len(samples)*.47:return
    filled=np.interp(distance,distance[obs],samples[obs])
    trend=median_filter(filled,5,mode='nearest')
    good=obs[np.abs(samples[obs]-trend[obs])<1.94]
    if len(good)<2 or np.diff(np.r_[0,distance[good],distance[-1]]).max()>73:return
    raw=np.interp(distance,distance[good],samples[good])
    return gaussian_filter1d(raw,.86,mode="nearest")


def solve(pieces):
    """Maximum slope envelope over a network, including forks.

    A connected road node must have identical clearance on all incoming
    segments. At an unconnected end, gradually meet the ground surface.
    """
    links=defaultdict(list)
    output={}
    ends=defaultdict(list)
    h=[]
    for way,(g,xy,dist,raw) in pieces.items():
        first=len(h)
        h.extend(np.maximum(0,raw))
        last=len(h)-1
        output[way]=(dist,slice(first,last+1))
        for a,b in [(first,xy[0]),(last,xy[-1])]:
            ends[tuple(np.rint(b*10).astype(int))].append(a)
        for i,length in enumerate(np.diff(dist)):
            x=first+i
            gain=length*.128
            links[x].append((x+1,gain))
            links[x+1].append((x,gain))
    for end in ends.values():
        if len(end)==1:
            h[end[0]]=0.
        else:
            level=float(np.median([h[i] for i in end]))
            for i in end:
                h[i]=level
                for j in end:
                    if i!=j:links[i].append((j,0.))
    todo=list(zip(h,range(len(h))))
    heapify(todo)
    while todo:
        z,i=heappop(todo)
        if z>h[i]:continue
        for j,rise in links[i]:
            val=z+rise
            if h[j]>val:
                h[j]=val
                heappush(todo,(val,j))
    return {way:(dist,np.array(h[idx])) for way,(dist,idx) in output.items()}


def fit(city,data):
    p=data.astype('float64')*.01
    p=p[(p[:,2]>-1)&(p[:,2]<400)]
    tree=cKDTree(p[:,:2])
    level=relief(city.out/'terrain.bkh')
    pieces={}
    attempted=0
    matches=0
    query="""SELECT data,shape FROM features WHERE kind='road' AND json_extract(data,'$[5]')=1"""
    for props,blob in Index(city,'streets').cx.execute(query):
        hw,width,lanes,name,foot,bridge,layer,way,one=json.loads(props)
        g=sh.from_wkb(blob)
        if g.length<.5:continue
        attempted+=1
        dist=np.linspace(0,g.length,1+max(2,math.ceil(g.length/11.5)))
        xy=sh.get_coordinates(sh.line_interpolate_point(g,dist))
        near=tree.query_ball_point(xy,min(12.3,max(7.51,width*.45+3.6)))
        raw=np.array([np.median(p[r,2]) if r else np.nan for r in near])
        z=profile(raw,dist)
        if z is None:continue
        height=z-level(xy)-.18
        if np.max(height)<.63 or np.min(height)<-5 or np.max(height)>124:continue
        if np.mean(np.abs(np.diff(z))>np.diff(dist)*.36+.26)>.22:continue
        pieces[way]=(g,xy,dist,height)
        matches+=sum(np.isfinite(raw))
    out={}
    length=0.
    for way,(dist,h) in solve(pieces).items():
        if h.max()<.43:continue
        # Decimetres, equally spaced along the source way. Keep end values
        # even at the lowest zoom to make independently clipped tiles meet.
        out[str(way)]=np.rint(h*10).astype(int).tolist()
        length+=float(dist[-1])
    stats=dict(ways_considered=attempted,ways_fitted=len(out),length_m=round(length),
               sampled_positions=int(matches),deck_returns=len(data))
    (city.temp/'decks.json').write_text(json.dumps(out,separators=(',',':')))
    (city.temp/'deck_stats.json').write_text(json.dumps(stats))
    print(city.id,stats,flush=True)


def main():
    parser=city_arg(__doc__)
    parser.add_argument('--jobs',type=int,default=6)
    parser.add_argument('--depth',type=int)
    args=parser.parse_args()
    city=City(args.city)
    if city.key=='nyc':
        from coastal import sample as coastal
        path=city.temp/'coastal-samples.npy'
        data=np.load(path) if path.exists() else coastal(city,args.jobs)
    else:
        depth=args.depth or (city.config['lidar']['depth']-2)
        path=city.temp/f'deck-samples-{depth}.npy'
        data=np.load(path) if path.exists() else sample(city,depth,args.jobs)
    fit(city,data)


if __name__=='__main__':main()
