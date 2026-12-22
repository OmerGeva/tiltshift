"""Small, optional intermediate file shared by the lidar pass and packer."""
import gzip
import json
import zlib

SHAPES = ('gable','hip','shed','steps')


def key(building):
    return str(zlib.crc32(building[0].wkb))


def read(city, i, j, buildings):
    path=city.temp/f'estimates/{i}_{j}.json.gz'
    changes, trees, _ = json.loads(gzip.decompress(path.read_bytes()))
    if not changes:
        return buildings,trees
    result=[]
    for b in buildings:
        p,ctr,h,style,variant,levels,faces,source,municipal=b
        if faces or source in ('newer','hudson'):
            result.append(b)
            continue
        record=changes.get(key(b))
        if record is None:
            result.append(b)
            continue
        kind,height,facets=record
        if source=='assumed':
            if height>=52:style=3+variant%2
            levels=max(1,round(height/(3.85 if style in (3,4,5) else 3.1)))
        if kind in ('gable','hip','shed'):
            eaves=min(v[2] for face in facets for v in face[0])
            if levels>1 and eaves/levels<2.34:
                levels=max(1,round(eaves/3.1))
        result.append((p,ctr,height,style,variant,levels,facets,kind,municipal))
    return result,trees
