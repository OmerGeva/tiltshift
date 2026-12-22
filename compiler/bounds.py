"""Small visibility index. Store the tallest feature and overhang in each block.

Rebuild after changing the basemap or elevations. Landmark-only changes never
need this pass. A site may omit the index and use conservative defaults.
"""
import gzip
import math
import struct

from common import City, city_arg
from wire import decode


def unpack_relief(path):
    if not path.exists():
        return lambda x, y: 0
    from relief import read_grid
    step,a,b,grid,scale,cells=read_grid(path)
    rows=grid.tolist()
    raised={}
    for (i,j),data in cells.items():
        cell=((i*step+a)//512,(j*step+b)//512)
        height=max(rows[j][i:i+2]+rows[j+1][i:i+2])
        raised[cell]=max(raised.get(cell,0),height+float(data.max()))
    def local(x, y):
        i, j = (x * 512-a)//step, (y * 512-b)//step
        edge = 512//step + 1
        return max(raised.get((x,y),0),max(max(row[i:i+edge]) for row in rows[j:j+edge]))
    return local


def scan(data):
    data = decode(data)
    version, level, _, _ = struct.unpack_from("<4sBhh", data)
    if version != b"BK01" or level != 3:
        raise ValueError("Expected a fine-resolution tile")
    i, top, extent = 9, 20., 256 + 40
    while i < len(data):
        kind = data[i]
        if kind == 4:
            i += 9
        elif kind == 5:
            i += 9 + data[i+8]
        elif kind == 2:
            n, = struct.unpack_from("<H", data, i+5)
            i += 7 + n*4
        elif kind == 9:
            n, = struct.unpack_from("<H",data,i+9)
            profile=bool(data[i+4]&32)
            if profile and n:
                coords=struct.unpack_from(f"<{3*n}h",data,i+11)
                top=max(top,max(coords[2::3])*.1+2.)
            i+=11+n*(6 if profile else 4)
        elif kind == 1:
            loops, = struct.unpack_from("<H", data, i+2)
            i += 4
            for _ in range(loops):
                n, = struct.unpack_from("<H", data, i)
                i += 2 + n*4
        elif kind == 3:
            h, _, _, faces = struct.unpack_from("<HhhH", data, i+4)
            top = max(top, h*.1)
            i += 12
            for _ in range(faces):
                z, loops = struct.unpack_from("<HH", data, i)
                top = max(top, z*.1)
                i += 4
                for _ in range(loops):
                    n, = struct.unpack_from("<H", data, i)
                    count = n*(2 if z else 3)
                    i += 2
                    coords = struct.unpack_from(f"<{count}h", data, i)
                    if count:
                        if not z:
                            top = max(top, max(coords[2::3])*.1)
                        extent = max(extent, max(coords)/16, -min(coords)/16)
                    i += count*2
        else:
            raise ValueError("Bad tile opcode")
    return top, extent-256


def run(city):
    a, b, c, d = (int(v // 512) for v in city.bounds)
    elevation = unpack_relief(city.out/"terrain.bkh")
    data = bytearray()
    pavement = bytearray()
    for j in range(b, d):
        for i in range(a, c):
            top, pad = scan(gzip.decompress((city.out/f"3/{i}_{j}.bkt").read_bytes()))
            ground = elevation(i, j)
            exists = (city.out / f"paint/{i}_{j}.bkt").is_file()
            extra = top+14 if city.key=='nyc' else 5
            pavement.append(max(1, min(255, math.ceil((ground + extra) / 3))) if exists else 0)
            data.extend((min(255, math.ceil((top+ground+3)/4)),
                         min(255, math.ceil(pad/8))))
    # Fold into the manifest at landmark compile time to avoid an extra round trip.
    (city.out/"bounds.bki").write_bytes(data)
    if any(pavement):
        (city.out / "paint.bki").write_bytes(pavement)
    else:
        (city.out / "paint.bki").unlink(missing_ok=True)
    print(city.id, len(data), "bytes,", len(gzip.compress(data)), "gzip")


if __name__ == "__main__":
    run(City(city_arg(__doc__).parse_args().city))
