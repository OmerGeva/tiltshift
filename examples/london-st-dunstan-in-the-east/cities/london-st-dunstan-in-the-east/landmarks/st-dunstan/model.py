"""St Dunstan in the East: Wren's crowned steeple and the open walls of the lost nave.

The origin is the centre of the tower. +X runs east down the nave.
"""
from math import acos, cos, pi, sin, sqrt
import mapbox_earcut as earcut
import numpy as np
from art import (ashlar, brass, clay, glass, leaf, metal, pavers, rectangle,
                 setts, shingle, warm)

PLACE = dict(
    name="St Dunstan in the East", at=[-0.0827266, 51.5097182], angle=-12,
    group="attraction", view=[11, 0, 17, 18.55, 60, 38], detail=62,
    replace=[[[-4.3, -4.3], [3.1, -4.3], [3.1, -10.6], [32.9, -10.6],
              [32.9, 10.6], [-4.0, 10.6]]],
    lot=dict(ground=[[-4.6, -4.7], [3, -11.6], [27.6, -11.6], [33.85, -10.7], [33.85, 10.9],
                     [33.1, 15.6], [26.7, 15.6], [-4.6, 11.4]], surface="plaza"),
)

STONE = ashlar("e6dfce")
PALE = ashlar("f2ecdd")
WORN = ashlar("b9b3a3")
RENDER = ashlar("a9a998")      # the plastered inner faces, green with damp
SHADE = "4d4c48"
LOUVRE = "77736a"
PANE = glass("33414c")
LEAD = metal("7d8586")
GOLD = brass("d2a544")
IVY = leaf("4f7438")
IVY2 = leaf("678a43")
OAK = "4a3a2e"

EAST = 32.9         # outer face of the east wall
SIDE = 10.6         # outer faces of the aisle walls
WALL = 10.0         # aisle parapet
BAY = (EAST-3.6)/5
CORNICE = 32.5


def gothic(s, z, w, h, n):
    """Pointed opening, counterclockwise from the left end of its sill."""
    r = w*.86
    rise = sqrt(r*r-(r-w/2)**2)
    spring = z+h-rise
    end = acos((r-w/2)/r)
    right = [(s+w/2-r+r*cos(end*i/n), spring+r*sin(end*i/n)) for i in range(n+1)]
    return [(s-w/2, z), (s+w/2, z)]+right+[(2*s-x, y) for x, y in right[-2::-1]]


def pierced(m, wall, z0, z1, holes, thick, tint, inner=None, top=None, ends=True):
    """A real wall with real openings: two faces, reveals, coping and ends."""
    n = wall.length
    ring = [(0, z0), (n, z0), (n, z1), (0, z1)]
    pts = ring+[p for h in holes for p in h]
    cuts = np.cumsum([4]+[len(h) for h in holes], dtype=np.uint32)
    for tri in earcut.triangulate_float64(np.array(pts, dtype=float), cuts).reshape(-1, 3):
        a, b, c = (pts[i] for i in tri)
        if (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0]) < 0:
            b, c = c, b
        m.tri(wall.pt(*a), wall.pt(*b), wall.pt(*c), tint)
        if inner:
            m.tri(wall.pt(*a, -thick), wall.pt(*c, -thick), wall.pt(*b, -thick), inner)
    for h in holes:
        for p, q in zip(h, h[1:]+h[:1]):
            m.quad(wall.pt(*p), wall.pt(*q), wall.pt(*q, -thick), wall.pt(*p, -thick), PALE)
    if top:
        m.quad(wall.pt(0, z1), wall.pt(n, z1), wall.pt(n, z1, -thick), wall.pt(0, z1, -thick), top)
    if ends and inner:
        m.quad(wall.pt(0, z0, -thick), wall.pt(0, z0), wall.pt(0, z1), wall.pt(0, z1, -thick), tint)
        m.quad(wall.pt(n, z0), wall.pt(n, z0, -thick), wall.pt(n, z1, -thick), wall.pt(n, z1), tint)


