"""Offline source.json archives for individual generated buildings.

One entry per level-3 building command, in the order the SDK reads them.
Always compare the full reconstructed command with the final tile before
issuing a record. The render path and tile format do not need these files.
"""
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor
from contextlib import contextmanager, nullcontext
from functools import lru_cache
import gzip
from hashlib import sha256
from io import BytesIO
import json
import math
import re
import struct
import tarfile

from common import ROOT, City, city_arg
from provenance import data_source, digest, read, register, require, unique, validate
from wire import decode, MAX_BYTES


def member_name(tile, ordinal):
    return f"3/{tile}/{ordinal}/source.json"


def block(tile):
    require(re.fullmatch(r"-?[0-9]+_-?[0-9]+", tile), "Invalid district tile")
    x, y = map(int, tile.split("_"))
    return f"{x//4}_{y//4}"


def commands(packed, tile):
    x, y = map(int, tile.split("_"))
    with gzip.GzipFile(fileobj=BytesIO(packed)) as stream:
        data = stream.read(MAX_BYTES+1)
    require(len(data) <= MAX_BYTES and data[:4] in (b"BK01", b"BK02") and
            data[4:9] == struct.pack("<Bhh", 3, x, y), f"Unexpected tile at {tile}")
    result = []
    decode(data, building_commands=result)
    return result


def describe(city, height_source, authority, ref, tile):
    """Keep measured shapes, inferred roofs and display choices separate."""
    surveys = []
    if city == "new-york":
        if isinstance(ref, str) and ref.startswith("3DEP/"):
            sheets = ref.split("/")[1].split("+")
            if any(not sheet.startswith("2014:") for sheet in sheets):
                surveys.append(("hudson", ref, "Classified roof tiers above local grade in the USGS northeast NJ survey."))
            if any(sheet.startswith("2014:") for sheet in sheets):
                surveys.append(("hudson-2014", ref, "Older USGS Post-Sandy survey. Roof outline and height inferred from locally planar returns."))
            surveys.append(("tiger", "Hudson County 34017", "Reject false roof detections on roadways, rail and water."))
            surveys.append(("nyc-boro", "New York City, five boroughs", "Exclude the New York shore and harbor islands."))
        else:
            require(isinstance(ref, list) and len(ref) == 3 and ref[1],
                    "Rebuild the NYC survey with DOITT identifiers before exporting records")
            bin_id, key, lot = ref
            surveys.append(("nyc-footprints", f"DOITT {key}, BIN {bin_id}", "Plan, roof height if present and construction year."))
            if lot:
                surveys.append(("nyc-pluto", "BBL "+lot, "Lot class, floors and age where available."))
            if height_source == "survey":
                surveys.append(("nyc-model", "DOITT "+key, "Matched CityGML roof faces."))
    elif city == "austin":
        require(authority and isinstance(ref, int) and ref > 0 and height_source in ("flat", "assumed"),
                "Expected an Austin Watershed Protection building OBJECTID")
        surveys.append(("atx-buildings", f"2023 OBJECTID {ref}",
                        "Municipal outline and MAX_HEIGHT where available, converted from US survey feet."))
    elif city == "boston":
        if authority:
            surveys.append(("bos-3d", "Model_ID "+ref, "Building outline and vertical measurements."))
        else:
            surveys.append(("mass-buildings", "STRUCT_ID "+ref, "Regional outline, excluding archived and restricted rows."))
    elif city == "washington-dc":
        require(authority and height_source in ("flat", "assumed"), "Unexpected District building")
        surveys.append(("dc-footprints", f"OBJECTID {ref}", "2023 roof outline and structure class."))
        if height_source == "flat":
            surveys.append(("dc-heights", f"OID_ORIG {ref}", "Median normalized roof elevation in metres."))
    elif city == "san-francisco":
        surveys.append(("sf-footprints", "Filtered row "+ref, "Outline and survey height. Zero-based CSV row in sf16_bldgid order."))
    else:
        raise ValueError(f"Specify the survey mapping for {city}")
    if height_source in ("height", "gable", "hip", "steps", "shed"):
        surveys.append(("usgs-lidar", "District "+block(tile)+", tile "+tile,
                        "Local laser samples for roof estimate ("+height_source+")."))
    require(height_source in ("flat", "assumed", "survey", "newer", "hudson", "height", "gable", "hip", "steps", "shed"),
            f"Unregistered roof input {height_source}")
    return surveys


