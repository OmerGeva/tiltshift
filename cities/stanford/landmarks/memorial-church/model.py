"""Memorial Church on the Main Quad. North (+y) is the quad front.

The origin is the centre of the crossing. Roof forms follow USGS lidar.
Openings and trim are eye estimates. The mosaic fields stay blank.
"""
from math import atan2, cos, hypot, pi, sin
import numpy as np
import mapbox_earcut as earcut
from art import (ashlar, ceramic, circle, edges, glass, metal, rectangle,
                 shingle, window)

PLACE = dict(name="Memorial Church", group="attraction", order=1,
             at=[-122.17047049, 37.42682640], angle=-12.63,
             view=[0, 10, 9, 19.1, 58, 212], detail=70, replace=[])

STONE = ashlar("dfc08c")
SMOOTH = "e9d1a4"
CARVED = "d6b47c"
SHADOW = "8d7350"
TILE = shingle("c4694a")
RIDGE = "b0573c"
RIB = "bb6044"
EAVE = "5d4438"
GOLD = ceramic("e8c67e")
OLIVE = ceramic("dcc184")
STAINED = glass("33455c")
AMBER = window("33455c")   # same pane by day, occupied at night
DOOR = "463a33"

AISLE = 28.2      # the lean-to stops against the turret
SLOPE = .743      # nave, transepts and chancel
RIDGE_Z = 20.9
EAVE_R = 8.95
EAVE_Z = 14.25
WALL_R = 8.1


def strip(m, a, b, paint):
    """Join two equal-length 3D paths. Faces look to the right of a, b above."""
    for p, q, r, s in zip(a, a[1:], b[1:], b):
        m.quad(p, q, r, s, paint)


def upright(m, outline, holes, y, paint):
    """A flat wall facing +y, with real openings. Points are x, z."""
    pts = outline+[p for h in holes for p in h]
    ends = np.cumsum([len(outline)]+[len(h) for h in holes], dtype=np.uint32)
    for i, j, k in earcut.triangulate_float64(np.array(pts, dtype=float), ends).reshape(-1, 3):
        a, b, c = (pts[n] for n in (i, j, k))
        if (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0]) > 0:
            b, c = c, b
        m.tri(*[(p[0], y, p[1]) for p in (a, b, c)], paint)


def arc(w, s, z, r, out, n):
    return [w.pt(s-r*cos(pi*i/n), z+r*sin(pi*i/n), out) for i in range(n+1)]


def band(w, s, z, r1, r2, out, paint, n=12, back=0):
    """Raised half ring, with its outer edge."""
    strip(w.model, arc(w, s, z, r2, out, n)[::-1], arc(w, s, z, r1, out, n)[::-1], paint)
    if w.model.detail:
        strip(w.model, arc(w, s, z, r2, back, n)[::-1], arc(w, s, z, r2, out, n)[::-1], paint)


def arched(w, s, z, width, h, paint, ring=.42, out=.09, columns=False):
    """Arched stained-glass window with a stone voussoir ring."""
    d = w.model.detail
    n = (10 if width > 1.3 else 7) if d else 3
    w.arch(s, z, width, h, paint, out, n)
    if not d:
        return
    spring = z+h-width/2
    band(w, s, spring, width/2, width/2+ring, out+.11, SMOOTH, n)
    w.box(s, z-.24, width+.7, .34, .24, SMOOTH, .15)
    w.panel(s, spring-.05, width, .1, SHADOW, out+.03)
    if width > 1.3:
        w.panel(s, z, .09, h-.06, SHADOW, out+.04)
    if columns:
        for side in (-1, 1):
            w.box(s+side*(width/2+.18), z, .26, .26, spring-z, SMOOTH, .15)
            w.box(s+side*(width/2+.18), spring-.2, .4, .36, .26, CARVED, .18)


def turn(quarter):
    c, s = [(1, 0), (0, 1), (-1, 0), (0, -1)][quarter]
    return lambda u, v: (u*c-v*s, u*s+v*c)


