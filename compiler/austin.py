"""Index Austin's public data for pack.py, with a separate local catalog update.

See docs/data/austin.md for grants, reproducible selections and rebuild order.
"""
import argparse
import gzip
import json
import re

import shapely as sh
from shapely.geometry import shape

from austin_banks import RIVER, refine_river
from austin_inputs import DIR, fetch
from common import City, FOOT, OUTPUT, RAW, compact_json, place_links
from provenance import digest, register, require
from sources import tiger
from store import Index, lines, project
from streets import TIGER_ROADS, area, parts, road, shape_file

SURFACES = {
    'Airport Runway/Taxiway': 'lot', 'Recreation Court/Ball Field': 'court',
    'Unpaved Athletic Field': 'lawn', 'In Ground Pool': 'pool', 'Golf Course': 'lawn',
    'Trail': 'walkbed', 'Dock': 'pier', 'Courtyard': 'plaza', 'Sidewalk': 'walkbed',
    'Paved Parking': 'lot', 'Median > 10 Feet': 'island', 'Paved Road': 'curb',
}
PRIMARY = re.compile(r'\b(Congress Ave|Lamar Blvd|Guadalupe St|Lavaca St|Cesar Chavez St|'
                     r'Riverside Dr|Airport Blvd|Barton Springs Rd|Martin Luther King|'
                     r'Ben White Blvd|Burnet Rd|Lake Austin Blvd|Manor Rd|'
                     r'15th St|7th St|6th St|5th St|1st St|Dean Keeton St|Koenig Ln)\b', re.I)


def verify_inputs(city):
    for group in register(city.path).values():
        for filename, expected in group['sha256'].items():
            if filename.startswith('laser/'):
                # The banks and canopy stages check each sheet before use.
                continue
            path = RAW/filename
            require(path.is_file() and digest(path) == expected,
                    f'Input snapshot changed: {filename}. Review before updating the source register.')


def records(key):
    paths = sorted(DIR.glob(key+'-*.json.gz'))
    require(paths, 'Missing Austin '+key)
    seen = set()
    for f in paths:
        with gzip.open(f) as stream:
            data = json.load(stream)
        if isinstance(data,list):
            yield from data
            continue
        for row in data['features']:
            oid = row['properties']['OBJECTID']
            if oid not in seen and row.get('geometry'):
                seen.add(oid)
                yield row


def buildings(city):
    db = Index(city, 'survey', write=True)
    for r in records('buildings'):
        attrs = r['properties']
        h = (attrs['MAX_HEIGHT'] or 0) * FOOT
        for geom in parts(project(city, shape(r['geometry']))):
            if geom.area >= 5 and city.contains(*geom.centroid.coords[0]):
                db.add('building', geom.simplify(.10), [attrs['OBJECTID'],h,0,0,'',[]])
    db.close()


def trees(city):
    db = Index(city, 'trees', write=True)
    # Two public surveys use different shorelines. Preserve overhanging trees
    # along the bank, removing trunks well inside the water polygon.
    wet = sh.STRtree([p.buffer(-1.6, quad_segs=2)
                      for _, _, p in Index(city, 'streets').nearby(city.bounds, ['water'])
                      if p.area > 42])
    seen = set()
    for r in records('trees'):
        p = project(city, shape(r['geometry']))
        key = round(p.x),round(p.y)
        if key not in seen and not wet.query(p, predicate='within').size:
            db.add('tree',p,[float(r.get('diameter') or 0),r.get('species') or ''])
            seen.add(key)
    db.close()


def airport_lawns(airports, runways):
    # Only tint unpaved ground. Two large polygons at the same depth can
    # otherwise flicker across the apron where the terrain changes grade.
    if airports:
        paved = sh.union_all(runways, grid_size=.03).buffer(.32, quad_segs=2)
        for key, field in airports:
            yield key, field.difference(paved)


# The 2023 survey groups the circuit and the kart course with ball courts.
# The four main segments stop at the surveyed deck boundaries.
CIRCUIT = {453154, 514670, 532050, 553197, 736439}
CIRCUIT_DECKS = {524731, 695031, 579121, 689724, 681503}


def circuit_ground(surfaces):
    """Join only the pavement in the surveyed footprint. Estimates, in metres."""
    if not surfaces:
        return
    asphalt = sh.union_all(surfaces, grid_size=.03).buffer(.32).buffer(-.32).simplify(.18)
    for p in parts(asphalt):
        yield 'curb', p
        yield 'paint', p.buffer(-.61).difference(p.buffer(-1.00))
        # Fitted green infields and an illustrative verge. Leave service
        # courts inside the small rings unfilled.
        for ring in p.interiors:
            interior = sh.Polygon(ring)
            if interior.area > 10000:
                yield 'lawn', interior
    shoulder = sh.union_all([sh.Polygon(p.exterior) for p in parts(asphalt)])
    yield 'lawn', shoulder.buffer(15, quad_segs=3).difference(shoulder)


