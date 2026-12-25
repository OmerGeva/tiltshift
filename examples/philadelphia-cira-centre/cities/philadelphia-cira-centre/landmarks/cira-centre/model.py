"""Cira Centre, Philadelphia. A glass prism with two sloping corner cuts.

The origin is the middle of the base, at plaza level. Arch Street and 30th
Street Station are on the negative Y side. Every large face is a plane fitted
to the 2015 federal lidar, so the silhouette is the intersection of ten planes.
"""
from math import hypot

from art import glass, lit, metal, silvered, warm

PLACE = dict(
    name="Cira Centre",
    at=[-75.18246214, 39.95733044],
    angle=-9.0,
    group="building",
    view=[2, 0, 62, 17.6, 62, -42],
    detail=60,
    anchor=[8, 0, 134],
    replace=[[(-35.1, -18.35), (35.1, -18.35), (35.1, 18.3), (-35.1, 18.3)]],
    lot=dict(ground=[-36.2, -19.7, 36.7, 18.7], surface="plaza"),
)

# Outward normal and offset of each face: nx*x + ny*y + nz*z <= d, in metres.
SOUTH = (0, -1, 0, 18.39)
EAST = (1, 0, -.0342, 35.15)             # leans out toward the top
NORTH = (0, 1, 0, 18.38)
WEST = (-1, 0, -.012, 35.12)
SE = (.7193, -.6883, .0939, 37.94)       # starts at a point on the plaza
NW = (-.8941, .4421, .072, 39.53)
ROOF_N = (-.23423, .37976, 1, 125.67)
ROOF_S = (-.13978, -.40228, 1, 125.87)
BASE = (0, 0, -1, 0)
SOLID = [SOUTH, EAST, NORTH, WEST, SE, NW, ROOF_N, ROOF_S, BASE]

LOBBY = 14.4
FLOOR = 4.12
MODULE = 1.524
VISION = 2.2                             # clear glass above each floor line

SKIN = silvered("8cafca")
BAND = silvered("7ca0bd")
PALE = silvered("a3c1d6")                # the sloping facets catch more sky
PALE_BAND = silvered("93b3ca")
LINE = silvered("5f7f9b")
FIN = silvered("9bbad1")
EDGE = metal("c3ccd2")
LOUVER = "adb5ba"
RIB = "98a2a9"
OPENING = glass("39434b")
ROOM = warm("86a9c4")
HALL = warm("86a9c4")
LED = lit("7aa6dc")
STEEL = metal("b8bfc3")


def dot(a, b):
    return sum(p*q for p, q in zip(a, b))


def trim(poly, a, b, c):
    """Keep the part of a flat polygon where a*s + b*t <= c."""
    out = []
    for p, q in zip(poly, poly[1:]+poly[:1]):
        u, v = a*p[0]+b*p[1]-c, a*q[0]+b*q[1]-c
        if u <= 0:
            out.append(p)
        if u*v < 0:
            k = u/(u-v)
            out.append((p[0]+k*(q[0]-p[0]), p[1]+k*(q[1]-p[1])))
    return out