def apse(m, quarter, apex, lower, upper=()):
    """A barrel of masonry from the crossing, ending in a half round."""
    at = turn(quarter)
    n = 24 if m.detail else 10

    def ring(r, start=8):
        end = [(apex+r*sin(pi*i/n), -r*cos(pi*i/n)) for i in range(n+1)]
        return [at(start, -r)]+[at(*p) for p in end]+[at(start, r)]

    body, lip = ring(WALL_R), ring(EAVE_R)
    path = lambda pts, z: [(*p, z) for p in pts]
    strip(m, path(body, -.6), path(body, EAVE_Z-.3), STONE)
    strip(m, path(lip, EAVE_Z-.38), path(lip, EAVE_Z), EAVE)
    strip(m, path(body, EAVE_Z-.38), path(lip, EAVE_Z-.38), EAVE)
    top = (*at(apex, 0), RIDGE_Z)
    inner = (*at(8, 0), RIDGE_Z)
    eaves = path(lip, EAVE_Z)
    m.quad(eaves[0], eaves[1], top, inner, TILE)
    m.quad(eaves[-2], eaves[-1], inner, top, TILE)
    for a, b in zip(eaves[1:-2], eaves[2:-1]):
        m.tri(a, b, top, TILE)
    if m.detail:
        # Fine ribs suggest the rolled terracotta tile.
        for a in eaves[1:-1:2]:
            m.beam((a[0], a[1], a[2]+.02), (*top[:2], top[2]+.02), .05, RIB, 3, .02)
        run = apex-8
        for sign in (-1, 1):
            for k in range(1, int(run/1.9)+1):
                u = apex-k*1.9
                m.beam((*at(u, sign*EAVE_R), EAVE_Z+.03), (*at(u, 0), RIDGE_Z+.03), .045, RIB, 3)
        m.beam(inner, top, .16, RIDGE, 5)
        m.column(*top[:2], RIDGE_Z-.1, .28, .55, RIDGE, 8, .06)
        for z in ((9.75,) if upper else (7.7,)):
            belt = ring(WALL_R+.09)
            strip(m, path(belt, z), path(belt, z+.22), SMOOTH)
            strip(m, path(belt, z+.22), path(body, z+.22), SMOOTH)
        plinth = ring(WALL_R+.16)
        strip(m, path(plinth, -.6), path(plinth, .9), STONE)
        strip(m, path(plinth, .9), path(body, .9), SMOOTH)
        for sign in (-1, 1):
            m.beam((*at(apex-.7, sign*(WALL_R+.16)), 0), (*at(apex-.7, sign*(WALL_R+.16)), EAVE_Z-.4),
                   .09, EAVE, 5)

    def tangent(degrees):
        a = degrees*pi/180
        c, s = cos(a), sin(a)
        p = lambda k: at(apex+WALL_R*c-k*s, WALL_R*s+k*c)
        return m.wall(p(-1.9), p(1.9))

    for deg, width, z, h, paint in lower:
        w = tangent(deg)
        arched(w, 1.9, z, width, h, paint, .55, .12, columns=True)
    for deg, paint in upper:
        w = tangent(deg)
        for s in (-.72, .72):
            w.panel(1.9+s, 10.55, 1.02, 2.1, paint if s < 0 else STAINED, .14)
        if m.detail:
            for s in (-1.42, 0, 1.42):
                w.box(1.9+s, 10.5, .27, .27, 2.1, SMOOTH, .16)
                w.box(1.9+s, 12.44, .42, .36, .24, CARVED, .18)
            w.box(1.9, 12.68, 3.35, .3, .26, SMOOTH, .16)
            w.box(1.9, 10.28, 3.35, .34, .22, SMOOTH, .16)


