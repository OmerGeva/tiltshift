"""Build the optional US WorldCover web layer, independently of city releases.

Use a fresh output directory when changing the inputs or the color table.
An interrupted run can resume from completed blocks. The runtime needs only
the indexed PNGs, the sparse row index, and the source / license record.
"""
import argparse
import concurrent.futures
from functools import lru_cache
import hashlib
import json
import math
from multiprocessing.util import Finalize
from pathlib import Path
import re
import struct
import time
import zlib

import numpy as np
import pyogrio
import rasterio
import requests
from rasterio import Affine
from rasterio.features import rasterize
from rasterio.windows import Window
import shapely as sh

MIN = 4
MAX = 12
SIZE = 1024
BLOCK = 8
STATES = 'https://www2.census.gov/geo/tiger/TIGER2025/STATE/tl_2025_us_state.zip'
STATE_HASH = '59a220888a8d9be8117c4fcd38f542bd02d81abf0d198c78113595ad540dd957'
BUCKET = 'https://esa-worldcover.s3.eu-central-1.amazonaws.com/'
PREFIX = 'v200/2021/map/'
# Census boundaries intersect eight far northwestern Hawaiian grid cells
# absent from the 2021 v200 source archive. Preserve no-data there.
UNMAPPED = {'N21W165','N21W168','N24W168','N24W171','N24W174','N24W177','N27W177','N27W180'}
CREDIT = ('© ESA WorldCover project 2021 / Contains modified Copernicus Sentinel data '
          '(2021) processed by ESA WorldCover consortium')
# Index zero is transparent. Keep Tiltshift's own shorelines, water and buildings.
COLORS = {0:'000000',10:'89c180',20:'b2cc81',30:'b6d393',40:'d3d998',
          60:'e1cea9',70:'deedf4',90:'9ac4a5',95:'7ebc96',100:'bcd997'}
LUT = np.zeros(256, np.uint8)
for idx,key in enumerate(COLORS):
    LUT[key] = idx
PALETTE = bytes.fromhex(''.join(COLORS.values()))

def digest(data):
    return hashlib.sha256(data).hexdigest()

def chunk(name,data):
    return struct.pack('>I',len(data))+name+data+struct.pack('>I',zlib.crc32(name+data))

def header(w,h):
    return (b'\x89PNG\r\n\x1a\n' + chunk(b'IHDR',struct.pack('>IIBBBBB',w,h,8,3,0,0,0))
            +chunk(b'PLTE',PALETTE)+chunk(b'tRNS',b'\0'))

def png(indices):
    h,w = indices.shape
    scan = np.empty((h,w+1),np.uint8)
    scan[:,0] = 0
    scan[:,1:] = indices
    return header(w,h)+chunk(b'IDAT',zlib.compress(scan,6))+chunk(b'IEND',b'')

def indices(path):
    # Private inverse for building lower zooms from the filter-zero encoder.
    buf = path.read_bytes()
    start = len(header(SIZE,SIZE))+8
    data = zlib.decompress(buf[start:-16])
    return np.frombuffer(data,np.uint8).reshape(SIZE,SIZE+1)[:,1:]

def mercator(ll):
    return np.column_stack((ll[:,0]/360+.5, .5-np.arcsinh(np.tan(np.radians(ll[:,1])))/(2*np.pi)))

def boundaries(path):
    if digest(path.read_bytes()) != STATE_HASH:
        raise ValueError('Unexpected Census boundary archive')
    info,_,geom,fields=pyogrio.raw.read(path)
    fips=dict(zip(info['fields'],fields))['STATEFP'].astype(int)
    keep=fips<60
    if keep.sum()!=51 or len(set(fips[keep]))!=51:
        raise ValueError('Expected all 50 states and DC')
    return sh.get_parts(sh.from_wkb(geom[keep]))

def source_name(x,y):
    return f'N{y:02d}{"W" if x<0 else "E"}{abs(x):03d}'

def sources(geom):
    # Include both sides of the antimeridian in the Aleutians.
    xx,yy=np.meshgrid(np.arange(-180,180,3),np.arange(0,81,3))
    x,y=xx.ravel(),yy.ravel()
    boxes=sh.box(x,y,x+3,y+3)
    hits=sh.STRtree(geom).query(boxes,predicate='intersects')[0]
    return sorted(source_name(x[i],y[i]) for i in np.unique(hits))

def key_for(name):
    return f'{PREFIX}ESA_WorldCover_10m_2021_v200_{name}_Map.tif'