class Face:
    """One plane of the solid. s runs level to the right, t runs up the slope."""

    def __init__(self, m, plane):
        self.m = m
        *n, d = plane
        size = hypot(*n)
        self.n = n = tuple(v/size for v in n)
        flat = hypot(n[0], n[1])
        self.right = (-n[1]/flat, n[0]/flat, 0)
        self.up = (-n[2]*self.right[1], n[2]*self.right[0], flat)
        self.o = tuple(v*d/size for v in n)
        self.poly = [(-300, -300), (300, -300), (300, 300), (-300, 300)]
        for other in SOLID:
            if other is not plane:
                k = other[:3]
                self.poly = trim(self.poly, dot(k, self.right), dot(k, self.up),
                                 other[3]-dot(k, self.o))
        self.s0, self.s1 = (f(p[0] for p in self.poly) for f in (min, max))

    def t(self, z):
        return (z-self.o[2])/self.up[2]

    def at(self, s, t, out=0):
        return tuple(o+s*r+t*u+out*n for o, r, u, n in zip(self.o, self.right, self.up, self.n))

    def clip(self, s0, s1, t0, t1):
        poly = self.poly
        for k in ((-1, 0, -s0), (1, 0, s1), (0, -1, -t0), (0, 1, t1)):
            poly = trim(poly, *k)
        return poly

    def fill(self, poly, paint, out=0):
        p = [self.at(*q, out) for q in poly]
        for i in range(1, len(p)-1):
            self.m.tri(p[0], p[i], p[i+1], paint)

    def patch(self, s0, s1, t0, t1, paint, out):
        self.fill(self.clip(s0, s1, t0, t1), paint, out)

    def whole(self, s0, s1, t0, t1):
        """True if a small panel sits entirely inside the face."""
        poly = self.clip(s0, s1, t0, t1)
        area = sum(a[0]*b[1]-b[0]*a[1] for a, b in zip(poly, poly[1:]+poly[:1]))/2
        return area > .995*(s1-s0)*(t1-t0)


def chance(*key):
    """A repeatable number from 0 to 1 for one room."""
    h = 2166136261
    for k in key:
        h = (h ^ (k+977))*16777619 & 0xffffffff
        h ^= h >> 13
    return (h*2654435761 & 0xffffffff)/2**32


def rooms(f, side):
    """Small groups of occupied bays. Both levels of detail share them."""
    count = int((f.s1-f.s0)/MODULE)
    for j in range(28):
        z = LOBBY+j*FLOOR
        busy = .1+.3*chance(side, j, 5)**2
        i = run = 0
        while i < count:
            size = 1+int(3.6*chance(side, j, i, 1))
            a = f.s0+i*MODULE+.12
            b = a+size*MODULE-.24
            run = run+1 if chance(side, j, i, 2) < busy and run < 2 else 0
            if run:
                t0, t1 = f.t(z+.3), f.t(z+VISION-.1)
                if f.whole(a, b, t0, t1):
                    f.patch(a, b, t0, t1, ROOM, .12)
            i += size


def points(f):
    """The grid of LED points behind the four main walls. The facets stay dark."""
    step, skip, r = (2*MODULE, 1, .16) if f.m.detail else (4*MODULE, 2, .32)
    middle = (f.s0+f.s1)/2
    n = int((f.s1-f.s0)/step/2)+1
    for j in range(0, 28, skip):
        t = f.t(LOBBY+j*FLOOR+VISION+.95)
        for i in range(-n, n+1):
            s = middle+i*step
            if f.whole(s-r-.3, s+r+.3, t-r-.3, t+r+.3):
                f.patch(s-r, s+r, t-r, t+r, LED, .25)


def skin(f, side):
    glazing, band = (PALE, PALE_BAND) if side > 3 else (SKIN, BAND)
    f.fill(f.poly, glazing)
    top = max(f.at(*p)[2] for p in f.poly)
    for j in range(29):
        z = LOBBY+j*FLOOR
        if z > top:
            break
        f.patch(f.s0, f.s1, f.t(z+VISION), f.t(z+FLOOR), band, .06)
        if f.m.detail:
            for y in (z, z+VISION):
                f.patch(f.s0, f.s1, f.t(y-.1), f.t(y+.1), LINE, .24)
    if f.m.detail:
        n = round((f.s1-f.s0)/MODULE)
        for i in range(1, n):
            s = f.s0+(f.s1-f.s0)*i/n
            f.patch(s-.035, s+.035, f.t(0), f.t(140), FIN, .19)
        for z in (2.6, 5.5, 8.4, 11.4):
            f.patch(f.s0, f.s1, f.t(z-.1), f.t(z+.1), LINE, .24)
    rooms(f, side)