def crossing(m):
    r, eave = 8.35, 9.4
    body = rectangle(0, 0, 2*r, 2*r)
    m.prism(body, 14, 21.8, STONE, cap=False)
    lip = rectangle(0, 0, 2*eave, 2*eave)
    m.sides(body, 21.75, lip, 21.8, EAVE)
    m.sides(lip, 21.8, lip, 22.15, EAVE)
    curb = rectangle(0, 0, 6.9, 6.9)
    m.sides(lip, 22.15, curb, 25.36, TILE)
    m.sides(curb, 25.3, curb, 26.0, metal("7d7f7c"))
    crown = rectangle(0, 0, 7.3, 7.3)
    m.sides(curb, 26.0, crown, 26.02, EAVE)
    for a, b in edges(crown):
        m.tri((*a, 26.02), (*b, 26.02), (0, 0, 28.0), glass("9aa7ab"))
    if not m.detail:
        return
    for (x, y), (u, v) in zip(crown, curb):
        m.beam((x, y, 26.04), (0, 0, 28.02), .07, metal("6d706e"), 4)
    for a, b in edges(crown):
        m.beam((*a, 26.04), (*b, 26.04), .08, metal("6d706e"), 4)
    for q in range(4):
        at = turn(q)
        for v in (-2.4, -1.2, 0, 1.2, 2.4):
            # A glazing bar rises from the curb and stops at the hip.
            m.beam((*at(3.65, v), 26.05), (*at(abs(v), v), 28.02-abs(v)*.541), .035, metal("6d706e"), 3)
    m.column(0, 0, 27.95, .16, .45, metal("6d706e"), 8, .05)
    for a, b in zip(lip, curb):
        m.beam((*a, 22.17), (*b, 25.38), .13, RIDGE, 5)
    for q in range(4):
        at = turn(q)
        for i in range(-4, 5):
            v = i*1.95
            k = max(abs(v), 3.45)
            m.beam((*at(eave, v), 22.18), (*at(k, v), 22.18+(eave-k)*3.21/5.95), .045, RIB, 3)
    for w in m.walls(body):
        for s in (.8, w.length-.8):
            w.box(s, 14, 1.6, .34, 7.76, STONE, .15)
        w.box(w.length/2, 21.3, w.length, .24, .42, SMOOTH, .1)
        for s in (2.9, w.length-2.9):
            w.panel(s, 18.5, .62, 1.4, glass("37414c"), .06)
            w.box(s, 18.28, .9, .22, .2, SMOOTH, .1)


def corner(m, sx, sy):
    """The four flat-topped stair blocks between the arms."""
    x, y = sx*11.0, sy*11.0
    body = rectangle(x, y, 6.2, 6.0)
    m.prism(body, -.6, 14.0, STONE, cap="c5b390")
    # Only the two exposed sides carry a parapet.
    m.box(sx*13.82, y, 14, .56, 6, .68, STONE, top=SMOOTH, bottom=False)
    m.box(sx*10.72, sy*13.72, 14, 5.64, .56, .68, STONE, top=SMOOTH, bottom=False)
    # Weathered buttress on the outer corner.
    px, py = sx*13.75, sy*13.65
    m.box(px, py, -.6, 1.5, 1.5, 15.45, STONE, top=SMOOTH)
    for w in m.walls(body):
        mx, my = w.xy(w.length/2, .1)
        if abs(mx) < 13.9 and abs(my) < 13.8:
            continue
        mid = w.length/2-(.35 if (abs(mx) > 13.9) == (sx*sy > 0) else -.35)
        if sy > 0 and abs(my) > 13.8:
            continue         # the aisle roof meets this face
        z, h = (8.0, 3.2) if sy > 0 else (6.4, 4.0)
        arched(w, mid, z, 1.7, h, STAINED, .5, columns=True)
        if m.detail:
            w.box(w.length/2, 13.55, w.length, .22, .3, SMOOTH, .06)
            w.box(w.length/2, -.6, w.length, .3, 1.5, STONE, .1)
    if m.detail:
        for z in (5.5, 9.6, 13.55):
            m.box(px, py, z, 1.68, 1.68, .24, SMOOTH)
        m.box(px, py, -.6, 1.9, 1.9, 2.0, STONE)


def lobby(m, x, y, apex, r, eave, windows):
    """Small conical-roofed rounds tucked into the corners."""
    n = 20 if m.detail else 8
    m.column(x, y, -.6, r-.5, eave+.5, STONE, n, cap=False)
    m.lathe(x, y, [(r-.5, eave-.2), (r, eave-.18), (r, eave)], EAVE, n)
    m.column(x, y, eave, r, apex-eave, TILE, n, 0, False)
    for a in windows if m.detail else ():
        c, s = cos(a), sin(a)
        p = lambda k: (x+(r-.5)*c-k*s, y+(r-.5)*s+k*c)
        w = m.wall(p(-.6), p(.6))
        arched(w, .6, 1.7, .8, 2.3, STAINED, .22, .06)