def tracery(m, wall, s, z, w, h, out, tint=PALE, r=.085):
    """Three lights, with small pointed heads and bars above."""
    rise = w*.68
    spring = z+h-rise
    for t in (-w/6, w/6):
        m.beam(wall.pt(s+t, z, out), wall.pt(s+t, z+h-rise*.2, out), r, tint, 4 if m.detail else 3)
    if m.detail:
        for t in (-w/3, 0, w/3):
            for d in (-w/6, w/6):
                m.beam(wall.pt(s+t+d, spring, out), wall.pt(s+t, spring+w*.24, out), r*.8, tint, 3)
        m.beam(wall.pt(s, spring+w*.24, out), wall.pt(s, z+h, out), r*.75, tint, 3)


def hood(m, wall, s, z, w, h, out=.06, r=.11, tint=PALE):
    """Drip mould over the arch only."""
    head = gothic(s, z, w, h, 4)[2:]
    for a, b in zip(head, head[1:]):
        m.beam(wall.pt(*a, out), wall.pt(*b, out), r, tint, 4)


def octagon(m, x, y, z, r, h, tint, upper=None, cap=False):
    m.column(x, y, z, r, h, tint, 8, upper, cap, pi/8)


def tower(m):
    fine = m.detail
    b = 3.5
    ring = rectangle(0, 0, 2*b, 2*b)
    faces = m.walls(ring)       # south, east, north, west
    # Three stages, each with a panelled base above its string course.
    for i, f in enumerate(faces):
        s = f.length/2
        door = i in (0, 3)
        low = [gothic(s, .25, 2.3, 6.1, 4)] if door else []
        mid = [gothic(s, 11.7, 2.2, 6.0, 4)] if i != 2 else []
        bell = [gothic(s, 22.7, 2.9, 7.8, 5)]
        if fine:
            pierced(m, f, 0, 9.0, low, .55, STONE)
            pierced(m, f, 9.0, 19.0, mid, .45, STONE)
            pierced(m, f, 19.0, CORNICE, bell, .6, STONE)
        else:
            f.panel(s, 0, 2*b, CORNICE, STONE, 0)
        d = -.5 if fine else .06
        if door:
            if fine:
                f.panel(s, .2, 2.3, 3.7, OAK, -.5)
                f.panel(s, 3.9, 2.3, 2.5, PANE, -.52)
                f.box(s, 3.75, 2.3, .2, .24, PALE, -.42)
                tracery(m, f, s, 3.9, 2.1, 2.3, -.42, r=.06)
                hood(m, f, s, .25, 2.75, 6.55, .1, .17)
                m.beam(f.pt(s, 6.8, .1), f.pt(s, 8.1, .12), .22, PALE, 4, .05)
                f.box(s, 7.75, .5, .4, .2, PALE, .12)
            else:
                f.arch(s, .2, 2.3, 6.1, SHADE, d, 3)
        if mid:
            if fine:
                f.panel(s, 11.6, 2.3, 6.2, PANE, -.44)
                tracery(m, f, s, 11.7, 2.2, 6, -.34)
                hood(m, f, s, 11.7, 2.4, 6.2)
            else:
                f.arch(s, 11.7, 2.2, 6, PANE, d, 3)
        # Belfry louvres stay behind the mullions.
        if fine:
            f.panel(s, 22.6, 3, 8, SHADE, -.59)
            for k in range(9):
                f.box(s, 23.0+k*.68, 2.86, .2, .13, LOUVRE, -.46)
            tracery(m, f, s, 22.7, 2.9, 7.8, -.27, r=.1)
            hood(m, f, s, 22.7, 3.15, 8.05, r=.14)
        else:
            f.arch(s, 22.7, 2.9, 7.8, SHADE, d, 4)
            for t in (-.48, .48):
                f.panel(s+t, 22.7, .17, 6.6, PALE, .11)
        # Dials face north and south. The other two sides carry a carved panel.
        if i in (0, 2):
            f.panel(s, 19.5, 2.05, 2.05, "3d4148", .07)
            c = 20.52
            n = 16 if fine else 8
            for k in range(n):
                p, q = 2*pi*k/n, 2*pi*(k+1)/n
                m.quad(f.pt(s+.72*sin(p), c+.72*cos(p), .12), f.pt(s+.72*sin(q), c+.72*cos(q), .12),
                       f.pt(s+.92*sin(q), c+.92*cos(q), .12), f.pt(s+.92*sin(p), c+.92*cos(p), .12), GOLD)
            if fine:
                for a, r in ((5.25, .5), (.95, .76)):
                    m.beam(f.pt(s, c, .16), f.pt(s+r*sin(a), c+r*cos(a), .16), .045, GOLD, 3)
        elif fine:
            f.panel(s, 19.5, 2.05, 2.05, WORN, .05)
            for a in range(4):
                p = a*pi/2
                m.ellipsoid(*f.pt(s+.36*cos(p), 20.52+.36*sin(p), .06), .28, .1, .28, SHADE, 6, 4, f.angle)
        if fine:
            f.panel(s, 9.55, 2.9, 1.15, PALE, .05)
    # Lead-covered string courses wrap the corner buttresses too.
    for z, w, h in ((8.85, .34, .32), (10.95, .26, .24), (18.85, .34, .32), (22.0, .26, .24), (CORNICE-.12, .5, .46)):
        if fine or z in (8.85, 18.85, CORNICE-.12):
            m.box(0, 0, z, 2*b+w, 2*b+w, h*.62, PALE, top=False)
            m.box(0, 0, z+h*.62, 2*b+w, 2*b+w, h*.38, LEAD)
    for x in (-3.28, 3.28):
        for y in (-3.28, 3.28):
            for z, r, h in ((0, 1.24, 9), (9, 1.14, 10), (19, 1.0, CORNICE-19)):
                octagon(m, x, y, z, r, h, STONE)
            if fine:
                octagon(m, x, y, 0, 1.38, .8, WORN, cap=WORN)
            for z, r in ((8.85, 1.4), (18.85, 1.29), (CORNICE-.12, 1.24)):
                octagon(m, x, y, z, r, .44, LEAD if not fine else PALE, cap=LEAD)
            # Pinnacle, gabled collar and slender obelisk.
            octagon(m, x, y, CORNICE, .92, 4.4, STONE)
            octagon(m, x, y, 34.9, 1.07, .26, LEAD, cap=LEAD)
            octagon(m, x, y, 36.75, 1.03, .3, PALE, cap=PALE)
            octagon(m, x, y, 37.05, .72, 4.35, PALE, .1)
            m.column(x, y, 41.3, .25, .42, WORN, 6, .2, WORN)
            m.box(x, y, 41.7, .1, .1, .62, WORN)
            if fine:
                m.box(x, y, 41.96, .4, .1, .1, WORN)
                for k in range(8):
                    a = k*pi/4
                    u, v = x+.92*cos(a), y+.92*sin(a)
                    m.column(u, v, 36.8, .17, .95, PALE, 4, 0)
    # Battlements, with a small pedestal and pinnacle at the middle of each side.
    m.cap(ring, CORNICE+.4, LEAD)
    for f in faces:
        s = f.length/2
        f.box(s, CORNICE+.3, 5.0, .32, .82, STONE, -.1)
        for t in (-1.45, 1.45):
            f.box(s+t, CORNICE+1.12, .72, .32, .6, PALE, -.1)
        x, y = f.xy(s, 0)
        f.box(s, CORNICE+.2, .62, .62, 2.0, PALE, 0)
        m.column(x, y, CORNICE+2.2, .42, 2.5, PALE, 4, .05, phase=pi/4+f.angle)
        if fine:
            m.column(x, y, CORNICE-1.15, .08, 1.0, WORN, 6, .42)