def lobby(f, a, b, bays):
    """Tall public hall, lit bay by bay between dark posts."""
    step = (b-a)/bays
    for i in range(bays):
        s = a+i*step
        for z0, z1 in ((.3, 5.3), (5.7, 11.2)):
            f.patch(s+.22, s+step-.22, f.t(z0), f.t(z1), HALL, .12)


def doors(f, s, n):
    for i in range(n):
        x = s+i*2.5
        f.patch(x, x+2.2, f.t(.05), f.t(2.75), STEEL, .3)
        f.patch(x+.12, x+1.05, f.t(.08), f.t(2.6), OPENING, .36)
        f.patch(x+1.15, x+2.08, f.t(.08), f.t(2.6), OPENING, .36)


def roof(f, cells, rise):
    """An open metal screen that follows the two roof slopes."""
    f.fill(f.poly, LOUVER)
    if not f.m.detail:
        return
    t0, t1 = (g(p[1] for p in f.poly) for g in (min, max))
    for i in range(1, cells):
        s = f.s0+(f.s1-f.s0)*i/cells
        f.patch(s-.07, s+.07, t0, t1, RIB, .1)
    k = t0+rise
    while k < t1:
        f.patch(f.s0, f.s1, k-.05, k+.05, RIB, .15)
        k += rise


def on_roof(x, y, up=0):
    return (x, y, min(125.67+.23423*x-.37976*y, 125.87+.13978*x+.40228*y)+up)


def build(m):
    walls = {k: Face(m, p) for k, p in
             dict(south=SOUTH, east=EAST, north=NORTH, west=WEST, se=SE, nw=NW).items()}
    for side, f in enumerate(walls.values()):
        skin(f, side)
    for k in ("south", "east", "north", "west"):
        points(walls[k])

    # The public hall faces the station forecourt and the eastern plaza.
    south, east = walls["south"], walls["east"]
    lobby(east, east.s0+3, east.s1-3, 9)
    lobby(south, 9.2, 24.2, 4)
    doors(south, 26.6, 3)
    if m.detail:
        doors(east, -2.4, 2)
    # Blank frame where the station footbridge enters the south wall.
    m.box(28.6, -18.75, 3.6, 8.2, .8, 7.7, STEEL)
    m.box(28.6, -19.13, 4.5, 7.4, .1, 5.9, OPENING)

    north, dip = Face(m, ROOF_N), Face(m, ROOF_S)
    roof(north, 24, 1.9)
    roof(dip, 24, 1.9)
    # Three service openings beside the ridge, with the parked cleaning crane.
    for x0, x1 in ((-21, -12.4), (-5.4, .2), (6.6, 11.4)):
        a, b, c, d = [on_roof(x, y, .24) for x, y in
                      ((x0, 4.0), (x1, 4.0), (x1, 7.4), (x0, 7.4))]
        m.quad(a, b, c, d, OPENING)
    base = on_roof(-5.5, 7)
    m.box(-5.5, 7, base[2]-1, 2.6, 1.7, 2.6, STEEL)
    m.beam((-7.5, 6.8, base[2]+1.9), (4.8, 7.8, base[2]+2.6), .28, STEEL, 4)

    # Pale metal coping on every roof edge and along the ridge.
    drawn = set()
    for f in (north, dip):
        p = [f.at(*q) for q in f.poly]
        for a, b in zip(p, p[1:]+p[:1]):
            key = frozenset(tuple(round(v, 1) for v in q) for q in (a, b))
            if key not in drawn and hypot(*(u-v for u, v in zip(a, b))) > .3:
                drawn.add(key)
                m.beam(a, b, .2, EDGE, 4)
    peak = max((f.at(*q) for f in (north, dip) for q in f.poly), key=lambda q: q[2])
    m.column(peak[0]-.5, peak[1]-.05, peak[2]-.2, .16, .55, lit("ff5a48"), 6)
