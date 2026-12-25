"""Audit what ships, then record the results for the license page.

Every model is rebuilt from its recipe in a fresh interpreter that has no
network and logs each file it opens. The result must equal the shipped bytes.
--live also asks the publishers for the current license and building records.
--changed keeps earlier results for models whose recipe, record and files are
the same. A different kind of computer can round a few coordinates differently.
--bundles only makes the downloads with credits again, and runs no recipe.

    PYTHON=.venv/bin/python; $PYTHON tests/website/audit.py --live
"""
from concurrent.futures import ThreadPoolExecutor
from datetime import date
import hashlib, json, os, re, subprocess, sys, tempfile, time, urllib.parse, urllib.request, zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT/"tests/website/audit.json"
sys.dont_write_bytecode = True


def building_numbers(record):
    """Keep BIN lists, skipping footprint IDs, object IDs and ten-digit lots."""
    cleaned = re.sub(r"\b(?:doitt|object)\s*(?:id)?[\s:#-]*\d+\b", " ", record, flags=re.I)
    return re.findall(r"(?<!\d)\d{7}(?!\d)", cleaned)


def rebuild(city, id, out):
    """Child process. Prints the project files read while the recipe runs."""
    os.environ["TILTSHIFT_OUT"] = out
    sys.path.insert(0, str(ROOT/"compiler"))
    import landmarks
    from common import City
    place = City(city)
    path = landmarks.recipe(place.path/"landmarks"/id)
    seen = set()
    library = tuple(str(Path(p).resolve()) for p in {sys.prefix, sys.base_prefix})

    def hook(event, args):
        if event.startswith("socket.") or event in ("subprocess.Popen", "os.system"):
            raise RuntimeError("Blocked "+event)
        if event == "open" and isinstance(args[0], (str, bytes)):
            file = Path(os.fsdecode(args[0])).resolve()
            if not str(file).startswith(library) and not str(file).startswith(str(Path(out).resolve())):
                seen.add(str(file))
    sys.addaudithook(hook)
    sys.stdout = sys.stderr
    landmarks.one(place, path)
    files = sorted(os.path.relpath(f, ROOT) for f in seen if "__pycache__" not in f)
    print(json.dumps(files), file=sys.__stdout__)


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def get(url):
    for wait in (1, 3, None):
        try:
            with urllib.request.urlopen(url, timeout=20) as r:
                return json.load(r)
        except OSError:
            if wait is None:
                raise
            time.sleep(wait)


def model(record, old=None):
    doc = json.loads(record.read_text())
    city, id = doc["id"].split("/")
    receipt = json.loads((ROOT/"tiles"/city/"landmarks"/id/"source.json").read_text())
    shipped = receipt["build"]["sha256"]
    if (old and old["rebuilt"] and old["files"] == shipped
            and old["recipeSha256"] == receipt["build"]["recipeSha256"] == sha(record.with_name(receipt["build"]["recipe"]))
            and all(old[k] == doc[k] for k in ("description", "checked", "license", "sources"))
            and all(sha(ROOT/"tiles"/city/k) == v for k, v in shipped.items())):
        return old
    with tempfile.TemporaryDirectory() as tmp:
        run = subprocess.run([sys.executable, __file__, "--rebuild", city, id, tmp], capture_output=True, text=True)
        if run.returncode:
            raise SystemExit(f"{doc['id']}: {run.stderr[-1500:]}")
        built = {name: sha(Path(tmp)/city/name) for name in shipped if (Path(tmp)/city/name).exists()}
    opened = json.loads(run.stdout)
    # The recipe itself must appear, or the log was not recording.
    assert any(f.endswith((f"{id}/model.py", f"{id}/model.json")) for f in opened), doc["id"]
    allowed = re.compile(rf"compiler/[a-z_]+\.py|cities/{city}/city\.json|cities/{city}/source\.json|cities/{city}/landmarks/{id}/(model\.(py|json)|source\.json)")
    names = {m["id"]: m["name"] for m in json.loads((ROOT/"tiles"/city/"city.json").read_text())["landmarks"]}
    return dict(id=doc["id"], audited=date.today().isoformat(), name=names[id], description=doc["description"], checked=doc["checked"], license=doc["license"],
                sources=doc["sources"], recipe=str(record.with_name(receipt["build"]["recipe"]).relative_to(ROOT)),
                recipeSha256=sha(record.with_name(receipt["build"]["recipe"])), files=shipped,
                onDisk=all(sha(ROOT/"tiles"/city/k) == v for k, v in shipped.items()),
                rebuilt=built == shipped, recipeMatches=sha(record.with_name(receipt["build"]["recipe"])) == receipt["build"]["recipeSha256"],
                otherInputs=[f for f in opened if not allowed.fullmatch(f)])