def crown(m):
    """Four curved ribs meet under the open lantern and needle spire."""
    fine = m.detail
    outer = [(4.25, 35.3), (3.98, 36.7), (3.45, 38.1), (2.7, 39.4), (1.85, 40.45), (1.25, 41.1)]
    inner = [(3.55, 33.9), (3.2, 35.8), (2.62, 37.35), (1.85, 38.55), (.95, 39.35), (0, 39.65)]
    if not fine:
        outer, inner = outer[::2]+outer[-1:], inner[::2]+inner[-1:]
    for q in range(4):
        a = pi/4+q*pi/2
        c, s = cos(a), sin(a)

        def at(p, side):
            return (p[0]*c-side*s, p[0]*s+side*c, p[1])
        w = .43
        for o0, o1, i0, i1 in zip(outer, outer[1:], inner, inner[1:]):
            m.quad(at(o0, -w), at(o0, w), at(o1, w), at(o1, -w), PALE)
            m.quad(at(i0, w), at(i0, -w), at(i1, -w), at(i1, w), WORN)
            m.quad(at(i0, -w), at(o0, -w), at(o1, -w), at(i1, -w), STONE)
            m.quad(at(o0, w), at(i0, w), at(i1, w), at(o1, w), STONE)
    octagon(m, 0, 0, 39.7, 1.3, 1.2, STONE, 1.6)
    octagon(m, 0, 0, 40.9, 1.82, .26, LEAD, cap=LEAD)
    # Lantern. Dark slots sit between stepped corner piers.
    octagon(m, 0, 0, 41.16, 1.0, 3.7, SHADE, .74)
    for k in range(8):
        a = k*pi/4+pi/8
        c, s = cos(a), sin(a)
        for j, (z, r, h) in enumerate(((41.16, 1.28, 1.35), (42.5, 1.08, 1.25), (43.75, .88, 1.2))):
            if fine:
                m.box(r*c, r*s, z, .56, .34, h, PALE if j % 2 else STONE, a, bottom=False)
            elif j == 0:
                m.beam((1.3*c, 1.3*s, 41.16), (.82*c, .82*s, 44.9), .27, STONE, 3)
    if fine:
        for k in range(4):
            a = k*pi/2
            m.ellipsoid(1.5*cos(a), 1.5*sin(a), 40.25, .2, .5, .42, WORN, 6, 4, a)
    octagon(m, 0, 0, 44.7, 1.04, .22, PALE, cap=PALE)
    octagon(m, 0, 0, 44.92, .9, 7.7, PALE, .15)
    m.column(0, 0, 52.55, .33, .22, WORN, 8, cap=WORN)
    m.ellipsoid(0, 0, 53.08, .33, .33, .33, GOLD, 8, 6)
    m.beam((0, 0, 53.3), (0, 0, 55), .06, GOLD, 4)
    m.box(.5, 0, 54.35, .9, .06, .42, GOLD)
    m.box(-.3, 0, 54.5, .5, .06, .12, GOLD)