def ground(city):
    db = Index(city,'streets',write=True)
    # Inland hydrology, never the sea-level plane. Split long river reaches before tiling.
    frame = sh.box(*city.bounds)
    water = []
    for g, r in shape_file(city,tiger('48453','areawater')[1],['FULLNAME','HYDROID']):
        if r['HYDROID']==RIVER:
            g = refine_river(city,g)
        for part in parts(g):
            for piece in parts(part.intersection(frame)):
                water.append(piece)
                area(db,'water',piece,r['FULLNAME'] or '',identifier=r['HYDROID'],tol=.24)
    wet = sh.STRtree(water)
    for r in records('parks'):
        p = project(city,shape(r['the_geom'])).buffer(0).intersection(frame)
        if p.is_empty:
            continue
        hits=wet.query(p,predicate='intersects')
        if len(hits):
            p=p.difference(sh.union_all(wet.geometries[hits]))
        wooded = r['park_type'] in ('Greenbelt','Nature Preserve')
        area(db,'wood' if wooded else 'park',p,r['location_name'],identifier=r['objectid'],tol=.28)

    # Municipal park inventories omit state land and university grounds.
    airports = []
    for g,r in shape_file(city,tiger('48','arealm')[1],['MTFCC','AREAID']):
        if r['MTFCC'] == 'K2457':
            airports.append((r['AREAID'], g.intersection(frame)))
        elif r['MTFCC'] in ('K2165', 'K2540'):
            area(db,'lawn',g.intersection(frame),identifier=r['AREAID'],tol=.3)

    bridges=[]
    runways=[]
    circuit=[]
    for key in ['surfaces','paths']:
        for r in records(key):
            a=r['properties']
            feature = a['FEATURE']
            p=project(city,shape(r['geometry']))
            if feature=='Recreation Court/Ball Field' and a['OBJECTID'] in CIRCUIT:
                circuit.append(p)
                continue
            if feature=='Bridge':
                if a['OBJECTID'] in CIRCUIT_DECKS:
                    circuit.append(p)
                bridges.append(p)
                continue
            if feature == 'Airport Runway/Taxiway':
                runways.append(p)
            if feature in SURFACES:
                if feature=='In Ground Pool' and p.area<95:
                    continue
                area(db,SURFACES[feature],p,identifier=a['OBJECTID'],tol=.13)
    for kind, shape_part in circuit_ground(circuit):
        area(db,kind,shape_part,feature='circuit',tol=.06 if kind=='paint' else .18)
    for key, field in airport_lawns(airports, runways):
        area(db, 'lawn', field, identifier=key, tol=.18)
    decks=sh.STRtree(bridges)
    for g,r in shape_file(city,tiger('48453','edges')[1],['MTFCC','FULLNAME','TLID','DECKEDROAD']):
        code=r['MTFCC']
        name=r['FULLNAME'] or ''
        if code!='R1011' and code not in TIGER_ROADS:
            continue
        for segment in lines(g):
            if code=='R1011':
                db.add('rail',segment,['no','0'])
                continue
            kind=TIGER_ROADS[code]
            if kind=='residential' and PRIMARY.search(name):
                kind='secondary'
            lanes=3 if kind=='motorway' else 2 if kind in ('primary','secondary') else 0
            width=5.9 if code in ('S1630','S1640') else 15 if kind=='secondary' else 0
            mid=segment.interpolate(.5,normalized=True)
            bridge=bool(len(decks.query(mid,predicate='intersects'))) or r['DECKEDROAD']=='Y'
            road(db,segment,kind,int(r['TLID'])%4000000000,name,width,lanes,bridge,int(bridge))
    db.close()
    Index(city,'curbs',write=True).close()


def catalog(city):
    """Preserve the exact other city entries. Their raw coastal inputs are unnecessary here."""
    from world import territory
    source = json.loads((city.out/'city.json').read_text())
    path = OUTPUT/'catalog.json'
    data = json.loads(path.read_text())
    record = {k:source[k] for k in ('id','name','origin','bounds','scale','home','attribution',
                                    'overview','terrain') if k in source}
    record.update(coverage=territory(city),places=place_links(source['landmarks']))
    data['cities']=[r for r in data['cities'] if r['id']!=city.id]+[record]
    path.write_bytes(compact_json(data)+b'\n')


def prepare(city):
    for folder in ['0','1','2','3','paint','landmarks']:
        (city.out/folder).mkdir(exist_ok=True)
    (city.temp/'far').mkdir(exist_ok=True)
    buildings(city)
    ground(city)
    trees(city)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('stage',choices=['fetch','index','catalog'])
    args=parser.parse_args()
    city=City('austin')
    if args.stage=='fetch':
        fetch()
    elif args.stage=='index':
        verify_inputs(city)
        prepare(city)
    else:
        catalog(city)