def live(models, cities):
    bins = sorted({b for m in models for s in m["sources"] if s.get("dataset") == "nyc-footprints" for b in building_numbers(s["record"])})
    rows = []
    # Keep each URL short and well under the publisher's result window.
    for start in range(0, len(bins), 200):
        where = urllib.parse.quote("bin in(%s)" % ",".join(f"'{b}'" for b in bins[start:start+200]))
        rows.extend(get("https://data.cityofnewyork.us/resource/5zhs-2jue.json?$select=bin,name,construction_year,height_roof&$where="+where))
    grants = {}
    sys.path.insert(0, str(ROOT/"compiler"))
    from dc_sources import SURVEYS

    def ask(item):
        city, key, d = item
        if city == "washington-dc" and d["terms"] == "CC-BY-4.0":
            layer = SURVEYS[key]
            if d["url"] != layer.url or d.get("credit") != layer.credit:
                raise ValueError("Unreviewed District citation for "+key)
            layer.check_metadata(get(layer.metadata))
            return city+"/"+key, "CC-BY-4.0"
        if "data.sf.gov" in d["url"]:
            return city+"/"+key, get(d["termsUrl"]).get("licenseId")
        if "data.boston.gov" in d["url"]:
            return city+"/"+key, get(d["termsUrl"])["result"].get("license_id")
        # NYC tables name no license of their own. The portal's FAQ governs them.
        return city+"/"+key, get(d["metadata"]).get("provenance")
    jobs = [(c, k, d) for c, sets in cities.items() for k, d in sets.items() if d.get("metadata")
            or "api/3" in d["termsUrl"] or d["terms"] == "CC-BY-4.0"]
    with ThreadPoolExecutor(4) as pool:
        grants = dict(pool.map(ask, jobs))
    return dict(date=date.today().isoformat(), cited=len(bins), buildings={r["bin"]: r for r in rows}, grants=grants)


def credit_bundle(model):
    """Keep the model and the required survey credits together on download."""
    credits = {s["dataset"]: s for s in model["sources"] if s.get("terms") == "CC-BY-4.0"}
    if not credits:
        return
    city, name = model["id"].split("/")
    if not model["rebuilt"] or not model["onDisk"] or not model["recipeMatches"] or model["otherInputs"]:
        raise ValueError("Unverified model "+model["id"])
    root = ROOT/"tiles"/city
    path = ROOT/"site/home/license/downloads"/city/(name+".zip")
    path.parent.mkdir(parents=True, exist_ok=True)
    lines = [
        model["name"], "",
        "The MIT license covers Tiltshift’s rights in the original model work.",
        "It does not grant rights in third-party designs, artwork or trademarks.",
        "Keep LICENSE and these credits with copies. Indicate any changes you make.",
        "Tiltshift used the public survey records in source.json to build simplified geometry.",
        "The data providers do not endorse this model.", "",
    ]
    public = {s["dataset"] for s in model["sources"] if s.get("terms") == "US-Public-Domain"}
    if "usgs-dem" in public:
        lines.extend(["Data available from U.S. Geological Survey, National Geospatial Program.", ""])
    if "tiger" in public:
        lines.extend(["Regional data from the U.S. Census Bureau, TIGER/Line 2025.", ""])
    for source in credits.values():
        lines.extend([source["credit"], source["url"], source["termsUrl"], ""])
    # Use fixed metadata so checking the same release keeps the same archive.
    with zipfile.ZipFile(path, "w") as archive:
        def put(filename, data):
            archive.writestr(zipfile.ZipInfo(filename), data)
        for file, checksum in model["files"].items():
            if file not in (f"landmarks/{name}.bkm", f"landmarks/{name}-small.bkm") or sha(root/file) != checksum:
                raise ValueError("Unexpected file for "+model["id"])
            put(Path(file).name, (root/file).read_bytes())
        put("source.json", (root/"landmarks"/name/"source.json").read_bytes())
        put("LICENSE", (ROOT/"LICENSE").read_bytes())
        put("CREDITS.txt", "\n".join(lines).encode())
    model["bundle"] = dict(file="/"+path.relative_to(ROOT/"site").as_posix(),
                           bytes=path.stat().st_size, sha256=sha(path))


def bundles():
    doc = json.loads(OUT.read_text())
    for entry in doc["models"]:
        entry.pop("bundle", None)
        credit_bundle(entry)
    OUT.write_text(json.dumps(doc, indent=1, ensure_ascii=False)+"\n")


def main():
    records = sorted((ROOT/"cities").glob("*/landmarks/*/source.json"))
    old = json.loads(OUT.read_text()) if OUT.exists() else {}
    known = {m["id"]: {"audited": old["date"], **m} for m in old.get("models", [])} if "--changed" in sys.argv else {}
    with ThreadPoolExecutor(6) as pool:
        models = list(pool.map(lambda r: model(r, known.get(f"{r.parents[2].name}/{r.parent.name}")), records))
    cities = {p.parent.name: json.loads(p.read_text())["datasets"] for p in sorted((ROOT/"cities").glob("*/source.json"))}
    doc = dict(date=date.today().isoformat(), models=models, cities=cities,
               live=live(models, cities) if "--live" in sys.argv else old.get("live"))
    for entry in models:
        credit_bundle(entry)
    OUT.write_text(json.dumps(doc, indent=1, ensure_ascii=False)+"\n")
    for k in ("rebuilt", "onDisk", "recipeMatches"):
        print(k, sum(m[k] for m in models), "of", len(models), [m["id"] for m in models if not m[k]])
    print("other inputs", {m["id"]: m["otherInputs"] for m in models if m["otherInputs"]})
    if doc["live"]:
        print("buildings found", len(doc["live"]["buildings"]), "of", doc["live"]["cited"])
        print("grants", {g: list(doc["live"]["grants"].values()).count(g) for g in set(doc["live"]["grants"].values())})


if __name__ == "__main__":
    if "--rebuild" in sys.argv:
        rebuild(*sys.argv[2:5])
    elif "--bundles" in sys.argv:
        bundles()
    else:
        main()
