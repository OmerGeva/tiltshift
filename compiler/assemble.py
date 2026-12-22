"""Build a complete model overlay in a fresh directory. No GIS rebuild."""
import argparse
import json
from pathlib import Path

from common import City, OUTPUT, ROOT
from landmarks import one, recipes
from object_cli import slug, validate_item, write
from provenance import audit


def assemble(destination):
    if destination.resolve().is_relative_to(OUTPUT.resolve()):
        raise ValueError("Keep the review directory outside the released map")
    audit()
    destination.mkdir(parents=True, exist_ok=False)
    catalog = json.loads((OUTPUT / "catalog.json").read_text())
    entries = {slug(r["id"]): r for r in catalog["cities"]}
    configs = {p.parent.name for p in (ROOT/"cities").glob("*/city.json")}
    if len(entries) != len(catalog["cities"]) or set(entries) != configs:
        raise ValueError("Each city needs one matching entry in the base catalog")
    total = 0
    for name, record in sorted(entries.items()):
        city = City(name)
        data = json.loads((city.out / "city.json").read_text())
        if (name != data["id"] or list(city.origin) != data["origin"] or
                list(city.bounds) != data["bounds"]):
            raise ValueError(f"Coordinate frame differs from the released city pack for {name}")
        city.out = destination / name
        city.out.mkdir()
        items = []
        files = set()
        for path in recipes(city):
            slug(path.parent.name)
            item = one(city, path)
            validate_item(item)
            paths = {item[k] for k in ("file", "overview") if k in item}
            if files.intersection(paths):
                raise ValueError(f"Two models use the same binary path in {name}")
            files.update(paths)
            items.append(item)
        items.sort(key=lambda i: (i["order"], i["id"]))
        data["landmarks"] = items
        keys = ("id", "name", "center", "zoom", "pitch", "bearing", "altitude", "group", "frame", "order")
        record["places"] = [{k:item[k] for k in keys} for item in sorted(items, key=lambda item: item["group"] == "detail")]
        write(city.out / "city.json", data)
        total += len(items)
    write(destination / "catalog.json", catalog)
    print(f"Review overlay · {total} objects in {len(entries)} city packs")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    assemble(parser.parse_args().out)
