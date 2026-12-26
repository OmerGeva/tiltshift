"""Royal Ontario Museum, Toronto. Two stone and brick wings with a cluster of
leaning aluminium crystals between them. +Y runs along the wings to Bloor Street."""
from itertools import combinations
from math import atan2
from art import (along, ashlar, brass, brick, circle, curtain, glass, metal,
                 rectangle, standing_seam, warm)

OUTLINE = [(-48.8, -75), (55, -75), (55.4, -14.9), (59.4, -14.9), (59.4, 4.4), (55.4, 4.9),
           (55.4, 64.6), (35.6, 64.6), (34.2, 69), (13, 77), (-6, 71), (-26.3, 66.3),
           (-41, 59.5), (-31, 45), (-42.2, 45), (-42.4, -60.5), (-48.8, -60.5)]

# Entrance steps and their low side walls on Queen's Park.
TERRACE = [(59.4, -13.8), (66.6, -13.8), (66.6, 4.4), (59.4, 4.4)]

PLACE = dict(name="Royal Ontario Museum", at=[-79.3948, 43.6677], angle=17.1,
             group="attraction", view=[6, 14, 12, 17.35, 56, 214], detail=60,
             replace=[OUTLINE, TERRACE],
             lot=dict(ground=[(-49.2, -75.3), (55.8, -75.3), (56.4, -15.9), (60.4, -15.9), (67.4, -14.8),
                              (67.4, 5.4), (60.4, 5.6), (56.4, 5.9), (56.4, 65.6), (36.4, 65.6), (35, 70),
                              (13.2, 78.2), (-6.6, 72.1), (-27, 67.4), (-42.6, 60), (-33, 46), (-43.2, 46),
                              (-45.8, 31), (-45.8, -38), (-43.4, -59.5), (-49.4, -59.5)], surface="plaza"))

STONE = ashlar("aea08a")
TRIM = ashlar("cbc0aa")
SHADE = ashlar("8a7d69")
BUFF = brick("c8ab72")
BUFF_TRIM = "dcc596"
SKIN = standing_seam("a3abb1")
PALE = standing_seam("b4bbbf")
SEAM = metal("8b949a")
BAND = glass("324654")
PANE = glass("40606f")
GLOW = curtain("56788a")
DARK = glass("35424b")
LAMP = warm("4b4d4b")
LEAD = standing_seam("5d5d5e")
ZINC = standing_seam("a9b1b2")
DECK = "bdb8aa"
GRAVEL = "a89f8f"
CONCRETE = "b9ab95"
SEDUM = "8b7d5c"
PLANT = metal("8d9293")


# ---- crystals ------------------------------------------------------------
def sub(a, b): return tuple(p-q for p, q in zip(a, b))
def dot(a, b): return sum(p*q for p, q in zip(a, b))


def cross(a, b):
    return (a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0])


def unit(a):
    n = dot(a, a)**.5
    return tuple(p/n for p in a)


def crystal(m, points, tint):
    """A convex solid around a few corners. One face per plane."""
    seen = set()
    for tri in combinations(range(len(points)), 3):
        a, b, c = (points[i] for i in tri)
        n = cross(sub(b, a), sub(c, a))
        if dot(n, n) < 1e-9:
            continue
        n = unit(n)
        d = [dot(n, sub(p, a)) for p in points]
        if max(d) > 1e-6:
            if min(d) < -1e-6:
                continue
            n = tuple(-t for t in n)
        face = tuple(i for i, t in enumerate(d) if abs(t) < 1e-6)
        if face in seen or n[2] < -.999:
            continue
        seen.add(face)
        ring = [points[i] for i in face]
        mid = tuple(sum(t)/len(ring) for t in zip(*ring))
        u = unit(sub(ring[0], mid))
        v = cross(n, u)
        ring.sort(key=lambda p: atan2(dot(sub(p, mid), v), dot(sub(p, mid), u)))
        for i in range(1, len(ring)-1):
            m.tri(ring[0], ring[i], ring[i+1], tint)