def turret(m, x):
    n = 20 if m.detail else 8
    m.column(x, 29.4, -.6, 2.3, 13.1, STONE, n, cap=False)
    m.lathe(x, 29.4, [(2.3, 12.4), (2.68, 12.44), (2.68, 12.75)], EAVE, n)
    m.column(x, 29.4, 12.75, 2.68, 4.5, TILE, n, 0, False)
    if m.detail:
        for z in (6.9, 10.0):
            m.column(x, 29.4, z, 2.38, .2, SMOOTH, n)
        for p in circle(x, 29.4, 2.68, 12):
            m.beam((*p, 12.78), (x, 29.4, 17.27), .04, RIB, 3, .01)
        m.column(x, 29.4, 17.0, .2, .6, SMOOTH, 8, .03)
        for a in (-.95, -.35, .3):
            a = a if x > 0 else pi-a
            c, s = cos(a), sin(a)
            p = lambda k: (x+2.3*c-k*s, 29.4+2.3*s+k*c)
            w = m.wall(p(-.4), p(.4))
            w.panel(.4, 10.4, .62, 1.35, STAINED, .09)
            if abs(s) < .3:
                w.panel(.4, 7.4, .55, 1.6, STAINED, .09)


def nave(m):
    top = lambda x: RIDGE_Z-SLOPE*abs(x)
    for side in (-1, 1):
        x = lambda v: side*v
        def slab(a, b, y0, y1):
            """Roof face from the ridge distance a out to b."""
            p = [(x(b), y0, top(b)), (x(b), y1, top(b)), (x(a), y1, top(a)), (x(a), y0, top(a))]
            m.quad(*(p if side > 0 else p[::-1]), TILE)
            q = [(x(b), y0, top(b)-.35), (x(b), y1, top(b)-.35), p[1], p[0]]
            m.quad(*(q if side > 0 else q[::-1]), EAVE)
            soffit = [(x(b-.95), y0, top(b)-.35), (x(b-.95), y1, top(b)-.35), q[1], q[0]]
            m.quad(*(soffit if side > 0 else soffit[::-1]), EAVE)
        slab(0, 9.15, 8, 31)
        slab(0, 11.5, 31, 36.7)
        south = [(x(9.15), 31, top(9.15)-.35), (x(11.5), 31, top(11.5)-.35),
                 (x(11.5), 31, top(11.5)), (x(9.15), 31, top(9.15))]
        m.quad(*(south if side > 0 else south[::-1]), EAVE)
        # Clerestory, then the lean-to roof over the aisle.
        walls = [((8.3, 13), (8.3, 31)), ((11.95, 13), (11.95, AISLE)), ((11.1, 30), (11.1, 36.7))]
        walls = [m.wall(a, b) if side > 0 else m.wall((-b[0], b[1]), (-a[0], a[1])) for a, b in walls]
        for w, z0, z1 in zip(walls, (8, -.6, -.6), (14.15, 8.45, 12.2)):
            w.panel(w.length/2, z0, w.length, z1-z0, STONE, 0)
        a = [(x(12.5), 13.5, 8.55), (x(12.5), AISLE, 8.55), (x(8.25), AISLE, 10.05), (x(8.25), 13.5, 10.05)]
        m.quad(*(a if side > 0 else a[::-1]), TILE)
        b = [(x(12.5), 13.5, 8.25), (x(12.5), AISLE, 8.25), a[1], a[0]]
        m.quad(*(b if side > 0 else b[::-1]), EAVE)
        c = [(x(11.95), 13.5, 8.25), (x(11.95), AISLE, 8.25), b[1], b[0]]
        m.quad(*(c if side > 0 else c[::-1]), EAVE)
        m.box(x(9.6), 31, -.6, 3, .2, 13.1, STONE)
        m.box(x(10), AISLE-.1, -.6, 3.9, .2, 9.05, STONE)
        for i in range(3):
            y = 16.1+i*4.15
            s = y-13 if side > 0 else 31-y
            t = y-13 if side > 0 else AISLE-y
            arched(walls[1], t, 2.5, 2.0, 4.6, AMBER if (i, side) == (1, 1) else STAINED, .5)
            for d in (-.72, .72):
                arched(walls[0], s+d, 10.9, .95, 2.3, AMBER if (i, side, d) == (2, -1, .72) else STAINED, .28)
            if m.detail:
                for e in ((-2.07, 2.07) if i == 2 else (-2.07,)):
                    m.box(x(12.25), y+e, -.6, .95, .8, 6.6, STONE, top=SMOOTH)
                    m.box(x(12.12), y+e, 6, .6, .8, .8, STONE, top=SMOOTH)
        if m.detail:
            walls[0].box(9, 12.55, 18, .16, .16, SMOOTH, .04)
            for i in range(14):
                y = 10+i*1.95
                e = 9.15 if y < 31 else 11.5
                m.beam((x(e), y, top(e)+.03), (0, y, RIDGE_Z+.03), .045, RIB, 3)
            for i in range(7):
                y = 14.9+i*1.95
                m.beam((x(12.5), y, 8.58), (x(8.3), y, 10.06), .045, RIB, 3)
    m.beam((0, 9.3, RIDGE_Z), (0, 36.6, RIDGE_Z), .17, RIDGE, 5)


