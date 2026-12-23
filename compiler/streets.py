"""Build an east/north index from unrestricted public-sector map releases."""
import math
import re
from collections import defaultdict

import numpy as np
import pyogrio
import shapely as sh

from common import City, RAW, FOOT, city_arg
from store import Index, lines, polygons, project
from survey import rows
from sources import COUNTIES, tiger

ROAD = {"motorway": 13, "trunk": 13, "primary": 14, "secondary": 12, "tertiary": 11,
        "residential": 9, "unclassified": 9, "living_street": 6, "service": 4,
        "busway": 7, "track": 3, "pedestrian": 5, "footway": 2.3, "path": 2.2,
        "cycleway": 2.5, "steps": 2, "bridleway": 3}
MAJOR = {"motorway", "trunk", "primary", "secondary", "tertiary"}
WALK = {"footway", "path", "pedestrian", "steps", "bridleway"}


class Shoreline:
    """Park property lines can extend far into a navigable channel.
    Intersect against the same hydrography before every level of detail.
    Keep mapped pier decks, including the gardens built on them.
    """
    def __init__(self, db):
        water, decks = [], []
        for kind, _, p in db.nearby(db.city.bounds, ("sea", "pier")):
            (water if kind == "sea" else decks).append(p)
        self.water = sh.STRtree(water)
        self.decks = sh.STRtree(decks)

    def ground(self, p):
        ids = self.water.query(p, predicate="intersects")
        if not len(ids):
            return p
        tide = sh.union_all(self.water.geometries[ids])
        piers = self.decks.query(p, predicate="intersects")
        if len(piers):
            tide = tide.difference(sh.union_all(self.decks.geometries[piers]))
        return (p if p.is_valid else p.buffer(0)).difference(tide)


def num(s, fallback=0):
    if not s:
        return fallback
    try:
        return float(s)
    except (ValueError, TypeError):
        return fallback


def title(name):
    if name and name.isupper():
        name = name.title()
        name = re.sub(r"(\d)(St|Nd|Rd|Th)\b", lambda m: m.group().lower(), name)
        name = re.sub(r"\b(Fdr|Nyc|Jfk|Lirr|Mit|Us|Ny|Un|Ne|Sw|Nw|Se)\b",
                      lambda m:m.group().upper(),name)
        name = re.sub(r"\b(Of|The|At)\b", lambda m:m.group().lower(),name)
        name = name[0].upper()+name[1:]
    return name or ""


def shape_file(city,path,fields,bounds=None,transform=None):
    """Read just the columns and neighbourhood of interest. pyogrio returns
    arrays, so both reprojections can operate on the full coordinate buffer.
    """
    if bounds is None:
        a,b,c,d=city.bounds
        bounds=(*city.ll(a-160,b-160),*city.ll(c+160,d+160))
    meta,_,raw,columns=pyogrio.raw.read(RAW/path,columns=fields,bbox=bounds)
    geoms=sh.force_2d(sh.from_wkb(raw,on_invalid='ignore'))
    if transform:
        geoms=sh.transform(geoms,transform,interleaved=False)
    geoms=project(city,geoms)
    cols=[c.tolist() for c in columns]
    for geom,*record in zip(geoms,*cols):
        if geom is not None and not geom.is_empty:
            yield geom,dict(zip(meta['fields'],record))


def records(city,layer):
    for row in rows(f"{city.key}-{layer}-???.csv"):
        value = next(iter(row.values()))
        if value:
            yield project(city,sh.force_2d(sh.from_wkt(value))),row


def parts(geom):
    for poly in polygons(geom):
        for p in polygons(poly if poly.is_valid else poly.buffer(0)):
            if p.area>1:
                yield p


def area(db,kind,geom,name='',feature='',identifier=0,tol=.17):
    for poly in parts(geom):
        db.add(kind,poly.simplify(tol) if tol else poly,[title(name),feature,identifier])


def road(db,line,kind,way,name='',width=0,lanes=0,bridge=False,level=0,one='no',foot=''):
    """One shared record layout for the cartography and deck passes."""
    if line.length < .24 or line.is_empty:
        return
    if width<=0:width=ROAD[kind]
    width=min(38,max(1.,width))
    db.add('road',line.simplify(.075),[kind,round(width,2),min(10,lanes),title(name),foot,
                                      int(bridge),str(level),int(way),one])