class Facet:
    """Glazing on one triangular face, placed by weights of its corners."""
    def __init__(self, m, a, b, c, inside):
        self.m, self.k = m, (a, b, c)
        n = unit(cross(sub(b, a), sub(c, a)))
        self.n = n if dot(n, sub(a, inside)) > 0 else tuple(-t for t in n)

    def pt(self, u, v, out=.2):
        w = 1-u-v
        return tuple(w*a+u*b+v*c+out*n for a, b, c, n in zip(*self.k, self.n))

    def pane(self, spots, tint, out=.2):
        p = [self.pt(*s, out) for s in spots]
        if dot(cross(sub(p[1], p[0]), sub(p[2], p[0])), self.n) < 0:
            p.reverse()
        for i in range(1, len(p)-1):
            self.m.tri(p[0], p[i], p[i+1], tint)

    def band(self, a, b, width, tint=BAND, out=.24):
        p, q = self.pt(*a, out), self.pt(*b, out)
        s = unit(cross(self.n, sub(q, p)))
        h = tuple(t*width/2 for t in s)
        self.m.quad(sub(p, h), sub(q, h), tuple(i+j for i, j in zip(q, h)),
                    tuple(i+j for i, j in zip(p, h)), tint)

    def lattice(self, spots, n, tint=SEAM):
        """Mullions across a four sided pane."""
        if not self.m.detail:
            return
        p = [self.pt(*s, .3) for s in spots]
        for i in range(1, n):
            t = i/n
            self.m.wire(along(p[0], p[1], t), along(p[3], p[2], t), .07, tint)
            self.m.wire(along(p[0], p[3], t), along(p[1], p[2], t), .07, tint)


