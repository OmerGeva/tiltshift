"""Hold wire.rs to the exact output of compiler/wire.py, on real and damaged tiles.

    python wasm/native/compare.py TILES

A damaged tile may differ in one way: Python returns more bytes than the tile
declares, and wire.rs refuses it. TILES is a folder of published .bkt files.
"""
import argparse, gzip, random, struct, sys
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/"compiler"))
from optimize import build, run
from wire import encode, decode

REFUSED = (ValueError,IndexError,struct.error)


def attempt(work,data):
    try:
        return work(data)
    except REFUSED:
        return None


def reference(path):
    """The live bytes, Python's BK01 and Python's BK02 (None if refused)."""
    file = path.read_bytes()
    live = gzip.decompress(file)
    plain = decode(live)
    packed = attempt(encode,plain)
    again = live[3:4] == b"2" and gzip.compress(packed,compresslevel=9,mtime=0) == file
    return live,plain,packed,again


def damage(job):
    seed,data = job
    r = random.Random(seed)
    data = bytearray(data)
    kind = seed%3
    if kind == 0:
        del data[r.randrange(len(data)):]
    elif kind == 1:
        for _ in range(r.randint(1,3)):
            data[r.randrange(4,len(data))] = r.randrange(256)
    else:
        data[r.randrange(4,min(len(data),60))] ^= 1 << r.randrange(8)
    data = bytes(data)
    return data,attempt(encode,data),attempt(decode,data)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("tiles",type=Path)
    p.add_argument("--jobs",type=int,default=8)
    p.add_argument("--damaged",type=int,default=20000)
    args = p.parse_args()
    binary = build() or sys.exit("Needs Rust")
    paths = sorted(args.tiles.rglob("*.bkt"))
    with ProcessPoolExecutor(args.jobs) as pool:
        rows = list(pool.map(reference,paths,chunksize=32))
        small = [r for row in rows for r in row[:3:2] if r and len(r) < 6000]
        picks = random.Random(7).choices(small,k=args.damaged)
        broken = list(pool.map(damage,enumerate(picks),chunksize=64))
    live,plain,packed,again = zip(*rows)
    second = [(a,b) for a,b in zip(live,packed) if a[3:4] == b"2"]
    print(len(paths),"tiles ·",len(second),"served as BK02/BP02 · Python re-encodes",sum(a == b for a,b in second),
          "exactly ·",sum(again),"gzip files identical ·",packed.count(None),"BK01 refused")
    data,enc,dec = zip(*broken)
    print(len(data),"damaged tiles · Python refuses",enc.count(None),"to encode,",dec.count(None),"to decode")
    tests = [("decode live","decode",live,plain),("encode","encode",plain,packed),
             ("damaged encode","encode",data,enc),("damaged decode","decode",data,dec)]
    failed = False
    with ThreadPoolExecutor(4) as pool:
        results = list(pool.map(lambda t:run(binary,t[1],t[2]),tests))
    for (name,_,source,want),got in zip(tests,results):
        wrong = [(d,w) for d,w,g in zip(source,want,got) if w != g and not
                 (g is None and w and name == "damaged decode" and len(w) > struct.unpack_from("<I",d,9)[0])]
        failed |= bool(wrong)
        same = sum(w == g for w,g in zip(want,got))
        print(name,same,"of",len(want),"equal ·",len(want)-same-len(wrong),"longer than declared ·",len(wrong),"wrong")
    sys.exit(failed)


if __name__ == "__main__":
    main()
