"""Comerica Park. Sunken bowl, steel canopy, light masts and the brick street wall.

Plan coordinates below are local survey metres from the city origin and every
elevation is the surveyed one. Survey() moves them to the object's own frame.
"""
from math import atan2, cos, hypot, pi, radians, sin, tau
from shapely import LineString, Polygon
from shapely.geometry.polygon import orient
import mapbox_earcut as earcut
import numpy as np
from art import (Model, along, brick, circle, clay, convex_parts, display, edges, glass,
                 leaf, lit, metal, pavers, rectangle, seats, standing_seam, turf, warm, washed, water)
from details import jet

X, Y, BASE = 20, -90, 175.906

GREEN = metal("2c5650")
STEEL = metal("33635c")
SEAT = "2d6157"
CONCRETE = "c3beb0"
STONE = "e0d3b8"
BRICK = brick("b0694c")
PATINA = standing_seam("639a9b")
ROOF = "a9a69c"
TERRACE = "bdb3a1"
DARK = "223f3d"
PANE = glass("31524f")
AWNING = "2f8b76"

# Field edge, front of the upper deck, inner and outer edges of the canopy.
# Measured clockwise from right field to the left field corner.
RIGHT = [((-23.5, -157.5), (-34.5, -172.5), (-53.5, -174), (-62.5, -176.5)),
         ((-22.3, -132), (-55.2, -133.5), (-75, -138), (-84.9, -138.6)),
         ((-24, -91), (-52.5, -90.5), (-70.5, -92), (-79.7, -92.5))]
MAIN = [((-22, -81), (-51, -81.5), (-68.2, -79), (-77, -78.5)),
        ((-19, -69), (-46.1, -62), (-61.6, -55), (-70.7, -54)),
        ((-16, -56.5), (-38, -39), (-52.1, -29), (-60, -25)),
        ((-13, -50.5), (-29, -28.5), (-41.7, -15.9), (-49, -11.3)),
        ((-8, -46), (-18, -20), (-26, -4.8), (-30, 2.6)),
        ((-1, -43.3), (-6, -16.3), (-9.8, 1.2), (-11, 10.2)),
        ((8, -43), (8, -15.3), (8, 1.6), (8, 11)),
        ((23, -47.3), (28, -20.7), (34, -4), (37, 4.2)),
        ((40.5, -51.8), (50.8, -27), (58, -10.8), (62.3, -4)),
        ((57, -61.7), (78, -42.5), (91, -30.4), (97, -24.5)),
        ((81, -75.5), (104.8, -58), (119, -47), (127.3, -43.2)),
        ((101, -88.3), (126, -99.2), (136.5, -87), (144, -77.5))]

HOME = (2.9, -60.7)
FENCE = [(-23.5, -159), (14, -170), (24, -173.7), (42, -179.5), (63.4, -171), (80, -161.5),
         (92, -127), (103.6, -90.7)]
GRASS = [(0, -49.7), (-7.5, -55), (-17.5, -90), (-20.8, -125.8), (-16.4, -135), (-20.2, -152),
         (-20, -155.8), (15, -166), (25, -169.7), (42, -175.4), (61.5, -167.2), (76.7, -158.6),
         (96.7, -91.3), (80.8, -85.8), (39.2, -60)]
LEFT_FRONT = [(107.5, -100.5), (100, -128), (92, -157.5)]
LEFT_BACK = [(132.4, -102), (124.5, -126), (115, -150)]

SITE = [(-149.5, -62), (-126, -105), (-105, -137), (-53, -229), (-32, -242), (-16, -238.5),
        (59, -195), (124, -156), (160, -138), (167, -100), (145, -58), (131, -36), (104, 21),
        (92, 52), (80, 73), (-15, 17), (-74, -22)]
# Sunken part of the ballpark, eight metres below the streets.
BOWL = [(-32, -177), (-61, -134), (-60, -87), (-54, -60), (-44, -34), (-34, -23), (-21, -13),
        (-7, -8.5), (9, -7.5), (31, -13), (54, -19.5), (82, -36), (111, -53), (134, -100),
        (125, -126), (115, -150), (93, -163.5), (52, -189), (19, -199)]
HOLE = [(x+(35-x)*-.012, y+(-95-y)*-.012) for x, y in BOWL]


def local(ring):
    return [(round(x-X, 2), round(y-Y, 2)) for x, y in ring]


def ccw(ring):
    return list(orient(Polygon(ring)).exterior.coords)[:-1]


PLACE = dict(name="Comerica Park", at=[-83.04875731, 42.33918977], angle=0, group="sport",
             order=1, view=[-3, 2, 12, 16.86, 51, 24], detail=70, replace=[],
             clear=[local(ccw(SITE))], cut=convex_parts(local(ccw(HOLE))),
             anchor=[0, 0, 40], area=local(ccw(SITE)))


class Survey(Model):
    """Receives survey coordinates and elevations, and fills the given model."""

    def __init__(self, target):
        self.target, self.detail, self._drape = target, target.detail, False

    def tri(self, a, b, c, tint):
        self.target.tri(*[(x-X, y-Y, z-BASE) for x, y, z in (a, b, c)], tint)

    def light(self, x, y, z, *rest):
        self.target.light(x-X, y-Y, z-BASE, *rest)

    def wire(self, a, b, radius, tint):
        self.target.wire(*[(x-X, y-Y, z-BASE) for x, y, z in (a, b)], radius, tint)

    def slab(self, ring, z, top, tint, cap=None):
        self.prism(ccw(ring), z, top, tint, cap=cap)


