"""Turn the public NYC 2017 land-cover classification into canopy estimates.

Read one scanline of 64x64 blocks at a time from the original zip. This
avoids extracting a 98 GB class raster, or the 32 GB of overviews. Keep
counts per 4 ft square. Source class 1 is top-down tree canopy (including
overhangs), not individual trunks. Class 0 is outside survey coverage.
"""
import json
import struct
import zipfile

import numpy as np
from pyproj import Transformer
from rasterio import Affine
from rasterio.features import rasterize, shapes
from rasterio.io import MemoryFile
from scipy.ndimage import binary_closing, gaussian_filter, uniform_filter
from scipy.spatial import cKDTree
import shapely as sh
from shapely.geometry import shape

from common import City, RAW, city_arg
from fetch import download
from store import polygons

NYC_URL = "https://data.cityofnewyork.us/download/he6d-2qns/application%2Fzip"
NYC_IMG = "Land_Cover/NYC_2017_LiDAR_LandCover"
STEP = 8


def fractions(blocks):
    """Count tree and lawn samples. Reserve 255 for unmapped cells."""
    n, tile, _ = blocks.shape
    a = blocks.reshape(n,tile//STEP,STEP,tile//STEP,STEP)
    invalid = a.max(axis=(2,4)) == 0
    def count(code):
        hit = np.count_nonzero(a==code,axis=(2,4)).astype(np.uint8)
        hit[invalid]=255
        return hit.transpose(1,0,2).reshape(tile//STEP,-1)
    return count(1),count(2)


def unpack(city):
    if city.key != 'nyc':
        raise ValueError("This importer reads the NYC 2017 six-inch classification")
    meta = city.temp/'cover.json'
    if meta.exists():
        return
    with zipfile.ZipFile(download(NYC_URL, 'nyc-landcover.zip')) as archive:
        with MemoryFile(archive.read(NYC_IMG+'.img'), ext='.img') as f, f.open() as src:
            w,h=src.width,src.height
            dx,_,west,_,dy,north=src.transform[:6]
            if src.crs.to_epsg()!=2263 or (dx,dy)!=(.5,-.5) or src.dtypes!=('uint8',):
                raise ValueError("Unexpected land-cover georeferencing or pixel size")
        with archive.open(NYC_IMG+'.ige') as f:
            # ERDAS external raster with uncompressed uint8 blocks, in row
            # order. A one-bit allocation mask precedes the block data.
            header=f.read(69)
            values=struct.unpack_from('<5I',header,27)
            if not header.startswith(b'ERDAS_IMG_EXTERNAL_RASTER\0') or values!=(1,w,h,64,64):
                raise ValueError("Unexpected ERDAS spill file")
            columns,rows=(w+63)//64,(h+63)//64
            if struct.unpack_from('<II',header,57)!=(rows,columns):
                raise ValueError("Unexpected ERDAS allocation dimensions")
            f.read(((columns+7)//8)*rows)
            shape=rows*8,columns*8
            files=[np.memmap(city.temp/p,mode='w+',shape=shape,dtype='u1')
                   for p in ('crown.raw','lawn.raw')]
            for i in range(rows):
                buf=f.read(columns*4096)
                blocks=np.frombuffer(buf,dtype='u1').reshape(columns,64,64)
                for dest,t in zip(files,fractions(blocks)):
                    dest[i*8:i*8+8]=t
                if (i+1)%300==0:
                    print(f"Reduced {(i+1)*64:,} / {h:,} rows",flush=True)
            if f.read(1):
                raise ValueError("Unexpected data after last row")
            for dest in files: dest.flush()
    meta.write_text(json.dumps(dict(crs=2263,shape=shape,west=west,north=north,step=dx*STEP)))


def peaks(cover, row=0, col=0, stride=8):
    """Choose a crown in each occupied 32 ft cell. The local maximum stays
    on the canopy. In dense woods, deterministic jitter breaks up the grid.

    64 means the entire 4 ft square is covered, 255 means no source data.
    Returns row, column and suggested height (an illustration, in metres).
    """
    field = np.minimum(cover, 64).astype(np.float32)
    field[cover==255]=0
    if not np.any(field):
        return np.empty((0,3))
    # Absolute grid coordinates ensure repeatability across tile boundaries.
    rows,cols=np.nonzero(field>=40)
    small=uniform_filter(field,5,mode="constant")
    large=uniform_filter(field,11,mode="constant")
    enough=small[rows,cols]>29
    rows,cols=rows[enough],cols[enough]
    if not len(rows):
        return np.empty((0,3))
    band=rows+row
    slot=cols+col
    key=((band*68147 ^ slot*9871)*131 ^ (slot*683^band*239)) % 9631
    score=(small[rows,cols]+large[rows,cols]*.32+key*.00148
           -np.abs(band%stride-stride//2)*.86-np.abs(slot%stride-stride//2)*.86)
    ids=(band//stride-band.min()//stride)*((col+cover.shape[1])//stride+1)+slot//stride
    choice=np.full(ids.max()+1,-1,dtype=np.float32)
    rank=score.astype('f4')
    np.maximum.at(choice,ids,rank)
    keep=np.flatnonzero(choice[ids]==rank)
    # Break even an exact tie consistently in source scan order.
    keep=keep[np.unique(ids[keep],return_index=True)[1]]
    r,c=rows[keep],cols[keep]
    h=(3.5+.083*small[r,c]+.146*large[r,c])*(.885+((key[keep]*137)%1009)*.000218)
    return np.column_stack((band[keep],slot[keep],h))


def open_ground(points, inventory, structures, features, exclude):
    """Avoid crowns overhanging traffic lanes, tracks, roofs and water.
    Only inferred trees are subject to these conservative setbacks.
    """
    if not len(points):
        return points
    keep=np.ones(len(points),bool)
    if len(inventory):
        keep &= cKDTree(inventory).query(points[:,:2])[0] > 5.5
    pts=sh.points(points[:,:2])
    for shapes,margin in (
        (structures,1.45),
        (list(exclude)+[p for k,t,p in features if k in ("water","court","pool","curb","walkbed")],.52),
        ([p for k,t,p in features if k=="road" and t[1]<=5],1.81),
        ([p for k,t,p in features if k=="road" and t[1]>5],3.85),
    ):
        if len(shapes):
            i,_=sh.STRtree(shapes).query(pts,predicate='dwithin',distance=margin)
            keep[i]=False
    points=points[keep]
    # Adjacent planting cells can both see a single crown. Keep the taller
    # of two neighbours when the centres are less than 4.5 m apart.
    a,b=cKDTree(points[:,:2]).query_pairs(4.5,output_type='ndarray').T
    keep=np.ones(len(points),bool)
    keep[np.where(points[a,2]>=points[b,2],b,a)]=False
    return points[keep]


class Cover:
    def __init__(self,city):
        meta=json.loads((city.temp/'cover.json').read_text())
        self.city=city
        self.forward=Transformer.from_crs(4326,meta['crs'],always_xy=True)
        self.reverse=Transformer.from_crs(meta['crs'],4326,always_xy=True)
        self.step=meta['step']
        self.west,self.north=meta['west'],meta['north']
        self.crown=np.memmap(city.temp/'crown.raw',mode='r',shape=tuple(meta['shape']),dtype='u1')
        self.lawn=np.memmap(city.temp/'lawn.raw',mode='r',shape=tuple(meta['shape']),dtype='u1')

    def pixels(self,x,y):
        e,n=self.forward.transform(*self.city.ll(x,y))
        return (self.north-n)/self.step,(e-self.west)/self.step

    def mapped(self,x,y):
        row,col=self.pixels(x,y)
        h,w=self.crown.shape
        inside=(row>=0)&(row<h)&(col>=0)&(col<w)
        return inside & (self.crown[np.clip(row.astype(int),0,h-1),np.clip(col.astype(int),0,w-1)]!=255)

    def trees(self,x,y,size):
        corners=[self.pixels(u,v) for u in (x-24,x+size+24) for v in (y-24,y+size+24)]
        a,b=np.floor(np.min(corners,axis=0)).astype(int).clip(0,self.crown.shape)
        c,d=np.ceil(np.max(corners,axis=0)).astype(int).clip(0,self.crown.shape)
        r,col,height=peaks(self.crown[a:c,b:d],a,b).T
        if not len(r):
            return np.empty((0,3))
        u=self.west+(col+.5)*self.step
        v=self.north-(r+.5)*self.step
        lon,lat=self.reverse.transform(u,v)
        return np.column_stack((*self.city.xy(lon,lat),height))

    def gardens(self,x,y,size,features):
        """Trace otherwise unmapped gardens in the 2 km square. Read from
        slightly beyond the edges so filters agree where districts meet.
        """
        left,top=x-16,y+size+16
        n=(size+32)//2
        start=np.array(self.pixels(left+1,top-1))
        dx=(np.array(self.pixels(left+1+n*2,top-1))-start)/n
        dy=(np.array(self.pixels(left+1,top-1-n*2))-start)/n
        end=start+n*dx+n*dy
        if any(max(a,b)<-12 or min(a,b)>v+12 for a,b,v in zip(start,end,self.lawn.shape)):
            return
        ids=np.arange(n)
        r,c=[np.floor(a+b*ids+c*ids[:,None]).astype('i4') for a,b,c in zip(start,dx,dy)]
        h,w=self.lawn.shape
        r[r>=h]=-1
        c[c>=w]=-1
        outside=(r<0)|(c<0)
        t=self.lawn[r.clip(0),c.clip(0)]
        t[outside|(t==255)]=0
        if t.sum()<640:
            return
        canopy=self.crown[r.clip(0),c.clip(0)]
        t=t.astype('f4')+.265*np.where((canopy==255)|outside,0,canopy)
        t=gaussian_filter(t.astype('f4'),1.15)>24
        transform=Affine(2,0,left,0,-2,top)
        habitat=[p for k,m,p in features if k in ('sea','water','lawn','park','wood','garden','court','pitch')]
        if habitat:
            t &= rasterize(habitat,out_shape=t.shape,transform=transform,dtype='u1')==0
        t=binary_closing(t,iterations=2)
        rect=sh.box(x,y,x+size,y+size)
        for geo,_ in shapes(t.astype('u1'),mask=t,transform=transform):
            p=shape(geo)
            if p.area<108:
                continue
            # Lose individual stems and pixel stairs. Preserve open courtyards.
            smooth=p.simplify(2.37,preserve_topology=False)
            if not smooth.is_empty:
                for q in polygons(smooth.intersection(rect)):
                    if q.area>8:
                        yield "park",["","",0],q


if __name__=='__main__':
    parser=city_arg(__doc__)
    args=parser.parse_args()
    unpack(City(args.city))
