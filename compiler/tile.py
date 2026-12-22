"""Tile bytecode. Every command is little-endian and local to the tile centre.

An ordinary city block is cheaper as a small list of outlines than GPU-ready
triangles. The browser worker reconstructs glass, walls and roof normals once.
"""
import gzip
import math
import struct

from shapely.geometry.polygon import orient

SIZE = (8192, 2048, 1024, 512)
UNIT = (1, 4, 8, 16)
SURFACE = {
    "sea": 1, "water": 2, "park": 3, "wood": 4, "lawn": 5,
    "beach": 6, "plaza": 7, "pier": 8, "lot": 9, "court": 10,
    "play": 11, "track": 12, "pool": 13, "fountain": 13, "curb": 14,
    "pond": 31, "bridge": 15, "diamond": 16, "tennis": 17, "garden": 18,
    "paint": 25, "walkbed": 26, "island": 27, "grass": 28, "mark": 29
}
ROAD = {"motorway": 0, "trunk": 0, "primary": 1, "secondary": 2, "tertiary": 3,
        "unclassified": 4, "residential": 4, "living_street": 4, "service": 5,
        "track": 5, "footway": 6, "path": 6, "pedestrian": 7, "cycleway": 8,
        "steps": 6, "bridleway": 6, "busway": 4, "rail": 9, "pierline": 10,
        "stream": 11, "crossing": 12, "sidewalk": 13, "stripe": 14}
POINT = {"tree": 0, "pine": 1, "palm": 2, "bench": 3, "lamp": 4, "signal": 5, "hydrant": 6}


def rings(p):
    # Normals for holes should face the courtyard.
    p = orient(p)
    yield list(p.exterior.coords)[:-1]
    for hole in p.interiors:
        yield list(hole.coords)[:-1]


def clamp(x, limit=255):
    return min(limit, max(0, round(x)))


class Tile:
    def __init__(self, level, i, j, markings=False):
        self.level = level
        self.x = (i + .5)*SIZE[level]
        self.y = (j + .5)*SIZE[level]
        self.q = UNIT[level]
        self.data = bytearray(struct.pack("<4sBhh", b"BP01" if markings else b"BK01", level, i, j))
        self.counts = [0]*6

    def xy(self, x, y):
        return round((x - self.x) * self.q), round((y - self.y) * self.q)

    def sequence(self, points, varying=False, *, half_metre=False):
        data = []
        last = None
        for p in points:
            xy = self.xy(p[0], p[1])
            if half_metre:
                xy = (round(xy[0]*.5)*2, round(xy[1]*.5)*2)
            if xy == last:
                continue
            data.extend(xy)
            if varying:
                data.append(clamp(p[2]*10, 32767))
            last = xy
        count = len(data) // (3 if varying else 2)
        if not count:
            return b"\0\0"
        return struct.pack(f"<H{len(data)}h", count, *data)

    def outline(self, paths, varying=False, *, half_metre=False):
        return struct.pack("<H", len(paths)) + b"".join(
            self.sequence(p, varying, half_metre=half_metre) for p in paths)

    def surface(self, kind, geom):
        self.data += bytes([1, SURFACE[kind]]) + self.outline(list(rings(geom)))
        self.counts[0] += 1

    def path(self, kind, geom, width, lanes=0, flags=0):
        self.data += bytes([2, ROAD[kind], clamp(width*5), clamp(lanes), flags]) + self.sequence(geom.coords)
        self.counts[1] += 1

    def bridge(self,kind,points,width,lanes,flags,way,measured):
        # Only bridge strokes carry a source id. Artists can detach an exact
        # roadway without cutting a hole in another level of an interchange.
        self.data += struct.pack("<BBBBBI",9,ROAD[kind],clamp(width*5),clamp(lanes),
                                 flags|(32 if measured else 0),way)
        self.data += self.sequence(points,varying=measured)
        self.counts[1] += 1

    def building(self, centre, style, seed, levels, height, faces):
        # A zero roof altitude signals a pitched face with per-vertex altitude.
        out = bytearray(struct.pack("<BBBBHhhH", 3, style, seed, clamp(levels), clamp(height*10, 65535),
                                    *self.xy(*centre), len(faces)))
        for h, face in faces:
            out += struct.pack("<H", max(1, clamp(h*10, 65535)) if h else 0)
            # Preserve the anchor used by terrain and replacement masks.
            out += self.outline(face, h == 0, half_metre=self.level == 1)
        self.data += out
        self.counts[2] += 1
        self.counts[5] += len(faces)

    def point(self, name, x, y, size, shade, angle=0, *, form=0):
        # Trees derive their rotation from the seed. The last byte can
        # carry a crown shape instead, at no additional cost per instance.
        variant = form if name == "tree" else round(angle/math.tau * 256) % 256
        self.data += struct.pack("<BBhhBBB", 4, POINT[name], *self.xy(x, y), clamp(size*10),
                                 shade % 256, variant)
        self.counts[3] += 1

    def canopies(self, trees):
        """Three bytes per tree. Two-metre cells plus four bits of height."""
        assert self.level == 1
        cells = {}
        for x, y, _, height, key, _ in trees:
            if height < 8 or not key % 5:
                continue
            i = int((x-self.x+1024)//2)
            j = int((y-self.y+1024)//2)
            if 0 <= i < 1024 and 0 <= j < 1024:
                at = i | j << 10
                cells[at] = max(cells.get(at, 0), clamp(height-4, 15))
        ordered = sorted(cells.items())
        for start in range(0,len(ordered),65535):
            group = ordered[start:start+65535]
            self.data.extend(struct.pack("<BBH",8,1,len(group)))
            for xy, h in group:
                self.data.extend((xy | h << 20).to_bytes(3,"little"))
            self.counts[3] += len(group)

    def fixture(self, position, props):
        kind, x, y, z, width, depth, height, angle = props
        # The roof uses the elevation at the building centroid. Store the
        # centroid for both terrain sampling and landmark replacement masks.
        self.data += struct.pack("<BBhhhhHBBBB", 7, kind, *self.xy(*position),
                                 *self.xy(x, y), clamp(z*10,65535), clamp(width*10),
                                 clamp(depth*10), clamp(height*10),round(angle/math.tau*256)%256)

    def label(self, name, x, y, role, angle=0, rank=0):
        s = name.encode("utf-8")
        if not 1 <= len(s) <= 150:
            return
        self.data += struct.pack("<BBhhBBB", 5, role, *self.xy(x, y),
                                 round(angle/math.tau*256) % 256, clamp(rank), len(s)) + s
        self.counts[4] += 1

    def save(self, path):
        path.parent.mkdir(parents=True, exist_ok=True)
        payload = gzip.compress(self.data, compresslevel=8, mtime=0)
        path.write_bytes(payload)
        return [len(payload), *self.counts]

    def cluster(self, geom, height):
        self.data += bytes([6, clamp(height)]) + self.outline(list(rings(geom)))