def spaced(stations, length):
    """Split long sections into even bays between the measured corners."""
    out = []
    for a, b in zip(stations, stations[1:]):
        n = max(1, round(hypot(a[1][0]-b[1][0], a[1][1]-b[1][1])/length))
        out += [tuple(along(p, q, i/n) for p, q in zip(a, b)) for i in range(n)]
    return out+[stations[-1]]


def tier(m, front, back, z, top, rows, aisle=True):
    """A raked bank of seats between two matching lines."""
    for (a, b), (p, q) in zip(zip(front, front[1:]), zip(back, back[1:])):
        if not m.detail:
            m.quad((*a, z), (*b, z), (*q, top), (*p, top), seats(SEAT))
            continue
        for j in range(rows):
            h, t = z+(top-z)*j/rows, z+(top-z)*(j+1)/rows
            c, d = along(a, p, j/rows), along(b, q, j/rows)
            u, v = along(a, p, (j+1)/rows), along(b, q, (j+1)/rows)
            m.quad((*c, h), (*d, h), (*d, t), (*c, t), "24514a")
            m.quad((*c, t), (*d, t), (*v, t), (*u, t), seats(SEAT))
        if aisle:
            w = 1.25/max(3, hypot(a[0]-b[0], a[1]-b[1]))
            v = 1.25/max(3, hypot(p[0]-q[0], p[1]-q[1]))
            lift = (top-z)/rows+.05
            m.quad((*a, z+lift), (*along(a, b, w), z+lift), (*along(p, q, v), top+.05),
                   (*p, top+.05), CONCRETE)


def field(m):
    m.cap(ccw(BOWL), 175.98, "41684a")
    floor = [s[0] for s in RIGHT+MAIN]+LEFT_FRONT+[(80, -163), (63.4, -173), (42, -182), (13, -172)]
    m.cap(ccw(floor), 176.06, clay("b9785a"))
    m.cap(ccw(GRASS), 176.12, turf("5f9f4c"))
    axis = radians(-61.15)
    if m.detail:
        shape = Polygon(GRASS)
        u, v = (cos(axis), sin(axis)), (-sin(axis), cos(axis))
        for i in range(-9, 9):
            s = i*11.6
            strip = Polygon([(HOME[0]+u[0]*a+v[0]*b, HOME[1]+u[1]*a+v[1]*b) for a, b in
                             ((-20, s), (150, s), (150, s+5.8), (-20, s+5.8))])
            part = strip.intersection(shape)
            if part.geom_type == "Polygon" and part.area > 2:
                m.cap(ccw(part.exterior.coords[:-1]), 176.16, turf("70b058"))
    a = axis-pi/4

    def at(i, j):
        return HOME[0]+i*cos(a)-j*sin(a), HOME[1]+i*sin(a)+j*cos(a)
    dirt, base = clay("cf9163"), 27.43
    n = 28 if m.detail else 12
    mound = at(13.04, 13.04)
    m.cap([(mound[0]+28.96*cos(a+t), mound[1]+28.96*sin(a+t)) for t in
           (-.42+2.41*k/n for k in range(n+1))]+[at(-1.4, 27.4), at(-1.4, -1.4), at(27.4, -1.4)], 176.2, dirt)
    m.cap([at(1.4, 1.4), at(base-1.6, 1.4), at(base-1.6, base-1.6), at(1.4, base-1.6)], 176.24, turf("68a951"))
    m.cap([at(-3.5, -3.5), at(3, -3.5), at(4.6, 1), at(4.6, 4.6), at(1, 4.6), at(-3.5, 3)], 176.28, dirt)
    m.column(*mound, 176.24, 2.75, .27, dirt, 16 if m.detail else 6, 1.5)
    for pole, h in ((FENCE[-1], 193), (FENCE[0], 203.4)):
        w = m.wall(HOME, pole)
        dx, dy = -w.sn*.09, w.cs*.09
        m.quad((HOME[0]-dx, HOME[1]-dy, 176.31), (pole[0]-dx, pole[1]-dy, 176.31),
               (pole[0]+dx, pole[1]+dy, 176.31), (HOME[0]+dx, HOME[1]+dy, 176.31), washed("fffaf0"))
        m.column(*pole, 175, .22, h-175, washed("f4d33d"), 6 if m.detail else 4)
    if m.detail:
        for i, j in ((base, 0), (base, base), (0, base)):
            m.cap(circle(*at(i-(1.2 if i else 0), j-(1.2 if j else 0)), 2.5, 12), 176.28, dirt)
            m.box(*at(i, j), 176.3, .6, .6, .12, "fffaf0", a)
        m.box(*mound, 176.52, .62, .16, .05, "fffaf0", a+pi/4+pi/2)
        for i, j in ((1.15, -1.15), (-1.15, 1.15)):
            m.cap(rectangle(*at(i, j), 1.8, 1.2, a), 176.32, "e6c19c")
    # Padded wall, with the bullpens in the strip behind left field.
    for p, q in zip(FENCE, FENCE[1:]):
        w = m.wall(q, p)
        w.box(w.length/2, 175, w.length, .5, 3.25, metal("245a50"))
        if m.detail:
            w.box(w.length/2, 178.25, w.length, .54, .12, "ecc944")
    m.cap(ccw([(98, -124), (101.5, -124), (106.2, -103), (103, -103)]), 176.13, turf("68a951"))
    m.cap(ccw([(85.5, -155), (90.3, -155.5), (96.5, -133), (93, -133)]), 176.13, turf("68a951"))
    for p, q in (((9, -43.4), (34, -50)), ((-17.6, -59), (-22.7, -83))):
        w = m.wall(q, p)
        w.box(w.length/2, 175, w.length, 3.3, 2.75, DARK, -1.3, metal("7d9491"))


