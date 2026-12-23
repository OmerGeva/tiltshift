"""Build the global overview and a small directory of detailed coverage.

The low zoom data comes from the public-domain Natural Earth 1:110m
release. No OpenStreetMap data or third-party vector tiles are copied.
"""
import argparse
from array import array
import base64
import gzip
import json
import struct

import numpy as np
import pyogrio
from rasterio import Affine
from rasterio.features import rasterize
from scipy.ndimage import binary_closing, binary_fill_holes, distance_transform_edt, map_coordinates
import shapely as sh

from common import City, OUTPUT, ROOT, compact_json, place_links
from fetch import download
from records import commands
from streets import land
from tile import SIZE, UNIT

EARTH={
    'admin_0_countries':('cultural',['NAME','LABEL_X','LABEL_Y','LABELRANK']),
    'lakes':('physical',[]),
    'rivers_lake_centerlines':('physical',[]),
    'populated_places_simple':('cultural',['name','pop_max']),
}


def features(layer):
    source,fields=EARTH[layer]
    file=f'ne_110m_{layer}.zip'
    path=download(f'https://naturalearth.s3.amazonaws.com/110m_{source}/{file}',file)
    info,_,shapes,columns=pyogrio.raw.read(path,columns=fields)
    for geom,*attrs in zip(sh.from_wkb(shapes),*[col.tolist() for col in columns]):
        yield geom,dict(zip(info['fields'],attrs))


def save(filename,data):
    path=OUTPUT/filename
    content=compact_json(data)
    path.write_bytes(content+b'\n')
    print(path.name,len(content),len(gzip.compress(content)),'gzip')


def earth():
    atlas=[]
    def add(kind,geom,**fields):
        if geom.is_empty:return
        geometry=json.loads(sh.to_geojson(sh.set_precision(geom,.001,mode='pointwise')))
        atlas.append(dict(type='Feature',properties=dict(k=kind,**fields),geometry=geometry))
    countries=list(features('admin_0_countries'))
    outlines=sh.boundary([p for p,_ in countries])
    tree=sh.STRtree(outlines)
    for i,(p,fields) in enumerate(countries):
        add('land',p)
        # Stroke only edges shared by two countries. A stroke around the
        # polygon would put a second, coarse coastline over the imagery.
        for j in sorted(tree.query(outlines[i],predicate='intersects')):
            if j>=i:continue
            shared=sh.intersection(outlines[i],outlines[j])
            if shared.length:add('border',sh.line_merge(shared))
        if fields['LABEL_Y'] is None:continue
        # Rank alone would label small countries well beyond their coast.
        area=p.area*np.cos(np.deg2rad(p.centroid.y))
        rank=max(fields['LABELRANK'],4 if area<25 else 3 if area<65 else 2)
        add('country',sh.Point(fields['LABEL_X'],fields['LABEL_Y']),
            name=fields['NAME'],rank=rank)
    for p,_ in features('lakes'):add('lake',p)
    for p,_ in features('rivers_lake_centerlines'):add('river',p)
    for p,fields in features('populated_places_simple'):
        add('city',p,name=fields['name'],rank=-fields['pop_max'])
    save('earth.geojson',dict(type='FeatureCollection',features=atlas))


