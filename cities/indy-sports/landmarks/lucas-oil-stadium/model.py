"""Brick field house of a football stadium, with its two-leaf roof closed.

Local +Y follows the ridge toward the big north window, +X the Capitol
Avenue side. Main planes come from the lidar survey described in source.json.
"""
from math import cos, pi
from zlib import crc32

import mapbox_earcut as earcut
import numpy as np

from art import Wall, brick, glass, metal, window

PLACE = dict(
    name="Lucas Oil Stadium",
    at=[-86.1637967, 39.7600663],
    angle=-25.82,
    group="stadium",
    order=30,
    detail=62,
    replace=[],
    view=[0, 0, 24, 16.6, 57, -128],
)

BASE = -2.6              # plaza falls about 2 m at the north-east corner
CLAY = brick("a8644c")
PANEL = "b67868"         # ribbed cladding above the brick
STONE = "dfd1b6"
NAVY = metal("34424f")
DECK = "7b8388"
SIDE = "70777b"
DARK = "4c565e"
PALE = "ccd3d3"
PANE = glass("3d5969")
FRAME = "3f505d"
ROOM = window("5c6c70")

TRUSSES = (-87.6, -43.9, -.3, 43.9, 87.6)


def fan(m, at, ring, tint, holes=()):
    """Fill a flat outline. Counterclockwise in (s, z) faces the viewer."""
    pts = list(ring) + [p for h in holes for p in h]
    ends = np.cumsum([len(ring)] + [len(h) for h in holes], dtype=np.uint32)
    for i, j, k in earcut.triangulate_float64(np.array(pts, float), ends).reshape(-1, 3):
        a, b, c = pts[i], pts[j], pts[k]
        if (b[0]-a[0])*(c[1]-a[1]) < (b[1]-a[1])*(c[0]-a[0]):
            b, c = c, b
        m.tri(at(*a), at(*b), at(*c), tint)


def extrude(m, section, y0, y1, tints, ends=None):
    """Run a counterclockwise (x, z) section along Y. One tint per edge."""
    n = len(section)
    tints = tints if isinstance(tints, list) else [tints]*n
    for i, tint in enumerate(tints):
        if tint is not None:
            (a, c), (b, d) = section[i], section[(i+1) % n]
            m.quad((a, y0, c), (a, y1, c), (b, y1, d), (b, y0, d), tint)
    if ends:
        fan(m, lambda x, z: (x, y0, z), section, ends)
        fan(m, lambda x, z: (-x, y1, z), [(-x, z) for x, z in section[::-1]], ends)


def block(m, w, s, z, wide, deep, h, tint, out=0, top=None, bottom=False, back=False):
    """Wall-aligned box. The buried back and hidden underside are optional."""
    if not m.detail and h < 1 and deep < 1 and not back:
        w.panel(s, z, wide, h, tint, out+deep/2)
        return
    if bottom or back:
        m.box(*w.xy(s, out), z, wide, deep, h, tint, w.angle, top, bottom)
        return
    p = [w.xy(s+a*wide/2, out+b*deep/2) for a, b in ((-1, -1), (-1, 1), (1, 1), (1, -1))]
    for a, b in zip(p, p[1:]):
        m.quad((*a, z), (*b, z), (*b, z+h), (*a, z+h), tint)
    if top is not False:
        m.quad(*[(*q, z+h) for q in p], top or tint)