def lower_bowl(m, bays):
    fronts, decks = [b[0] for b in bays], [b[1] for b in bays]
    rear = []
    for f, d in zip(fronts, decks):
        n = hypot(d[0]-f[0], d[1]-f[1])
        rear.append((d[0]+(d[0]-f[0])*7/n, d[1]+(d[1]-f[1])*7/n))
    tier(m, fronts, rear, 176.95, 183.6, 12)
    for a, b in zip(fronts, fronts[1:]):
        m.quad((*b, 175.5), (*a, 175.5), (*a, 177.2), (*b, 177.2), GREEN)
    for a, b in zip(rear, rear[1:]):
        m.quad((*a, 183.6), (*b, 183.6), (*b, 186.4), (*a, 186.4), "3f4a49")


def deck(m, bays, z, top, roof, levels):
    """Suites, the raked upper deck, its frame and the narrow steel canopy."""
    front = [b[1] for b in bays]
    inner, outer = [b[2] for b in bays], [b[3] for b in bays]
    walk0 = [along(a, b, .16) for a, b in zip(front, inner)]
    walk1 = [along(a, b, .22) for a, b in zip(front, inner)]
    rear = [along(a, b, .3) for a, b in zip(inner, outer)]
    suite = [along(a, b, .14) for a, b in zip(front, inner)]
    back = [along(a, b, .55) for a, b in zip(inner, outer)]
    tier(m, front, walk0, z+.35, z+1.9, 4)
    tier(m, walk1, rear, z+2.4, top, 10)
    floor = z-3.7*levels-.75
    for i in range(len(bays)-1):
        a, b, c, d = front[i], front[i+1], rear[i+1], rear[i]
        w = m.wall(a, b)
        m.quad((*walk0[i], z+1.9), (*walk0[i+1], z+1.9), (*walk1[i+1], z+1.9), (*walk1[i], z+1.9), CONCRETE)
        m.quad((*walk1[i], z+1.9), (*walk1[i+1], z+1.9), (*walk1[i+1], z+2.4), (*walk1[i], z+2.4), CONCRETE)
        # Fascia, underside of the rake and the wall behind the top row.
        w.box(w.length/2, z-.75, w.length+.1, .5, 1.45, GREEN, -.2)
        m.quad((*b, z-.75), (*a, z-.75), (*d, top-1.4), (*c, top-1.4), "938f86")
        m.quad((*c, top-1.4), (*d, top-1.4), (*d, top+1), (*c, top+1), GREEN)
        m.quad((*d, top), (*c, top), (*c, top+1), (*d, top+1), GREEN)
        # Suite floors with a few occupied rooms set back under the deck.
        s = m.wall(suite[i], suite[i+1])
        for k in range(levels):
            e = floor+3.7*k
            if m.detail:
                m.quad((*a, e), (*b, e), (*suite[i+1], e), (*suite[i], e), "8d918b")
            if k or m.detail:
                w.box(w.length/2, e-.5, w.length+.1, .4, .95, STONE if k else GREEN, -.15)
            s.panel(s.length/2, e, s.length, 3.3, PANE, 0)
            n = max(1, round(s.length/4.2))
            for j in range(n if m.detail else 0):
                s.panel((j+1)*s.length/n, e, .22, 3.3, STEEL, .06)
        # Concourses at the back, open to the street between dark columns.
        g = m.wall(back[i+1], back[i])
        g.panel(g.length/2, 182, g.length, z-182-.4, "46605c", 0)
        for e in ((187.4, z-.6) if levels > 1 and m.detail else (187.4,)):
            f = m.wall(outer[i+1], outer[i])
            f.box(f.length/2, e, f.length+.2, .35, 1.3, GREEN, -.5)
            m.quad((*back[i], e+.4), (*back[i+1], e+.4), (*outer[i+1], e+.4), (*outer[i], e+.4), CONCRETE)
        # Canopy.
        p, q, r, t = inner[i], inner[i+1], outer[i+1], outer[i]
        m.quad((*p, roof), (*q, roof), (*r, roof), (*t, roof), PATINA)
        m.quad((*t, roof-.55), (*r, roof-.55), (*q, roof-.55), (*p, roof-.55), DARK)
        if m.detail:
            for u, v in ((p, q), (r, t)):
                m.quad((*u, roof-.55), (*v, roof-.55), (*v, roof), (*u, roof), STEEL)
            m.beam((*p, roof-2), (*q, roof-2), .13, STEEL, 3)
            m.beam((*p, roof-2), (*along(p, q, .5), roof-.5), .09, STEEL, 3)
            m.beam((*along(p, q, .5), roof-.5), (*q, roof-2), .09, STEEL, 3)
            if i % 2:
                # Openings where the stairs reach the cross aisle.
                gate = m.wall(walk1[i], walk1[i+1])
                gate.box(gate.length*.55, z+1.95, 3, 2.7, 2.1, CONCRETE, -1.45)
                gate.panel(gate.length*.55, z+2, 2, 1.7, "3a4442", -.06)
    for i, (p, t, r) in enumerate(zip(inner, outer, rear)):
        if m.detail or i % 2 == 0:
            post = along(p, t, .8)
            m.box(*post, 181, .6, .6, roof-181.5, STEEL, bottom=False, top=False)
            m.beam((*r, top), (*along(p, t, .1), roof-.6), .17, STEEL, 3)
        if m.detail:
            m.beam((*p, roof-2), (*post, roof-3), .14, STEEL, 3)
            m.beam((*post, roof-9), (*r, top-1), .16, STEEL, 3)
    for i in (0, -1):
        for a, b, z0, z1, z2 in ((front[i], rear[i], z-.7, top-1.4, z+.4),):
            m.quad((*a, z0), (*b, z1), (*b, top+1), (*a, z2), GREEN)
        m.quad((*suite[i], floor-.5), (*back[i], floor-.5), (*back[i], z+1), (*suite[i], z-.3), "4b625e")


