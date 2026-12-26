"""The Metropolitan Miami, 333 SE 2nd Avenue. Formerly Met 2 / Wells Fargo Center.

Two teal wings hold a blue bay between them. The bay leans back over the
avenue and its twin flares out on the east. A slanted crease crosses both long
faces, from the avenue corner at the pavement to the far end at the roof.
"""
from math import cos, sin, tau
from art import glass, metal, silvered, warm, washed

# Wall planes in metres, from the 2019 federal survey. +X east, +Y north, before the 2 degree turn.
EAST, NORTH, SOUTH = 14.9, 29.73, -32.48
NW, NW_IN = (-22.8, 27.87), (-26.9, 14.2)
SW, SW_IN = (-23.2, -30.56), (-26.6, -17.6)
SLOT, BAY_N, BAY_S = -24.6, 11.6, -14.3      # recessed strips and the blue avenue bay
BACK_N, BACK_S = 12.9, -16.3                 # the flared bay over the podium
SOFFIT, PODIUM, DECK = 14.0, 71.0, 191.2
FLOOR = 4.03
LEVELS = [SOFFIT+FLOOR*i for i in range(44)]

PLACE = dict(name="The Metropolitan Miami", at=[-80.1897, 25.7713], angle=2,
             group="building", view=[-5, -2, 100, 17.5, 60, 48], detail=70,
             anchor=[-5, -2, 204],
             replace=[[SW, (-10, SOUTH), (EAST, SOUTH), (EAST, NORTH), (-15, NORTH), NW, NW_IN, SW_IN]],
             lot=dict(ground=[(-24, -33), (15.5, -33), (15.5, 30.8), (-24, 30.8), (-28, 14.4), (-28, -17.8)],
                      surface="plaza"))

TEAL, TEAL_BAND = silvered("3f908f"), silvered("63b0ab")
BLUE, BLUE_BAND = silvered("40649f"), silvered("5a80b8")
FACET = silvered("23605f")
LOBBY = glass("2c5a5c")
LINE = metal("2f5a60")
PALE = metal("b9c8d2")
LOUVRE = glass("3a3634")
TILE = "d8d6cf"
GRANITE = "2f2e30"
STEEL = "eceeed"
INNER = "c9cecd"
ROOF = "d9d9d4"
ROOMS = (warm("8fb5ae"), warm("a9b7a4"), warm("7fa9b0"))


def top(x):
    """Wing parapets fall in one line from the avenue to the east."""
    return min(200.3, 200.1-.157*(x+23))


def crease_n(z): return -16.8+.112*z
def crease_s(z): return -14.5+.1*z
def inner_n(x): return 28.98+.0485*x
def inner_s(x): return -31.72-.05*x
def bay_w(z): return -26.85+.0093*(z-SOFFIT)
def bay_e(z): return EAST+.0175*(z-PODIUM)
def at(x, y): return lambda z: (x, y)


class Face:
    """A flat wall between two upright or slanted edges, counterclockwise in plan."""

    def __init__(self, a, b, z, ta, tb, tint, band=None, key=0, bays=0, low=None):
        self.a, self.b, self.z, self.ta, self.tb = a, b, z, ta, tb
        self.tint, self.band, self.key, self.bays, self.low = tint, band, key, bays, low

    def pt(self, u, z, out=0.):
        (ax, ay), (bx, by) = self.a(z), self.b(z)
        dx, dy = bx-ax, by-ay
        n = max((dx*dx+dy*dy)**.5, 1e-6)
        return ax+dx*u+out*dy/n, ay+dy*u-out*dx/n, z

    def width(self, z):
        (ax, ay), (bx, by) = self.a(z), self.b(z)
        return ((bx-ax)**2+(by-ay)**2)**.5

    def patch(self, m, u, v, z, h, tint, out=.05):
        m.quad(self.pt(u, z, out), self.pt(v, z, out), self.pt(v, z+h, out), self.pt(u, z+h, out), tint)

    def draw(self, m):
        m.quad(self.pt(0, self.z), self.pt(1, self.z), self.pt(1, self.tb), self.pt(0, self.ta), self.tint)
        start = self.low or self.z
        for j, z in enumerate(LEVELS):
            if z < start-.1 or z+3.4 > min(self.ta, self.tb):
                continue
            if m.detail and self.band:
                self.patch(m, 0, 1, z+1.2, 1.85, self.band)
            if self.bays:
                self.rooms(m, j, z)

    def rooms(self, m, j, z):
        """The same few occupied rooms at both levels of detail."""
        n = self.bays
        for i in range(n):
            if chance(self.key, i, j) > .075:
                continue
            wide = .55+.4*chance(self.key, j, i, 3)
            self.patch(m, (i+.06)/n, (i+.06+wide*.9)/n, z+1.25, 1.75,
                       ROOMS[int(chance(self.key, i, j, 9)*2.99)], .11)