def pier(m, w, s, top, wide=2.1, deep=1.5, bottom=BASE):
    """Brick buttress under a sloping stone cap."""
    block(m, w, s, bottom, wide, deep, top-2.7-bottom, CLAY, deep/2, top=False)
    a = [w.xy(s-wide*.6, -.05), w.xy(s-wide*.6, deep+.25),
         w.xy(s+wide*.6, deep+.25), w.xy(s+wide*.6, -.05)]
    b = [a[0], w.xy(s-wide*.6, deep*.4), w.xy(s+wide*.6, deep*.4), a[3]]
    # The back edge is buried in the wall, so only three sides are drawn.
    def hood(p, z0, q, z1):
        for i in range(3):
            m.quad((*p[i], z0), (*p[i+1], z0), (*q[i+1], z1), (*q[i], z1), STONE)
    mid = top-1.2
    if m.detail:
        hood(a, top-2.7, a, mid)
        hood(a, mid, b, top)
        m.quad(*[(*p, top) for p in b], STONE)
    else:
        (p, q, r, t), z = a, top-2.7
        m.quad((*q, z), (*r, z), (*t, top), (*p, top), STONE)
        m.tri((*p, z), (*q, z), (*p, top), STONE)
        m.tri((*r, z), (*t, z), (*t, top), STONE)
    if m.detail:
        block(m, w, s, bottom, wide+.35, deep+.2, 2.2-bottom, STONE, deep/2)


def bay(m, w, s, wide, rows, seed, cols=3, out=.12):
    """Dark steel-sash glazing. The same few rooms stay lit at both levels."""
    for r, (z, h) in enumerate(rows):
        w.panel(s, z, wide, h, PANE, out)
        floors = max(1, round(h/4.3))
        for f in range(floors):
            for c in range(cols):
                if crc32(bytes((seed & 255, r, f, c))) % 23 < 2:
                    w.panel(s+wide*((c+.5)/cols-.5), z+h*f/floors+.35,
                            wide/cols-.5, h/floors-.8, ROOM, out+.09)
        if m.detail:
            for c in range(cols+1):
                w.panel(s+(wide-.3)*(c/cols-.5), z, .3, h, FRAME, out+.18)
            for f in range(floors+1):
                w.panel(s, z+(h-.4)*f/floors, wide, .4, FRAME, out+.2)


def arched(s, z, wide, h, rise, n):
    """Outline of an opening under a shallow arch."""
    return [(s-wide/2, z), (s+wide/2, z)] + [
        (s+wide/2*cos(pi*i/n), z+h-rise+rise*(1-cos(pi*i/n)**2)**.5)
        for i in range(n+1)]