def land(city):
    if city.id=='austin':
        # Inland survey. Lakes and the Colorado River follow local terrain.
        return sh.box(*city.bounds)
    if city.key=='bos':
        coast=[p for p,_ in shape_file(city,'bos-land.geojson',[])]
    else:
        coast=[p for p,_ in records(city,'boro' if city.key=='nyc' else 'land')]
    landmass=sh.union_all([p for geom in coast for p in parts(geom)])
    return landmass.intersection(sh.box(*city.bounds)).simplify(.32)


def ocean(db,coast):
    """Join county water across administrative seams. Local boundaries
    carry more shoreline detail, particularly at piers. Keep tidal water
    at sea level and inland water draped over the terrain.
    """
    city=db.city
    a,b,c,d=city.bounds
    frame=sh.box(a-10,b-10,c+10,d+10)
    coverage=coast.buffer(17,quad_segs=2)
    sh.prepare(coverage)
    locations=[]
    for code in COUNTIES[city.key].split():
        for geom,r in shape_file(city,tiger(code,'areawater')[1],['FULLNAME','MTFCC']):
            name=r['FULLNAME'] or ''
            kind=r['MTFCC']
            if kind in ('H2030','H2040') or (kind=='H3010' and geom.area<150000):
                if not coverage.contains(geom.representative_point()):
                    area(db,'water',geom,name,tol=.3)
                continue
            for p in parts(geom):
                if frame.intersects(p):
                    locations.append(p.intersection(frame))
    # Keep the Charles and Harlem rivers continuous from shore to shore.
    joined=sh.union_all(locations)
    joined=joined.simplify(.42).buffer(.64,quad_segs=1).buffer(-.64,quad_segs=1)
    # Surveyed land supersedes cartographic approximations near the coast.
    water=joined.difference(coast)
    if city.key=='nyc':
        # Borough outlines include some piers and revetments as land.
        # The hydrographic survey follows the water directly underneath.
        tidal=[p for g,r in records(city,'water')
               if r['feat_code'] in ('2620','2660') and g.area>250000
               for p in parts(g)]
        water=water.union(sh.union_all(tidal).intersection(frame).simplify(.28))
    for p in parts(water):
        if p.area<16:continue
        # Keep large rings manageable. Split on 4096m tile boundaries.
        w,s,e,n=p.bounds
        for x in range(math.floor(w/4096),math.ceil(e/4096)):
            for y in range(math.floor(s/4096),math.ceil(n/4096)):
                clip=sh.box(4096*x,4096*y,4096*(x+1),4096*(y+1))
                for section in parts(p.intersection(clip)):
                    db.add('sea',section,[])


TIGER_ROADS={'S1100':'motorway','S1200':'primary','S1400':'residential','S1500':'track',
             'S1630':'trunk','S1640':'service','S1710':'footway','S1720':'steps',
             'S1730':'service','S1740':'service','S1750':'service','S1780':'service',
             'S1820':'cycleway','S1830':'bridleway'}


def surroundings(db,coast):
    city=db.city
    # Use the county compilation for neighbouring towns. Test each segment
    # against local coverage, keeping mapped approaches to river crossings.
    interior=coast.buffer(-2,quad_segs=2)
    sh.prepare(interior)
    known=set()
    for code in COUNTIES[city.key].split():
        if city.key=='nyc' and code in ('36005','36047','36061','36081','36085'):continue
        if city.key=='sf' and code=='06075':continue
        for geom,r in shape_file(city,tiger(code,'edges')[1],['TLID','MTFCC','FULLNAME']):
            f=r['MTFCC']
            way=int(r['TLID'])
            if way in known or (f not in TIGER_ROADS and f!='R1011'):continue
            name=r['FULLNAME'] or ''
            if 'tunnel' in name.lower() or 'Tunl' in name:continue
            if interior.contains(geom.interpolate(.5,normalized=True)):continue
            known.add(way)
            for segment in lines(geom):
                if f=='R1011':
                    db.add('rail',segment,['no','0'])
                else:
                    kind=TIGER_ROADS[f]
                    road(db,segment,kind,way if way<4000000000 else way%4000000000,name,
                         5.9 if f in ('S1630','S1640') else 0,3 if f=='S1100' else 0,
                         'Brg' in name or 'Bridge' in name)
    for code in sorted({f[:2] for f in COUNTIES[city.key].split()}):
        for geom,r in shape_file(city,tiger(code,'arealm')[1],['MTFCC','FULLNAME']):
            if r['MTFCC'] not in ('K2180','K2184','K2188','K2582','K2561','K2457'):continue
            if (interior.intersects(geom.representative_point()) or
                    interior.intersects(geom) and interior.intersection(geom).area>geom.area*.25):
                continue
            area(db,'park',geom,r['FULLNAME'] or '',tol=.42)