def buttress(m, wall, s, top=8.6):
    wall.box(s, 0, .85, 1.0, 4.4, STONE, .48)
    wall.box(s, 4.4, .75, .62, top-4.4, STONE, .29)
    if m.detail:
        # Weathered stone slopes on both offsets.
        for z, d0, d1, w in ((4.4, .98, .58, .85), (top, .6, 0, .75)):
            a, b = wall.pt(s-w/2, z, d0), wall.pt(s+w/2, z, d0)
            c, d = wall.pt(s+w/2, z+.75, d1), wall.pt(s-w/2, z+.75, d1)
            m.quad(a, b, c, d, WORN)
            m.tri(a, d, wall.pt(s-w/2, z, d1), WORN)
            m.tri(b, wall.pt(s+w/2, z, d1), c, WORN)


def nave(m):
    fine = m.detail
    n = 4 if fine else 2
    south = m.wall((3.6, -SIDE), (EAST, -SIDE))
    north = m.wall((EAST, SIDE), (3.6, SIDE))
    for wall, west in ((south, 0), (north, 4)):
        spots = [BAY*(i+.5) for i in range(5)]
        holes = []
        for i, s in enumerate(spots):
            door = i == west or (wall is north and i == 0)
            holes.append(gothic(s, .02, 2.0, 4.5, n) if door else gothic(s, 2.65, 2.75, 5.5, n))
        pierced(m, wall, 0, WALL, holes, .92, STONE, RENDER, WORN)
        for i, s in enumerate(spots):
            if i == west or (wall is north and i == 0):
                if fine:
                    hood(m, wall, s, .02, 2.2, 4.7)
                continue
            tracery(m, wall, s, 2.65, 2.75, 5.5, -.42, r=.11)
            if fine:
                hood(m, wall, s, 2.65, 3.0, 5.75, r=.13)
                wall.box(s, 2.42, 3.1, .3, .22, WORN, .1)
        for i in range(1, 5):
            if not (wall is north and i == 1):
                buttress(m, wall, BAY*i)
        wall.box(wall.length/2, 8.95, wall.length, .22, .26, PALE, .08)
    # Free ends: the west front of the south aisle, and broken returns at the east.
    west = m.wall((3.6, -4.2), (3.6, -SIDE))
    pierced(m, west, 0, WALL, [gothic(3.2, 2.0, 2.8, 5.9, n)], .92, STONE, RENDER, WORN)
    tracery(m, west, 3.2, 2, 2.8, 5.9, -.42, r=.11)
    for y0, y1 in ((-SIDE, -5.6), (5.6, SIDE)):
        m.box(EAST-.46, (y0+y1)/2, 0, .92, y1-y0, WALL, RENDER, top=WORN)
        s = -1 if y0 < 0 else 1
        # Torn masonry steps down beside the vanished chancel arch.
        for k, h in enumerate((7.6, 5.4)):
            m.box(EAST-.5, s*(5.3-.55*k), 0, .84, .6, h, WORN)
        m.box(EAST+.42, s*(SIDE-.55), 0, .9, .85, 8.4, STONE, top=WORN)
    # Lower garden wall and its gate stand on the line of the east front.
    for y in (-2.95, 2.95):
        m.box(EAST-.4, y, 0, .5, 3.7, 3.4, RENDER, top=WORN)
    if fine:
        for k in range(9):
            m.box(EAST-.4, -1+k*.25, .08, .05, .05, 2.6, SHADE)
        m.box(EAST-.4, 0, 2.6, .07, 2.2, .1, SHADE)


