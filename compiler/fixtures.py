"""NYC street islands and optional rooftop details.

A tank inspection identifies only a building. Look independently for a compact
round crown in the 3D survey. Never use the inspection address as a tank point.
"""
from collections import defaultdict, Counter
from concurrent.futures import ProcessPoolExecutor
import csv
import json
import math

import numpy as np
import shapely as sh

import buildings
from common import RAW, City, city_arg
from store import Index, polygons, project
from tile import SIZE


def records(pattern):
    csv.field_size_limit(80_000_000)
    for path in sorted(RAW.glob(pattern)):
        with path.open(encoding='utf-8-sig') as f:
            yield from csv.DictReader(f)


def roofs(shapes):
    layers=[]
    for face in shapes:
        if len(face[0])<3:continue
        outline=sh.Polygon([p[:2] for p in face[0]],[[p[:2] for p in loop] for loop in face[1:] if len(loop)>=3])
        if not outline.is_valid:outline=outline.buffer(0)
        if outline.area<.5:continue
        zs=[p[2] for p in face[0]]
        layers.append((float(np.mean(zs)),outline,max(zs)-min(zs)))
    return sorted(layers,key=lambda a:-a[0])


def roof_level(layers, center, default):
    for z,footprint,tilt in layers:
        if footprint.covers(center):
            return z if tilt<.92 else 0
    return default if not layers else 0


def vent(outline, layers, center, height):
    p=outline.centroid
    z=roof_level(layers,p,height)
    if z<2:return
    rect=outline.minimum_rotated_rectangle
    if rect.geom_type!='Polygon':return
    a,b,c=list(rect.exterior.coords)[:3]
    width,depth=math.dist(a,b),math.dist(b,c)
    angle=math.atan2(b[1]-a[1],b[0]-a[0])
    if min(width,depth)<.59 or max(width,depth)>24 or outline.area<.65*rect.area:
        return
    if depth>width:
        width,depth=depth,width
        angle+=math.pi/2
    # The survey footprint measures the fan enclosure, not the fan height.
    lift=min(2.75,.59+depth*.31)
    yield ('fan',[0,*center,z,width,depth,lift,angle],p)


def measured_tanks(layers, center, height):
    # A small cylinder can already be part of the roof in CityGML.
    # Wrap that volume instead of adding a second tank above it.
    for z,shape,tilt in layers:
        if tilt>.85 or z<height+1.85 or not 6.7<shape.area<39:
            continue
        compact=4*math.pi*shape.area/shape.length**2
        if compact<.851:continue
        c=shape.centroid
        r=math.sqrt(shape.area/math.pi)
        around=c.buffer(r+.91)
        shelf=max((base for base,path,_ in layers if base<z-1.8 and path.intersects(around)),
                  default=height)
        if 2.23<=z-shelf<=13.5:
            yield ('survey tank',[2,*center,shelf,r*2.16,r*2.16,z-shelf+.38,0],c)


def inferred_tanks(layers, center, height, cells, ground):
    """Require an isolated, compact top above a broad flat roof.

    The candidate position and diameter come from local return clusters.
    Support shape, wood, hoops and cap are illustrative.
    """
    from scipy import ndimage
    if len(cells)<55:return
    xy=cells[:,:2]
    x0,y0=xy.min(axis=0)
    # Calibrate the scan's base height against surrounding roof terraces.
    observed=cells[:,2]-ground
    expected=np.full(len(cells),height)
    if layers:
        for z,footprint,_ in reversed(layers):
            expected[sh.contains_xy(footprint,*xy.T)]=z
    dz=observed-expected
    good=dz[np.abs(dz)<2.7]
    if len(good)<max(25,.18*len(cells)):return
    diff=dz-np.median(good)
    select=(diff>3.1)&(diff<13.5)
    if select.sum()<8:return
    # Connected components on a sub-metre grid linking neighbouring returns.
    ix,iy=np.rint((xy[select]-[x0,y0])/.84).astype(int).T
    shape=(int(iy.max())+1,int(ix.max())+1)
    if shape[0]*shape[1]>480000:return
    pixels=np.zeros(shape,dtype=bool)
    pixels[iy,ix]=True
    marks,count=ndimage.label(ndimage.maximum_filter(pixels,size=3))
    ids=marks[iy,ix]
    for i in range(1,count+1):
        keep=np.flatnonzero(select)[ids==i]
        if not 8<=len(keep)<=130:continue
        cluster=sh.MultiPoint(xy[keep]).convex_hull
        if not 4.6<cluster.area<34 or 4*math.pi*cluster.area/cluster.length**2<.676:continue
        a,b,c=list(cluster.minimum_rotated_rectangle.exterior.coords)[:3]
        u,v=sorted([math.dist(a,b),math.dist(b,c)])
        if not 2.07<u<=v<6.7 or v>1.36*u:continue
        top=np.percentile(diff[keep],90)
        span=np.percentile(diff[keep],85)-np.percentile(diff[keep],22)
        if not 4.4<top<13.3 or span>2.18:continue
        p=cluster.centroid
        z=roof_level(layers,p,height)
        if z<14 or z<height-5.6 or abs(z-np.median(expected[keep]))>1:continue
        d=min(6.4,max(3.26,(u+v)*.5+.38))
        yield ('estimated tank',[1,*center,z,d,d,top,0],p)