def junctions(db,ends,signals):
    """Approximate pedestrian stripes using approach widths. pack.py clips
    each stripe to a measured roadbed and places signals on the sidewalk.
    """
    lights=sh.STRtree(signals)
    for i,(xy,legs) in enumerate(ends.items()):
        if len(legs)<3 or len(legs)>7:
            continue
        cross=sh.Point(*xy)
        widths=sorted(e[1] for e in legs)
        if widths[-1] < 7:continue
        if not lights.query(cross,predicate='dwithin',distance=22).size:
            db.add('object',cross,['traffic_signals' if widths[-1]>12.05 else 'crossing','','',i])
        for p,width in legs:
            if p.length<24:continue
            a,b=p.coords[0]
            q=p.interpolate(min(15,p.length*.46))
            angle=math.atan2(q.y-b,q.x-a)
            other=[w for g,w in legs if g is not p]
            offset=max(other)*.5+3.12
            if p.length < offset*2+3:continue
            u,v=p.interpolate(offset).coords[0]
            r=width*.55+.75
            stripe=sh.LineString([(u-s*r*math.sin(angle),v+s*r*math.cos(angle)) for s in (-1,1)])
            road(db,stripe,'footway',0,'',3.5,foot='crossing')


def new_york(db):
    city=db.city
    for geom,row in records(city,'park'):
        if row['retired']=='true':continue
        kind=row['typecategory']
        space='wood' if kind=='Nature Area' else 'park'
        area(db,space,geom,row['signname'],kind,row['gispropnum'])
    for layer,key in [('green','lawn'),('play','play'),('fields','court'),('plaza','plaza'),('pool','pool')]:
        for geom,row in records(city,layer):
            if row.get('retired')=='true':continue
            area(db,key,geom,feature='soccer' if key=='court' else '')
    for geom,row in records(city,'pier'):
        if row['feat_code']=='2820':continue
        area(db,'pier',geom)
    for geom,row in records(city,'water'):
        k=row['feat_code']
        if k in ('2620','2660') and geom.area>250000:continue
        if k=='2640':
            area(db,'lawn',geom)
        elif k=='2650':
            area(db,'beach',geom)
        else:
            area(db,'water',geom,row['name'] or ('Pond' if k in ('2600','2610') else ''))
    # The survey includes yard tracks below the completed platforms east
    # of 11th Avenue. Draw the open cut up to the face of the deck.
    decks=sh.union_all([sh.Polygon([city.xy(*p) for p in ring])
                        for ring in city.config.get('railDecks',[])])
    for geom,row in records(city,'rail'):
        code=row['feat_code']
        if code not in ('2400','2410','2420','2440'):continue
        if not decks.is_empty and geom.intersects(decks):
            geom=geom.difference(decks)
        for g in lines(geom):
            db.add('rail',g.simplify(.11),['yes' if code=='2410' else 'no','0'])
    signals=[]
    for layer,kind in [('seat','bench'),('signal','traffic_signals')]:
        for j,(geom,row) in enumerate(records(city,layer)):
            if geom.geom_type!='Point':continue
            if layer=='signal':signals.append(geom)
            db.add('object',geom,[kind,'','',j])
    # CSCL vertical group 13 is local grade. A lower value can also
    # describe a depressed open cut, so only type 4 denotes a tunnel.
    ends=defaultdict(list)
    paths=[]
    for geom,row in records(city,'centerline'):
        key=int(row['rw_type'])
        way=int(row['physicalid'])
        if key in (4,11,12,14) or row['status']!='2':continue
        name=row['stname_label'] or row['full_street_name']
        if name in ('DRIVEWAY','CONNECTOR','ALLEY','PEDESTRIAN PATH'):name=''
        ft=int(num(row['from_level_code'],13))
        to=int(num(row['to_level_code'],13))
        elevated=key==3 or max(ft,to)>13 and key in (1,2,6,9)
        width=FOOT*num(row['streetwidth'])
        lanes=int(num(row['number_travel_lanes']))
        direction={'FT':'yes','TF':'-1'}.get(row['trafdir'],'no')
        if key in (5,6,7) or row['trafdir']=='NV':
            if key==7:kind='steps'
            elif key==5:kind='pedestrian'
            else:kind='footway'
            lanes=0
            width=min(width or (5 if key==5 else 2.45),6)
        elif key in (8,10,13):
            kind='service'
            width=min(width or 4.3,7)
        elif key in (2,9):
            kind='motorway' if key==2 else 'trunk'
            width=min(24,max(5,lanes*3.45+1.16 if lanes else width or 6.1))
        else:
            if not width:width=lanes*3.06+3.1 if lanes else 8.72
            if width>27 and lanes<5:
                width=min(width,max(9.5,(lanes or 2)*3.85+3.81))
            if key==3:width=min(width,max(5.4,(lanes or 3)*3.39+2.03))
            kind=('primary' if width>17 or lanes>=4 else 'secondary' if width>12.1 or lanes>=3
                  else 'tertiary' if width>9.7 else 'residential')
        for j,g in enumerate(lines(geom)):
            road(db,g,kind,way*10+j,name,width,lanes,elevated,max(ft,to)-13,direction)
            if key==1 and not elevated and kind not in WALK and g.length>6:
                for line in (g,sh.reverse(g)):
                    a,b=line.coords[0]
                    ends[(round(a,1),round(b,1))].append((line,width))
            if kind in WALK:paths.append(g)
    junctions(db,ends,signals)
    mapped=sh.STRtree(paths)
    for layer in ('trail','bike'):
        for geom,row in records(city,layer):
            if layer=='bike' and (row['onoffst']!='OFF' or row['status']!='Current'):continue
            for g in lines(geom):
                if mapped.query(g.interpolate(.5,normalized=True),predicate='dwithin',distance=2.5).size:continue
                if layer=='bike':
                    road(db,g,'cycleway',0,'',2.8)
                else:
                    width=2.82 if row['width_ft']=='Over 8 feet' else 1.975
                    road(db,g,'path',0,'',width)


