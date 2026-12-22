"""Small modelling vocabulary. Distances are metres. Z points up.

Solids take their bottom Z. A wall walks from A to B with local positive
depth to its right. All tints are sRGB. Keep large, distant shapes in both
levels of detail, and gate additional close-up work with model.detail.
"""
from contextlib import contextmanager
from dataclasses import dataclass
from math import sin, cos, pi, sqrt, hypot, tau
from typing import NamedTuple
import numpy as np
import mapbox_earcut as earcut


class Paint(NamedTuple):
    color: str
    kind: int = 64


def lit(color): return Paint(color, 65)
def glass(color): return Paint(color, 66)
def clear_glass(color): return Paint(color, 111)
def silvered(color): return Paint(color, 112)
def window(color): return Paint(color, 67)
def water(color): return Paint(color, 68)
def glow(color): return Paint(color, 69)
def metal(color): return Paint(color, 70)
def washed(color): return Paint(color, 71)
def warm(color): return Paint(color, 72)
def curtain(color): return Paint(color, 73)
def cascade(color): return Paint(color, 74)
def alabaster(color): return Paint(color, 75)
def mirror(color): return Paint(color, 76)
def floodlit(color): return Paint(color, 77)
def masonry(color): return Paint(color, 78)
# 79 is the grille on a roof fixture.
def brick(color): return Paint(color, 80)
def ashlar(color): return Paint(color, 81)
def standing_seam(color): return Paint(color, 82)
def shingle(color): return Paint(color, 83)
def spray(color): return Paint(color, 84)
def brass(color): return Paint(color, 85)
def ceramic(color): return Paint(color, 86)
def leaf(color): return Paint(color, 87)
def curved_glass(color): return Paint(color, 88)
def seats(color): return Paint(color, 89)  # quads, first edge along the row
def turf(color): return Paint(color, 90)
def clay(color): return Paint(color, 91)
def display(color): return Paint(color, 92)
def pavers(color): return Paint(color, 93)
def lit_stone(color): return Paint(color, 94)
def setts(color): return Paint(color, 95)
def pavement(color):
    """A road, trail or bridge surface that can receive a route on the map."""
    return Paint(color.color if isinstance(color, Paint) else color, 110)


def circle(x, y, r, n=24, phase=0):
    return [(x+r*cos(phase+tau*i/n), y+r*sin(phase+tau*i/n)) for i in range(n)]


def rectangle(x, y, w, d, a=0):
    return [(x+u*cos(a)-v*sin(a), y+u*sin(a)+v*cos(a))
            for u, v in ((-w/2, -d/2), (w/2, -d/2), (w/2, d/2), (-w/2, d/2))]


def scale(ring, k, x=0, y=0):
    return [(x+(a-x)*k, y+(b-y)*k) for a, b in ring]


def edges(ring):
    return zip(ring, ring[1:] + ring[:1])


def along(a, b, t):
    return tuple(x+(y-x)*t for x, y in zip(a, b))


def convex_parts(ring):
    """Turn a simple concave footprint into a short list of ground cuts.

    Earcut gives non-overlapping triangles. Dissolve an internal edge only
    if the resulting polygon can still be clipped with half planes.
    """
    points = np.asarray(ring, dtype=np.float64)
    ends = np.array([len(ring)], dtype=np.uint32)
    cells = earcut.triangulate_float64(points, ends).reshape(-1, 3).tolist()

    def left(i, j, k):
        x, y = ring[i]
        u, v = ring[j]
        a, b = ring[k]
        return (u-x)*(b-v) - (v-y)*(a-u) > 1e-6

    def join():
        owner = {}
        for i, cell in enumerate(cells):
            for a, (u, v) in enumerate(edges(cell)):
                if (v, u) in owner:
                    j, b = owner[v, u]
                    other = cells[j]
                    first = cell[a+1:] + cell[:a+1]
                    second = other[b+1:] + other[:b+1]
                    if left(first[-2], u, second[1]) and left(second[-2], v, first[1]):
                        cells[j] = first[:-1] + second[:-1]
                        cells.pop(i)
                        return True
                owner[u, v] = i, a
        return False

    while join():
        pass
    return [[ring[i] for i in cell] for cell in cells]


def color_of(tint):
    color, mode = tint if isinstance(tint, Paint) else (tint, 64)
    color = color.lstrip("#")
    if len(color) != 6 or not (64 <= mode <= 95 or mode in (110, 111, 112)) or mode == 79:
        raise ValueError(f"Invalid paint: {tint}")
    return mode | (int(color[0:2], 16) << 8) | (int(color[2:4], 16) << 16) | (int(color[4:6], 16) << 24)