def rooms(m, bays, z, levels):
    """A few occupied suites, in the same places at either distance."""
    line = [along(b[1], b[2], .14) for b in bays]
    for i, (a, b) in enumerate(zip(line, line[1:])):
        s = m.wall(a, b)
        n = max(1, round(s.length/4.2))
        for k in range(levels):
            for j in range(n):
                if (i*7+j*5+k*3) % 9 in (0, 4):
                    s.panel((j+.5)*s.length/n, z-3.7*levels-.05+3.7*k, min(2.6, s.length*.7/n), 1.9,
                            warm("7d7258"), .07 if m.detail else .25)


def masts(m, x, y, angle, foot, roof, span=12.7):
    """Three field lights on one frame, with a crossbar and tie rods."""
    t = radians(angle)
    side = (-sin(t), cos(t))
    if (25-x)*side[0]+(-85-y)*side[1] < 0:
        t += pi
        side = (-side[0], -side[1])
    spots = [(x+k*span*cos(t), y+k*span*sin(t)) for k in (-1, 0, 1)]
    for px, py in spots:
        m.column(px, py, foot, .45, 229.4-foot, STEEL, 5 if m.detail else 3, cap=False)
        lamps(m, px, py, 222.6, 229.7, 3.7, 3.8, t)
    a, b = spots[0], spots[2]
    m.beam((*a, 227.2), (*b, 227.2), .42, STEEL, 4)
    if m.detail:
        for p, q in zip(spots, spots[1:]):
            m.wire((*p, 222), (*q, roof+.8), .05, STEEL)
            m.wire((*q, 222), (*p, roof+.8), .05, STEEL)
    m.light(x+side[0]*3, y+side[1]*3, 226, 13, "e9efdc")


def lamps(m, x, y, z, top, width, depth, t):
    """An open lattice cage with its lamps facing the diamond."""
    side = (-sin(t), cos(t))
    a = (x-cos(t)*width/2+side[0]*depth/2, y-sin(t)*width/2+side[1]*depth/2)
    b = (x+cos(t)*width/2+side[0]*depth/2, y+sin(t)*width/2+side[1]*depth/2)
    w = m.wall(b, a)
    n = max(3, round((top-z)/1.75))
    if not m.detail:
        w.box(width/2, z, width, depth*.7, top-z, STEEL, -depth/2)
        for j in range(n):
            w.panel(width/2, z+(j+.25)*(top-z)/n, width*.86, (top-z)/n*.45, lit("fff3d6"), .05)
        return
    for u in (.12, width-.12):
        for v in (-.1, -depth+.1):
            w.box(u, z, .22, .22, top-z, STEEL, v)
    for j in range(n+1):
        w.box(width/2, min(top-.18, z+j*(top-z)/n), width, depth, .18, STEEL, -depth/2)
    for j in range(n):
        h = z+(j+.2)*(top-z)/n
        w.panel(width/2, h, width, (top-z)/n*.68, GREEN, 0)
        for k in range(3):
            w.panel((k+.5)*width/3, h+.12, width*.23, (top-z)/n*.45, lit("fff6df"), .04)


def lattice(m, x, y, z, top, r, t, steps):
    """Four corner posts and diagonals."""
    pts = rectangle(x, y, r*2, r*2, t)
    for p in pts:
        m.beam((*p, z), (*p, top), .24, STEEL, 4)
    if not m.detail:
        return
    for j in range(steps):
        h, k = z+(top-z)*j/steps, z+(top-z)*(j+1)/steps
        for i, (p, q) in enumerate(edges(pts)):
            m.beam((*p, h), (*q, h), .1, STEEL, 3)
            m.beam((*(p if (i+j) % 2 else q), h), (*(q if (i+j) % 2 else p), k), .1, STEEL, 3)