def chance(*seed):
    k = 2166136261
    for v in seed:
        k = ((k ^ (v+17))*16777619) & 0xffffffff
        k ^= k >> 13
        k = (k*1540483477) & 0xffffffff
        k ^= k >> 15
    return (k % 1009)/1009


def shell(m):
    zn, zs = 195.68, 195.7                       # where each crease meets the parapet
    cn, cs = crease_n(zn), crease_s(zs)
    n_in = lambda z: (crease_n(z), inner_n(crease_n(z)))
    s_in = lambda z: (crease_s(z), inner_s(crease_s(z)))
    north = Face(at(EAST, NORTH), lambda z: (crease_n(z), NORTH), 0, top(EAST), zn, TEAL, TEAL_BAND, 1, 8, PODIUM)
    south = Face(lambda z: (crease_s(z), SOUTH), at(EAST, SOUTH), 0, zs, top(EAST), TEAL, TEAL_BAND, 2, 8, PODIUM)
    faces = [
        north, south,
        Face(n_in, at(*NW), 0, zn, top(NW[0]), TEAL, TEAL_BAND, 3, 6),
        Face(at(*SW), s_in, 0, top(SW[0]), zs, TEAL, TEAL_BAND, 4, 6),
        Face(lambda z: (crease_n(z), NORTH), n_in, 0, zn, zn, FACET),
        Face(s_in, lambda z: (crease_s(z), SOUTH), 0, zs, zs, FACET),
        Face(at(*NW), at(*NW_IN), 0, top(NW[0]), top(NW_IN[0]), TEAL, TEAL_BAND, 5, 5),
        Face(at(*SW_IN), at(*SW), 0, top(SW_IN[0]), top(SW[0]), TEAL, TEAL_BAND, 6, 5),
        Face(at(*NW_IN), at(SLOT, NW_IN[1]), 0, top(NW_IN[0]), top(SLOT), FACET),
        Face(at(SLOT, SW_IN[1]), at(*SW_IN), 0, top(SLOT), top(SW_IN[0]), FACET),
        Face(at(SLOT, NW_IN[1]), at(SLOT, BAY_N), 0, 193.8, 193.8, TEAL, TEAL_BAND, 7),
        Face(at(SLOT, BAY_S), at(SLOT, SW_IN[1]), 0, 193.8, 193.8, TEAL, TEAL_BAND, 8),
        Face(lambda z: (bay_w(z), BAY_N), lambda z: (bay_w(z), BAY_S), SOFFIT, 196.7, 196.7, BLUE, BLUE_BAND, 9, 9),
        Face(at(SLOT, BAY_N), lambda z: (bay_w(z), BAY_N), SOFFIT, 196.7, 196.7, PALE),
        Face(lambda z: (bay_w(z), BAY_S), at(SLOT, BAY_S), SOFFIT, 196.7, 196.7, PALE),
        Face(at(EAST, SOUTH), at(EAST, BACK_S), 0, 194.1, 194.1, TEAL, TEAL_BAND, 10, 5, PODIUM),
        Face(at(EAST, BACK_N), at(EAST, NORTH), 0, 194.1, 194.1, TEAL, TEAL_BAND, 11, 5, PODIUM),
        Face(lambda z: (bay_e(z), BACK_S), lambda z: (bay_e(z), BACK_N), PODIUM, 193.8, 193.8, BLUE, BLUE_BAND, 12, 9),
        Face(at(EAST, BACK_S), lambda z: (bay_e(z), BACK_S), PODIUM, 193.8, 193.8, FACET),
        Face(lambda z: (bay_e(z), BACK_N), at(EAST, BACK_N), PODIUM, 193.8, 193.8, FACET),
    ]
    for f in faces:
        f.draw(m)
    m.quad((EAST, BACK_S, 0), (EAST, BACK_N, 0), (EAST, BACK_N, PODIUM), (EAST, BACK_S, PODIUM), TILE)
    garage(m, north, south)
    # Louvred plant and parking levels show in the two recessed strips.
    for f in faces[10:12]:
        for z in LEVELS[:14]:
            if m.detail:
                f.patch(m, .04, .96, z+.6, 2.3, LOUVRE, .11)
    if m.detail:
        joints(m, faces)
    # Outline of the hung bay.
    for y in (BAY_N, BAY_S):
        m.wire((bay_w(SOFFIT)-.05, y, SOFFIT), (bay_w(196.7)-.05, y, 196.7), .13, PALE)


