"""Build the isolated house scene from the repository root with PYTHONPATH=compiler."""

from pathlib import Path

from shapely.geometry import box
from shapely.affinity import rotate
from common import City, ROOT
from landmarks import run
from provenance import audit
from tile import SIZE, Tile


def build():
    if ROOT != Path(__file__).resolve().parent:
        raise SystemExit("Set TILTSHIFT_PROJECT=examples/somerset")
    audit()
    city = City("somerset")
    run(city)
    # One local lawn, clipped at each level so tiles share the same edges.
    lawn = rotate(box(-15, -22, 18, 22), 5.3, origin=(0, 0))
    for level, width in enumerate(SIZE):
        for i in (-1, 0):
            for j in (-1, 0):
                tile = Tile(level, i, j)
                region = box(i * width, j * width, (i + 1) * width, (j + 1) * width)
                tile.surface("lawn", lawn.intersection(region))
                tile.save(city.out / str(level) / f"{i}_{j}.bkt")


if __name__ == "__main__":
    build()
