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

def fetch():
    DIR.mkdir(exist_ok=True)
    queries=[("addresses","9s7j-tygf","objectid,full_street_name,the_geom","objectid","the_geom"),
             ("parks","v8hw-gz65","objectid,location_name,park_type,the_geom","objectid",None),
             ("trees","wrik-xasw","geometry,diameter,species",":id","geometry")]
    with concurrent.futures.ThreadPoolExecutor(2) as hub_pool, concurrent.futures.ThreadPoolExecutor(3) as pool:
        futures=[hub_pool.submit(hub,t) for t in queries]
        futures += [pool.submit(block,t) for t in tasks()]
        for f in concurrent.futures.as_completed(futures): f.result()
    for code,layer in (("48453","edges"),("48453","areawater")):
        download(*tiger(code, layer))
    download("https://prd-tnm.s3.amazonaws.com/StagedProducts/Elevation/13/TIFF/current/n31w098/USGS_13_n31w098.tif","n31w098.tif")

if __name__ == '__main__': fetch()
