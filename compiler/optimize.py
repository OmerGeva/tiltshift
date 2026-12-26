"""Optimize a static city tree after packing. Safe to rerun on mixed versions.

Uses the Rust twin of wire.py if rustc is installed, and wire.py if not. Both
write the same bytes.
"""
from concurrent.futures import ProcessPoolExecutor
from collections import defaultdict
from functools import partial
from hashlib import sha256
from pathlib import Path
from gzip import compress, decompress
from struct import pack, unpack_from
import os
import subprocess

from common import CACHE, City, city_arg
from wire import encode, decode

SOURCE = Path(__file__).resolve().parents[1]/'wasm/native/wire.rs'
RUSTC = ('rustc','--edition','2024','-C','opt-level=3','-C','codegen-units=1','-C','lto=fat','-C','panic=abort')
BATCH = 64


def build():
    """The compiled wire.rs, or None without a Rust compiler that can build it."""
    env = {**os.environ,'RUSTUP_AUTO_INSTALL':'0'}
    try:
        version = subprocess.run(['rustc','-vV'],capture_output=True,check=True,env=env).stdout
    except (OSError,subprocess.CalledProcessError):
        return None
    key = sha256(SOURCE.read_bytes()+version+' '.join(RUSTC).encode()).hexdigest()[:16]
    binary = CACHE/f'wire-{key}'
    if not binary.exists():
        binary.parent.mkdir(parents=True,exist_ok=True)
        tmp = binary.with_suffix(f'.{os.getpid()}.partial')
        done = subprocess.run([*RUSTC,'-o',tmp,SOURCE],capture_output=True,text=True,env=env)
        if done.returncode:
            print(done.stderr)
            return None
        tmp.replace(binary)
    return binary


def run(binary,mode,tiles):
    """Encode or decode a batch natively. A refused tile gives None."""
    frames = b''.join(pack('<I',len(t))+t for t in tiles)
    out = subprocess.run([binary,mode],input=frames,stdout=subprocess.PIPE,check=True).stdout
    result = []
    i = 0
    while i < len(out):
        n, = unpack_from('<I',out,i)
        i += 4
        if n == 0xffffffff:
            result.append(None)
        else:
            result.append(out[i:i+n])
            i += n
    if len(result) != len(tiles):
        raise ValueError('Native encoder lost a tile')
    return result


def optimize(path: Path,binary=None):
    return optimize_all([path],binary)[0]


def optimize_all(paths,binary=None):
    """Rewrite tiles which get smaller. Returns the size of each before and after."""
    sizes = []
    todo = []
    for path in paths:
        original = path.read_bytes()
        size = len(original)
        sizes.append((size,size))
        if size < 384:
            continue
        data = decompress(original)
        if data[:4] not in (b'BK02',b'BP02'):
            todo.append((len(sizes)-1,path,data))
    tiles = [data for _,_,data in todo]
    packed = run(binary,'encode',tiles) if binary else map(encode,tiles)
    ready = []
    for (n,path,data),new in zip(todo,packed):
        if new is None:
            encode(data)  # Python says why
            raise ValueError(f"Native encoder refused {path}")
        smaller = compress(new, compresslevel=9, mtime=0)
        if len(smaller) < sizes[n][0]:
            ready.append((n,path,data,smaller))
    unzipped = [decompress(smaller) for *_,smaller in ready]
    back = run(binary,'decode',unzipped) if binary else map(decode,unzipped)
    for (n,path,data,smaller),again in zip(ready,back):
        if again != data:
            raise ValueError(f"Round trip failed on {path}")
        tmp = path.with_suffix(f".{os.getpid()}.partial")
        tmp.write_bytes(smaller)
        tmp.replace(path)
        sizes[n] = sizes[n][0],len(smaller)
    return sizes


def main():
    parser = city_arg(__doc__)
    parser.add_argument('--jobs',type=int,default=4)
    args = parser.parse_args()
    city = City(args.city)
    paths = sorted(city.out.glob('*/*.bkt'))
    batches = [paths[i:i+BATCH] for i in range(0,len(paths),BATCH)]
    levels = defaultdict(lambda: [0,0])
    binary = build()
    if not binary:
        print('No native encoder, so this takes longer. Install Rust 1.85 or later to speed it up.')
    with ProcessPoolExecutor(args.jobs) as pool:
        for batch,sizes in zip(batches,pool.map(partial(optimize_all,binary=binary),batches)):
            for path,(before,after) in zip(batch,sizes):
                counts = levels[path.parent.name]
                counts[0] += before
                counts[1] += after
    for key,(before,after) in levels.items():
        print(city.id,key,before,after,f"{(1-after/before)*100:.1f}% smaller")


if __name__ == "__main__":
    main()