def massgis(db):
    """Public MassGIS roof and footprint polygons. The city survey wins at
    every overlap. State-plane coordinates are transformed in a single pass.
    """
    from pyproj import Transformer
    city=db.city
    a,b,c,d=city.bounds
    to=Transformer.from_crs(4326,26986,always_xy=True)
    back=Transformer.from_crs(26986,4326,always_xy=True)
    bounds=to.transform_bounds(*city.ll(a-180,b-180),*city.ll(c+180,d+180))
    for geom,row in shape_file(city,'structures_poly.zip',['STRUCT_ID','ARCHIVED','SOURCEDATA'],
                               bounds,back.transform):
        if row['ARCHIVED'] or row['SOURCEDATA']=='GOOGLE ORTHO':continue
        for p in parts(geom):
            if p.area>7:
                db.add('infill',p.simplify(.149),['','','','','','','','','',row['STRUCT_ID']])


def boston(db):
    city=db.city
    for geom,r in shape_file(city,'bos-park.geojson',['site_name','typelong','OBJECTID']):
        kind={'Malls, Squares & Plazas':'plaza','Urban Wilds':'wood',
              'Harborwalk':'plaza'}.get(r['typelong'],'park')
        if r['site_name'] in ('Boston Common','Public Garden','Copley Square'):kind='park'
        area(db,kind,geom,r['site_name'],'',r['OBJECTID'])
    for geom,r in shape_file(city,'bos-furniture.geojson',['OBJECTID','asset','asset_deta']):
        if r['asset']=='Ornamental Fountain':
            area(db,'fountain',geom.buffer(2.07,quad_segs=4))
        elif r['asset']=='Athletic Seating':
            db.add('object',geom,['bench','','',r['OBJECTID']])
    fields=['st_name','st_type','pre_dir','suf_dir','cfcc','oneway','segment_id','f_zlev','t_zlev']
    for geom,r in shape_file(city,'bos-centerline.geojson',fields):
        code=r['cfcc'] or ''
        h=max(r['f_zlev'] or 0,r['t_zlev'] or 0)
        name=' '.join(title(r[k])for k in ('pre_dir','st_name','st_type','suf_dir') if r[k])
        if not r['st_name']:name=''
        if h<0 or 'Tunnel' in name or 'Tunl' in name:continue
        one='yes' if r['oneway']=='FT' else 'no'
        group=code[:2]
        kind={'A1':'motorway','A2':'primary','A3':'secondary','A4':'residential',
              'A6':'trunk' if code=='A63' else 'service','A7':'service'}.get(group,'residential')
        if code in ('A72','A73'):kind='pedestrian' if code=='A73' else 'steps'
        if 'Alley' in name:kind='service'
        lanes={'motorway':3,'trunk':1,'primary':3,'secondary':2}.get(kind,0)
        width={'motorway':12.6,'trunk':6.4,'primary':14.3,'secondary':11.4}.get(kind,0)
        if one=='yes' and kind=='secondary':width=8.1
        for g in lines(geom):
            road(db,g,kind,r['segment_id'],name,width,lanes,h>0 or 'Bridge' in name or 'Brg' in name,h,one)
    massgis(db)


