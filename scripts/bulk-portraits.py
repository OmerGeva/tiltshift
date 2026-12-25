"""Attach or restore gallery portraits for a reviewed, reproducible city-pack build."""
import argparse
import hashlib
import json
import re
import shutil
from pathlib import Path
from zipfile import ZipFile

INDEX = "gallery/inputs.json"
THEMES = ("day", "night")


def hash_file(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def inputs(models):
    models = sorted(models)
    if not models or len(set(models)) != len(models):
        raise ValueError("Expected unique city/model pairs")
    files = {Path("tiles.json"), Path("tests/engine.mjs"), Path("tests/website/portraits.mjs")}
    renderer = Path(".cache/model-review-site")
    for name in ("render.html", "tiltshift.js", "worker.js", "webgpu.js", "mesh.bin"):
        files.add(renderer / name)
    for model in models:
        if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*/[a-z0-9]+(?:-[a-z0-9]+)*", model):
            raise ValueError("Invalid city/model pair")
        city, name = model.split("/")
        tile = Path("tiles") / city
        folder = tile / "landmarks"
        files.update((tile / "city.json", folder / (name + ".bkm"), folder / name / "source.json"))
        far = folder / (name + "-small.bkm")
        if far.exists():
            files.add(far)
    return {"models": models, "inputs": {p.as_posix(): hash_file(p) for p in sorted(files)}}


def names(models):
    for model in models:
        for theme in THEMES:
            yield model + "-" + theme + ".webp"


def check_image(data):
    if not 30 <= len(data) <= 2_000_000 or data[:4] != b"RIFF" or data[8:12] != b"WEBP" or (
            int.from_bytes(data[4:8], "little") + 8 != len(data)):
        raise ValueError("Expected a complete WebP gallery portrait")
    kind = data[12:16]
    if kind == b"VP8X":
        width = 1 + int.from_bytes(data[24:27], "little")
        height = 1 + int.from_bytes(data[27:30], "little")
    elif kind == b"VP8 " and data[23:26] == bytes.fromhex("9d012a"):
        width = int.from_bytes(data[26:28], "little") & 0x3fff
        height = int.from_bytes(data[28:30], "little") & 0x3fff
    elif kind == b"VP8L" and data[20] == 0x2f:
        bits = int.from_bytes(data[21:25], "little")
        width, height = 1 + (bits & 0x3fff), 1 + ((bits >> 14) & 0x3fff)
    else:
        raise ValueError("Unknown gallery portrait encoding")
    if (width, height) != (800, 960):
        raise ValueError("Expected an 800 by 960 gallery portrait")


def pack(original, archive, folder, models):
    receipt = inputs(models)
    with original.open("rb") as src, archive.open("xb") as dest:
        shutil.copyfileobj(src, dest)
    try:
        with ZipFile(archive, "a") as z:
            if INDEX in z.namelist():
                raise ValueError("Archive already contains gallery portraits")
            for name in names(models):
                data = (folder / name).read_bytes()
                check_image(data)
                z.writestr("gallery/" + name, data)
            z.writestr(INDEX, json.dumps(receipt, sort_keys=True))
    except Exception:
        archive.unlink()
        raise


def restore(archive, folder, models):
    with ZipFile(archive) as z:
        if INDEX not in z.namelist():
            return False
        if z.getinfo(INDEX).file_size > 4_000_000 or json.loads(z.read(INDEX)) != inputs(models):
            raise ValueError("Gallery renderer, survey or compiled models differ from the approved review")
        for name in names(models):
            entry = z.getinfo("gallery/" + name)
            if entry.file_size > 2_000_000:
                raise ValueError("Oversized gallery portrait")
            data = z.read(entry)
            check_image(data)
            dest = folder / name
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_bytes(data)
    return True


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    for command in ("pack", "restore"):
        p = commands.add_parser(command)
        if command == "pack":
            p.add_argument("original", type=Path, help="Existing reviewed lot archive")
        p.add_argument("archive", type=Path)
        p.add_argument("folder", type=Path, help="Gallery portraits directory")
        p.add_argument("models", nargs="+", metavar="CITY/ID")
    args = vars(parser.parse_args())
    if args.pop("command") == "pack":
        pack(**args)
    else:
        print("restored" if restore(**args) else "render")