def crystals(m):
    # Gallery roofs close the gaps between the leaning volumes.
    m.prism([(-21, 5.5), (34.5, 5.5), (34.5, 36), (10, 48), (-3, 50), (-21, 44)], 0, 15.5, SKIN)

    # North east: the tall prow over Bloor Street.
    tip, ridge = (13, 77, 38.5), (13, 21, 33)
    low = (34.2, 69, 15)
    back = (34.2, 33, 15-5.5*36/56)   # in the plane of the roof
    foot, heel = (27, 63.5, 0), (10, 62, 0)
    west = (1, 41, 13)
    a = [tip, ridge, low, back, foot, heel, west, (4, 42, 0), (14, 22, 0), (33, 34, 0)]
    crystal(m, a, SKIN)
    core = (18, 48, 12)
    roof = Facet(m, tip, low, ridge, core)       # skylights slope down to the stone wing
    roof.band((.1, .05), (.1, .82), .95)
    roof.band((.04, .5), (.72, .08), 1.35)
    for v in (.2, .33, .46):
        roof.band((.1, v), (.46, v+.05), .85)
    for q, tint in (([(.14, .03), (.34, .02), (.36, .13), (.18, .15)], PANE),
                    ([(.6, .02), (.86, .01), (.88, .08), (.66, .15)], GLOW)):
        roof.pane(q, tint, .28)
        roof.lattice(q, 4)
    prow = Facet(m, tip, foot, heel, core)
    q = [(.12, .1), (.34, .1), (.52, .34), (.16, .6)]
    prow.pane(q, GLOW)
    prow.lattice(q, 6)
    base = Facet(m, low, foot, tip, core)
    q = [(.2, .1), (.76, .06), (.62, .3), (.22, .36)]
    base.pane(q, GLOW)
    base.lattice(q, 4)
    side = Facet(m, tip, west, heel, core)
    q = [(.24, .22), (.55, .12), (.42, .48), (.16, .64)]
    side.pane(q, PANE)
    side.lattice(q, 5)

    # Centre: a shorter leaning pair of planes above the entrance.
    peak, rear = (-6, 71, 23), (1, 43, 27)
    left, right = (-17, 54, 16), (9, 63, 12)
    b = [peak, rear, left, right, (-3, 61, 0), (7, 60, 0), (-13, 53, 0), (4, 38, 0), (-14, 38, 0)]
    crystal(m, b, PALE)
    core = (-3, 52, 9)
    f = Facet(m, peak, left, rear, core)
    f.band((.38, .02), (.02, .4), 1.7)
    f.band((.36, .22), (.1, .88), .7)
    f = Facet(m, peak, left, (-13, 53, 0), core)
    f.band((.3, .06), (.3, .64), 1)
    f.band((.7, .04), (.06, .7), 1.2)
    f = Facet(m, peak, right, (7, 60, 0), core)
    q = [(.3, .14), (.62, .08), (.36, .54), (.16, .56)]
    f.pane(q, GLOW)
    f.lattice(q, 4)
    # The glazed slot of the public entrance.
    door = m.wall((8.5, 63.2), (-1.5, 64))
    door.panel(5, .1, 7.6, 3.6, GLOW, .1)
    door.box(5, 3.7, 8.6, 1.5, .35, SEAM, -.3)
    if m.detail:
        for i in range(6):
            door.box(1.2+i*1.52, .1, .12, .16, 3.6, SEAM, .16)

    # North west: its broad face looks along Bloor Street.
    jut, tail, nose = (-41, 59.5, 14), (1, 9, 22), (-6, 58, 13)
    toe, heel = (-26.3, 66.3, 0), (-33, 55, 0)
    n = cross(sub(nose, jut), sub(toe, jut))      # keep the broad face flat
    crest = (-25, 59.5-(16*n[0]+13*n[2])/n[1], 27)
    c = [jut, crest, tail, nose, toe, heel, (-5, 60, 0), (-21, 46, 0), (0, 12, 10)]
    crystal(m, c, SKIN)
    core = (-20, 48, 9)
    f = Facet(m, jut, crest, toe, core)
    f.band((.2, .06), (.2, .6), .8)
    f.band((.44, .04), (.44, .5), .8)
    f.band((.86, .02), (.2, .62), 1.1)
    if m.detail:
        for i in range(5):
            f.band((.09+.02*i, .17+.09*i), (.3-.02*i, .14+.09*i), .72, BAND, .3)
    f = Facet(m, crest, nose, toe, core)
    q = [(.24, .34), (.6, .12), (.46, .5), (.12, .82)]
    f.pane(q, GLOW)
    f.lattice(q, 5)
    f.band((.12, .05), (.08, .82), .9)
    f.band((.62, .02), (.04, .58), .9)
    f = Facet(m, crest, jut, tail, core)
    f.band((.7, .06), (.12, .38), 1.4)
    f = Facet(m, crest, nose, tail, core)
    f.band((.1, .1), (.12, .8), .8)
    f.band((.5, .08), (.08, .84), .7)

    # South west: a long prism lying across the brick wing.
    d = [(-22, 36, 25), (-37.5, -22, 24), (-27, -25, 30.5), (7, 2, 26.5), (-1, 22, 24.5),
         (-31, -19, 14), (-22, -20, 14), (4, -3, 14), (-22, 30, 14)]
    crystal(m, d, PALE)
    f = Facet(m, d[2], d[1], d[0], (-18, 5, 18))
    q = [(.42, .04), (.8, .03), (.62, .3), (.4, .3)]
    f.pane(q, PANE)
    f.lattice(q, 5)
    f.band((.35, .38), (.4, .56), 1.2)

    # The low wedge that meets the rotunda.
    e = [(34, 33, 21), (13, 23, 23), (33.5, 6, 18), (9, 5.5, 18.4), (-4, 16, 19),
         (34, 33, 8), (13, 23, 8), (33.5, 6, 8), (9, 5.5, 8), (-4, 16, 8)]
    crystal(m, e, PALE)
    if m.detail:
        for x, y, r in ((12, 11, .5), (20, 9.5, -.4)):
            m.box(x, y, 18, 1.2, 6, 2.9, SKIN, r)
            m.box(x+.9, y, 18, .5, 4.6, 2.5, PANE, r)


# ---- heritage wings ------------------------------------------------------
def lit_room(j, i, f):
    return (j*7+i*5+f*11+i*f*3) % 17 < 3