def san_francisco(db):
    city=db.city
    for geom,r in records(city,'park'):
        area(db,'park',geom,r['map_park_n'],'',r['gis_fd_pk'])
    for geom,r in records(city,'fields'):
        key=r['functional_area_type']
        k={'Planted Bed':'garden','Tennis Court':'court','Lawn':'lawn','Parking':'lot',
           'Childrens Play Area':'play','Baseball Diamond':'court','Athletic Field':'court',
           'Basketball Court':'court','Non-landscaped Greenspace':'lawn','Running Track':'track',
           'Path':'plaza','Hardscape Area':'plaza','Sidewalk':'walkbed','Beach':'beach',
           'Road':'curb','Picnic Area':'plaza','Stairway or Steps':'plaza'}.get(key)
        if k:area(db,k,geom,'',key.split(' ')[0].lower(),r['objectid'])
    for geom,r in records(city,'water'):
        area(db,'water',geom,r['body_name'] or 'Lake')
    for geom,r in records(city,'signal'):
        if geom.geom_type=='Point':
            db.add('object',geom,['traffic_signals','','',int(num(r['objectid']))])
    ends=defaultdict(list)
    for geom,r in records(city,'centerline'):
        if r['active']!='true' or r['layer'].startswith(('PAPER','PSEUDO')):continue
        kind={'1':'motorway','2':'trunk','3':'primary','4':'secondary','6':'service'}.get(
            r['classcode'],'residential')
        name=r['streetname']
        if r['layer']=='FREEWAYS':kind='motorway'
        if r['layer'] in ('STREETS_PEDESTRI','UPROW'):kind='steps' if 'STAIR' in name else 'footway'
        if 'TUNNEL' in name:continue
        bridge='BRIDGE' in name or kind=='motorway' or 'SKYWAY' in name
        one={'F':'yes','T':'-1'}.get(r['oneway'],'no')
        width={'motorway':14,'trunk':11,'primary':14.12,'secondary':12.76}.get(kind,ROAD[kind])
        lanes=3 if kind in ('motorway','primary') else 2 if kind in MAJOR else 0
        if one=='yes' and kind in ('trunk','primary','secondary'):width*=.841
        for g in lines(geom):
            road(db,g,kind,int(num(r['cnn'])),name,width,lanes,bridge,1 if bridge else 0,one)
            if kind not in WALK and not bridge and g.length>7:
                for line in (g,sh.reverse(g)):
                    x,y=line.coords[0]
                    ends[(round(x,1),round(y,1))].append((line,width))


def read(city):
    db=Index(city,'streets',write=True)
    coast=land(city)
    print(f'{city.id} · mapped land {coast.area/1e6:.2f} km²',flush=True)
    ocean(db,coast)
    print('Outside city limits',flush=True)
    surroundings(db,coast)
    print('City detail',flush=True)
    if city.key=='nyc':new_york(db)
    if city.key=='bos':boston(db)
    if city.key=='sf':san_francisco(db)
    db.close()


if __name__ == '__main__':
    read(City(city_arg(__doc__).parse_args().city))