def roof_samples(city, step):
    """Grid coordinates of the anchors in the full survey, before LOD grouping."""
    w, s, e, n = city.bounds
    samples = array('d')
    size = SIZE[3]
    anchor = struct.Struct('<hh')
    for j in range(s//size, n//size):
        for i in range(w//size, e//size):
            key = f'{i}_{j}'
            # Missing tiles mean an incomplete build, never an empty district.
            packed = (city.out/'3'/f'{key}.bkt').read_bytes()
            for roof in commands(packed, key):
                dx, dy = anchor.unpack_from(roof, 6)
                x = (i+.5)*size + dx/UNIT[3] - w
                y = (j+.5)*size + dy/UNIT[3] - s
                samples.extend((y/step, x/step))
    if not samples:
        raise ValueError(f'No survey buildings for {city.id}')
    return np.frombuffer(samples, dtype=np.float64).reshape(-1, 2).T


def preserve_roofs(old, field, samples):
    """Preserve the four samples at roofs that would otherwise fade out."""
    points = samples-.5
    before = map_coordinates(old, points, order=1, output=float)
    after = map_coordinates(field, points, order=1, output=float)
    # The host uses >95 for anchors and a slightly lower opacity threshold.
    edge = after < np.minimum(96, before)
    y, x = np.floor(points[:, edge]).astype(int)
    for j in (y, (y+1).clip(max=old.shape[0]-1)):
        for i in (x, (x+1).clip(max=old.shape[1]-1)):
            field[j, i] = old[j, i]
    return field


def landscape(city, shape, step):
    """Keep the shorelines and large parks drawn by the city overview."""
    path = city.out/'overview.bka'
    if not path.exists():
        return np.zeros(shape, dtype=bool)
    raw = gzip.decompress(path.read_bytes())
    version, count, _, _ = struct.unpack_from('<4sIII', raw)
    if version != b'BA01':
        raise ValueError(f'Unknown overview format for {city.id}')
    # atlas.Packet stores land before streets, with four-metre deltas.
    i, areas = 16, []
    for _ in range(count):
        kind, _, rings = struct.unpack_from('<BBH', raw, i)
        if kind == 19:
            break
        i += 4
        coordinates = []
        for _ in range(rings):
            size, = struct.unpack_from('<H', raw, i)
            xy = np.frombuffer(raw, '<i2', size*2, i+2).reshape(-1, 2)
            coordinates.append(xy.cumsum(axis=0)*4)
            i += 2+4*size
        if kind in (1, 3, 4, 31):
            areas.append(sh.Polygon(coordinates[0], coordinates[1:]))
    if not areas:
        return np.zeros(shape, dtype=bool)
    w, s, _, _ = city.bounds
    transform = Affine(step, 0, w, 0, step, s)
    return rasterize(areas, out_shape=shape, transform=transform).astype(bool)


def trim(city, coverage, landmarks):
    """Coastal padding can reach unsurveyed neighborhoods on another bank.
    Keep nearby streets, enclosed parks and water, and whole custom models.
    Only take coverage away where the global map should show through.
    """
    w, s, e, n = city.bounds
    step = 256
    width, height = coverage['width'], coverage['height']
    if (width*step, height*step) != (e-w, n-s):
        raise ValueError(f'Unexpected coverage grid for {city.id}')
    samples = roof_samples(city, step)
    cells = np.zeros((height, width), dtype=bool)
    rows, cols = samples.astype(int)
    cells[rows.clip(0, height-1), cols.clip(0, width-1)] = True
    y, x = np.ogrid[:height, :width]
    for place in landmarks:
        px, py, _ = place['position']
        cells |= ((x+.5)*step+w-px)**2 + ((y+.5)*step+s-py)**2 <= (place['radius']+2*step)**2
    # Close narrow gaps before following the outside edge. Padding keeps
    # the last row of real buildings when the survey fills its tile bounds.
    inside = binary_fill_holes(binary_closing(np.pad(cells, 1)))[1:-1, 1:-1]
    old = np.frombuffer(base64.b64decode(coverage['values']), np.uint8).reshape(cells.shape)
    # Only protect the landscape after finding the exterior. Otherwise
    # a river could enclose an entire missing district.
    inside |= landscape(city, cells.shape, step) & (old > 0)
    depth = distance_transform_edt(np.pad(inside, 1))[1:-1, 1:-1]
    # Leave two cells of the original coastal ramp at the last roof.
    limit = np.where(inside, (depth+2)*step/1536*255, 0)
    field = np.minimum(old, limit.round()).astype('uint8')
    return dict(coverage, values=base64.b64encode(preserve_roofs(old, field, samples)).decode())


def territory(city):
    """A metre-space blend field. It fades into the world at the survey
    boundary rather than cutting the imagery off at an axis-aligned box.
    A row contains a small number of constant runs, so it travels well.
    """
    west,south,east,north=city.bounds
    step=256
    width=(east-west)//step
    height=(north-south)//step
    areas=[land(city)]
    for outline in city.config.get('extraCoverage',[]):
        areas.append(sh.Polygon([city.xy(*p)for p in outline]))
    inside=rasterize(areas,out_shape=(height,width),transform=Affine(step,0,west,0,step,south))
    inside=distance_transform_edt(1-inside)*step < city.config.get('coastBuffer',1700)
    depth=distance_transform_edt(np.pad(inside,1))[1:-1,1:-1]*step
    # 0..255 denotes the first 1.5 km of coverage. The sentinel full
    # value also lets the explorer keep its world source asleep downtown.
    field=(np.clip(depth/1536,0,1)*255).round().astype('uint8')
    coverage = dict(width=width,height=height,values=base64.b64encode(field).decode())
    return trim(city, coverage, json.loads((city.out/'city.json').read_bytes())['landmarks'])


def trim_catalog():
    """Tighten an existing release without downloading the raw GIS inputs."""
    doc = json.loads((OUTPUT/'catalog.json').read_bytes())
    for region in doc['cities']:
        city = City(region['id'])
        if list(city.bounds) != region['bounds'] or list(city.origin) != region['origin']:
            raise ValueError(f'Coordinate frame differs for {city.id}')
        models = json.loads((city.out/'city.json').read_bytes())['landmarks']
        region['coverage'] = trim(city, region['coverage'], models)
    save('catalog.json', doc)


def catalog():
    result=[]
    for path in sorted((ROOT/'cities').glob('*/city.json')):
        city=City(path.parent.name)
        doc=json.loads((city.out/'city.json').read_text())
        item={k:doc[k]for k in ('id','name','origin','bounds','scale','home','attribution')}
        item['coverage']=territory(city)
        for k in ['overview','terrain']:
            if k in doc:item[k]=doc[k]
        item['places']=place_links(doc['landmarks'])
        result.append(item)
    save('catalog.json',dict(version=1,cities=result))


if __name__=='__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--trim', action='store_true', help=trim_catalog.__doc__)
    args = parser.parse_args()
    OUTPUT.mkdir(parents=True,exist_ok=True)
    if args.trim:
        trim_catalog()
    else:
        earth()
        catalog()