def gable(m, side):
    """End wall with the great movable window and a row of entry arches."""
    y0, y1 = sorted((124*side, 131*side))
    e, body = 66, [(-66, BASE), (66, BASE), (66, 68.8), (48, 68.8),
                   (0, 80), (-48, 68.8), (-66, 68.8)]
    extrude(m, body, y0, y1, [None, CLAY, None, None, None, None, CLAY])
    for x, u in ((-e, -48), (-48, 0), (0, 48), (48, e)):
        z = {-e: 68.8, -48: 68.8, 0: 80, 48: 68.8, e: 68.8}
        extrude(m, [(x, z[x]), (u, z[u]), (u, z[u]+.6), (x, z[x]+.6)],
                y0-.35, y1+.35, STONE, STONE)
    w = Wall(m, (e*side, 131*side), (-e*side, 131*side))
    back = Wall(m, (-e*side, 124*side), (e*side, 124*side))
    fan(m, lambda s, z: back.pt(s, z), [(x+e, max(z, 40)) for x, z in body], CLAY)

    # 74.4 m by 26.8 m of operable glass sits inside a wider arched frame.
    n = 14 if m.detail else 8
    hole = arched(e, 21.6, 81, 37.6, 8.2, n)
    fan(m, lambda s, z: w.pt(s, z), [(x+e, z) for x, z in body], CLAY, [hole])
    for a, b in zip(hole, hole[1:]+hole[:1]):
        m.quad(w.pt(*a), w.pt(*a, -1.5), w.pt(*b, -1.5), w.pt(*b), NAVY)
    fan(m, lambda s, z: w.pt(s, z, -1.5), hole, PANE)
    block(m, w, e, 49.2, 80.4, 1, 1.1, NAVY, -.9)
    for i in range(7):
        if m.detail:
            block(m, w, e+12.4*(i-3), 21.6, .8, .9, 27.6, NAVY, -.95, top=False)
        else:
            w.panel(e+12.4*(i-3), 21.6, .8, 27.6, NAVY, -.5)
        if abs(i-3) < 3 and m.detail:
            block(m, w, e+12.4*(i-3), 50.3, .5, .6, 6.2 if i-3 else 8.6, NAVY, -1.2, top=False)
    for i in range(6):
        for r in range(5):
            for c in range(3):
                if crc32(bytes((99+side, i, r, c))) % 23 < 3:
                    w.panel(e+12.4*(i-2.5)+3.8*(c-1), 22.1+5.4*r, 3.4, 4.7,
                            window("63797a"), -1.38)
    if m.detail:
        for r in range(1, 5):
            w.panel(e, 21.5+5.4*r, 80.4, .32, FRAME, -1.3)
        for i in range(6):
            for c in (-1, 1):
                w.panel(e+12.4*(i-2.5)+1.95*c, 21.6, .28, 27.6, FRAME, -1.28)
    block(m, w, e, 20.7, 83, 1.3, .9, STONE, .5)

    for i in range(9):
        pier(m, w, e+10*(i-4), 20.7, 2, 1.7)
    for i in range(8):
        s = e+10*(i-3.5)
        bay(m, w, s, 7.4, [(10.2, 8.9)], i+(4 if side > 0 else 17))
        w.arch(s, 0, 6.8, 7.9, PANE, .12, 8 if m.detail else 4)
        if m.detail:
            for c in (-1.7, 0, 1.7):
                w.panel(s+c, 0, .2, 7, FRAME, .22)
            w.panel(s, 3.6, 6.8, .3, FRAME, .24)
    for q in (-1, 1):
        for d in (52.8, 64.6):
            pier(m, w, e+q*d, 36.4, 2.4, 1.9)
        for j, d in enumerate((46.8, 58.7)):
            bay(m, w, e+q*d, 8 if j else 8.4, [(.3, 6.8), (9.5, 10.6)],
                31+j*5+q*3+side)
            for z in (23.6, 29.4, 35):
                if m.detail:
                    block(m, w, e+q*d, z, 9.2, .5, .65, STONE, .2)
                else:
                    w.panel(e+q*d, z, 9.2, .65, STONE, .45)
    block(m, w, e, 4.7, 78, 3, .4, NAVY, 3.1, bottom=True)
    for i in range(4):
        m.light(*w.xy(e+20*(i-1.5), 5), 4.2, 8, "ffd9a6")