class Model:
    def __init__(self, detail=True):
        self.faces = []
        self.lights = []
        self.trees = []
        self.wires = []
        self.detail = detail
        self._drape = False

    @contextmanager
    def drape(self):
        """Draw on the local terrain. Flat surfaces are split to follow the slope."""
        old, self._drape = self._drape, True
        try:
            yield
        finally:
            self._drape = old

    def light(self, x, y, z, radius, tint="ffb968", bulb=False):
        """A pool of additive light. Optional small luminous core at the source."""
        if not 0.1 <= radius <= 3276:
            raise ValueError("Light radius is in metres, between 0.1 and 3276")
        self.lights.append((x, y, z, radius if bulb else -radius, tint, self._drape))

    def tree(self, x, y, z, height, species=""):
        """Share the map's tree meshes, palettes and distance thresholds."""
        from planting import canopy
        from zlib import crc32
        if not 0 < height < 100:
            raise ValueError("Tree height must be in metres")
        shape = canopy(species)
        if shape is not None:
            kind, form = shape
            seed = crc32(f"{x:.1f}/{y:.1f}".encode()) & 255
            self.trees.append((x, y, z, height, ("tree","pine","palm").index(kind),
                               form, seed, self._drape))

    def wire(self, a, b, radius, tint):
        """A thin, straight cable. The renderer integrates its projected
        coverage per pixel, even when a cable is much thinner than a pixel.
        For thick beams that cast shadows and have depth, use beam().
        """
        if self._drape:
            raise ValueError("Cables use absolute model heights")
        if not .001 <= radius <= 2:
            raise ValueError("Cable radius must be between .001 and 2 m")
        if len(a)!=3 or len(b)!=3 or not np.isfinite([a,b]).all():
            raise ValueError("Invalid cable endpoints")
        self.wires.append((a,b,radius,tint))

    def tri(self, a, b, c, tint):
        self.faces.append((a, b, c, color_of(tint) | (128 if self._drape else 0)))

    def quad(self, a, b, c, d, tint):
        self.tri(a, b, c, tint)
        self.tri(a, c, d, tint)

    def cap(self, ring, z, tint, holes=()):
        points = ring + [p for path in holes for p in path]
        indices = np.cumsum([len(ring)] + [len(path) for path in holes], dtype=np.uint32)
        xy = np.array(points, dtype=np.float64)
        xyz = [(x, y, z) for x, y in points]
        for i, j, k in earcut.triangulate_float64(xy, indices).reshape(-1, 3):
            self.tri(xyz[i], xyz[j], xyz[k], tint)

    def sides(self, ring, z, roof, top, tint):
        if len(ring) != len(roof):
            raise ValueError("Rings must have matching vertex counts")
        for (a, b), (c, d) in zip(edges(ring), edges(roof)):
            self.quad((*a, z), (*b, z), (*d, top), (*c, top), tint)

    def prism(self, ring, z, top, tint, cap=None, roof=None, bottom=False):
        upper = ring if roof is None else roof
        self.sides(ring, z, upper, top, tint)
        if cap is not False:
            self.cap(upper, top, cap or tint)
        if bottom:
            self.cap(ring, z, tint)

    def box(self, x, y, z, w, d, h, tint, angle=0, top=None, bottom=True):
        v = rectangle(x, y, w, d, angle)
        self.sides(v, z, v, z+h, tint)
        if top is not False:
            self.quad(*[(*p, z+h) for p in v], top or tint)
        if bottom:
            self.quad(*[(*p, z) for p in v[::-1]], tint)

    def column(self, x, y, z, r, h, tint, n=12, upper=None, cap=None, phase=0):
        a = circle(x, y, r, n, phase)
        b = circle(x, y, r if upper is None else upper, n, phase)
        self.sides(a, z, b, z+h, tint)
        if cap is not False and upper != 0:
            self.cap(b, z+h, cap or tint)

    def lathe(self, x, y, profile, tint, n=24):
        for (r1, z1), (r2, z2) in zip(profile, profile[1:]):
            self.column(x, y, z1, r1, z2-z1, tint, n=n, upper=r2, cap=False)

    def dome(self, x, y, z, r, height, tint, n=28, steps=9):
        self.lathe(x, y, [(r*cos(pi*i/(2*steps)), z+height*sin(pi*i/(2*steps)))
                         for i in range(steps+1)], tint, n)

    def ellipsoid(self, x, y, z, rx, ry, rz, tint, n=10, rows=6, angle=0):
        """Radii on three local axes. The centre lies halfway up the shape."""
        ca, sa = cos(angle), sin(angle)
        prev = []
        for j in range(rows+1):
            t = pi*(j/rows-.5)
            ring = []
            for i in range(n):
                a = tau*(i+.5*j)/n
                u, v = rx*cos(a)*cos(t), ry*sin(a)*cos(t)
                ring.append((x+u*ca-v*sa, y+v*ca+u*sa, z+rz*sin(t)))
            if j:
                for i in range(n):
                    k = (i+1)%n
                    if j>1: self.tri(prev[i],prev[k],ring[i],tint)
                    if j<rows: self.tri(ring[i],prev[k],ring[k],tint)
            prev = ring

    def beam(self, a, b, r, tint, n=5, r2=None):
        x, y, z = (q-p for p, q in zip(a, b))
        length = hypot(x, y, z)
        if length < .00001:
            return
        dx, dy, dz = x/length, y/length, z/length
        width = hypot(dx, dy)
        u, v = (-dy/width, dx/width) if width else (1., 0.)
        points = []
        for i in range(n):
            c, s = cos(tau*i/n), sin(tau*i/n)
            vec = (u*c-dz*v*s, v*c+dz*u*s, (dx*v-dy*u)*s)
            points.append((tuple(q+r*t for q, t in zip(a, vec)),
                           tuple(q+(r if r2 is None else r2)*t for q, t in zip(b, vec))))
        for (a1, a2), (b1, b2) in edges(points):
            self.quad(a1, b1, b2, a2, tint)

    def rail(self, path, r, tint, n=5, loop=False):
        for a, b in zip(path, path[1:]+(path[:1] if loop else [])):
            self.beam(a, b, r, tint, n)

    def edge(self, ring, z, radius, tint, n=5):
        self.rail([(*p, z) for p in ring], radius, tint, n, True)

    def wall(self, a, b):
        return Wall(self, a, b)

    def walls(self, ring):
        return [self.wall(a, b) for a, b in edges(ring)]