PORTALS = [(-5.55, 1.55, 3.0), (0, 1.95, 2.95), (5.55, 1.55, 3.0)]


def front(m):
    d = m.detail
    y, half = 37.4, 11.2
    n = 14 if d else 5
    peak = lambda x: 21.75-SLOPE*abs(x)
    # Lower storey with three real arches and a shallow porch behind.
    holes = [[(x+r*cos(pi*i/n), zs+r*sin(pi*i/n)) for i in range(n+1)]+[(x-r, .02), (x+r, .02)]
             for x, r, zs in PORTALS]
    upright(m, [(-half, -.6), (half, -.6), (half, 7.3), (-half, 7.3)], holes, y, OLIVE)
    upright(m, [(-half, 7.3), (half, 7.3), (half, peak(half)), (0, peak(0)), (-half, peak(half))],
            [], y, GOLD)
    # Gable slab, back and coping.
    for side in (-1, 1):
        a = [(side*half, 36.6, -.6), (side*half, y, -.6), (side*half, y, peak(half)), (side*half, 36.6, peak(half))]
        m.quad(*(a if side > 0 else a[::-1]), STONE)
        m.beam((side*(half+.1), 37.05, peak(half)+.06), (0, 37.05, peak(0)+.06), .47, SMOOTH, 4 if d else 3)
        m.box(side*(half-.2), 37.05, 13.0, .95, 1.1, 1.45, CARVED, top=SMOOTH)
    m.quad((-half, 36.6, 12), (half, 36.6, 12), (0, 36.6, peak(0)), (0, 36.6, peak(0)), STONE)
    # Porch: floor, ceiling, back wall, ends and jambs.
    b = 33.6
    m.box(0, (b+y)/2, -.6, 18, y-b-.02, .8, "cdb68b", bottom=False)
    m.quad((-9, y, 6.2), (9, y, 6.2), (9, b, 6.2), (-9, b, 6.2), SMOOTH)
    m.quad((9, b, 0), (-9, b, 0), (-9, b, 6.2), (9, b, 6.2), STONE)
    m.quad((-9, b, 0), (-9, y, 0), (-9, y, 6.2), (-9, b, 6.2), STONE)
    m.quad((9, y, 0), (9, b, 0), (9, b, 6.2), (9, y, 6.2), STONE)
    w = m.wall((half, y), (-half, y))
    back = m.wall((9, b), (-9, b))
    for x, r, zs in PORTALS:
        s = half-x
        back.panel(9-x, .68, 2.0 if x else 2.5, 3.1, DOOR, .06)
        inner = [(x+r, .02)]+[(x+r*cos(pi*i/n), zs+r*sin(pi*i/n)) for i in range(n+1)]+[(x-r, .02)]
        depth = 1.25
        strip(m, [(p[0], y-depth, p[1]) for p in inner], [(p[0], y, p[1]) for p in inner], CARVED)
        band(w, s, zs, r, r+.5, .16, SMOOTH, n)
        band(w, s, zs, r+.5, 2.76 if x else 3.2, .27, CARVED, n)
        if not d:
            continue
        band(w, s, zs, r+.62, r+.72, .34, SHADOW, n, .27)
        for k in range(3):
            m.box(x, b+.75-k*.3, .2, 3.2, 1.5-k*.6, .16*(k+1), SMOOTH)
        back.panel(9-x, .7, .07, 3.0, SHADOW, .09)
        for side in (-1, 1):
            for k, o in ((0, .1), (.42, .3)):
                q = w.xy(s+side*(r+.22+k), o)
                m.column(*q, .45, .16, zs-.85, SMOOTH, 8, cap=False)
            w.box(s+side*(r+.45), 0, 1.1, .75, .45, SMOOTH, .3)
            w.box(s+side*(r+.45), zs-.42, 1.1, .7, .42, CARVED, .28)
    for side in (-1, 1):
        # Rusticated base beside the doors.
        w.box(half+side*9.85, -.6, 2.7, .3, 3.2, STONE, .1, SMOOTH)
    # Corbelled string course.
    w.box(half, 7.25, 2*half+.5, .62, .38, SMOOTH, .22)
    if d:
        w.box(half, 6.62, 2*half, .16, .12, SMOOTH, .05)
        for i in range(37):
            w.box(.35+i*(2*half-.7)/36, 6.85, .24, .36, .4, CARVED, .14)
    # Window arcade: one broad light between two groups of three.
    w.box(half, 7.63, 16.9, .3, 1.42, SMOOTH, .1)
    w.box(half, 8.98, 17.1, .5, .2, CARVED, .2)
    w.arch(half, 9.18, 4.3, 4.35, STAINED, .2, n)
    band(w, half, 11.38, 2.15, 2.6, .34, SMOOTH, n)
    band(w, half, 11.38, 2.6, 3.55, .42, CARVED, n)
    for side in (-1, 1):
        w.box(half+side*5.9, 9.18, 4.7, .16, 2.4, SMOOTH, .04, False)
        for k in range(3):
            s = half+side*(4.62+1.3*k)
            w.arch(s, 9.2, .8, 2.7, AMBER if (side, k) in ((-1, 1), (1, 2)) else STAINED, .16, 8 if d else 3)
            band(w, s, 11.5, .4, .98, .36, CARVED, 8 if d else 3)
            if d:
                for z in (9.9, 10.7):
                    w.panel(s, z, .8, .06, SHADOW, .19)
        if d:
            for k, wide in ((3.0, .75), (3.72, .42), (5.27, .2), (6.57, .2), (7.95, .42)):
                w.box(half+side*k, 9.18, wide, .3, 2.1, SMOOTH, .2)
                w.box(half+side*k, 11.2, wide+.16, .42, .3, CARVED, .24)
            for k in (3.36, 4.62, 5.92, 7.22):
                # Plain marble inlays under the lights.
                w.panel(half+side*k, 8.02, .62, .55, "a98274" if k in (4.62, 7.22) else "8f9390", .28)
    if d:
        for r in (.5, 1.0, 1.5):
            strip(m, arc(w, half, 11.38, r, .24, n)[::-1], arc(w, half, 11.38, r-.06, .24, n)[::-1], SHADOW)
        for k in (-1.4, -.7, 0, .7, 1.4):
            w.panel(half+k, 9.2, .07, 2.18+(2.15**2-k*k)**.5-.05, SHADOW, .23)
        for z in (9.9, 10.65, 11.36):
            w.panel(half, z, 4.3, .07, SHADOW, .23)
        w.panel(half, 8.02, 4.4, .55, "a98274", .28)
        # Narrow plain border around the blank mosaic field.
        for side in (-1, 1):
            w.panel(half+side*10.95, 7.7, .24, 5.4, CARVED, .05)
            strip(m, *[[(p[0], y+.05, p[1]) for p in path][::side] for path in
                       ([(side*11.0, peak(11.0)-1.05), (0, peak(0)-1.05)],
                        [(side*11.0, peak(11.0)-.8), (0, peak(0)-.8)])], CARVED)
        for x in (-2.78, 2.78):
            m.light(x, 38.1, 4.8, 3.2, "ffc684", True)
    m.light(0, 39.5, .3, 9, "ffbd78")
    # The stone cross stands on a small wheel at the peak.
    c, z = 37.05, 21.85
    m.box(0, c, z-.25, 1.15, .7, .55, SMOOTH)
    m.box(0, c, z+.3, .28, .3, 2.45, SMOOTH)
    m.box(0, c, z+1.6, 1.5, .3, .28, SMOOTH)
    if d:
        for side in (-1, 1):
            m.ellipsoid(side*.36, c, z+.5, .42, .24, .42, CARVED, 10, 4)
            m.box(side*.72, c, z+1.51, .2, .34, .46, SMOOTH)
        m.box(0, c, z+2.6, .46, .34, .2, SMOOTH)


