"""Create or validate one object without writing shared tiles or catalogs."""
import argparse
import json
import math
import re
from pathlib import Path
from urllib.parse import urlparse

from common import City, ROOT

SLUG=r"[a-z0-9]+(?:-[a-z0-9]+)*"


def slug(text):
    if not re.fullmatch(SLUG,text):
        raise argparse.ArgumentTypeError("Use lowercase letters, digits and single dashes")
    return text


def write(path, value):
    path.write_text(json.dumps(value,indent=2,ensure_ascii=False,allow_nan=False)+"\n")


def start(city, obj, name, lon, lat, moving):
    if not city.contains(*city.xy(lon,lat)):
        raise ValueError("Outside this city's local coordinate frame")
    path=city.path/"landmarks"/obj
    path.mkdir(parents=True,exist_ok=False)
    options="motion=[[0,0,0,0],[3,0,0,6],[6,0,0,0]]" if moving else "replace=[]"
    text=f'''"""Original teaching model. Replace the geometry and document the actual site."""
from art import glass, lit, metal

PLACE=dict(name={name!r},at={[lon,lat]},angle=0,group="attraction",
           view=[0,0,12,19.3,53,-28],detail=52,{options})


def build(m):
    # Coordinates in metres. The base is at local street height.
    x=0
    z={5 if moving else 0}
    m.box(x,0,z,8,8,12,glass("4688a6"),top=False)
    m.box(x,0,z+12,8.5,8.5,.55,metal("e1d9c5"))
    m.column(x,0,z+12.55,2.58,2.54,lit("ffa760"),12,1.95)
    if m.detail:
        for i in range(4):
            m.box(x,0,z+1.4+i*2.8,8.12,8.12,.18,metal("c7e1eb"),top=False,bottom=False)
'''
    (path/"model.py").write_text(text)
    write(path/"sources.json",dict(license="MIT",description="Original teaching model. No external geometry.",
                                    sources=[]))
    print(path.relative_to(ROOT))


def provenance(folder):
    doc=json.loads((folder/"sources.json").read_text())
    if doc.get("license")!="MIT" or not doc.get("description","").strip():
        raise ValueError("Record the MIT contribution and the origin of the geometry in sources.json")
    if not isinstance(doc.get("sources"),list):
        raise ValueError("sources must be a list")
    for s in doc["sources"]:
        url=urlparse(s["url"])
        if url.scheme not in ("https","http") or not url.hostname or not s["use"].strip():
            raise ValueError("Each source needs a full URL and a specific use")
        if s["kind"] not in ("data","reference") or not s["terms"].strip():
            raise ValueError("Declare kind (reference or data) and upstream terms")
        if s["kind"]=="data" and re.search(r"ODbL|Open Database License|non.?commercial|no.?derivatives",s["terms"],re.I):
            raise ValueError("Use a separately licensed layer for restricted or share-alike data")
    return doc


def validate_item(item):
    if not item["name"].strip() or not 0<item["zoom"]<=26 or not 0<=item["pitch"]<90:
        raise ValueError("Check name, zoom and pitch")
    if not all(math.isfinite(n) for n in [*item["center"],item["bearing"],item["altitude"]]):
        raise ValueError("All camera coordinates must be finite")


def compile_one(city,obj,directory):
    from landmarks import one, recipe
    src=city.path/"landmarks"/obj
    provenance(src)
    path=recipe(src)
    base=city.out/"city.json"
    if not base.is_file():
        raise ValueError(f"Missing base map at {base}. Select the matching tiles with BOROUGH_OUT.")
    data=json.loads(base.read_text())
    city.out=directory/city.id
    city.out.mkdir(parents=True,exist_ok=True)
    item=one(city,path)
    validate_item(item)
    data["landmarks"]=[m for m in data["landmarks"] if m["id"]!=obj]+[item]
    data["landmarks"].sort(key=lambda m:(m["order"],m["id"]))
    write(city.out/"city.json",data)
    # Use the same public manifest format as a release, but expose it only to
    # this preview. All other requests fall back to the existing city pack.
    print(f"Validated {city.id}/{obj} · {len(item.get('motion',[]))} motion keys")
    return item


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    sub=parser.add_subparsers(required=True,dest="action")
    for action in ("new","check"):
        cmd=sub.add_parser(action)
        cmd.add_argument("city",type=slug)
        cmd.add_argument("id",type=slug)
        if action=="new":
            cmd.add_argument("name")
            cmd.add_argument("longitude",type=float)
            cmd.add_argument("latitude",type=float)
            cmd.add_argument("--moving",action="store_true")
        else:
            cmd.add_argument("--out",type=Path,required=True)
    arg=parser.parse_args()
    try:
        city=City(arg.city)
        if arg.action=="new":
            start(city,arg.id,arg.name,arg.longitude,arg.latitude,arg.moving)
        else:
            compile_one(city,arg.id,arg.out)
    except (KeyError,ValueError,OSError) as exc:
        parser.error(str(exc))


if __name__=="__main__":
    main()
