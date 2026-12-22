"""Compile the always-resident city overview.

Get three scales of information into the first render. Draw shorelines,
big parks and the road skeleton, use real street loops to aggregate the
low roofs they enclose, and reserve individual silhouettes for tall towers.
No imagery, tile downloads or synthetic street grid.
"""
from collections import defaultdict
import gzip
import math
import struct

import numpy as np
import shapely as sh

from common import City, city_arg
from store import Index, lines, polygons

# These envelopes affect only the density of the first, temporary view.
def centers(city):
    return [city.xy(*p) for p in city.config.get('overviewCenters',[city.config['center']])]


def grid(city,x,y):
    return np.minimum.reduce([np.maximum(abs(x-a)*1.16,abs(y-b)) for a,b in centers(city)])


def paths(ring):
    return [(round(x*.25),round(y*.25)) for x,y in ring.coords]


class Packet:
    def __init__(self):
        self.ops=bytearray()
        self.count=0

    def shape(self,kind,value,lines):
        rings=[]
        for loop in lines:
            points=[]
            for pair in loop:
                if not points or points[-1]!=pair:
                    points.append(pair)
            if kind!=19 and len(points)>1 and points[0]==points[-1]:
                points.pop()
            if len(set(points))<(2 if kind==19 else 3):
                if not rings:return
                continue
            raw=np.asarray(points,dtype='<i2')
            # A small delta is much more common than a small coordinate.
            raw[1:] -= raw[:-1]
            rings.append(struct.pack("<H",len(raw))+raw.tobytes())
        if not rings:return
        self.ops+=struct.pack('<BBH',kind,value,len(rings))+b''.join(rings)
        self.count+=1

    def poly(self,kind,poly,value=0,tolerance=21,minimum=6000):
        for part in polygons(poly.simplify(tolerance,preserve_topology=False)):
            if part.area<minimum:continue
            self.shape(kind,value,[paths(part.exterior), *(
                paths(h) for h in part.interiors if sh.Polygon(h).area>=minimum)])


def landscape(city,db):
    from streets import Shoreline
    shoreline = Shoreline(db)
    land=Packet()
    for layer,material,area in [('wood',4,78000),('park',3,41000),('sea',1,10000),('water',31,17000)]:
        for _,props,p in db.nearby(city.bounds,[layer]):
            if layer in ('wood','park'):
                p = shoreline.ground(p)
            if p.area<6200:continue
            d=grid(city,*p.representative_point().coords[0])
            local=d<3700
            if not local and p.area<area:continue
            tol=14 if layer=='sea' else 8 if local else 27
            if layer=='water' and local:tol=5
            land.poly(material,p,tolerance=tol,minimum=2800 if local else area)
        print(layer,land.count,len(gzip.compress(land.ops,3)),flush=True)
    return land


def skeleton(city,db):
    transport=Packet()
    sections=defaultdict(list)
    blocks=[]
    for kind,t,g in db.nearby(city.bounds,['road']):
        role,w,lanes,name,foot,bridge,_,_,_=t
        if role not in ('motorway','trunk','secondary','primary','tertiary','residential','unclassified'):continue
        if g.length<1:continue
        x,y=g.coords[0]
        d=grid(city,x,y)
        local=d<2690
        if local and not bridge and role not in ('motorway','trunk'):
            blocks.append(g)
        if role in ('motorway','trunk') and (d<5100 or role=='motorway'):
            width=21 if role=='motorway' else 11
        elif local:
            width=15 if role in ('primary','secondary') else 10
        elif d<5350 and role in ('primary','secondary') and w>11 or role=='primary' and w>=15:
            width=17
        else:continue
        if not name and role=='trunk':continue
        sections[(width,name)].append(g)
    for (width,_),segments in sections.items():
        for line in lines(sh.line_merge(sh.MultiLineString(segments))):
            if line.length>=max(36,width*3.5):
                transport.shape(19,width,[paths(line.simplify(9))])
    gridlines=sh.set_precision(sh.multilinestrings(blocks),1)
    loops=sh.get_parts(sh.polygonize(sh.get_parts(sh.node(gridlines))))
    areas=sh.area(loops)
    regions=loops[(areas>=3800)&(areas<129500)]
    print("streets",transport.count,len(gzip.compress(transport.ops,3)),"lots",len(regions),flush=True)
    return transport,regions


def buildings(city,regions):
    surveys = [Index(city,'survey')]
    if "hudson" in city.config.get("surveys", []):
        import hudson
        surveys.append(hudson.opened(city))
    occupied=sh.STRtree(regions)
    low=Packet()
    tall=[]
    data=np.zeros((len(regions),3))
    query="""SELECT (west+east)*.5,(north+south)*.5,json_extract(data,'$[1]'),id
             FROM boxes JOIN features USING(id) WHERE kind='building'"""
    for layer,db in enumerate(surveys):
        cursor=db.cx.execute(query)
        while rows:=cursor.fetchmany(50000):
            x,y,h,i=np.asarray(rows,dtype=float).T
            active=(grid(city,x,y)<3100)&(h>3.9)&(h<66)
            a,b=occupied.query(sh.points(x[active],y[active]),predicate='within')
            weights=h[active][a]
            data[:,0]+=np.bincount(b,minlength=len(data))
            data[:,1]+=np.bincount(b,weights=weights,minlength=len(data))
            np.maximum.at(data[:,2],b,weights)
            tall.extend((layer,int(key)) for key in i[h>=66])
    for p,(count,total,peak) in zip(regions,data):
        if count<1:continue
        height=max(5,round(.24*peak+.76*total/count))
        for piece in polygons(p.buffer(-10.4,join_style=2)):
            low.poly(32,piece,height,5.8,1500)
    towers=bytearray()
    seen=set()
    for layer,i in sorted(tall):
        db=surveys[layer]
        wkb,height=db.cx.execute("SELECT shape,json_extract(data,'$[1]') FROM features WHERE id=?",(i,)).fetchone()
        p=sh.from_wkb(wkb)
        if p.area<72 or p.area>14000:continue
        rect=p.minimum_rotated_rectangle
        if rect.geom_type!='Polygon':continue
        a,b,c,d,_=rect.exterior.coords
        x,y=rect.centroid.coords[0]
        x,y=round(x/2),round(y/2)
        if (x,y) in seen:continue
        seen.add((x,y))
        ratio=math.sqrt(p.area/rect.area)
        angle=math.atan2(b[1]-a[1],b[0]-a[0])%math.pi
        pro=lambda a,b:max(2,min(96,round(math.dist(a,b)*.49*ratio)))
        towers+=struct.pack('<hhBBBB',x,y,min(255,round(height*.5)),pro(a,b),pro(b,c),round(angle*255/math.pi))
    print('roof groups',low.count,len(gzip.compress(low.ops)),'tall buildings',len(seen),len(gzip.compress(towers)),flush=True)
    return low,towers


def build(city):
    streets=Index(city,'streets')
    land=landscape(city,streets)
    paths,regions=skeleton(city,streets)
    blocks,towers=buildings(city,regions)
    raw=struct.pack('<4sIII',b'BA01',land.count+paths.count,blocks.count,len(towers)//8)
    data=gzip.compress(raw+land.ops+paths.ops+blocks.ops+towers,compresslevel=9,mtime=0)
    (city.out/'overview.bka').write_bytes(data)
    print(f'{city.id} {len(data):,} bytes')


if __name__=='__main__':
    build(City(city_arg(__doc__).parse_args().city))