def round_room(m):
    """Vestry of 1902 and its diagonal, tiled link to the church."""
    x, y = -21.8, -16.7
    n = 32 if m.detail else 12
    m.column(x, y, -.6, 5.35, 5.7, STONE, n, cap=False)
    m.lathe(x, y, [(5.35, 4.9), (6.1, 4.92), (6.1, 5.22)], EAVE, n)
    m.column(x, y, 5.22, 6.1, 4.0, TILE, n, 0, False)
    q = 2**-.5
    pt = lambda u, v, z: (x+(u-v)*q, y+(u+v)*q, z)
    end = 9.6
    for side in (-1, 1):
        o = lambda pts: pts if side < 0 else pts[::-1]
        m.quad(*o([pt(1.5, side*4.6, 5.3), pt(end, side*4.6, 5.3), pt(end, 0, 8.1), pt(1.5, 0, 8.1)]), TILE)
        m.quad(*o([pt(1.5, side*4.6, 5), pt(end, side*4.6, 5), pt(end, side*4.6, 5.3), pt(1.5, side*4.6, 5.3)]), EAVE)
        m.quad(*o([pt(1.5, side*4, -.6), pt(end, side*4, -.6), pt(end, side*4, 5), pt(1.5, side*4, 5)]), STONE)
        m.quad(*o([pt(1.5, side*4, 5), pt(end, side*4, 5), pt(end, side*4.6, 5), pt(1.5, side*4.6, 5)]), EAVE)
    m.quad(pt(end, -4, -.6), pt(end, 4, -.6), pt(end, 4, 5.2), pt(end, -4, 5.2), STONE)
    m.tri(pt(end, -4.6, 5.3), pt(end, 4.6, 5.3), pt(end, 0, 8.1), STONE)
    # Low flat-roofed room inside a parapet.
    ring = [(-25.3, -12.6), (-19.5, -12.6), (-19.5, -7), (-22.7, -6.3), (-25.3, -8.6)]
    cx, cy = (sum(p[i] for p in ring)/5 for i in (0, 1))
    inside = [(cx+(a-cx)*.88, cy+(b-cy)*.88) for a, b in ring]
    m.prism(ring, -.6, 4.75, STONE, cap=False)
    m.cap(ring, 4.75, SMOOTH, [inside[::-1]])
    m.sides(inside[::-1], 3.45, inside[::-1], 4.75, SMOOTH)
    m.cap(inside, 3.45, "aaa394")
    for i in range(7):
        a = (150+i*30)*pi/180
        c, s = cos(a), sin(a)
        p = lambda k: (x+5.35*c-k*s, y+5.35*s+k*c)
        w = m.wall(p(-1.4), p(1.4))
        for k in (-.58, .58):
            arched(w, 1.4+k, 1.3, .86, 2.5, AMBER if (i, k) in ((2, .58), (5, -.58)) else STAINED, .24)
        if m.detail:
            m.box(x+5.5*cos(a+pi/12), y+5.5*sin(a+pi/12), -.6, .5, .85, 4.6, STONE, a+pi/12, SMOOTH)
    if m.detail:
        for p in circle(x, y, 6.1, 16):
            m.beam((*p, 5.25), (x, y, 9.24), .045, RIB, 3, .015)
        for sign in (-1, 1):
            for k in range(5):
                u = 2.6+k*1.5
                m.beam(pt(u, sign*4.6, 5.33), pt(u, 0, 8.13), .045, RIB, 3)
        m.beam(pt(0, 0, 8.1), pt(end, 0, 8.1), .14, RIDGE, 5)
        m.column(x, y, 9.1, .25, .6, RIDGE, 8, .06)


def build(m):
    def arm(on, up):
        return ([(a, 2.35, 3.1, 5.5, AMBER if a == on else STAINED) for a in (-60, -30, 0, 30, 60)],
                [(a, AMBER if a == up else STAINED) for a in (-60, -30, 0, 30, 60)])
    apse(m, 0, 15.6, *arm(30, -30))
    apse(m, 2, 15.6, *arm(-30, 60))
    apse(m, 3, 12.75, [(-38, 2.2, 4.4, 4.7, STAINED), (0, 2.8, 4.4, 5.0, AMBER), (38, 2.2, 4.4, 4.7, STAINED)])
    crossing(m)
    for sx in (-1, 1):
        for sy in (-1, 1):
            corner(m, sx, sy)
        # Side porches to the north, stair rounds to the south.
        lobby(m, sx*14.1, 10.3, 7.8, 3.7, 5.85, [.9 if sx > 0 else pi-.9])
        lobby(m, sx*8.2, -14.2, 7.5, 3.6, 5.75, [k if sx > 0 else pi-k for k in (-.6, -1.1, -1.6)])
        turret(m, sx*10)
    nave(m)
    front(m)
    round_room(m)