def scoreboard(m):
    # The survey fixes the frame. The screen replaced in 2024 is 1,457.5 m².
    w = m.wall((143, -88), (123, -151))
    t = w.angle
    s0, s1 = 10.2, 59.7
    mid = (s0+s1)/2
    for s in (6.5, 19, 50, 63):
        lattice(m, *w.xy(s, -2.4), 182, 225 if s in (6.5, 63) else 226, 1.5, t, 6)
    # wall() faces its right-hand side, which looks west to the diamond here.
    w.box(mid, 192.15, s1-s0, 1.6, 29.45, "20302f")
    w.panel(mid, 192.5, s1-s0-.7, 28.75, display("1d3442"), .86)
    w.box(mid, 221.6, s1-s0+7.4, 1.9, .45, STEEL, -.3)
    w.box(mid, 187.6, s1-s0-6, 1.2, 3.6, GREEN)
    # Plain color fields at both distances. No graphics or lettering.
    for u, z, a, h, c in ((mid, 204.2, 27, 15.6, "3f7387"), (15.7, 197, 8.4, 22.8, "294c5e"),
                          (54.2, 197, 8.4, 22.8, "294c5e"), (mid, 195, 27, 7.2, "54685b")):
        w.panel(u, z, a, h, display(c), .92 if m.detail else 1.1)
    if m.detail:
        for z in (195, 203, 211, 219):
            w.box(mid, z, s1-s0+6, 1, .2, STEEL, -3.1)
    for s, top in ((19, 240.1), (50, 240.1)):
        lamps(m, *w.xy(s), 226, top, 5.4, 4.6, t+pi)
        m.beam((*w.xy(s, -1), 221.6), (*w.xy(s, -1), 226), .8, STEEL, 4)
    m.beam((134.87, -105.63, 239.9), (134.87, -105.63, 243.4), .09, "d4d8d0", 4)
    m.light(*w.xy(19, 5), 233, 17, "e9efdc")
    m.light(*w.xy(50, 5), 233, 17, "e9efdc")
    # Blank sign frame between the two light stacks.
    for h in (222.6, 227.2, 231.8):
        w.box(34.5, h, 22, .3, .35, STEEL)
    for i in range(6) if m.detail else (0, 5):
        w.box(24+i*4.2, 222, .28, .3, 10, STEEL)
    w.box(34.5, 224.2, 19, .4, 4.6, "e6e5dc", .3)


def right_tower(m):
    """Twin masts over the oval terrace roof in right field."""
    t = radians(-16)
    n = 24 if m.detail else 8

    def oval(a, b):
        return [(-22.7+a*cos(t)*cos(u)-b*sin(t)*sin(u), -188.7+a*sin(t)*cos(u)+b*cos(t)*sin(u))
                for u in (tau*i/n for i in range(n))]
    m.prism(oval(8.3, 5.6), 188, 192.4, DARK, cap=False)
    m.prism(oval(9.6, 6.9), 192.4, 194, metal("3b6a8f"), cap="dfe2da")
    m.prism(oval(8.8, 6.1), 194, 194.7, "eef0e8")
    for k in (-1, 1):
        x, y = -22.7+7*k*cos(t), -188.7+7*k*sin(t)
        lattice(m, x, y, 188, 227, 1.15, t, 6)
        lamps(m, x, y, 226.4, 240.2, 4.4, 4.6, t)
    a, b = [(-22.7+6*k*cos(t), -188.7+6*k*sin(t)) for k in (-1, 1)]
    for h in (200.4, 203, 212.8):
        m.beam((*a, h), (*b, h), .28, STEEL, 4)
    m.light(-22, -184, 233, 16, "e9efdc")


def arcade(m, a, b, z, top, bay=6.6, glazed=True, lamps=True):
    """Street wall of wide arched windows, brick piers and pale capitals."""
    w = m.wall(a, b)
    n = max(1, round(w.length/bay))
    step = w.length/n
    w.box(w.length/2, top-1.25, w.length, .5, .5, STONE, .1)
    w.box(w.length/2, top-.1, w.length+.3, .8, .55, STONE, .05)
    for i in range(n):
        s = (i+.5)*step
        if (i*5+n) % 7 in (1, 4):
            w.panel(s, z+(top-z)*.5, step*.5, 1.5, warm("8d7a54"), .1)
        if not m.detail:
            w.panel(s, z+.4, step*.7, top-z-2.3, PANE, .04)
            continue
        w.panel(s, z+.35, step*.74, top-z-2.9, PANE, .07)
        w.arch(s, z+.35, step*.74, top-z-1.9, PANE, .07, 6)
        for u in (-.123, .123):
            w.panel(s+u*step, z+.35, .13, top-z-2.6, GREEN, .11)
        w.box(s, z+(top-z)*.43, step*.74, .16, .7, GREEN, .08)
        w.box(s-step/2 if i else .5, z, step*.2, .5, (top-z)*.66, BRICK, .12)
        w.box(s-step/2 if i else .5, z+(top-z)*.66, step*.24, .95, 1.5, STONE, .25)
        if lamps and i % 3 == 1:
            m.light(*w.xy(s-step/2, 1), z+5.4, 6.5, "ffbf7a")


def building(m, ring, z, top, roof=ROOF, faces=(), bay=6.6, body=BRICK):
    ring = ccw(ring)
    m.prism(ring, z, top, body, cap=roof)
    if m.detail:
        for a, b in edges(ring):
            if hypot(a[0]-b[0], a[1]-b[1]) > 3:
                w = m.wall(a, b)
                w.box(w.length/2, top-.05, w.length, .4, .75, STONE, -.1)
    for a, b in faces:
        arcade(m, a, b, 183.7, top, bay)