def group(m, w, s, z, n, width, h, key, trim=TRIM, arched=False):
    """A pair or triplet of narrow lights in a stone surround."""
    pitch = width+.42
    lit = lit_room(*key)
    if not m.detail:
        w.panel(s, z, n*pitch-.42, h, LAMP if lit else DARK, .16)
        return
    w.panel(s, z-.3, n*pitch+.5, .3, trim, .2)
    w.panel(s, z+h+(.05 if arched else 0), n*pitch+.4, .32, trim, .17)
    for i in range(n):
        t = s+(i-(n-1)/2)*pitch
        paint = LAMP if lit and (i+key[1]) % n < 2 else DARK
        if arched:
            w.arch(t, z, width, h, paint, .16, 5)
        else:
            w.panel(t, z, width, h, paint, .16)
            w.panel(t, z+h*.56, width, .1, SEAM, .2)


def stone_bays(m, a, b, j, n):
    w = m.wall(a, b)
    step = w.length/n
    for i in range(n):
        s = (i+.5)*step
        count = 3 if i % 2 else 2
        group(m, w, s, 2, count, 1.02, 2.5, (j, i, 0))
        group(m, w, s, 6.5, count, 1.02, 3.6, (j, i, 1))
        group(m, w, s, 12.3, 3 if i % 2 else 2, .72, 1.75, (j, i, 2), arched=True)
        if i:
            w.box(i*step, 0, .95, .8, 15.7, STONE, .1, TRIM)
    if m.detail:
        w.panel(w.length/2, .02, w.length, 1.1, SHADE, .06)
        w.panel(w.length/2, 5.6, w.length, .22, TRIM, .08)
        w.panel(w.length/2, 11.3, w.length, .22, TRIM, .08)


def triple_window(m, w, s, z, h, width, key):
    """The tall window under a round arch. The carved panels stay blank."""
    w.arch(s, z-.6, width+2.2, h+width/2+2.6, TRIM, .18, 12 if m.detail else 6)
    w.arch(s, z-.2, width+.9, h+width/2+1.5, SHADE, .3, 12 if m.detail else 6)
    for i in (-1, 0, 1):
        w.panel(s+i*width/3, z, width/3-.42, h, GLOW if key else DARK, .42)
        if m.detail:
            for k in range(1, 4):
                w.panel(s+i*width/3, z+h*k/4, width/3-.42, .1, SEAM, .47)
    if m.detail:
        for i in (-1.5, -.5, .5, 1.5):
            w.box(s+i*width/3, z, .4, .5, h, TRIM, .4)
        w.box(s, z+h, width+.7, .5, .4, TRIM, .4)


def aisled_roof(m, south, north):
    """Dark raised roof between two lower decks, with stone cross walls."""
    lo, hi = 41.6, 49.6
    mid, z = (lo+hi)/2, 16
    m.box(mid, (south+north)/2, z, hi-lo, north-south, .8, SHADE, top=False, bottom=False)
    a, b = [(lo-.25, south), (hi+.25, south), (hi+.25, north), (lo-.25, north)], 16.8
    m.quad((*a[0], b), (mid, south, 19), (mid, north, 19), (*a[3], b), LEAD)
    m.quad((mid, south, 19), (*a[1], b), (*a[2], b), (mid, north, 19), LEAD)
    m.tri((*a[0], b), (*a[1], b), (mid, south, 19), LEAD)
    m.tri((*a[2], b), (*a[3], b), (mid, north, 19), LEAD)
    n = round((north-south)/7.2)
    for i in range(1, n):
        y = south+(north-south)*i/n
        if m.detail:
            m.box(38.6, y, z, 5.6, .5, .75, TRIM, bottom=False)
            m.box(52.4, y, z, 5.2, .5, .75, TRIM, bottom=False)


def parapet(m, ring, z, top, tint, cap, thick=.55):
    if not m.detail:
        for w in m.walls(ring):
            w.box(w.length/2, z, w.length, .4, top-z, tint, -.2, cap)
        return
    for w in m.walls(ring):
        w.box(w.length/2, z, w.length, thick, top-z-.25, tint, -thick/2, cap)
        w.box(w.length/2, top-.25, w.length+.1, thick+.25, .25, cap, -thick/2+.05)