def porch(m):
    """Roofless stone porch on the easternmost north bay."""
    x0, x1, y0, y1, h = 27.15, 32.55, SIDE, 14.7, 6.2
    n = 4 if m.detail else 2
    east = m.wall((x1, y0), (x1, y1))
    north = m.wall((x1, y1), (x0, y1))
    west = m.wall((x0, y1), (x0, y0))
    for w, hole in ((east, gothic(east.length/2, .02, 2.0, 4.2, n)),
                    (north, gothic(north.length/2, 1.5, 1.35, 3.2, n)),
                    (west, gothic(west.length/2, 1.5, 1.35, 3.2, n))):
        pierced(m, w, 0, h, [hole], .55, STONE, WORN, WORN, ends=False)
        w.box(w.length/2, 5.2, w.length+.2, .2, .24, PALE, .07)
        if w is not east and m.detail:
            m.beam(w.pt(w.length/2, 1.5, -.25), w.pt(w.length/2, 4.4, -.25), .07, PALE, 4)
            hood(m, w, w.length/2, 1.5, 1.5, 3.35)
    for x in (x0, x1):
        m.box(x, y1+.3, 0, .7, .75, 4.6, STONE, top=WORN)


def pane(m, wall, s, z, w, h, lit=False):
    """Square-headed mullioned window. The lit rooms match at both levels."""
    if m.detail:
        wall.box(s, z-.12, w+.3, .16, h+.24, PALE, .02)
    wall.panel(s, z, w, h, warm("a89c82") if lit else PANE, .13)
    if m.detail:
        wall.box(s, z, .1, .12, h, PALE, .14)
        wall.box(s, z+h*.62, w, .12, .09, PALE, .14)