def garage(m, north, south):
    """Striped parking levels behind the lower half of both long faces."""
    for f, crease, east_first in ((north, crease_n, True), (south, crease_s, False)):
        def cut(z, gap):
            w = EAST-crease(z)
            return (0, 1-gap/w) if east_first else (gap/w, 1)
        a, b = cut(0, 7), cut(PODIUM, 7)
        lo, hi = f.z, PODIUM
        m.quad(f.pt(a[0], lo, .05), f.pt(a[1], lo, .05), f.pt(b[1], hi, .05), f.pt(b[0], hi, .05), TILE)
        for z in LEVELS[:14]:
            u, v = cut(z, .5)
            f.patch(m, u, v, z+.55, 1.95, LOUVRE, .12)
        if m.detail:
            for z in (3.2, 8.3):
                u, v = cut(z, 11)
                f.patch(m, u+.04, v-.04, z, 2.4, LOUVRE, .12)


def joints(m, faces):
    """Upright mullions about three metres apart, stopped at the slanted edges."""
    for f in faces:
        if not f.band:
            continue
        z0 = max(f.z, f.low or 0)
        if f.key in (1, 2, 3, 4):
            north = f.key in (1, 3)
            crease = crease_n if north else crease_s
            wall = (lambda x: NORTH) if f.key == 1 else (lambda x: SOUTH) if f.key == 2 else inner_n if north else inner_s
            for i in range(1, 13):
                x = -23+37.9*i/13
                meet = (x+16.8)/.112 if north else (x+14.5)/.1
                lo, hi = (z0, min(top(x), meet)) if f.key < 3 else (max(0, meet), top(x))
                if hi > lo+3:
                    y = wall(x)+(.09 if north else -.09)
                    m.wire((x, y, lo), (x, y, hi), .05, LINE)
        else:
            n = max(1, round(f.width(100)/3))
            for i in range(1, n):
                m.wire(f.pt(i/n, z0, .09), f.pt(i/n, min(f.ta, f.tb), .09), .05, PALE if f.key in (9, 12) else LINE)


def entrance(m):
    """Tall lobby under the hung bay, with a blank canopy fascia."""
    m.quad((bay_w(SOFFIT), BAY_N, SOFFIT), (SLOT, BAY_N, SOFFIT), (SLOT, BAY_S, SOFFIT), (bay_w(SOFFIT), BAY_S, SOFFIT), "aeb4b6")
    w = m.wall((SLOT, BAY_N), (SLOT, BAY_S))
    w.panel(w.length/2, 0, w.length, SOFFIT, LOBBY, 0)
    w.box(w.length/2, 5.6, 19.5, 2.7, 1.6, metal("c3c6c6"), 1.35)
    n = 9
    for i in range(n):
        s = w.length*(i+.5)/n
        if i in (1, 3, 4, 6, 7):
            w.panel(s, .5, w.length/n-.35, 4.7, warm("c9b48c"), .06)
        if i in (2, 5):
            w.panel(s, 7.8, w.length/n-.35, 5.2, warm("7e9a8f"), .06)
    if m.detail:
        for i in range(n+1):
            w.panel(min(max(w.length*i/n, .1), w.length-.1), 0, .16, SOFFIT, PALE, .1)
        w.panel(w.length/2, 10.6, w.length, .14, PALE, .12)
        for s in (w.length/2-1.3, w.length/2+1.3):
            w.panel(s, .1, 2.1, 3.1, glass("23383c"), .14)
        for a, b in ((NW, NW_IN), (SW_IN, SW)):
            v = m.wall(a, b)
            v.panel(v.length/2, 0, v.length, 1.05, GRANITE, .1)
    for y in (-8, -1.3, 5.4):
        m.light(-26, y, 4.9, 6.5, "ffd6a0")