def document(city, datasets, checked, tile, ordinal, building, ref):
    height_source, authority = building[-2:]
    inputs = describe(city, height_source, authority, ref, tile)
    desc = "Generated building. Facade, light pattern and unmeasured details are illustrative."
    if height_source == "assumed":
        desc += " Height estimated from floor count or footprint."
    return dict(version=1, id=f"{city}/3/{tile}/{ordinal}", license="MIT", origin="survey",
                checked=checked, description=desc,
                sources=[data_source(datasets, *row) for row in inputs])


@contextmanager
def writer(path):
    # No filename, current user or timestamps in the archive, even when
    # compiled in separate worktrees.
    with path.open("wb") as raw, gzip.GzipFile(filename="",fileobj=raw,mode="wb",
                                               mtime=0,compresslevel=6) as compressed:
        with tarfile.open(fileobj=compressed, mode="w|", format=tarfile.USTAR_FORMAT) as tar:
            yield tar


def append(tar, tile, number, doc):
    raw = json.dumps(doc, ensure_ascii=False, separators=(",",":"), allow_nan=False).encode()
    info = tarfile.TarInfo(member_name(tile, number))
    info.size = len(raw)
    tar.addfile(info, BytesIO(raw))


@lru_cache(maxsize=1)
def context(name):
    import pack
    city = City(name)
    pack.setup(city.id, city.out)
    return city, register(city.path), read(city.path/"source.json")["checked"]


def build_archive(task):
    import buildings
    import pack
    import supplement
    from tile import Tile, SIZE
    name, district, paths, use_estimates, directory = task
    city, datasets, checked = context(name)
    i, j = map(int, district.split("_"))
    refs = []
    values = pack.survey_buildings(i*pack.S, j*pack.S, refs)
    if use_estimates:
        values, _ = supplement.read(city, i, j, values)
    records = defaultdict(list)
    for value, ref in zip(values, refs, strict=True):
        x, y = (math.floor(n/SIZE[3]) for n in value[1])
        tile = f"{x}_{y}"
        if block(tile) == district:
            records[tile].append((value, ref))
    result = {}
    filename = directory/(district+".tar.gz")
    temporary = filename.with_suffix(".partial")
    with writer(temporary) as tar:
        for path in paths:
            tile = path.stem
            packed = path.read_bytes()
            rows = commands(packed, tile)
            check = Tile(3, *map(int, tile.split("_")))
            count = 0
            for value, ref in records.pop(tile, []):
                start = len(check.data)
                if not buildings.write(check, value):
                    continue
                require(count < len(rows) and check.data[start:] == rows[count],
                        f"Survey and packed geometry differ in {name}/3/{tile} at building {count}")
                doc = document(name, datasets, checked, tile, count, value, ref)
                validate(doc, doc["id"], datasets)
                append(tar, tile, count, doc)
                count += 1
            require(count == len(rows), f"Unexpected building in {name}/3/{tile}")
            result[tile] = dict(count=count, sha256=sha256(packed).hexdigest())
    require(not records, f"Missing full-detail tiles in {district}")
    temporary.replace(filename)
    return district, dict(sha256=digest(filename), tiles=result)


def generate(city, jobs, use_estimates):
    directory = ROOT/"sources"/city.id
    directory.mkdir(parents=True, exist_ok=True)
    districts = defaultdict(list)
    for path in sorted((city.out/"3").glob("*.bkt")):
        districts[block(path.stem)].append(path)
    require(districts, "Build a city pack before exporting source records")
    tasks = [(city.id, key, paths, use_estimates, directory) for key, paths in sorted(districts.items())]
    archives = {}
    total = 0
    with ProcessPoolExecutor(jobs) as pool:
        for key, entry in pool.map(build_archive, tasks):
            archives[key] = entry
            total += sum(row["count"] for row in entry["tiles"].values())
            if len(archives)%20 == 0:
                print(city.id, len(archives), "/", len(tasks), total, flush=True)
    index = dict(version=1, city=city.id, registerSha256=digest(city.path/"source.json"),
                 count=total, archives=archives)
    (directory/"index.json").write_text(json.dumps(index, sort_keys=True, indent=2)+"\n")
    print(city.id, len(archives), "districts", total, "records")