def project_axis(z,x,y):
    n = SIZE*(2**z)
    offsets = np.arange(SIZE)+.5
    lon = (x*SIZE+offsets)*(360/n)-180
    lat = np.degrees(np.arctan(np.sinh(np.pi*(1-2*(y*SIZE+offsets)/n))))
    return lon,lat

def bands(axis):
    bins=np.floor(axis/3).astype(int)*3
    stops=np.r_[0,np.flatnonzero(np.diff(bins))+1,len(bins)]
    return [(int(bins[start]),slice(start,stop)) for start,stop in zip(stops,stops[1:])]

class Cover:
    def __init__(self,root):
        self.root=root
        self.geo=boundaries(root/'states.zip')
        self.shapes=sh.transform(self.geo,mercator)
        self.tree=sh.STRtree(self.shapes)
        self.files=set(sources(self.geo))-UNMAPPED

    @lru_cache(maxsize=10)
    def dataset(self,name):
        src=rasterio.open(self.root/'sources'/(name+'.tif'))
        x=int(name[4:])*(-1 if name[3]=='W' else 1)
        y=int(name[1:3])
        if (src.shape!=(36000,36000) or src.crs.to_epsg()!=4326
                or not np.allclose(src.bounds,(x,y,x+3,y+3),atol=1e-7,rtol=0)):
            raise ValueError('Unexpected WorldCover source grid '+name)
        return src

    def sample(self,lon,lat):
        # Pixel centers. Each 3-degree COG contains exactly 12,000 cells per degree.
        out=np.zeros((len(lat),len(lon)),np.uint8)
        for x,u in bands(lon):
            for y,v in bands(lat):
                name=source_name(x,y)
                if name not in self.files:
                    continue
                f=self.dataset(name)
                i=np.clip(np.floor((lon[u]-x)*12000).astype(int),0,35999)
                j=np.clip(np.floor((y+3-lat[v])*12000).astype(int),0,35999)
                part=f.read(1,window=Window(i[0],j[0],i[-1]-i[0]+1,j[-1]-j[0]+1))
                out[v,u]=part[np.ix_(j-j[0],i-i[0])]
        return LUT[out]

    def mask(self,z,x,y):
        scale=2**z
        box=(x/scale,y/scale,(x+1)/scale,(y+1)/scale)
        found=self.tree.query(sh.box(*box))
        polys=sh.clip_by_rect(self.shapes[found],*box)
        polys=polys[~sh.is_empty(polys)]
        if not len(polys):
            return np.zeros((SIZE,SIZE),np.uint8)
        return rasterize(polys,out_shape=(SIZE,SIZE),dtype='uint8',
                         transform=Affine.translation(*box[:2])@Affine.scale(1/(SIZE*scale)))

    def plan(self,z):
        n=2**z
        tr=Affine.scale(1/n)
        inside=rasterize(self.shapes,out_shape=(n,n),transform=tr,dtype='uint8',all_touched=True)
        edge=rasterize(sh.boundary(self.shapes),out_shape=(n,n),transform=tr,dtype='uint8',all_touched=True)
        groups={}
        for y,x in zip(*np.nonzero(inside)):
            i,j=int(x),int(y)
            groups.setdefault((i//BLOCK,j//BLOCK),[]).append((i,j,bool(edge[j,i])))
        return groups

    def needed(self,block):
        xs,ys,_=zip(*block)
        west,north=project_axis(MAX,min(xs),min(ys))
        east,south=project_axis(MAX,max(xs),max(ys))
        return {source_name(x*3,y*3)
                for x in range(math.floor(west[0]/3),math.floor(east[-1]/3)+1)
                for y in range(math.floor(south[-1]/3),math.floor(north[0]/3)+1)} & self.files

    def tile(self,z,x,y,edge):
        if z==MAX:
            pixels=self.sample(*project_axis(z,x,y))
        else:
            pixels=np.zeros((SIZE,SIZE),np.uint8)
            half=SIZE//2
            for j in range(2):
                for i in range(2):
                    path=self.root/'tiles'/f'{z+1}/{2*x+i}/{2*y+j}.png'
                    if path.is_file():
                        pixels[j*half:(j+1)*half,i*half:(i+1)*half]=reduce_cells(indices(path))
        if edge and pixels.any():
            pixels *= self.mask(z,x,y)
        return pixels

def reduce_cells(a):
    """Choose a local mode with stable northwest, northeast, southwest tie order."""
    nw=a[::2,::2]; ne=a[::2,1::2]; sw=a[1::2,::2]; se=a[1::2,1::2]
    return np.where((nw==ne)|(nw==sw)|(nw==se),nw,
                    np.where((ne==sw)|(ne==se),ne,np.where(sw==se,sw,nw)))

def atomic(path,data):
    path.parent.mkdir(exist_ok=True,parents=True)
    tmp=path.with_suffix(path.suffix+'.tmp')
    tmp.write_bytes(data)
    tmp.replace(path)

def write_json(path,value):
    atomic(path,(json.dumps(value,ensure_ascii=False,separators=(',',':'))+'\n').encode())

def city_tiles(cover,catalog):
    """One projected web tile per 3D view, so a city loads no national pyramid.

    North is the first row. Preserve the exact extent even where rounded image
    dimensions differ between the mobile and desktop versions.
    """
    grids={}
    tree=sh.STRtree(cover.geo)
    for region in json.loads(catalog.read_text())['cities']:
        city=region['id']
        if not re.fullmatch('[a-z0-9-]+',city):
            raise ValueError('Invalid city ID')
        w,s,e,n=region['bounds']
        lon,lat=region['origin']
        sx,sy=region['scale']
        west,east=lon+w/sx,lon+e/sx
        south,north=lat+s/sy,lat+n/sy
        found=tree.query(sh.box(west,south,east,north),predicate='intersects')
        if not len(found):
            continue
        record={key:region[key] for key in ('bounds','origin','scale')}
        for size,variant in [(3072,'full'),(1536,'small')]:
            spacing=max(10.24,(e-w)/size,(n-s)/size)
            width,height=round((e-w)/spacing),round((n-s)/spacing)
            dx,dy=(east-west)/width,(south-north)/height
            pixels=cover.sample(west+(np.arange(width)+.5)*dx,north+(np.arange(height)+.5)*dy)
            pixels*=rasterize(cover.geo[found],out_shape=pixels.shape,dtype='uint8',
                              transform=Affine(dx,0,west,0,dy,north))
            data=png(pixels)
            file=f'cities/{city}-{variant}.png'
            atomic(cover.root/'tiles'/file,data)
            record[variant]=dict(file=file,width=width,height=height,bytes=len(data),sha256=digest(data))
            print(file,width,height,len(data),flush=True)
        grids[city]=record
    write_json(cover.root/'tiles'/'cities.json',grids)

def spans(values):
    """Sorted, inclusive pairs are cheap to decode in a tile source's hasTile."""
    row=[]
    for x in sorted(values):
        if not row or x>row[-1]+1:
            row.extend([x,x])
        else:
            row[-1]=x
    return row

def index(cover):
    rows={}
    levels={}
    credits=Path(__file__).with_name('us_cover_credits.txt').read_bytes()
    if CREDIT.encode() not in credits:
        raise ValueError('Missing ESA credit')
    atomic(cover.root/'tiles'/'credits.txt',credits)
    for z in range(MIN,MAX+1):
        grouped={}
        count=total=0
        for (i,j),block in sorted(cover.plan(z).items()):
            done=cover.root/'done'/f'{z}/{i}-{j}.json'
            valid={(x,y) for x,y,_ in block}
            for x,y,size,_ in json.loads(done.read_text()):
                valid.remove((x,y))
                grouped.setdefault(y,[]).append(x)
                count+=1
                total+=size
        rows[z]={y:spans(xs) for y,xs in sorted(grouped.items())}
        levels[z]=dict(count=count,bytes=total)
    write_json(cover.root/'tiles'/'index.json',dict(version=1,tileSize=SIZE,minzoom=MIN,maxzoom=MAX,
               rows=rows,levels=levels,attribution=CREDIT,license='https://creativecommons.org/licenses/by/4.0/',
               changes='credits.txt',source='https://doi.org/10.5281/zenodo.7254221'))
    print('XYZ tiles',sum(v['count'] for v in levels.values()),'bytes',sum(v['bytes'] for v in levels.values()))

def download(path,url,expected):
    if path.is_file() and digest(path.read_bytes())==expected:
        return
    path.parent.mkdir(parents=True,exist_ok=True)
    tmp=path.with_suffix('.partial')
    for attempt in range(5):
        try:
            with requests.get(url,stream=True,timeout=(15,90)) as response:
                response.raise_for_status()
                checksum=hashlib.sha256()
                with tmp.open('wb') as f:
                    for data in response.iter_content(256*1024):
                        f.write(data)
                        checksum.update(data)
            if checksum.hexdigest()!=expected:
                raise ValueError('Unexpected SHA-256 for '+url)
            tmp.replace(path)
            return
        except requests.RequestException:
            if attempt==4:
                raise
            time.sleep(2**attempt)

def fetch(cover,jobs):
    checksums=json.loads(Path(__file__).with_name('us_cover_sources.json').read_text())
    if set(checksums)!=cover.files:
        raise ValueError('Source grid differs from the reviewed list')
    def get(name):
        download(cover.root/'sources'/(name+'.tif'),BUCKET+key_for(name),checksums[name])
    with concurrent.futures.ThreadPoolExecutor(max_workers=min(jobs,6)) as pool:
        for i,_ in enumerate(pool.map(get,sorted(checksums)),1):
            if i%10==0 or i==len(checksums):
                print('Checked',i,'of',len(checksums),'source grids',flush=True)

def init(root):
    global worker
    rasterio.env.set_gdal_config('GDAL_CACHEMAX',192*1024*1024)
    worker=Cover(root)
    Finalize(None,worker.dataset.cache_clear,exitpriority=15)

def build(job):
    z,group,block=job
    rows=[]
    for x,y,edge in block:
        pixels=worker.tile(z,x,y,edge)
        if pixels.any():
            data=png(pixels)
            path=worker.root/'tiles'/f'{z}/{x}/{y}.png'
            atomic(path,data)
            rows.append([x,y,len(data),digest(data)])
    name=worker.root/'done'/f'{z}/{group[0]}-{group[1]}.json'
    atomic(name,json.dumps(rows,separators=(',',':')).encode())
    return len(block),len(rows),sum(r[2] for r in rows)

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('root',type=Path)
    parser.add_argument('--jobs',default=6,type=int)
    parser.add_argument('--fetch',action='store_true',help='download and verify the reviewed inputs')
    parser.add_argument('--catalog',type=Path,help='also project web tiles for the city catalog')
    parser.add_argument('--cities-only',action='store_true',help='skip the national pyramid')
    parser.add_argument('--available',action='store_true',help='build available full-resolution blocks only')
    parser.add_argument('--limit',type=int,help='for a scoped full-resolution trial')
    parser.add_argument('--plan',action='store_true')
    args=parser.parse_args()
    root=args.root.resolve()
    if args.jobs<1 or (args.cities_only and not args.catalog):
        parser.error('Use at least one worker and pass --catalog for --cities-only')
    if args.limit is not None and args.limit<1:
        parser.error('Use a positive limit')
    if args.fetch:
        download(root/'states.zip',STATES,STATE_HASH)
    cover=Cover(root)
    if args.fetch:
        fetch(cover,args.jobs)
    if args.catalog and not args.plan:
        city_tiles(cover,args.catalog)
    if args.cities_only:
        return
    started=time.monotonic()
    available={f.stem for f in (root/'sources').glob('*.tif')}
    print('Sources',len(available & cover.files),'of',len(cover.files),flush=True)
    if not args.available and not args.plan and cover.files-available:
        raise SystemExit('Missing '+', '.join(sorted(cover.files-available)))
    with concurrent.futures.ProcessPoolExecutor(max_workers=args.jobs,initializer=init,initargs=(root,)) as pool:
        for z in range(MAX,MIN-1,-1):
            groups=cover.plan(z)
            pending=[(z,g,v) for g,v in groups.items() if not (root/'done'/f'{z}/{g[0]}-{g[1]}.json').exists()]
            print('zoom',z,'candidates',sum(map(len,groups.values())),'groups',len(groups),'pending',len(pending),flush=True)
            if args.plan:continue
            if args.available:
                pending=[j for j in pending if cover.needed(j[2])<=available]
            if args.limit:pending=pending[:args.limit]
            print('building',len(pending),'blocks',flush=True)
            n=present=size=0
            for i,(tested,kept,length) in enumerate(pool.map(build,pending),1):
                n+=tested;present+=kept;size+=length
                if i%50==0 or i==len(pending):
                    elapsed=time.monotonic()-started
                    print(f'z{z} {i}/{len(pending)} blocks {present}/{n} files {size/1e6:.1f}MB in {elapsed:.1f}s',flush=True)
            if args.available or args.limit:break
    if not (args.available or args.limit or args.plan):
        index(cover)

if __name__=='__main__':
    main()