def parapet(m, a, b, za, zb, base=DECK):
    """The pale back and coping of a glass screen, given counterclockwise."""
    w = m.wall(a, b)
    q, r = w.xy(0, -.45), w.xy(w.length, -.45)
    m.quad((*r, base), (*q, base), (*q, za), (*r, zb), INNER)
    m.quad((*a, za), (*b, zb), (*r, zb), (*q, za), STEEL)


def wing(m, outer, inner, west, west_in, crease, wall):
    """An open crown. Steel frames tie the tall glass to the roof beside a fan bank."""
    side = 1 if outer > 0 else -1
    c = crease(195.7)
    path = [(EAST, outer), (c, outer), (c, wall(c)), west, west_in]
    for a, b in zip(path, path[1:]):
        za, zb = (top(p[0]) for p in (a, b))
        parapet(m, *((a, b, za, zb) if side > 0 else (b, a, zb, za)))
    ends = ((EAST, inner), (EAST, outer)) if side > 0 else ((EAST, outer), (EAST, inner))
    parapet(m, *ends, 194.1, 194.1)
    # Inner frame along the roof, with a solid glass return at the avenue.
    lip = lambda x: (x, inner, top(x)-.25)
    m.beam(lip(-26.5), lip(EAST-.3), .28, STEEL, 4)
    m.beam((EAST-.5, inner, 193.9), (EAST-.5, outer-.5*side, 193.9), .25, STEEL, 4)
    a, b = (SLOT, inner), (-18.4, inner)
    m.quad((*a, DECK), (*b, DECK), (*b, top(b[0])), (*a, top(a[0])), TEAL)
    m.quad((*b, DECK), (*a, DECK), (*a, top(a[0])), (*b, top(b[0])), INNER)
    posts = (-18, -12.4, -5.4, 3.2, EAST-.5)
    edge = lambda x: (NORTH if side > 0 else SOUTH) if x > c else wall(x)
    for i, x in enumerate(posts):
        z = top(x)-.3
        m.beam((x, inner, DECK), (x, inner, z), .22, STEEL, 4)
        if i < 4:
            m.beam((x, inner, z), (x, edge(x)-.3*side, z), .22, STEEL, 4)
            u = posts[i+1]
            if m.detail:
                m.beam((x, inner, z), (u, edge(u)-.5*side, top(u)-.4), .17, STEEL, 4)
                m.beam((x, inner, DECK+.2), (u, inner, top(u)-.4), .15, STEEL, 4)
    # Four cooling fans fill the avenue end.
    y = (inner+wall(-20))/2+.4*side
    m.box(-20.4, y, DECK, 5.1, 7.2, 7.1, "b3ab9c", top="8d877c", bottom=False)
    for dx in (-1.25, 1.25):
        for dy in (-1.75, 1.75):
            n = 12 if m.detail else 6
            m.column(-20.4+dx, y+dy, DECK+7.1, 1.15, .22, "d8d4c9", n, cap="35383a")
            if m.detail:
                for k in range(5):
                    t = tau*k/5+dx+dy
                    m.beam((-20.4+dx, y+dy, DECK+7.4), (-20.4+dx+cos(t), y+dy+sin(t), DECK+7.4), .13, "8b9294", 3)
    # Slim masts at the avenue corners carry the red beacons.
    x, y = -24.1, 19.7 if side > 0 else -22.3
    m.beam((x, y, 198), (x, y, 204.6), .17, metal("5b676c"), 4)
    m.light(x, y, 204.7, 5.5, "ff6a4c", True)