def east_wing(m):
    for j, (s, n) in enumerate(((4.4, 64.6), (-75.1, -14.8))):
        ring = [(35.4, s), (55.2, s), (55.2, n), (35.4, n)]
        m.prism(ring, 0, 16, STONE, DECK)
        parapet(m, ring, 16, 17, STONE, TRIM)
        stone_bays(m, (55.2, s+(.6 if j == 0 else 4)), (55.2, n-(4 if j == 0 else .6)), j, 8)
    aisled_roof(m, 4.9, 63.4)
    aisled_roof(m, -73.8, -15.2)
    # Shouldered gables close the north and south ends.
    for a, b, key in (((55.2, 64.6), (35.4, 64.6), 1), ((35.4, -75.1), (55.2, -75.1), 0)):
        w = m.wall(a, b)
        c = w.length/2
        face = [(c-6.2, 16.9), (c+6.2, 16.9), (c+6.2, 18.1), (c, 20.2), (c-6.2, 18.1)]
        for out, order in ((.12, 1), (-.8, -1)):
            p = [w.pt(s, z, out) for s, z in face][::order]
            for i in range(1, 4):
                m.tri(p[0], p[i], p[i+1], STONE)
        for (s, z), (t, y) in zip(face[1:], face[2:]+face[:1]):
            m.quad(w.pt(s, z, .12), w.pt(s, z, -.8), w.pt(t, y, -.8), w.pt(t, y, .12), TRIM)
        triple_window(m, w, c, 6.6, 4.4, 5.2, key)
        group(m, w, c, 2, 3, 1.25, 2.3, (key, 3, 0))
        for s in (2.6, w.length-2.6):
            group(m, w, s, 12.3, 1, .9, 1.8, (key, int(s), 2), arched=True)
        m.light(*w.xy(c, 1.2), 2, 9, "ffd9a6")


def rotunda(m):
    m.box(45.4, -5.2, 0, 20, 19.3, 21, STONE, top=DECK)
    m.box(56.9, -5.2, 0, 4.2, 16.6, 19.6, STONE, top=TRIM)
    m.box(58.2, -5.2, 0, 2.6, 11.8, 18.4, STONE, top=TRIM)
    parapet(m, rectangle(45.4, -5.2, 20, 19.3), 21, 22.1, STONE, TRIM)
    base = circle(44.9, -4.6, 5.3, 8, .3927)
    m.prism(base, 21, 22.3, TRIM, cap=False)
    m.prism(base, 22.3, 24.4, LEAD, roof=circle(44.9, -4.6, .9, 8, .3927))
    if m.detail:
        m.edge(circle(44.9, -4.6, 6.3, 8, .3927), 21.6, .16, TRIM, 4)
    # Flagpole with a plain red and white flag.
    m.beam((44.9, -4.6, 24.2), (44.9, -4.6, 35.6), .15, metal("dadada"), 5)
    for i, tint in enumerate(("c8362f", "f2efe8", "c8362f")):
        p, q = 45.1+i*1.05, 46.15+i*1.05
        for y, o in ((-4.6, 1), (-4.56, -1)):
            r = [(p, y, 33.1), (q, y, 33.1), (q, y, 35.1), (p, y, 35.1)][::o]
            m.quad(*r, tint)
    w = m.wall((59.5, -11.1), (59.5, .7))
    c = w.length/2
    triple_window(m, w, c, 6.6, 6, 4.8, 1)
    w.box(c, 0, 9.4, 1.3, 5.4, TRIM, .4)
    for i in (-1, 0, 1):
        w.panel(c+i*2.5, .75, 1.45, 3, LAMP, 1.1)
        if m.detail:
            w.panel(c+i*2.5, .75, .12, 3, brass("9d7a45"), 1.15)
            w.panel(c+i*2.5, 4, 1.9, .9, ashlar("dccdaf"), 1.1)
    if m.detail:
        for i in (-1.5, -.5, .5, 1.5):
            w.box(c+i*2.5, .7, .62, .5, 4.9, TRIM, 1.2)
        # Blank side panels.
        for s in (-4.6, 4.6):
            w.panel(c+s, 6.3, 1.7, 9.2, TRIM, .12)
    for y in (-13.6, 3.2):
        side = m.wall((59, y-.8), (59, y+.8))
        for f, (z, h) in enumerate(((2, 2.5), (6.5, 3.6), (12.3, 1.7))):
            group(m, side, .8, z, 1, .95, h, (3, int(y) % 5, f), arched=f == 2)
    k = 5 if m.detail else 2
    for i in range(k):       # broad steps up to the doors
        out = 7*(1-.62*i/k)
        m.box(59.4+out/2, -4.7, .75*i/k, out, 15.6, .75/k, TRIM, bottom=False)
    for y in (-13.1, 3.7):
        m.box(62.9, y, 0, 7, 1.3, 1.15, STONE, top=TRIM, bottom=False)
    m.light(62, -5.2, 1.4, 8, "ffd39a")
    for x, y in ((36.6, 3.2), (37.6, -13.5), (53.8, 3.4)):   # rooftop aerials
        for d in (0, .8, 1.6) if m.detail else (.8,):
            m.beam((x+d, y, 22), (x+d, y, 24.4), .13 if m.detail else .3, PLANT, 4 if m.detail else 3)


