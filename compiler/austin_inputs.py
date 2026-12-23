"""Austin public data. Extract only map attributes, in fixed, reproducible windows."""
import concurrent.futures, gzip, json, math, requests, time
from fetch import download
from common import RAW
from sources import tiger

DIR = RAW / "austin"
ROOT = "https://maps.austintexas.gov/arcgis/rest/services/Shared/PlanimetricsSurvey_1/MapServer/"
HUB = "https://datahub.austintexas.gov/resource/"
# Query districts in longitude/latitude. Overlapping edges are deduplicated by OBJECTID.
EXTENT = (-97.900, 30.114, -97.610, 30.402)
COVERS = ("Bridge", "Recreation Court/Ball Field", "Unpaved Athletic Field", "In Ground Pool",
          "Airport Runway/Taxiway", "Golf Course", "Trail", "Dam", "Dock")
WALKS = ("Sidewalk", "Courtyard", "Paved Parking", "Median > 10 Feet", "Paved Road")

def page(dest, url, params):
    path = DIR / (dest + ".json.gz")
    if path.exists():
        with gzip.open(path) as f:
            return json.load(f)
    for attempt in range(5):
        try:
            r = requests.get(url, params=params, timeout=(12, 150), headers={"User-Agent":"Tiltshift Austin map research/0.1"})
            r.raise_for_status()
            doc = r.json()
            if isinstance(doc, dict) and "features" not in doc:
                raise ValueError(str(doc)[:400])
            tmp=path.with_suffix('.tmp')
            tmp.write_bytes(gzip.compress(r.content, compresslevel=6,mtime=0))
            tmp.replace(path)
            print(dest,len(doc.get("features",[])) if isinstance(doc,dict) else len(doc),flush=True)
            return doc
        except (ValueError, requests.RequestException) as exc:
            print(dest, exc,flush=True)
            if attempt == 4: raise
            time.sleep(4 * (attempt+1))

def block(task):
    layer, ix, iy, box, features = task
    key = "buildings" if layer==0 else "paths" if features==WALKS else "surfaces"
    fields = "OBJECTID,MAX_HEIGHT,BASE_ELEVATION" if layer==0 else "OBJECTID,FEATURE"
    where = "1=1" if not features else "FEATURE IN (" + ",".join(repr(f) for f in features) + ")"
    params=dict(geometry=','.join(f"{v:.6f}" for v in box),geometryType="esriGeometryEnvelope",
                inSR=4326, outSR=4326, where=where, outFields=fields, orderByFields="OBJECTID",
                geometryPrecision=8,f="geojson",resultRecordCount=4000)
    n=0
    while True:
        params["resultOffset"]=n
        data=page(f"{key}-{ix:02}-{iy:02}-{n:05}",ROOT+str(layer)+"/query",params)
        if not data.get("properties",{}).get("exceededTransferLimit") and not data.get("exceededTransferLimit") and len(data["features"])<4000:
            break
        if not data["features"]: raise RuntimeError("Empty page")
        n+=len(data["features"])

def hub(task):
    key, dataset, select, order, geom = task
    w,s,e,n=EXTENT
    for i in range(100):
        params={"$select":select,"$order":order,"$limit":40000,"$offset":i*40000}
        if geom: params["$where"]=f"within_box({geom},{n},{w},{s},{e})"
        data=page(f"{key}-{i:02}", HUB+dataset+'.json',params)
        if len(data)<40000:break

def tasks():
    boxes=[]
    for kind, window, size in [((),EXTENT,.036), (COVERS,EXTENT,.06),
                              (WALKS,(-97.79,30.232,-97.69,30.312),.019)]:
        w,s,e,n=window
        for i in range(math.ceil((e-w)/size)):
            for j in range(math.ceil((n-s)/size)):
                box=(w+i*size,s+j*size,min(e,w+(i+1)*size),min(n,s+(j+1)*size))
                d=abs((box[0]+box[2])/2+97.743)+abs((box[1]+box[3])/2-30.27)
                boxes.append((d+(0.015 if kind==WALKS else 0), (int(bool(kind)),i,j,box,kind)))
    return [p for _,p in sorted(boxes)]

# Smaller objects whose survey categories are too broad to draw citywide.
# Include the two open canopies, their courts, a service drive and a covered deck.
SITE_IDS = [395660, 685371, 725366, 564580, 755170, 807471]


def landmark_details():
    params = dict(where='OBJECTID IN (' + ','.join(map(str, SITE_IDS)) + ')',
                  outSR=4326, outFields='OBJECTID,FEATURE', orderByFields='OBJECTID',
                  geometryPrecision=8, f='geojson')
    data = page('details-00', ROOT+'1/query', params)
    if sorted(r['properties']['OBJECTID'] for r in data['features']) != sorted(SITE_IDS):
        raise ValueError('Missing Austin surface records')


def fetch():
    DIR.mkdir(exist_ok=True)
    queries=[("addresses","9s7j-tygf","objectid,full_street_name,the_geom","objectid","the_geom"),
             ("parks","v8hw-gz65","objectid,location_name,park_type,the_geom","objectid",None),
             ("trees","wrik-xasw","geometry,diameter,species",":id","geometry")]
    with concurrent.futures.ThreadPoolExecutor(2) as hub_pool, concurrent.futures.ThreadPoolExecutor(3) as pool:
        futures=[hub_pool.submit(hub,t) for t in queries]
        futures += [pool.submit(block,t) for t in tasks()]
        for f in concurrent.futures.as_completed(futures): f.result()
    landmark_details()
    lidar_index()
    for code,layer in (("48453","edges"),("48453","areawater"),("48","arealm")):
        download(*tiger(code, layer))
    download("https://prd-tnm.s3.amazonaws.com/StagedProducts/Elevation/13/TIFF/current/n31w098/USGS_13_n31w098.tif","n31w098.tif")



# Evidence for selected hand-built objects, river banks and vegetation. These sheets never supply a
# building height or a coordinate for the citywide background extrusions.
LAS_ROOT = ('https://rockyweb.usgs.gov/vdelivery/Datasets/Staged/Elevation/LPC/Projects/'
            'USGS_LPC_TX_Central_B1_2017_LAS_2019/laz/')
SHEETS = ('3097424d1 3097424d2 3097424d3 3097424d4 3097433a1 3097433a2 3097433a3 '
          '3097433a4 3097433c1 3097433c2 3097433c3 3097433c4 3097511a1 '
          '3097422a3 3097422a4 3097514d3 3097514d4 3097502b2 3097502a2 '
          '3097422d3 3097424b1 3097424b4 3097511b1 3097433b1 3097502b4 '
          '3097503a1 3097512c4 3097433d3 3097433b3').split()


def sheet_name(key):
    return f'USGS_LPC_TX_Central_B1_2017_stratmap17_50cm_{key}_LAS_2019.laz'


def lidar_index():
    """Record the selection, independent of changing HTML and download times."""
    import re
    listing = download(LAS_ROOT, 'austin-tx-central-b1.html').read_text()
    available = set(re.findall(r'href="([^"/]+\.laz)"', listing))
    selected = [sheet_name(k) for k in SHEETS]
    if not set(selected) <= available:
        raise ValueError("Missing a TX Central B1 lidar sheet")
    (DIR/'laser-sheets.txt').write_text(''.join(f'{name}\n' for name in selected))


def laser(key):
    if key not in SHEETS:
        raise ValueError('Unregistered sheet')
    (RAW/'laser').mkdir(exist_ok=True)
    return download(LAS_ROOT+sheet_name(key), 'laser/'+sheet_name(key))


if __name__ == '__main__':
    fetch()