def long_side(m, side):
    """Low slope, exposed cladding and the buttressed street elevation."""
    pts = [(48, BASE), (103.6, BASE), (103.6, 35), (102.6, 35), (102.6, 46.7), (48, 58.1)]
    tints = [None, CLAY, STONE, PANEL, SIDE, None]
    if side < 0:
        pts = [(-x, z) for x, z in pts[::-1]]
        tints = tints[-2::-1] + tints[-1:]
    extrude(m, pts, -92.5, 92.5, tints, CLAY)
    w = Wall(m, (103.6*side, -92.5*side), (103.6*side, 92.5*side))
    o = 92.5
    block(m, w, o, 46.3, 185, .5, .75, DARK, -1, back=True)
    for i in range(8):
        pier(m, w, o+11.4*(i-3.5), 37.8, 2.5, 2.3)
    for i in range(7):
        s = o+11.4*(i-3)
        if i == 3:
            bay(m, w, s, 8.8, [(0, 34.2)], 9+side)
            continue
        bay(m, w, s, 8.6, [(13, 20.6)], 11+i*3+side)
        w.panel(s, 33.9, 8.9, .8, STONE, .3)
    for q in (-1, 1):
        # Three-arch entry porch on each side of the middle bay.
        c = o+22.8*q
        block(m, w, c, BASE, 35.2, 6, 11.5-BASE, CLAY, 3, top=SIDE)
        block(m, w, c, 11.5, 35.8, 6.5, .75, STONE, 3)
        for k in range(3):
            s = c+11.4*(k-1)
            w.arch(s, 0, 7, 8.6, PANE, 6.12, 8 if m.detail else 4)
            if m.detail:
                for d in (-1.75, 0, 1.75):
                    w.panel(s+d, 0, .2, 7.2, FRAME, 6.22)
                w.panel(s, 3.7, 7, .3, FRAME, 6.24)
        for k in range(4):
            s = c+(11.4*(k-1.5))*.985
            if m.detail:
                block(m, w, s, BASE, 1.9, .7, 11.4-BASE, CLAY, 6.3)
                block(m, w, s, 8.6, 2.3, .95, 2, STONE, 6.45)
                block(m, w, s, BASE, 2.2, .95, 2-BASE, STONE, 6.4)
        block(m, w, c, 4.5, 33, 2.6, .35, NAVY, 7.6, bottom=True)
        m.light(*w.xy(c-8, 9), 4, 8, "ffd9a6")
        m.light(*w.xy(c+8, 9), 4, 8, "ffd9a6")

        bay(m, w, o+q*43.9, 5.6, [(0, 34.6)], 23+q+side, 2)
        pier(m, w, o+q*48.3, 37.8, 2.3, 2.1)
        bay(m, w, o+q*54.6, 9, [(.3, 8.4), (11.6, 21.6)], 41+q*2+side)
        pier(m, w, o+q*78, 37.2, 2.2, 1.9)
        bay(m, w, o+q*74.7, 4, [(.3, 8.4), (11.6, 21.6)], 52+q+side, 2)
        bay(m, w, o+q*81.7, 4.6, [(0, 34.2)], 57+q+side, 2)

        # Stone-crowned stair towers. The survey puts the west pair higher.
        top, s = (44.4 if side > 0 else 50.2), o+q*66
        block(m, w, s, 11, 12, 3.4, top-21, CLAY, 1.4, top=STONE)
        block(m, w, s, BASE, 12.4, 3.9, 11-BASE, STONE, 1.6)
        block(m, w, s, top-10, 10.4, 4.6, 6.4, STONE, 1.2)
        block(m, w, s, top-3.6, 8.6, 4, 2.9, STONE, 1.1)
        block(m, w, s, top-.7, 9.3, 4.5, .7, STONE, 1.1)
        w.arch(s, top-9.2, 5, 7.2, "b9a88a", 3.56, 8 if m.detail else 5)
        w.panel(s, top-9.2, 1, 5.6, STONE, 3.64)
        bay(m, w, s, 3, [(11.4, top-22.4)], 63+q+side, 2, 3.25)
        bay(m, w, s, 3.2, [(.2, 7.4)], 67+q+side, 2, 3.7)

        # Solid brick end block below the outermost truss.
        y = 90.4*q
        m.box(99.7*side, y, BASE, 13.4, 12.2, 34.5-BASE, CLAY)
        m.box(99.7*side, y, 34.5, 13.9, 12.7, .6, STONE, top=SIDE)

    # Steel sign rack stays blank.
    for z in (36.6, 42, 48.9):
        block(m, w, o, z, 32, .3, .35, NAVY, 1.4, back=True)
    for i in range(7 if m.detail else 5):
        s = o+31.6*(i/(6 if m.detail else 4)-.5)
        m.beam(w.pt(s, 36, 1.2), w.pt(s, 49.3, 1.2), .2, NAVY, 4)
    block(m, w, o, 42.9, 30, .35, 5.2, metal("9b4b48"), 1.9, back=True)
    block(m, w, o, 37.6, 21, .35, 3.6, metal("c9ccc9"), 1.9, back=True)
    m.beam((101.3*side, 2, 46), (101.3*side, 2, 61.7), .22, NAVY, 4)