@dataclass
class Wall:
    model: Model
    a: tuple
    b: tuple

    def __post_init__(self):
        dx, dy = self.b[0]-self.a[0], self.b[1]-self.a[1]
        self.length = hypot(dx, dy)
        self.angle = np.arctan2(dy, dx)
        self.cs, self.sn = dx/self.length, dy/self.length

    def xy(self, s, out=0):
        return (self.a[0]+s*self.cs+out*self.sn, self.a[1]+s*self.sn-out*self.cs)

    def pt(self, s, z, out=0):
        return (*self.xy(s, out), z)

    def panel(self, s, z, w, h, tint, out=.035):
        self.model.quad(self.pt(s-w/2, z, out), self.pt(s+w/2, z, out),
                        self.pt(s+w/2, z+h, out), self.pt(s-w/2, z+h, out), tint)

    def box(self, s, z, w, depth, h, tint, out=0, top=None):
        self.model.box(*self.xy(s, out), z, w, depth, h, tint, self.angle, top)

    def row(self, n, z, h, width, tint, margin=0, out=.045):
        for i in range(n):
            s = margin+(self.length-2*margin)*(i+.5)/n
            self.panel(s, z, width, h, tint(i) if callable(tint) else tint, out)

    def arch(self, s, z, width, h, tint, out=.05, n=10):
        self.panel(s, z, width, h-width/2, tint, out)
        centre = self.pt(s, z+h-width/2, out)
        for i in range(n):
            def at(j):
                return self.pt(s+width*.5*cos(pi*j/n), z+h+width*.5*(sin(pi*j/n)-1), out)
            self.model.tri(centre, at(i), at(i+1), tint)

    def clock(self, s, z, r, out=.1, face=None, ink="354052", hour=10, minute=9):
        m = self.model
        def at(a, distance, d=0):
            return self.pt(s+distance*sin(a), z+distance*cos(a), out+d)
        for i in range(36):
            m.tri(at(0, 0), at(tau*(i+1)/36, r), at(tau*i/36, r), face or washed("fff2d0"))
            m.beam(at(tau*i/36, r), at(tau*(i+1)/36, r), r*.053, ink)
        for i in range(12):
            m.beam(at(tau*i/12, r*.73, .03), at(tau*i/12, r*.92, .03), r*.032, ink)
        for a, length in ((tau*(hour+minute/60)/12, .47), (tau*minute/60, .7)):
            m.beam(at(a, -r*.11, .09), at(a, r*length, .09), r*.045, ink)