def roof(m):
    c, d = crease_n(195.68), crease_s(195.7)
    m.cap([SW_IN, SW, (d, inner_s(d)), (d, SOUTH), (EAST, SOUTH), (EAST, BACK_S), (bay_e(DECK), BACK_S),
           (bay_e(DECK), BACK_N), (EAST, BACK_N), (EAST, NORTH), (c, NORTH), (c, inner_n(c)), NW, NW_IN,
           (SLOT, NW_IN[1]), (SLOT, BAY_N), (bay_w(DECK), BAY_N), (bay_w(DECK), BAY_S), (SLOT, BAY_S), (SLOT, SW_IN[1])],
          DECK, ROOF)
    w, e = bay_w(196.7), bay_e(193.8)
    parapet(m, (w, BAY_N), (w, BAY_S), 196.7, 196.7)
    parapet(m, (e, BACK_S), (e, BACK_N), 193.8, 193.8)
    for y in (BACK_S, BACK_N):
        m.beam((EAST-.3, y, 193.6), (e, y, 193.6), .2, STEEL, 4)
    # Plant between the wings: penthouse, stair block, tanks, ducts and a window-cleaning boom.
    m.box(-9.1, -6, DECK, 8.2, 8, 6.1, "e2e2de", top="c6c7c4", bottom=False)
    m.box(1.6, 6.2, DECK, 6, 7, 6.2, "d3d6d5", top="aeb3b3", bottom=False)
    m.box(7, -11.4, DECK, 3.6, 3.6, 5.3, "aaa79c", top="3b3e3f", bottom=False)
    for x in (-12.2, -8.4):
        n = 8 if m.detail else 5
        m.beam((x, 2.4, DECK+2.7), (x, 9.4, DECK+2.7), 1.2, "f1f1ee", n)
        for y in (2.4, 9.4):
            m.ellipsoid(x, y, DECK+2.7, 1.2, .6, 1.2, "f1f1ee", n, 4)
        for y in (3.8, 8):
            m.box(x, y, DECK, 1.4, .4, 1.7, "9a9f9f", bottom=False)
    m.beam((-17.5, -2.6, 197.4), (5.5, .6, 198.2), .34, STEEL, 4)
    m.box(-9, -1.4, DECK, .8, .8, 6.4, "bfc4c4", bottom=False)
    if m.detail:
        green, red = "3f8f55", "b4533f"
        m.beam((-15.8, -13.5, DECK+.9), (-15.8, 9.2, DECK+.9), .33, green, 5)
        m.beam((-15.8, 9.2, DECK+.9), (-17.6, 17.5, DECK+.9), .33, green, 5)
        m.beam((-10.3, 1.5, DECK+1), (-10.3, 11, DECK+1), .16, red, 4)
        m.box(-11, 11.6, DECK, 13, 1.7, 2.2, "bcc2c3", bottom=False)
        m.box(-9, -14, DECK, 17, 1.7, 2.1, "bcc2c3", bottom=False)
        for x, y in ((6.2, -3.4), (8.1, -3.4), (6.2, -1.2), (8.1, -1.2)):
            m.box(x, y, DECK, 1.3, 1.5, 1.3, "cfd2d0", top="55595a", bottom=False)
        for y in (-13, -8.2, -3.4, 1.4, 6.2, 10.4):
            m.beam((w+.5, y, 196.4), (w+3.4, y, DECK+.1), .13, STEEL, 4)
            m.beam((e-.5, y, 193.6), (e-3, y, DECK+.1), .11, STEEL, 4)


def build(m):
    shell(m)
    entrance(m)
    wing(m, NORTH, NW_IN[1], NW, NW_IN, crease_n, inner_n)
    wing(m, SOUTH, SW_IN[1], SW, SW_IN, crease_s, inner_s)
    roof(m)