def west_wing(m):
    ring = [(-42.3, -60.5), (-20.9, -60.5), (-20.9, 45), (-42.3, 45)]
    m.prism(ring, 0, 17, BUFF, DECK)
    parapet(m, ring, 17, 18.1, BUFF, BUFF_TRIM)
    m.box(-35.3, -67.8, 0, 27, 14.4, 14.6, BUFF, top=GRAVEL)
    parapet(m, rectangle(-35.3, -67.8, 27, 14.4), 14.6, 15.4, BUFF, BUFF_TRIM)
    m.box(-17, -70.5, 0, 9.8, 9.4, 13, BUFF, top=GRAVEL)
    front = m.wall((-42.3, 45), (-42.3, -60.5))
    centres = [45-y for y in (28.9, -3.3, -35.4)]
    for k, s in enumerate(centres):
        x, y = front.xy(s)
        bay = [(x, y+4.3), (x-2.7, y+2.2), (x-2.7, y-2.2), (x, y-4.3)]
        m.prism(bay, 0, 14.2, BUFF, BUFF_TRIM)
        f = m.wall(bay[1], bay[2])
        for r, (z, h) in enumerate(((1.7, 2.6), (6, 3.7), (11, 2.1))):
            group(m, f, 2.2, z, 2, 1.2, h, (5, k*3, r), BUFF_TRIM)
    n = 22
    for i in range(n):
        s = (i+.5)*front.length/n
        if min(abs(s-c) for c in centres) < 5.5:
            continue
        for r, (z, h) in enumerate(((1.7, 2.5), (5.8, 4.3), (12.2, 2.4))):
            group(m, front, s, z, 1 if r == 1 else 2, 2.2 if r == 1 else .95, h, (6, i, r), BUFF_TRIM, r > 0)
    for w, bays in ((m.wall((-20.9, 45), (-42.3, 45)), 4), (m.wall((-48.8, -75), (-21.8, -75)), 5)):
        for i in range(bays):
            for r, (z, h) in enumerate(((1.7, 2.5), (5.8, 4), (11.2 if bays == 5 else 12.2, 2.1))):
                group(m, w, (i+.5)*w.length/bays, z, 2, .95, h, (7+bays, i, r), BUFF_TRIM, r > 0)
    if m.detail:
        for z, h in ((5, .28), (11.3, .25), (15.9, .5)):
            front.panel(front.length/2, z, front.length, h, BUFF_TRIM, .1)
        for i in range(70):
            front.box((i+.5)*front.length/70, 16.2, .55, .5, .8, BUFF_TRIM, .15)
    # Raised lights on the north roof, planting and angular skylights to the south.
    for x in (-37.6, -30.4):
        m.box(x, 25.5, 17, 4.4, 28, .75, DECK, bottom=False, top="d3d0c6")
    m.box(-31.6, -43.2, 17, 19.6, 32.8, .35, SEDUM, bottom=False)
    for t in ([(-39, -27.5), (-30, -34), (-37.5, -31.4)], [(-27, -30), (-25.5, -43), (-29.5, -39)],
              [(-40, -48), (-31, -47), (-37, -56.5)], [(-24, -46), (-23, -57.5), (-30.5, -47.6)]):
        m.prism(t if (t[1][0]-t[0][0])*(t[2][1]-t[0][1]) > (t[1][1]-t[0][1])*(t[2][0]-t[0][0]) else t[::-1],
                17.3, 17.8, PANE)