def entries(tar, tile, count, city, datasets):
    for number in range(count):
        info = tar.next()
        require(info is not None and info.name == member_name(tile, number) and
                info.isfile() and 0 < info.size < 16384, f"Invalid source entry in {city}/{tile}/{number}")
        doc = json.loads(tar.extractfile(info).read(), object_pairs_hook=unique)
        yield validate(doc, f"{city}/3/{tile}/{number}", datasets)


def read_index(city_path, directory):
    index = read(directory/"index.json")
    require(index["city"] == city_path.name and index["registerSha256"] == digest(city_path/"source.json"),
            f"Stale survey index for {city_path.name}")
    return index


def verify_archive(path, entry):
    require(path.is_file() and not path.is_symlink() and digest(path) == entry["sha256"],
            f"Missing or changed survey archive {path}")


def verify_tile(path, row):
    require(path.is_file() and not path.is_symlink() and digest(path) == row["sha256"],
            f"Stale source records for {path}")
    require(type(row["count"]) is int and 0 <= row["count"] <= MAX_BYTES//12, "Invalid building count")


def lookup(city, x, y, ordinal):
    directory = ROOT/"sources"/city.id
    tile = f"{x}_{y}"
    key = block(tile)
    entry = read_index(city.path, directory)["archives"][key]
    path = directory/(key+".tar.gz")
    verify_archive(path, entry)
    row = entry["tiles"][tile]
    verify_tile(city.out/"3"/(tile+".bkt"), row)
    require(0 <= ordinal < row["count"], f"Only {row['count']} buildings in tile {tile}")
    name = member_name(tile, ordinal)
    with tarfile.open(path, "r|gz") as tar:
        for info in tar:
            if info.name == name:
                require(info.isfile() and 0 < info.size < 16384, f"Invalid member {name}")
                doc = json.loads(tar.extractfile(info).read(), object_pairs_hook=unique)
                return validate(doc, f"{city.id}/3/{tile}/{ordinal}", register(city.path))
    raise ValueError("No source record for "+name)


def audit_archives(city_path, out, directory, *, deep=False, published=None):
    index = read_index(city_path, directory)
    datasets = register(city_path)
    total = 0
    tiles = set()
    for key, entry in index["archives"].items():
        require(re.fullmatch(r"-?[0-9]+_-?[0-9]+", key), "Invalid archive name")
        path = directory/(key+".tar.gz")
        verify_archive(path, entry)
        with tarfile.open(path, "r|gz") if deep else nullcontext() as tar:
            for tile, row in sorted(entry["tiles"].items()):
                require(block(tile) == key, "Misplaced tile "+tile)
                filename = out/"3"/(tile+".bkt")
                if published is None:
                    verify_tile(filename, row)
                else:
                    require(published.get(f"{city_path.name}/3/{tile}.bkt", [None])[0] == row["sha256"],
                            f"Stale source records for {filename}")
                    require(type(row["count"]) is int and 0 <= row["count"] <= MAX_BYTES//12, "Invalid building count")
                total += row["count"]
                tiles.add(filename)
                if deep:
                    require(len(commands(filename.read_bytes(), tile)) == row["count"],
                            "Bad source count in "+tile)
                    for doc in entries(tar, tile, row["count"], city_path.name, datasets):
                        pass
            if deep:
                require(tar.next() is None, f"Unexpected member in {path}")
    available = set((out/"3").glob("*.bkt")) if published is None else {
        out.parent/name for name in published if name.startswith(city_path.name+"/3/") and name.endswith(".bkt")}
    require(tiles == available, "Source index and full-detail tile set differ")
    require(set(directory.glob("*.tar.gz")) == {directory/(k+".tar.gz") for k in index["archives"]},
            "Source index and archive set differ")
    require(total == index["count"] and total == json.loads((city_path/"coverage.json").read_text())["footprints"],
            f"Wrong building count for {city_path.name}")
    return total


if __name__ == "__main__":
    parser = city_arg(__doc__)
    parser.add_argument("--jobs", type=int, default=3)
    parser.add_argument("--with-lidar", action="store_true")
    parser.add_argument("--verify", action="store_true")
    args = parser.parse_args()
    c = City(args.city)
    if args.verify:
        print(audit_archives(c.path, c.out, ROOT/"sources"/c.id, deep=True), "verified records")
    else:
        generate(c, args.jobs, args.with_lidar)