def truss(m, side, y):
    """Open box truss that carries the roof rails out to the facade."""
    def low(x): return 58.4-.21*(x-51)
    x0, x1, half = 50.8, 102.3, 2.9
    n = 9 if m.detail else 4
    xs = [x0+(x1-x0)*i/n for i in range(n+1)]
    sides = 4 if m.detail else 3
    for d in (-half, half):
        def p(x, h): return (x*side, y+d, low(x)+h)
        m.beam(p(x0, 8.2), p(x1, 8.2), .52, NAVY, sides)
        m.beam(p(x0, .3), p(x1, .3), .42, NAVY, sides)
        for i in range(n):
            a, b = (0, 8.2) if i % 2 else (8.2, 0)
            if m.detail or d > 0:
                m.beam(p(xs[i], a), p(xs[i+1], b), .27, NAVY, sides)
            if m.detail:
                m.beam(p(xs[i], .3), p(xs[i], 8.2), .24, NAVY, 4)
        for x in (100.4, 104.6) if m.detail else (104.6,):
            m.beam((x*side, y+d, 34.8), (x*side, y+d, 55.9), .42, NAVY, sides)
        m.beam((100.4*side, y+d, 55.6), (104.6*side, y+d, 55.6), .42, NAVY, sides)
        if m.detail:
            for i in range(4):
                a, b = (100.4, 104.6) if i % 2 else (104.6, 100.4)
                m.beam((a*side, y+d, 35+5.1*i), (b*side, y+d, 40.1+5.1*i), .22, NAVY, 4)
    m.box(51.2*side, y, 56, 3, 6.6, 12.4, NAVY)
    if m.detail:
        for i, x in enumerate(xs[1:]):
            t = half if i % 2 else -half
            m.beam((x*side, y-half, low(x)+8.2), (x*side, y+half, low(x)+8.2), .25, NAVY, 4)
            m.beam((xs[i]*side, y-t, low(xs[i])+8.2), (x*side, y+t, low(x)+8.2), .2, NAVY, 4)
        for i in range(5):
            z = 35.4+5*i
            m.beam((104.6*side, y-half, z), (104.6*side, y+half, z), .22, NAVY, 4)


def corner(m, sx, sy):
    """Two brick steps, cladding penthouse and four bent exhaust hoods."""
    def flip(ring):
        ring = [(x*sx, y*sy) for x, y in ring]
        return ring if sx*sy > 0 else ring[::-1]

    def face(a, b):
        a, b = flip([a, b])
        return Wall(m, a, b)
    tier = flip([(62, 91), (93, 91), (93, 116.4), (88.4, 116.4), (88.4, 120.4),
                 (84.2, 120.4), (84.2, 123.7), (62, 123.7)])
    m.prism(tier, BASE, 34.6, CLAY, cap=SIDE)
    for a, b in (((93, 96.5), (93, 116.4)), ((84.2, 123.7), (66, 123.7))):
        w = face(a, b)
        block(m, w, w.length/2, 33.9, w.length+.2, .7, 1.1, STONE, .1, back=True)
        block(m, w, w.length/2, 8.7, w.length-2, .5, .8, STONE, .2)
        for i in range(3):
            pier(m, w, 1.1+(w.length-2.2)*i/2, 36, 2.1, 1.3)
        for i in range(2):
            bay(m, w, w.length*(.27+.46*i), w.length/2-3.2,
                [(.3, 7.4), (10.4, 16.8), (28.7, 4.4)],
                71+i*5+sx*3+sy*7+int(w.length))
    for a, b in (((93, 116.4), (88.4, 116.4)), ((88.4, 116.4), (88.4, 120.4)),
                 ((88.4, 120.4), (84.2, 120.4)), ((84.2, 120.4), (84.2, 123.7))
                 ) if m.detail else ():
        w = face(a, b)
        block(m, w, w.length/2, 33.9, w.length+.2, .6, 1.1, STONE, .1, back=True)
    top = flip([(62, 91.5), (88.4, 91.5), (88.4, 111.6), (81.4, 111.6),
                (81.4, 118.8), (62, 118.8)])
    m.prism(top, 34.5, 44.3, PANEL, cap=SIDE)
    for a, b in zip(top, top[1:]+top[:1]) if m.detail else ():
        w = Wall(m, a, b)
        block(m, w, w.length/2, 44, w.length, .5, .8, PANEL, -.2, back=True)
    # Upper shoulder between the end roof and penthouse.
    pts = [(48, 30), (63.6, 30), (63.6, 55.7), (48, 58.2)]
    tints = [None, CLAY, SIDE, None]
    if sx < 0:
        pts, tints = [(-x, z) for x, z in pts[::-1]], [SIDE, CLAY, None, None]
    y0, y1 = sorted((92*sy, 124.5*sy))
    extrude(m, pts, y0, y1, tints)
    for i in range(4):
        y = (96.6+3.5*i)*sy
        x = 77-1.4*(i % 2)
        path = [(x*sx, y, 44), (x*sx, y, 45.6), ((x-1.3)*sx, y+.3*sy, 46.9),
                ((x-4.6)*sx, y+1.2*sy, 47.2), ((x-7.6)*sx, y+2.6*sy, 46.4)]
        if not m.detail:
            path = [path[0], path[2], path[4]]
        m.rail(path, 1.12, metal("80898c"), 8 if m.detail else 3)
        if m.detail:
            a, b = path[-2], path[-1]
            end = tuple(q+(q-p)*.05 for p, q in zip(a, b))
            m.beam(b, end, 1.2, DARK, 8, r2=.05)