def house(m):
    """The compact range north of the tower, in line with the north aisle."""
    fine = m.detail
    x0, x1, y0, y1, top = -3.45, 3.6, 3.5, SIDE, WALL
    m.prism([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], 0, top-.55, STONE, LEAD)
    west, north = m.wall((x0, y1), (x0, y0)), m.wall((x1, y1), (x0, y1))
    for a, b in (((x0, y1), (x0, y0)), ((x1, y1), (x0, y1)), ((x1, y0), (x1, y1))):
        w = m.wall(a, b)
        w.box(w.length/2, top-.9, w.length, .2, .26, WORN, .08)
        w.box(w.length/2, top-.55, w.length, .3, .55, PALE, -.15)
    for i, (s, z, lit) in enumerate(((1.95, 5.9, False), (4.55, 5.9, True), (4.55, 1.7, False))):
        pane(m, west, s, z, 1.0 if i == 0 else 1.45, 1.85, lit)
    west.panel(1.95, .1, 1.0, 2.35, OAK, .06)
    # Blind aisle window with glazing low in its lights.
    if fine:
        north.arch(3.5, 2.65, 2.75, 5.5, SHADE, .05, 6)
        tracery(m, north, 3.5, 2.65, 2.75, 5.5, .1, r=.1)
        hood(m, north, 3.5, 2.65, 3.0, 5.75, r=.13)
    else:
        north.arch(3.5, 2.65, 2.75, 5.5, SHADE, .06, 3)
    buttress(m, north, north.length-.45, 7.3)
    buttress(m, west, .45, 7.3)
    # Clay-tiled hip with two lead dormers toward Idol Lane.
    eave = [(x0+.8, y0), (x1-.4, y0), (x1-.4, y1-.7), (x0+.8, y1-.7)]
    ridge = [(-.2, y0), (.5, y0), (.5, y1-2.9), (-.2, y1-2.9)]
    m.prism(eave, top-.5, top+2.5, shingle("9a5a45"), roof=ridge)
    for y, lit in ((5.3, False), (8.0, False)):
        m.box(-1.95, y, top-.4, 1.7, 1.75, 1.75, "555b61", top=LEAD)
        f = m.wall((-2.8, y+.88), (-2.8, y-.88))
        f.panel(.88, top+.2, 1.35, .95, PANE, .04)
        if fine:
            f.box(.88, top+.2, .09, .08, .95, PALE, .05)
            m.box(-1.95, y, top+1.35, 1.95, 1.98, .12, LEAD)


def creeper(m):
    """Ragged growth along the copings, hanging unevenly down both faces."""
    fine = m.detail

    def noise(i, k):
        return ((i*37+k*53+i*i*11) % 29)/29
    south = m.wall((3.6, -SIDE), (EAST, -SIDE))
    north = m.wall((EAST, SIDE), (3.6, SIDE))
    for k, (wall, s0, s1) in enumerate(((south, 7.2, 27.9), (north, 5.6, 22.6))):
        n = 13 if fine else 6
        step = (s1-s0)/n
        for i in range(n):
            s = s0+step*(i+.5+.55*(noise(i, k+1)-.5))
            size = .62+.62*noise(i, k+3)
            m.ellipsoid(*wall.pt(s, WALL-.06, -.46), step*(.72+.4*noise(i, k+7)), .78+.3*noise(i, k), .62*size,
                        IVY if noise(i, k+9) < .62 else IVY2, 7 if fine else 5, 4 if fine else 3, wall.angle)
            for out, sign in ((.16, 1), (-1.06, -1)):
                if not fine and (i % 2 or sign < 0):
                    continue
                t = s+step*.8*(noise(i, k+12+sign)-.5)
                # Long strands stay on the piers, short ones cross the arches.
                pier = abs((t % BAY)-BAY/2) > 1.5
                drop = 2.4+3.6*noise(i, k+5+sign) if pier else 1.1+.8*noise(i, k+5)
                m.ellipsoid(*wall.pt(t, WALL+.1-drop*.46, out), step*(.46+.3*size), .2, drop*.55,
                            IVY2 if noise(i, k+15+sign) > .68 else IVY, 7 if fine else 5, 4 if fine else 3, wall.angle)
    # Fuller leaf mass on the porch parapet and the east garden wall.
    for x, y, z, a, b, c in ((27.4, 12.8, 6.2, .75, 1.9, .65), (29.6, 14.5, 6.15, 1.9, .7, .55),
                             (EAST-.4, 3.3, 3.3, .7, 1.7, .6), (31.9, -8.9, 9.6, .7, 1.2, 1.3)):
        m.ellipsoid(x, y, z, a, b, c, IVY, 7 if fine else 5, 4 if fine else 3)