def middle(m):
    # Low galleries with toplights tie the wings together.
    m.prism([(-21.5, -66.8), (35.5, -66.8), (35.5, 6), (-21.5, 6)], 0, 13, CONCRETE, DECK)
    m.box(9.9, -4.9, 13, 38.4, 19.6, 4, BUFF, top=False, bottom=False)
    for y, o in ((-14.9, 1), (5.1, -1)):
        p = [(-9.5, y, 17), (29.2, y, 17), (29.2, -4.9, 20.4), (-9.5, -4.9, 20.4)]
        m.quad(*(p if o > 0 else p[::-1]), ZINC)
    for x, o in ((-9.3, -1), (29.1, 1)):
        p = [(x, -14.7, 17), (x, 4.9, 17), (x, -4.9, 20.4)][::o]
        m.tri(*p, BUFF)
    m.box(32.2, -4.9, 13, 4.4, 18.4, 3.4, SEAM, top=PANE, bottom=False)
    if m.detail:
        for i in range(12):
            m.box(32.2, -13.4+i*1.55, 16.4, 4.4, .16, .14, PALE, bottom=False)
    n = 18 if m.detail else 1
    for x in (-16.3, 31.9):
        for i in range(n):
            d = 44/n
            m.box(x, -64+(i+.5)*d, 13, 4.2, d*(.6 if m.detail else .9), .5, DECK, top=PANE, bottom=False)
    n = 13 if m.detail else 1
    for i in range(n):
        d = 38/n
        m.box(-9.5+(i+.5)*d, -20.6, 13, d*(.62 if m.detail else .9), 4, .5, DECK, top=PANE, bottom=False)
    # The curatorial centre, a plain concrete block with setbacks.
    m.box(8, -50.3, 0, 40.6, 49.8, 17.5, CONCRETE, top=GRAVEL)
    m.box(6.7, -48.2, 17.5, 29.4, 32.2, 4.7, CONCRETE, top=DECK, bottom=False)
    m.box(-1.5, -69.8, 17.5, 15.5, 10.2, 6, metal("6b6c6b"), top="77756f", bottom=False)
    m.box(4.5, -29.2, 17.5, 15.5, 4.2, 3.2, PLANT, bottom=False)
    if m.detail:
        parapet(m, rectangle(6.7, -48.2, 29.4, 32.2), 22.2, 22.9, CONCRETE, DECK, .4)
        for i in range(4):
            m.column(-1+i*3.7, -29.2, 20.7, 1.25, .35, SEAM, 10)
    for x, y, a, b, h in ((13, -68, 6, 4.5, 2.5), (-5, -38, 2.5, 9, 1.8), (17.5, -56, 3, 5, 1.7),
                          (24.2, -52, 2, 12, 1.5), (4, -58, 5, 2.2, 1.6)):
        m.box(x, y, 22.2 if -7 < x < 21 and -64 < y < -33 else 17.5, a, b, h, PLANT, bottom=False)
    south = m.wall((-12.3, -75.2), (28.3, -75.2))
    for f in range(4):
        for i in range(8):
            s = 2.9+i*4.97
            lit = lit_room(12, i, f)
            if m.detail or lit:
                south.panel(s, 1.8+f*4, 3.6, 1.9, LAMP if lit else DARK, .1)
        if not m.detail:
            south.panel(south.length/2, 1.8+f*4, 38.4, 1.9, DARK, .05)


def build(m):
    east_wing(m)
    rotunda(m)
    west_wing(m)
    middle(m)
    crystals(m)
    for x, y in ((20, 67), (2, 65), (-20, 65.5)):
        m.light(x, y, 1.5, 9, "e9e2d6")