def leaf_roof(m, y0, y1, eave, ridge, drop):
    """Gabled deck with a steel fascia and slightly raised dark borders."""
    x = 50.5
    extrude(m, [(-x, eave-drop), (x, eave-drop), (x, eave), (0, ridge), (-x, eave)],
            y0, y1, [NAVY, NAVY, DECK, DECK, NAVY], NAVY)

    def strip(a, b, c, d, lift=.25, tint=DARK):
        """Keep a painted band just above one slope between x=a..b, y=c..d."""
        def z(q): return ridge-(ridge-eave)*abs(q)/x+lift
        m.quad((a, c, z(a)), (b, c, z(b)), (b, d, z(b)), (a, d, z(a)), tint)
    for s in (-1, 1):
        a, b = sorted((0, s*x))
        for c in (y0, y1-1.7):
            strip(a, b, c, c+1.7)
        a, b = sorted((s*(x-1.7), s*x))
        strip(a, b, y0+1.7, y1-1.7)
        a, b = sorted((0, s*.8))
        strip(a, b, y0+1.7, y1-1.7)
        if y1-y0 > 100:
            for y in TRUSSES[1:-1]:
                a, b = sorted((s*.8, s*(x-1.7)))
                strip(a, b, y-1.6, y+1.6, tint="636d73")
        if m.detail:
            for k in range(1, 6):
                q = s*x*k/6
                strip(q-.22, q+.22, y0+1.7, y1-1.7, .42, "5f696f")


def build(m):
    # Pale clerestory below the movable roof.
    for s in (-1, 1):
        w = Wall(m, (49.4*s, -124*s), (49.4*s, 124*s))
        w.panel(124, 55, 185, 14, PALE, 0)
        for q in (15.75, 232.25):
            w.panel(q, 55, 31.5, 11, PALE, 0)
        if m.detail:
            for i in range(46):
                w.panel(3+5.38*i, 57.5, .22, 8, "a4adaf", .15)
    leaf_roof(m, -92.5, 92.5, 71.3, 83, 3.5)
    leaf_roof(m, -124.2, -92.5, 67.6, 78.5, 2.6)
    leaf_roof(m, 92.5, 124.2, 67.6, 78.5, 2.6)
    for s in (-1, 1):
        long_side(m, s)
        gable(m, s)
        for y in TRUSSES:
            truss(m, s, y)
        for t in (-1, 1):
            corner(m, s, t)
            # Lightning masts give the highest survey returns.
            m.beam((45.7*s, 93.6*t, 68), (45.7*s, 93.6*t, 90.1), .24, metal("a8b0b3"), 4)
            m.column(45.7*s, 93.6*t, 68, .7, 1.4, NAVY, 6)