def packed_roofs(building):
    """Mirror the detail tile's 1/16 m positions and 10 cm elevations."""
    layers=[]
    for z,rings in buildings.sections(3,building):
        if z<=0:continue
        loops=[[(round(p[0]*16)/16,round(p[1]*16)/16) for p in ring] for ring in rings if len(ring)>2]
        if not loops:continue
        surface=sh.Polygon(loops[0],loops[1:])
        if not surface.is_valid:surface=surface.buffer(0)
        if surface.area>.25:
            layers.append((round(z*10)/10,surface,0))
    return sorted(layers,key=lambda a:-a[0])


def placed(features, buildings):
    """Reconcile with changes to the roof between survey and packaging."""
    by_center={tuple(b[1]):b for b in buildings}
    levels={}
    for kind,attrs,point in features:
        if kind in ('mark','island','grass'):
            yield kind,attrs,point
            continue
        center=tuple(attrs[1:3])
        building=by_center.get(center)
        if building is None:continue
        if center not in levels:levels[center]=packed_roofs(building)
        anchor=sh.Point(round(attrs[8]*16)/16,round(attrs[9]*16)/16)
        z=roof_level(levels[center],anchor,0)
        if z<=0:continue
        if attrs[0]==2:
            if abs(z-(attrs[3]+attrs[6]-.38))>.12:continue
            attrs[6]=z-attrs[3]+.38
        else:
            if attrs[0] and abs(z-attrs[3])>1.15:continue
            attrs[3]=z
        yield kind,attrs,point


def process(task):
    city_id,i,j,records,laser=task
    city=City(city_id)
    fixtures=[]
    jobs=[]
    for (bin,h,year,_,_,faces),blob,devices,tanks in records:
        if h<1.8 or year>2022:continue
        poly=sh.from_wkb(blob)
        if not poly.is_valid:poly=poly.buffer(0)
        if poly.is_empty or poly.geom_type!='Polygon':continue
        center=poly.centroid.coords[0]
        layers=roofs(faces)
        vents=[]
        for form in devices:
            if poly.covers(form.centroid):
                vents.extend(vent(form,layers,center,h))
        fixtures.extend(vents)
        if not tanks:continue
        existing=list(measured_tanks(layers,center,h))
        if existing:
            fixtures.extend(existing[:tanks])
        elif laser and year<2014 and 15<=h<150:
            jobs.append((poly,center,h,layers,tanks,vents))
    if jobs:
        from samples import Cloud
        path=city.temp/f'lidar/{i}_{j}.bin'
        cloud=Cloud(np.fromfile(path,dtype='<i4').reshape(-1,4),i*SIZE[1],j*SIZE[1])
        if cloud.ground():
            for job,pts in zip(jobs,cloud.group([q[0] for q in jobs])):
                poly,center,h,layers,tanks,vents=job
                u,v=int((center[0]-cloud.x)/4),int((center[1]-cloud.y)/4)
                if cloud.distance[v,u]>60:continue
                ground=cloud.level[v,u]
                candidates=inferred_tanks(layers,center,h,pts,ground)
                for tank in candidates:
                    if poly.boundary.distance(tank[2])<1.6:continue
                    if any(tank[2].distance(fan[2])<fan[1][4]*.5+1.8 for fan in vents):
                        continue
                    fixtures.append(tank)
                    tanks-=1
                    if not tanks:break
    return fixtures


def build(city, jobs=4, laser=False):
    fans=defaultdict(list)
    for row in records('nyc-cooling-*.csv'):
        if row['bin']=='0' or not row['the_geom']:continue
        for p in polygons(project(city,sh.from_wkt(row['the_geom']))):
            if p.area>1:fans[row['bin']].append(p)
    tanks=Counter(r['bin'] for r in records('nyc-tanks-*.csv') if not r['bin'].endswith('000000'))
    wanted=set(tanks)|set(fans)
    survey=Index(city,'survey')
    groups=defaultdict(list)
    for raw,geom in survey.cx.execute("SELECT data,shape FROM features WHERE kind='building'"):
        # BIN leads both the old string and the new [BIN, DOITT ID, lot] key.
        bin=raw.split('"',2)[1]
        if bin not in wanted:continue
        props=json.loads(raw)
        center=sh.from_wkb(geom).centroid
        if not city.contains(center.x,center.y):continue
        k=(math.floor(center.x/SIZE[1]),math.floor(center.y/SIZE[1]))
        groups[k].append((props,geom,fans.get(bin,[]),min(4,tanks[bin])))
    survey.close()
    db=Index(city,'fixtures',write=True)
    for row in records('nyc-medians-*.csv'):
        if not row['the_geom']:continue
        code=int(float(row['sub_code'] or 0))
        for p in polygons(project(city,sh.from_wkt(row['the_geom']))):
            if p.area>1.7:
                tag='island' if code in (360020,360080) else 'grass' if code==360050 else 'mark'
                db.add(tag,p.simplify(.12),[])
    with ProcessPoolExecutor(jobs) as pool:
        work=[(city.id,i,j,r,laser) for (i,j),r in sorted(groups.items())]
        for rows in pool.map(process,work):
            for kind,attrs,point in rows:
                # Select the same tile and same lidar estimate as the building,
                # even when a wide rooftop straddles a district boundary.
                db.add(kind,sh.Point(*attrs[1:3]),[*attrs,point.x,point.y])
    db.close()


if __name__=='__main__':
    p=city_arg(__doc__)
    p.add_argument('--jobs',type=int,default=4)
    p.add_argument('--with-lidar',action='store_true')
    args=p.parse_args()
    c=City(args.city)
    if c.key!='nyc':p.error('This survey is specific to New York.')
    build(c,args.jobs,args.with_lidar)