def west_side(m):
    nw = ccw([(-148.7, -62.5), (-126, -104.5), (-114, -101.5), (-104, -101), (-98, -96), (-92, -87),
              (-81, -86), (-81, -77), (-78, -62), (-74.5, -47), (-74, -23)])
    court = circle(-106, -72, 13.7, 24 if m.detail else 10)
    m.sides(nw, 180, nw, 193.4, BRICK)
    m.cap(nw, 193.4, TERRACE, [court[::-1]])
    m.sides(court[::-1], 183.8, court[::-1], 193.4, brick("a3684f"))
    m.cap(court, 184.8, "cfbfa3")
    arcade(m, (-148.7, -62.5), (-126, -104.5), 183.8, 193.4)
    arcade(m, (-74, -23), (-148.7, -62.5), 184.4, 193.4)
    sw = ccw([(-104.5, -136), (-93, -119.5), (-84.5, -122), (-87, -139), (-64.5, -177), (-46, -203),
              (-43, -213), (-52.5, -227.5)])
    m.prism(sw, 180, 193.3, BRICK, cap=TERRACE)
    low, high = (-104.5, -136), (-52.5, -227.5)
    arcade(m, low, along(low, high, .47), 183.6, 193.3)
    arcade(m, along(low, high, .62), high, 183.4, 193.3)
    # Office entry with two square towers behind it.
    w = m.wall(low, high)
    s = w.length*.545
    w.box(s, 180, 15.6, 6, 16.4, BRICK, -2.2, TERRACE)
    w.box(s, 196.4, 16, 6.4, .6, STONE, -2.2)
    w.box(s, 184, 9.4, .5, 10.8, STONE, .85)
    for i in range(3):
        for j in range(2):
            w.panel(s+(i-1)*2.8, 188.2+j*3.2, 2, 2.6, PANE, 1.13)
    w.box(s, 187, 10.2, 2.2, .45, GREEN, 1.9)
    for x, y in ((-70, -180.5), (-63, -192.3)):
        m.box(x, y, 192, 5.4, 5.4, 9, BRICK, w.angle, ROOF)
        m.box(x, y, 199.5, 5.7, 5.7, .55, STONE, w.angle)
    # Brick stair towers behind the main gate.
    for x, y, a, b, h in ((-84.3, -65.5, 11, 5, 203), (-83.5, -73, 13, 8.5, 201.2), (-84.5, -81.5, 11, 5, 202.6)):
        m.box(x, y, 183, a, b, h-183, BRICK, radians(6), ROOF)
        if m.detail:
            m.box(x, y, h-1, a+.3, b+.3, .5, STONE, radians(6))
    # The bridge between the two parts of the upper deck.
    m.slab([(-52.5, -81.8), (-52.5, -90.4), (-79, -91.5), (-77, -79)], 186.5, 193.2, GREEN, TERRACE)
    # Covered ride in the round court.
    m.column(-106, -72, 188.3, 6, 1.4, AWNING, 16 if m.detail else 8, 2.7, cap=False)
    m.column(-106, -72, 189.7, 2.7, 2.1, "d9a04c", 16 if m.detail else 8, 0)
    if m.detail:
        m.column(-106, -72, 184.5, 4.8, .4, "b65b45", 12)
        m.column(-106, -72, 184.9, 1.2, 3.6, "e8d4a0", 8)
        for i in range(8):
            x, y = -106+5.2*cos(tau*i/8), -72+5.2*sin(tau*i/8)
            m.column(x, y, 184.5, .1, 3.9, "e8d4a0", 4)
        for x, y in circle(-106, -72, 16.4, 10):
            m.column(x, y, 193.4, .06, 2.4, STEEL, 4)
            m.column(x, y, 195.6, 1.6, .7, AWNING, 6, .1)
    m.light(-106, -72, 187.5, 11, "ffc27a")
    for x, y, a in ((-131, -80, .5), (-120, -97, .5), (-128, -58, .5), (-92, -44, .5),
                    (-90, -142, -1.05), (-80, -158, -1.05), (-55, -211, -1.05)):
        m.box(x, y, 193.3, 5.6, 4, 2.6, DARK, a, AWNING)
        if m.detail:
            m.box(x, y, 195.9, 6.2, 4.6, .25, AWNING, a)
    # Main gate, a shallow curved truss over the turnstiles.
    n = 10 if m.detail else 5
    arch = [(-118+22*cos(u), -124+22*sin(u)) for u in (radians(86-88*i/n) for i in range(n+1))]
    top = [193.6+4.6*sin(pi*i/n) for i in range(n+1)]
    for d, r in ((0, .22), (-1.7, .17)) if m.detail else ((0, .4),):
        m.rail([(*p, h+d) for p, h in zip(arch, top)], r, metal("3b8d8d"), 4)
    m.rail([(*p, 188) for p in arch], .35, metal("cf7a46"), 4)
    for i, (p, h) in enumerate(zip(arch, top)):
        if i < n and m.detail:
            m.beam((*p, h-1.7), (*arch[i+1], top[i+1]), .1, metal("3b8d8d"), 3)
        if i % 2 == 0:
            m.column(*p, 182, .28, h-183.4, metal("7b7a70"), 5 if m.detail else 3)
    m.box(-95.8, -110.5, 182, .8, 17, 5.2, DARK, .28)
    gate = m.wall(arch[2 if n == 5 else 4], arch[3 if n == 5 else 6])
    gate.box(gate.length/2, 189, 5.5, .4, 5, "3f5b70", .3)
    m.light(-106, -113, 187, 12, "ffc58a")