def bench(m, x, y, angle):
    ring = rectangle(x, y, 1.7, .5, angle)
    m.prism(ring, .8, .88, "8d6c4d")
    c, s = cos(angle), sin(angle)
    m.box(x-.25*s, y+.25*c, .93, 1.7, .07, .42, "8d6c4d", angle)
    for t in (-.72, .72):
        m.box(x+t*c, y+t*s, .4, .1, .48, .4, "6d533c", angle)


def garden(m):
    """Lawn, paving and a plain low basin inside the shell of the church.

    The floor is raised a step so the live map keeps it solid between the walls.
    """
    fine = m.detail
    floor = [(3.62, -9.66), (EAST-.94, -9.66), (EAST-.94, 9.66), (3.62, 9.66)]
    m.cap(floor, .36, pavers("aaa394"))
    green = "6f8c4b"
    for x0, y0, x1, y1 in ((9.1, 5.4, 26.7, 9.3), (9.1, -9.3, 30.2, -5.4), (5.4, -3.5, 11.3, 3.5), (24.6, -3.5, 29.2, 3.5)):
        m.cap([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], .4, green)
    n = 28 if fine else 12
    m.column(18, 0, .36, 4.7, .07, setts("8f8a80"), n)
    m.lathe(18, 0, [(1.75, .43), (1.75, .58), (1.45, .58), (1.45, .45)], WORN, 20 if fine else 10)
    m.column(18, 0, .43, 1.05, .4, clay("93532f"), 20 if fine else 8, 1.24, cap=clay("a8643b"))
    if fine:
        m.column(18, 0, .83, .26, .06, PALE, 10)
        for k in range(8):
            if k % 4:
                a = k*pi/4
                bench(m, 18+4.0*cos(a), 4.0*sin(a), a-pi/2)
        for x, y, r in ((6.4, 8.7, .8), (12, -8.9, .75), (17.6, -8.9, .9), (23.4, -8.8, .8), (29.9, -8.6, .95),
                        (14.8, 8.9, .75), (20.4, 8.9, .85), (30.7, 7.6, .9)):
            m.ellipsoid(x, y, .7, r*1.35, r*.8, r*.75, IVY2 if r > .8 else IVY, 7, 4)
    for x, y, h, kind in ((10.2, 1.8, 8.6, "cherry"), (25.9, -1.9, 9.3, "maple"), (26.9, 6.8, 7.7, "cherry"),
                          (11.1, -6.7, 7.4, "maple"), (29.7, -7.3, 5.2, "palm")):
        m.tree(x, y, .38, h, kind)


def build(m):
    tower(m)
    crown(m)
    nave(m)
    porch(m)
    house(m)
    creeper(m)
    garden(m)
    # Soft pools at the doors, basin and belfry. The ruin itself stays dark.
    for x, y, z, r in ((0, -4.7, 1.2, 6), (-4.7, 0, 1.2, 6), (18, 0, .7, 6.5), (4.8, 0, 2, 7),
                       (0, -4.8, 24, 7), (4.8, 0, 24, 7), (0, 4.8, 24, 7), (-4.8, 0, 24, 7), (0, 0, 36, 6)):
        m.light(x, y, z, r, "ffd49a")
