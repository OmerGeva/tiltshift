"""Optimize a static city tree after packing. Safe to rerun on mixed versions."""
from concurrent.futures import ProcessPoolExecutor
from collections import defaultdict
from pathlib import Path
from gzip import compress, decompress
import os

from common import City, city_arg
from wire import encode, decode


def optimize(path: Path):
    original = path.read_bytes()
    size = len(original)
    if size < 384:
        return size,size
    data = decompress(original)
    if data[:4] in (b'BK02',b'BP02'):
        return size,size
    packed = encode(data)
    smaller = compress(packed, compresslevel=9, mtime=0)
    if len(smaller) >= size:
        return size,size
    if decode(decompress(smaller)) != data:
        raise ValueError(f"Round trip failed on {path}")
    tmp = path.with_suffix(f".{os.getpid()}.partial")
    tmp.write_bytes(smaller)
    tmp.replace(path)
    return size,len(smaller)


def main():
    parser = city_arg(__doc__)
    parser.add_argument('--jobs',type=int,default=4)
    args = parser.parse_args()
    city = City(args.city)
    paths = sorted(city.out.glob('*/*.bkt'))
    levels = defaultdict(lambda: [0,0])
    with ProcessPoolExecutor(args.jobs) as pool:
        for path,(before,after) in zip(paths,pool.map(optimize,paths,chunksize=8)):
            counts = levels[path.parent.name]
            counts[0] += before
            counts[1] += after
    for key,(before,after) in levels.items():
        print(city.id,key,before,after,f"{(1-after/before)*100:.1f}% smaller")


if __name__ == "__main__":
    main()