def outfield(m):
    # Right field seats and the open terrace behind them.
    rf0, rf1 = [(-23.5, -158), (13, -171), (42, -181.7)], [(-38.6, -178.2), (11, -192), (52, -189)]
    if m.detail:
        def split(line):
            return [along(a, b, i/4) for a, b in zip(line, line[1:]) for i in range(4)]+[line[-1]]
        a, b = split(rf0), split(rf1)
    else:
        a, b = rf0, rf1
    tier(m, a, b, 178.2, 183.2, 11)
    for p, q in zip(a, a[1:]):
        m.quad((*p, 175.5), (*q, 175.5), (*q, 178.4), (*p, 178.4), GREEN)
    m.cap(ccw([(11, -192), (52, -189), (58, -194.5), (22, -215), (15, -204)]), 183.1, "b8a68f")
    m.slab([(-56, -186), (-39, -177.5), (-30, -180.6), (11, -192), (15, -204), (-11, -216), (-45, -204)],
           182, 188.2, GREEN, TERRACE)
    building(m, [(-16, -237.5), (22, -215), (15, -204), (-11, -216.5)], 180, 193.1, TERRACE,
             [((-16, -237.5), (22, -215))])
    building(m, [(13, -220.3), (22, -215), (17, -206), (9, -211)], 193.1, 197, ROOF)
    # Left field seats, with service rooms along the street.
    lf0, lf1 = LEFT_FRONT, LEFT_BACK
    if m.detail:
        lf0, lf1 = [[along(a, b, i/4) for a, b in zip(q, q[1:]) for i in range(4)]+[q[-1]] for q in (lf0, lf1)]
    tier(m, lf0, lf1, 178.2, 183.8, 11)
    tier(m, [(101, -88.3), (107.5, -100.5)], [(132.3, -101.9), (132.4, -102)], 177, 183.7, 13, False)
    m.quad((92, -157.5, 175), (115, -150, 175), (115, -150, 183.8), (92, -157.5, 178.2), GREEN)
    m.slab([(80.5, -161.5), (92, -157.5), (115, -150), (93, -163.5)], 175, 180.4, leaf("4d7f43"))
    for p, q in zip(lf0, lf0[1:]):
        m.quad((*q, 175.5), (*p, 175.5), (*p, 178.6), (*q, 178.6), GREEN)
    for ring, h in (([(130, -40), (137, -38), (151, -60), (143, -65)], 188.2),
                    ([(145, -75), (154, -74), (166, -100), (162, -113), (151, -111), (154, -99)], 188.3),
                    ([(145, -127.5), (157, -128), (155, -137.5), (142, -144.5)], 188.7),
                    ([(139.5, -66), (150.5, -61.5), (154, -71), (143, -76)], 202.2)):
        building(m, ring, 180, h, ROOF)
    # Planted steps, ivy wall and the fountain above center field.
    w = m.wall((80, -162.8), (46, -182.8))
    for d, h in ((-1.6, 180.2), (-3.6, 182.3)):
        w.box(w.length/2, 175, w.length+2, 2, h-175, leaf("4d7f43"), d)
    m.slab([(51, -188), (90, -163.5), (94, -171), (58, -194)], 176, 188.4, leaf("4b7a40"), STONE)
    m.cap(ccw([(54.5, -188), (89.3, -166), (91.3, -170.2), (58.5, -191.4)]), 188.75, water("6fb7c6"))
    w = m.wall((90, -163.5), (51, -188))
    w.box(w.length/2, 187.6, w.length+.6, .8, 1.5, STONE)
    w.box(w.length*.55, 184.2, 9, 1.8, 2.8, DARK, .5, AWNING)
    if m.detail:
        for i in range(7):
            jet(m, *w.xy(5+i*6, -3.6), 188.8, 3+1.6*sin(pi*(i+.5)/7), .1, 0, .22)
    m.light(*w.xy(w.length/2, 1), 190, 14, "9fdcf0")
    # Open steel arches along Adams Avenue.
    for a, b, n in (((22, -215), (58, -194), 6), ((94, -171), (124, -153.5), 5)):
        w = m.wall(a, b)
        w.box(w.length/2, 179, w.length, .6, 5.1, BRICK)
        w.box(w.length/2, 187, w.length, 1.1, 1.1, STONE)
        w.box(w.length/2, 186.4, w.length, .6, .6, GREEN)
        for i in range(n+1):
            s = i*w.length/n
            if m.detail or i % 2 == 0:
                w.box(s, 183.5, .45, .55, 3.5, GREEN)
            if m.detail and i < n:
                q = w.length/n
                pts = [w.pt(s+q*(.5-.47*cos(pi*k/6)), 184.7+1.9*sin(pi*k/6)) for k in range(7)]
                m.rail(pts, .13, GREEN, 4)
                for k in range(1, 8):
                    w.panel(s+k*q/8, 184.1, .07, 2.2, STEEL, 0)
    for i in range(3):
        m.column(64+i*9, -192.5+i*5.4, 182, .12, 18, "d9dcd4", 5, .07)
    # Curved southwest entrance.
    n = 10 if m.detail else 5
    ring = [(-33+18*cos(u), -224+17*sin(u)) for u in (radians(192+130*i/n) for i in range(n+1))]
    for i, (a, b) in enumerate(zip(ring, ring[1:])):
        w = m.wall(a, b)
        w.box(w.length/2, 186.6, w.length+.4, 1, 1.6, metal("2b4a5e") if i in (n//2-1, n//2) else STONE)
        if m.detail:
            w.box(0, 180, .8, .8, 6.6, GREEN)
        if m.detail:
            for k in range(1, 5):
                w.panel(k*w.length/5, 182.5, .1, 3, STEEL, 0)
            m.light(*w.xy(w.length/2, .8), 185.8, 5, "ffc483")
    w = m.wall(ring[n//2-1], ring[n//2+1])
    w.box(w.length/2, 189, 5.4, .5, 5.6, "35516b", -1.5)
    m.cap(circle(-32, -221, 14.5, 16), 184.02, "c99a78")


def north_side(m):
    # Offices on Montcalm, the corner building and the open court between them.
    building(m, [(15, 30.5), (80, 72), (94, 46.5), (22, 10.5)], 182, 197.2, "c9c7bf",
             [((94, 46.5), (80, 72))] if m.detail else (), 7)
    building(m, [(-14.5, 16), (15, 31), (24.5, 10.5), (5, 10.8), (-10, 11.4)], 182, 202.7, "c9c7bf")
    m.box(13, 19, 202.7, 13, 9, 3.4, "8c8f8a", .5, "a5a7a1")
    building(m, [(-66, -10), (-52, -1), (-46, -9), (-62, -21)], 182, 202.7, ROOF)
    building(m, [(76.5, -8), (90, 11), (105, 19.5), (110, 7.5), (130, -34), (119.5, -29.5)], 182, 202.9, "c9c7bf")
    building(m, [(63, 1), (99, 31), (105, 19.5), (90, 11), (76.5, -8)], 182, 191.9, "c9c7bf")
    building(m, [(105.5, 17), (113, 12), (138, -42), (130, -34), (110, 7.5)], 182, 195, ROOF)
    m.box(98, -5, 202.9, 12, 9, 3.6, "8c8f8a", radians(-61), "a5a7a1")
    # Plain window rows on the Montcalm and Brush fronts.
    for a, b, z in (((80, 72), (15, 30.5), 187), ((15, 31), (-14.5, 16), 187), ((138, -42), (113, 12), 186.2),
                    ((130, -34), (110, 7.5), 196.6), ((-52, -1), (-66, -10), 187)):
        w = m.wall(a, b)
        n = round(w.length/5.2)
        for h in (z, z+4.4) if z < 190 else (z,):
            w.row(n, h, 2.5, 3.1, lambda i, h=h: warm("7d7258") if (i*5+int(h)) % 9 == 2 else PANE, 1.5, .08)
    for i in range(6):
        x, y = 36+i*8.4, 5+i*5
        m.box(x, y, 188, 6, 3.4, .3, AWNING if i % 2 else "eee7d6", .55)
        m.box(x, y, 184.5, .3, .3, 3.5, STEEL, .55, bottom=False)
    # Small observation wheel, its surveyed top at 200.8 m.
    cx, cy, hub, r = 90, 39, 193, 6.7
    u = (cos(.52), sin(.52))
    n = 12
    rim = [(cx+u[0]*r*cos(tau*i/n), cy+u[1]*r*cos(tau*i/n), hub+r*sin(tau*i/n)) for i in range(n)]
    m.rail(rim, .16, metal("e7dcc1"), 4 if m.detail else 3, True)
    for i, p in enumerate(rim):
        if m.detail:
            m.beam((cx, cy, hub), p, .08, metal("e7dcc1"), 3)
            m.ellipsoid(p[0], p[1], p[2]-.2, 1, 1, 1, "f1eee2" if i % 2 else "d98a4a", 6, 4)
        elif i % 2 == 0:
            m.box(*p[:2], p[2]-.9, 1.5, 1.5, 1.6, "d98a4a")
    for k in (-1, 1):
        m.beam((cx+u[0]*4*k-u[1], cy+u[1]*4*k+u[0], 184), (cx, cy, hub), .22, STEEL, 4)
    m.light(cx, cy, 193, 9, "ffcc88")


def ground(m):
    """Paving at the surveyed grade, which falls gently to the south."""
    rings = [ccw(SITE), ccw(BOWL)[::-1]]
    pts = [p for ring in rings for p in ring]

    def lift(p):
        return (*p, 184.62+.0062*p[1])
    ends = np.array([len(rings[0]), len(pts)], dtype=np.uint32)
    for i, j, k in earcut.triangulate_float64(np.array(pts, dtype=float), ends).reshape(-1, 3):
        m.tri(*[lift(pts[q]) for q in (i, j, k)], "b9ab98")
    for ring in rings:
        for a, b in edges(ring):
            m.quad((*a, 175.2), (*b, 175.2), lift(b), lift(a), "a69c8c")
    # Brick forecourt at the main gate, and the paved court beside the offices.
    m.cap(ccw([(-128, -106.5), (-114, -101.3), (-104, -100.8), (-98, -95.8), (-86, -100), (-93, -119.7),
               (-106.5, -138.5)]), 184.04, pavers("b97a62"))
    m.cap(ccw([(24, 10), (94, 46.7), (92, 50), (99.5, 31), (63, 1), (45, 1)]), 185.8, pavers("c3a88c"))


def build(model):
    m = Survey(model)
    ground(m)
    field(m)
    size = 11 if m.detail else 200
    lower_bowl(m, spaced(RIGHT+MAIN, size))
    deck(m, spaced(RIGHT, size), 191.1, 200.9, 207.3, 1)
    deck(m, spaced(MAIN, size), 195, 205, 212, 2)
    rooms(m, spaced(RIGHT, 11), 191.1, 1)
    rooms(m, spaced(MAIN, 11), 195, 2)
    masts(m, -67.2, -62.4, 74.3, 184, 212)
    masts(m, -75.2, -108.4, 83.7, 184, 207.3)
    masts(m, 40.8, -2.7, 163.7, 184, 212)
    masts(m, 86.1, -23.7, 149.4, 184, 212)
    scoreboard(m)
    right_tower(m)
    outfield(m)
    west_side(m)
    north_side(m)
