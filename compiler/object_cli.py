"""Create or validate one object without writing shared tiles or catalogs."""
import argparse
import json
import math
import re
from pathlib import Path
from datetime import date
from provenance import audit, data_source, register

from common import City, ROOT, compact_json, place_links

SLUG=r"[a-z0-9]+(?:-[a-z0-9]+)*"


def slug(text):
    if not re.fullmatch(SLUG,text):
        raise argparse.ArgumentTypeError("Use lowercase letters, digits and single dashes")
    return text


def write(path, value):
    path.write_text(json.dumps(value,indent=2,ensure_ascii=False,allow_nan=False)+"\n")


def start(city, obj, name, lon, lat, moving, invented=False):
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
    write(path/"source.json",dict(version=1,id=f"{city.id}/{obj}",license="MIT",
        origin="invented" if invented else "draft",checked=date.today().isoformat(),
        description="Original teaching object with invented proportions." if invented else "",
        sources=[]))
    print(path.relative_to(ROOT))
    if not invented:
        print("Complete source.json with the actual inputs before checking this model.")


def cite(city, obj, key, record, use):
    path=city.path/"landmarks"/obj/"source.json"
    doc=json.loads(path.read_text())
    entry=data_source(register(city.path),key,record,use)
    if entry not in doc["sources"]:
        doc["sources"].append(entry)
        write(path,doc)
    print("Check record, use, origin, description and checked date in",path)


def validate_item(item):
    if not item["name"].strip() or not 0<item["zoom"]<=26 or not 0<=item["pitch"]<90:
        raise ValueError("Check name, zoom and pitch")
    if not all(math.isfinite(n) for n in [*item["center"],item["bearing"],item["altitude"]]):
        raise ValueError("All camera coordinates must be finite")


def compile_one(city,obj,directory):
    from landmarks import one, recipe
    src=city.path/"landmarks"/obj
    path=recipe(src)
    base=city.out/"city.json"
    if not base.is_file():
        raise ValueError(f"Missing base map at {base}. Select the matching tiles with TILTSHIFT_OUT.")
    data=json.loads(base.read_text())
    city.out=directory/city.id
    city.out.mkdir(parents=True,exist_ok=True)
    from lot import save
    save(city,path)
    item=one(city,path)
    validate_item(item)
    data["landmarks"]=[m for m in data["landmarks"] if m["id"]!=obj]+[item]
    data["landmarks"].sort(key=lambda m:(m["order"],m["id"]))
    write(city.out/"city.json",data)
    # Use the same public manifest format as a release, but expose it only to
    # this preview. All other requests fall back to the existing city pack.
    print(f"Validated {city.id}/{obj} · {len(item.get('motion',[]))} motion keys")
    return item


def add(city,obj):
    """Put one object into the local tiles and catalog, and nothing else.
    The other packs stay byte for byte the same, so a release stays small."""
    data=json.loads((city.out/"city.json").read_text())
    before={m["id"]:m for m in data["landmarks"]}
    root=city.out.parent
    item=compile_one(city,obj,root)
    if "overview" not in item:
        (city.out/"landmarks"/f"{obj}-small.bkm").unlink(missing_ok=True)
    (city.out/"source.json").write_bytes((city.path/"source.json").read_bytes())
    data=json.loads((city.out/"city.json").read_text())
    # The first object is also where the city opens.
    data["home"]={k:data["landmarks"][0][k] for k in data["home"]}
    write(city.out/"city.json",data)
    path=root/"catalog.json"
    catalog=json.loads(path.read_text())
    entry=next(c for c in catalog["cities"] if c["id"]==city.id)
    entry["home"]=data["home"]
    entry["places"]=place_links(data["landmarks"])
    path.write_bytes(compact_json(catalog)+b"\n")
    print(("Updated " if obj in before else "Added ")+f"{city.id}/{obj} in {root}")


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    sub=parser.add_subparsers(required=True,dest="action")
    sources=sub.add_parser("sources")
    sources.add_argument("--release",action="store_true")
    sources.add_argument("--preview",metavar="URL",help="Check the release and compare the served model files")
    lookup_parser = sub.add_parser("lookup", help="Read one generated building's source.json")
    lookup_parser.add_argument("city", type=slug)
    for field in ("x","y","ordinal"):
        lookup_parser.add_argument(field, type=int)
    for action in ("new","check","cite","add"):
        cmd=sub.add_parser(action)
        cmd.add_argument("city",type=slug)
        cmd.add_argument("id",type=slug)
        if action=="new":
            cmd.add_argument("name")
            cmd.add_argument("longitude",type=float)
            cmd.add_argument("latitude",type=float)
            cmd.add_argument("--moving",action="store_true")
            cmd.add_argument("--invented",action="store_true")
        elif action=="cite":
            cmd.add_argument("dataset",type=slug)
            cmd.add_argument("record")
            cmd.add_argument("use")
        elif action=="check":
            cmd.add_argument("--out",type=Path,required=True)
    arg=parser.parse_args()
    try:
        if arg.action=="sources":
            audit(arg.release,preview=arg.preview)
            return
        city=City(arg.city)
        if arg.action=="lookup":
            from records import lookup
            print(json.dumps(lookup(city,arg.x,arg.y,arg.ordinal),indent=2,ensure_ascii=False))
        elif arg.action=="new":
            start(city,arg.id,arg.name,arg.longitude,arg.latitude,arg.moving,arg.invented)
        elif arg.action=="cite":
            cite(city,arg.id,arg.dataset,arg.record,arg.use)
        elif arg.action=="add":
            add(city,arg.id)
        else:
            compile_one(city,arg.id,arg.out)
    except (KeyError,ValueError,OSError) as exc:
        parser.error(str(exc))


if __name__=="__main__":
    main()
