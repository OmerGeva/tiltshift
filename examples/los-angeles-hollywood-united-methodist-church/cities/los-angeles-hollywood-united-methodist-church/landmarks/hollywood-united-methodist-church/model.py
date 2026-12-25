"""Hollywood United Methodist Church, 1927-1930, at Franklin and Highland.

The origin is a survey station beside the courtyard, not a corner of the building.
Franklin Avenue is on the negative Y side. Extents and heights follow the 2023
federal lidar, with zero at the forecourt.
"""
from math import cos, hypot, pi, sin, tau

import mapbox_earcut as earcut
import numpy as np

from art import glass, metal, rectangle, shingle, warm

OUTLINE = [(-29.8, -16.7), (-19.5, -16.7), (-19.5, -14.2), (-4.6, -14.2), (-4.6, -9.4), (2.4, -9.4),
           (2.4, -14.4), (22, -14.4), (22, -10.4), (26.9, -10.4), (26.9, -1.5), (23.5, -1.5), (23.5, 33),
           (24.8, 35), (24.8, 54.4), (-31.7, 54.4), (-31.7, 38.4), (-31.3, 33.8), (-31.3, 1.6), (-29.8, 1.6)]

PLACE = dict(
    name="Hollywood United Methodist Church",
    at=[-118.339, 34.1044],
    angle=0,
    group="attraction",
    view=[1, 6, 17, 18.85, 60, -32],
    detail=52,
    replace=[OUTLINE],
    lot=dict(ground=[-32.6, -19.6, 28.2, 55.6],
             driveway=dict(path=[[11.85, -14.6], [11.85, -19.4]], width=8.4, color="c9c4b8")),
)

WALL = "eee4cc"
TRIM = "f6eedb"
SHADE = "d3cbb7"
RECESS = "c3bba8"
SLATE = shingle("77807d")
DECK = "d6d5cf"
WALK = "c9c4b8"
PANE = glass("35424f")
GLOW = warm("4a4c50")             # leaded glass by day, a lit room at night
DARK = "2f3336"
OAK = "6f4430"
IRON = metal("303437")

CX = 11.85                        # ridge of the sanctuary
TX, TY = 22.0, -5.6               # centre of the tower
SLOPE = 1.256


def plane(m, poly, at, tint, axis, flip=False):
    """Fill a polygon in a vertical plane. Points are (along, z)."""
    pts = np.array(poly, dtype=np.float64)
    for t in earcut.triangulate_float64(pts, np.array([len(poly)], dtype=np.uint32)).reshape(-1, 3):
        p = [(poly[i][0], at, poly[i][1]) if axis == "y" else (at, poly[i][0], poly[i][1]) for i in t]
        a, b, c = [poly[i] for i in t]
        ccw = (b[0]-a[0])*(c[1]-a[1]) - (b[1]-a[1])*(c[0]-a[0]) > 0
        out = ccw != flip
        m.tri(*(p if out else p[::-1]), tint)


def slab(m, top, near, far, tint, axis, base=0., cope=TRIM):
    """A wall with a shaped top. `near` faces -Y or +X and `far` the other way."""
    poly = [(top[0][0], base), (top[-1][0], base)] + top[::-1]
    plane(m, poly, near, tint, axis)
    plane(m, poly, far, tint, axis, True)
    line = [(top[0][0], base)] + top + [(top[-1][0], base)]
    for i, ((a, za), (b, zb)) in enumerate(zip(line, line[1:])):
        paint = cope if 0 < i < len(line)-2 else tint
        if axis == "y":
            m.quad((a, near, za), (b, near, zb), (b, far, zb), (a, far, za), paint)
        else:
            m.quad((near, a, za), (near, b, zb), (far, b, zb), (far, a, za), paint)


def gable(ridge, half, eave, peak, lift=.55):
    return [(ridge-half, eave), (ridge, peak+lift), (ridge+half, eave)]


def block(m, x0, y0, x1, y1, h, roof=None, rail=0, tint=WALL):
    """A flat-roofed box. With `rail`, the walls stand above the roof."""
    r = rectangle((x0+x1)/2, (y0+y1)/2, x1-x0, y1-y0)
    m.prism(r, 0, h+rail, tint, cap=False)
    m.cap(r, h, roof or DECK)
    if rail:
        t = .32
        n = rectangle((x0+x1)/2, (y0+y1)/2, x1-x0-2*t, y1-y0-2*t)
        m.cap(r, h+rail, TRIM, [n[::-1]])
        m.sides(n[::-1], h, n[::-1], h+rail, SHADE)


def crenels(m, a, b, z, n, h=.6, t=.4, fill=.62):
    """Merlons spaced along a parapet."""
    w = m.wall(a, b)
    step = w.length/n
    for i in range(n):
        w.box((i+.5)*step, z, step*fill, t, h, TRIM, -t/2)


def arch(width, h, n, rise=.86):
    """Outline of a pointed opening, from the lower left, over the point."""
    half, spring = width/2, h-width*rise
    r = (half*half+(width*rise)**2)/(2*half)
    top = np.arctan2(width*rise, r-half)
    left = [(-half+r-r*cos(top*i/n), spring+r*sin(top*i/n)) for i in range(n+1)]
    return [(-half, 0)] + left + [(-u, v) for u, v in left[-2::-1]] + [(half, 0)]


def headroom(width, h, u, rise=.86):
    half, k = width/2, width*rise
    r = (half*half+k*k)/(2*half)
    x = r-half+abs(u)
    return h-k + max(0, r*r-x*x)**.5


def pointed(m, w, s, z, width, h, tint, out=.05, n=4, rise=.86):
    p = arch(width, h, n if m.detail else 2, rise)
    c = w.pt(s, z, out)
    for (u, v), (a, b) in zip(p[1:], p[:-1]):
        m.tri(c, w.pt(s+u, z+v, out), w.pt(s+a, z+b, out), tint)


def splay(m, w, s, z, outer, inner, tint, n=4, rise=.86):
    """Reveal between two pointed outlines. Each is (width, height, out)."""
    k = n if m.detail else 2
    p, q = arch(outer[0], outer[1], k, rise), arch(inner[0], inner[1], k, rise)
    for i in range(len(p)-1):
        m.quad(w.pt(s+p[i][0], z+p[i][1], outer[2]), w.pt(s+q[i][0], z+q[i][1], inner[2]),
               w.pt(s+q[i+1][0], z+q[i+1][1], inner[2]), w.pt(s+p[i+1][0], z+p[i+1][1], outer[2]), tint)


def lancet(m, w, s, z, width, h, lights=2, lit=False, trim=.2, rise=.86):
    """Leaded window: raised frame, sloping reveal, mullions and simple tracery."""
    if m.detail:
        pointed(m, w, s, z-trim, width+2*trim, h+2.2*trim, TRIM, .05, rise=rise)
    else:
        pointed(m, w, s, z-trim, width+2*trim, h+2.2*trim, TRIM, .06, rise=rise)
    pointed(m, w, s, z, width, h, GLOW if lit else PANE, .1, rise=rise)
    if not m.detail:
        return
    for i in range(1, lights):
        u = -width/2+width*i/lights
        w.panel(s+u, z, .11, headroom(width, h, u, rise), TRIM, .15)
    # A pointed head on every light, below the main arch.
    spring, step = h-width*rise, width/lights
    for i in range(lights):
        c = s-width/2+step*(i+.5)
        for side in (-1, 1):
            a, b = c+side*step/2, c
            lo, hi = z+spring-.1, z+spring+step*.7
            p = [w.pt(a, lo, .16), w.pt(b, hi, .16), w.pt(b, hi+.13, .16), w.pt(a, lo+.13, .16)]
            m.quad(*(p if side < 0 else p[::-1]), TRIM)
    w.box(s, z-trim-.12, width+.5, .3, .14, TRIM)


def grouped(m, w, s, z, width, h, lights=3, lit=()):
    """Square-headed Tudor window with stone mullions."""
    w.panel(s, z-.14, width+.28, h+.28, TRIM, .05)
    step = width/lights
    dark = [i for i in range(lights) if i not in lit]
    if len(dark) == lights:
        w.panel(s, z, width, h, PANE, .09)
    else:
        for i in range(lights):
            w.panel(s-width/2+step*(i+.5), z, step, h, GLOW if i in lit else PANE, .09)
    if m.detail:
        for i in range(1, lights):
            w.panel(s-width/2+step*i, z, .12, h, TRIM, .13)
        w.panel(s, z+h*.62, width, .09, TRIM, .14)


def sanctuary(m):
    ridge, y0, y1 = 25.95, -1.9, 35.3
    low = 14.7
    # The nave: tall side walls with a small parapet at the foot of the slates.
    for x, wall in ((21.5, m.wall((21.5, y0), (21.5, y1))), (2.35, m.wall((2.35, y1), (2.35, y0)))):
        wall.panel(wall.length/2, 0, wall.length, 15.5, WALL, 0)
        inner = x-.55 if x > CX else x+.55
        a, b = sorted((x, inner))
        m.quad((a, y0, 15.5), (b, y0, 15.5), (b, y1, 15.5), (a, y1, 15.5), TRIM)
        p = [(inner, y0, low), (inner, y1, low), (inner, y1, 15.5), (inner, y0, 15.5)]
        m.quad(*(p[::-1] if x > CX else p), SHADE)
    m.quad((2.9, y1, low), (2.9, y0, low), (CX, y0, ridge), (CX, y1, ridge), SLATE)
    m.quad((20.95, y0, low), (20.95, y1, low), (CX, y1, ridge), (CX, y0, ridge), SLATE)
    end = [(2.35, 0), (21.5, 0), (21.5, 15.5), (20.1, 15.5), (CX, ridge-.3), (3.6, 15.5), (2.35, 15.5)]
    plane(m, end, y0, WALL, "y")
    # The narrower front bay, between the link and the tower.
    f = -12.3
    for x, s in ((5.6, -1), (18.2, 1)):
        z = ridge-SLOPE*abs(CX-x)
        p = [(x, f, 0), (x, y0, 0), (x, y0, z), (x, f, z)]
        m.quad(*(p if s > 0 else p[::-1]), WALL)
        lap = y0+.4                 # one continuous slope, so no crack at the joint
        p = [(x, lap, z), (x, f, z), (CX, f, ridge), (CX, lap, ridge)]
        m.quad(*(p if s < 0 else p[::-1]), SLATE)
    m.beam((CX, f, ridge), (CX, y1, ridge), .1, "8b918d", 4)
    back = [(2.35, 15.9), (3.2, 15.9), (CX, 26.45), (20.65, 15.9), (21.5, 15.9)]
    slab(m, back, y1-.5, y1, WALL, "y", 7)
    # Tall windows toward the parking lot and the courtyard.
    east, west = m.wall((21.5, 0), (21.5, 33)), m.wall((2.35, 33), (2.35, 0))
    for i in range(7):
        s = 2.7+4.6*i
        lancet(m, east, s, 7.0, 2.1, 6.3, 3, i in (1, 2, 5))
        lancet(m, west, s, 7.0, 2.1, 6.3, 3, i in (0, 3, 4))
    for x0, x1 in ((21.4, 23.45), (-.95, 2.45)):
        block(m, x0, y0+.3, x1, 33, 5.0, rail=.35)
    side = m.wall((23.45, 0), (23.45, 33))
    cloister = m.wall((-.95, 33), (-.95, 0))
    for i in range(7):
        s = 2.7+4.6*i
        grouped(m, side, s, 1.9, 1.7, 1.7, 3, (1,) if i in (2, 6) else ())
        pointed(m, cloister, s, .15, 2.3, 3.7, TRIM, .04)
        pointed(m, cloister, s, .15, 1.9, 3.4, GLOW if i in (1, 4) else DARK, .08)
    m.box(17.12, 35.25, 11, 1.65, 1.65, 15.7, WALL, top=False, bottom=False)
    m.box(17.12, 35.25, 26.7, 1.95, 1.95, .35, TRIM)
    m.box(17.12, 35.25, 27.05, 1.35, 1.35, .35, DARK, bottom=False)


def front(m):
    """The south gable: a great traceried window over a low entrance storey."""
    y = -12.9
    half = [(6.3, 19.1), (6.3-.9, 19.1), (6.3-.9, 20.2), (6.3-1.7, 20.2), (6.3-1.7, 21.1), (4.25, 21.35), (3.75, 21.85)]
    top = [(CX-a, z) for a, z in half] + [(CX, 26.65)] + [(CX+a, z) for a, z in half[::-1]]
    slab(m, top, y, y+.7, WALL, "y", 5)
    w = m.wall((CX-6.25, y), (CX+6.25, y))
    s = 6.25
    # Stepped buttresses with gabled heads, on either side of the window.
    for d in (-4.65, 4.65):
        w.box(s+d, 5.4, 1.75, .75, 10.0, WALL, .3)
        w.box(s+d, 15.4, 1.95, .95, .22, TRIM, .3)
        w.box(s+d, 15.62, 1.3, .55, 3.6, WALL, .25)
        q = [w.pt(s+d-.8, 19.2, .6), w.pt(s+d+.8, 19.2, .6), w.pt(s+d, 20.9, .6),
             w.pt(s+d-.8, 19.2, -.02), w.pt(s+d+.8, 19.2, -.02), w.pt(s+d, 20.9, -.02)]
        m.tri(q[0], q[1], q[2], TRIM)
        m.quad(q[0], q[2], q[5], q[3], TRIM)
        m.quad(q[2], q[1], q[4], q[5], TRIM)
        if m.detail:
            pointed(m, w, s+d, 16.0, .72, 2.6, RECESS, .55)
            w.panel(s+d, 9.9, .5, 5.3, SHADE, .69)
            w.box(s+d, 9.7, .8, .16, .18, TRIM, .72)
    z, rise = 6.1, .72
    # Deep moulded arch. The window sits inside two sloping orders.
    splay(m, w, s, z, (7.45, 12.75, .02), (7.25, 12.6, .42), TRIM, 7, rise)
    splay(m, w, s, z, (7.25, 12.6, .42), (6.35, 11.9, .22), SHADE, 7, rise)
    splay(m, w, s, z, (6.35, 11.9, .22), (5.7, 11.4, .06), TRIM, 7, rise)
    width, h = 5.7, 11.4
    pointed(m, w, s, z, width, h, GLOW, .05, 7, rise)
    for i in range(1, 8) if m.detail else (2, 4, 6):
        u = -width/2+width*i/8
        big = i in (2, 6)
        w.panel(s+u, z, .26 if big else .14, headroom(width, h, u, rise)-.05, TRIM, .16 if big else .12)
    w.panel(s, z+2.75, width, .42, TRIM, .18)
    if m.detail:
        step = width/8
        for i in range(8):
            u = -width/2+step*(i+.5)
            for base, k in ((z+1.95, 1), (z+7.0, 1), (z+7.9, .9), (z+8.8, .8)):
                if base+step*1.1 > z+headroom(width, h, abs(u)+step/2, rise):
                    continue
                for side in (-1, 1):
                    a, b = s+u+side*step/2, s+u
                    p = [w.pt(a, base, .14), w.pt(b, base+step*.75, .14),
                         w.pt(b, base+step*.75+.12, .14), w.pt(a, base+.12, .14)]
                    m.quad(*(p if side < 0 else p[::-1]), TRIM)
        for v in (4.55, 6.0):
            w.panel(s, z+v, width, .05, SHADE, .1)
    # Corbelled balcony, empty niche and blind panels under the gable.
    m.lathe(CX, y, [(.35, 18.9), (1.0, 19.6), (1.25, 20.0), (1.25, 20.35)], TRIM, 10 if m.detail else 6)
    m.cap([(CX+1.25*cos(tau*i/10), y+1.25*sin(tau*i/10)) for i in range(10)], 20.35, TRIM)
    pointed(m, w, s, 20.35, 1.7, 3.1, TRIM, .12)
    pointed(m, w, s, 20.35, 1.15, 2.65, RECESS, .16)
    for d in (-2.35, 2.35):
        w.panel(s+d, 19.7, 2.0, 2.2, TRIM, .05)
        w.panel(s+d, 19.85, 1.7, 1.25, WALL, .09)
        if m.detail:
            for i in range(4):
                w.panel(s+d-.64+i*.43, 21.25, .3, .5, RECESS, .09)


def entrance(m):
    y, h = -14.2, 5.45
    block(m, 2.5, y, 21.9, -12.2, h)
    for a, b, n in ((2.5, 6.4, 3), (17.3, 21.9, 3)):
        crenels(m, (a, y), (b, y), h, n, .45)
    m.box(CX, y+.1, h, 10.9, .55, .35, TRIM)
    w = m.wall((2.5, y), (21.9, y))
    s = CX-2.5
    for d, width, height in ((-3.6, 1.9, 3.3), (0, 2.5, 3.7), (3.6, 1.9, 3.3)):
        pointed(m, w, s+d, .3, width+.6, height+.35, TRIM, .06, 4, .4)
        pointed(m, w, s+d, .3, width+.1, height+.05, SHADE, .1, 4, .4)
        pointed(m, w, s+d, .3, width-.3, height-.2, OAK, .13, 4, .4)
        if m.detail:
            w.panel(s+d, .3, .05, height-.35, DARK, .16)
            for e in (-1, 1):
                w.panel(s+d+e*(width-.3)/4, 1.9, (width-.3)*.34, .08, "553222", .16)
    # A gablet over the middle door, and a blind arcade each side.
    p = [w.pt(s-1.6, 4.1, .3), w.pt(s+1.6, 4.1, .3), w.pt(s, 7.2, .3)]
    q = [w.pt(s-1.6, 4.1, -.4), w.pt(s+1.6, 4.1, -.4), w.pt(s, 7.2, -.4)]
    m.tri(*p, TRIM)
    m.tri(q[1], q[0], q[2], TRIM)
    m.quad(p[0], p[2], q[2], q[0], TRIM)
    m.quad(p[2], p[1], q[1], q[2], TRIM)
    for d in (-1.85, 1.85, -5.35, 5.35):
        w.box(s+d, 0, .42, .5, 5.9, TRIM, .15)
    if m.detail:
        for side in (-1, 1):
            for i in range(6):
                pointed(m, w, s+side*(2.3+i*.52), 4.25, .38, .95, RECESS, .05, 2)
    for d in (-7.7, 7.7):
        w.panel(s+d, 2.1, .55, 1.5, TRIM, .05)
        w.panel(s+d, 2.2, .32, 1.3, PANE, .09)
    m.box(CX, -14.9, 0, 11.2, 1.4, .3, SHADE, bottom=False)
    m.box(CX, -15.8, 0, 11.2, .4, .15, SHADE, bottom=False)
    m.box(CX, -16.85, 0, 8.4, 5.1, .1, WALK, bottom=False)
    for d in (-1.85, 1.85):
        x, q = CX+d, y-.6
        m.box(x, q, 2.9, .32, .32, .6, warm("e8cf9c"), top=IRON)
        m.light(x, q, 3.1, 4.2, "ffc987", True)


def octagon(m, x, y, z, flat, h, tint, upper=None, cap=False):
    k = 1/cos(pi/8)
    m.column(x, y, z, flat*k, h, tint, 8, None if upper is None else upper*k, cap, pi/8)


def tower(m):
    # Broad base storey with a weathered top.
    r = rectangle(22.3, -5.95, 9.0, 8.7)
    m.prism(r, 0, 6.9, WALL, cap=False)
    m.prism(rectangle(22.3, -5.95, 9.25, 8.95), 6.9, 7.25, TRIM, bottom=True)
    m.prism(rectangle(22.3, -5.95, 9.0, 8.7), 7.25, 7.8, WALL, roof=rectangle(TX, TY, 7.9, 7.9))
    core, deck, rail = 3.42, 44.4, 45.15
    body = rectangle(TX, TY, 2*core, 2*core)
    m.prism(body, 7.3, rail, WALL, cap=False)
    m.cap(body, deck, DECK)
    well = rectangle(TX, TY, 2*core-.8, 2*core-.8)[::-1]
    m.sides(well, deck, well, rail, SHADE)
    m.cap(body, rail, TRIM, [well])
    d = 2.8
    for sx in (-1, 1):
        for sy in (-1, 1):
            x, y = TX+sx*d, TY+sy*d
            octagon(m, x, y, 7.3, 1.32, 27.7, WALL)
            octagon(m, x, y, 35.0, 1.32, .5, TRIM, 1.16)
            octagon(m, x, y, 35.5, 1.16, 5.0, WALL)
            octagon(m, x, y, 40.5, 1.16, .6, TRIM, .84)
            octagon(m, x, y, 41.1, .84, 4.2, WALL)
            octagon(m, x, y, 45.3, .84, .5, TRIM, .46)
            octagon(m, x, y, 45.8, .46, 1.5, WALL)
            octagon(m, x, y, 47.3, .54, 2.1, TRIM, .04)
            m.beam((x, y, 49.2), (x, y, 49.6), .1, TRIM, 4)
            if m.detail:
                # Attached shafts and small gables where each stage steps back.
                for i in range(8):
                    a = tau*i/8
                    if cos(a)*sx < -.1 or sin(a)*sy < -.1:
                        continue
                    for z, r1, hh, ww in ((32.6, 1.33, 2.4, .5), (38.2, 1.17, 2.3, .45), (43.2, .85, 2.1, .36)):
                        u, v = cos(a), sin(a)
                        px, py = x+u*(r1+.1), y+v*(r1+.1)
                        t = [(px+v*ww/2, py-u*ww/2), (px-v*ww/2, py+u*ww/2)]
                        m.quad((*t[0], z), (*t[1], z), (*t[1], z+hh), (*t[0], z+hh), TRIM)
                        m.tri((*t[0], z+hh), (*t[1], z+hh), (px-u*.06, py-v*.06, z+hh+.75), TRIM)
                    b = a+pi/8
                    e = 1.32/cos(pi/8)
                    m.beam((x+e*cos(b), y+e*sin(b), 7.8), (x+e*cos(b), y+e*sin(b), 35), .07, TRIM, 4)
    for j, w in enumerate(m.walls(body)):
        s = core
        for t in (-1.36, 1.36):
            w.box(s+t, 7.8, .24, .3, 34.6, TRIM, .1)
        # Belfry opening, its sill, and slit windows below.
        pointed(m, w, s, 32.9, 2.35, 8.6, TRIM, .06)
        splay(m, w, s, 33.1, (2.35, 8.3, .3), (1.75, 7.8, .1), SHADE)
        pointed(m, w, s, 33.1, 1.75, 7.8, GLOW, .1)
        w.panel(s, 33.1, .16, 7.3, TRIM, .2)
        w.box(s, 32.3, 2.5, .5, .5, TRIM, .2)
        if m.detail:
            for u in (-.44, .44):
                w.panel(s+u, 38.4, .08, headroom(1.75, 7.8, u)-5.3, TRIM, .17)
            for v in (35.8, 38.3):
                w.panel(s, v, 1.75, .18, TRIM, .18)
            for u in (-.44, .44):
                for side in (-1, 1):
                    p = [w.pt(s+u+side*.42, 37.5, .18), w.pt(s+u, 38.2, .18),
                         w.pt(s+u, 38.36, .18), w.pt(s+u+side*.42, 37.66, .18)]
                    m.quad(*(p if side < 0 else p[::-1]), TRIM)
            for i in range(7):
                w.panel(s-.96+i*.32, 32.42, .17, .26, RECESS, .47)
        pointed(m, w, s, 28.7, 1.05, 2.9, TRIM, .06)
        pointed(m, w, s, 28.9, .72, 2.5, PANE, .1)
        if j in (0, 1):
            pointed(m, w, s, 14.6, 1.05, 2.9, TRIM, .06)
            pointed(m, w, s, 14.8, .72, 2.5, PANE, .1)
        # Pierced parapet, taller in the middle.
        w.box(s, 42.4, 3.9, .3, .3, TRIM, .1)
        w.box(s, 43.0, 3.9, .24, .16, TRIM, .08)
        for t, a, h in ((0, 1.0, .75), (-1.45, .85, .35), (1.45, .85, .35)):
            w.box(s+t, rail, a, .4, h, TRIM, -.2)
        w.box(s, rail+.75, .45, .4, .3, TRIM, -.2)
        if m.detail:
            for i in range(9):
                w.panel(s-1.6+i*.4, 42.74, .2, .2, RECESS, .06)
                w.panel(s-1.6+i*.4, 43.4, .24, 1.35, RECESS, .05)
    # Windows in the base storey.
    e = m.wall((26.8, -10.3), (26.8, -1.6))
    lancet(m, e, 4.7, 7.9-4.6, 1.5, 3.0, 2, True)
    w = m.wall((17.8, -10.3), (26.8, -10.3))
    grouped(m, w, 6.7, 2.4, .5, 1.6, 1)


def link(m):
    """Crenellated passage between the sanctuary and the west wing."""
    block(m, -1.1, -9.4, 5.7, -2.1, 15.6, rail=.45)
    crenels(m, (-1.1, -9.4), (5.7, -9.4), 16.05, 4, .5)
    crenels(m, (-1.1, -2.1), (-1.1, -9.4), 16.05, 4, .5)
    w = m.wall((-1.1, -9.4), (5.7, -9.4))
    w.box(3.4, 13.9, 6.8, .25, .22, TRIM)
    grouped(m, w, 2.6, 10.0, 1.8, 2.3, 3, (0,))
    lancet(m, w, 2.6, 5.4, 1.6, 3.2, 2)
    pointed(m, w, 1.9, .1, 2.2, 3.8, TRIM, .05)
    pointed(m, w, 1.9, .1, 1.7, 3.4, DARK, .1)
    b = m.wall((5.7, -2.1), (-1.1, -2.1))
    lancet(m, b, 5.0, 8.0, 1.6, 4.0, 2, True)
    block(m, -4.7, -9.2, -1.1, -2.2, 10.3, rail=.9)
    c = m.wall((-4.7, -9.2), (-1.1, -9.2))
    grouped(m, c, 1.8, 6.0, 1.7, 2.0, 3, (1, 2))
    pointed(m, c, 1.8, .1, 1.9, 3.4, TRIM, .05)
    pointed(m, c, 1.8, .1, 1.4, 3.0, OAK, .1)


def gabled(m, x0, x1, y0, y1, ridge, half, eave, peak, axis):
    """Two slates. The ridge runs along `axis` at the given cross position."""
    if axis == "y":
        m.quad((ridge-half, y1, eave), (ridge-half, y0, eave), (ridge, y0, peak), (ridge, y1, peak), SLATE)
        m.quad((ridge+half, y0, eave), (ridge+half, y1, eave), (ridge, y1, peak), (ridge, y0, peak), SLATE)
        m.beam((ridge, y0, peak), (ridge, y1, peak), .08, "8b918d", 4)
    else:
        m.quad((x0, ridge-half, eave), (x1, ridge-half, eave), (x1, ridge, peak), (x0, ridge, peak), SLATE)
        m.quad((x1, ridge+half, eave), (x0, ridge+half, eave), (x0, ridge, peak), (x1, ridge, peak), SLATE)
        m.beam((x0, ridge, peak), (x1, ridge, peak), .08, "8b918d", 4)


def west_wing(m):
    # Long classroom range beside the alley.
    y0, y1, rx = -1.0, 36.3, -22.1
    block(m, -30.0, y0, -22.0, y1, 8.85, rail=.6)
    block(m, -22.0, 2.9, -11.6, y1, 8.85, rail=.6)
    plane(m, [(rx-4.9, 8.85), (rx+4.9, 8.85), (rx+4.9, 10.8), (rx, 16.85), (rx-4.9, 10.8)], y0, WALL, "y")
    m.quad((-27, y1, 8.85), (-27, y0, 8.85), (-27, y0, 10.8), (-27, y1, 10.8), WALL)
    m.quad((-17.2, y0, 8.85), (-17.2, y1, 8.85), (-17.2, y1, 10.8), (-17.2, y0, 10.8), WALL)
    gabled(m, 0, 0, y0, y1, rx, 4.9, 10.8, 16.85, "y")
    slab(m, gable(rx, 4.95, 10.9, 16.85, .4), y1-.4, y1, WALL, "y", 8.8)
    # Two gabled bays on the alley and one on the courtyard.
    for c in (4.4, 30.9):
        gabled(m, -31.2, -24.2, 0, 0, c, 2.8, 10.9, 14.25, "x")
        m.box((-31.2-26.9)/2, c, 0, 4.3, 5.6, 10.9, WALL, top=False, bottom=False)
        slab(m, gable(c, 2.85, 11.0, 14.25, .35), -30.8, -31.25, WALL, "x", 0)
        w = m.wall((-31.25, c+2.85), (-31.25, c-2.85))
        lancet(m, w, 2.85, 6.6, 2.2, 4.8, 3, c > 9)
        grouped(m, w, 2.85, 2.3, 2.6, 2.0, 4, (1,) if c < 9 else ())
    gabled(m, -18.8, -11.5, 0, 0, 19.4, 2.4, 10.4, 12.75, "x")
    m.box(-14.3, 19.4, 0, 5.8, 4.8, 10.4, WALL, top=False, bottom=False)
    slab(m, gable(19.4, 2.45, 10.5, 12.75, .3), -11.35, -11.8, WALL, "x", 0)
    lancet(m, m.wall((-11.35, 16.95), (-11.35, 21.85)), 2.45, 5.6, 2.0, 5.0, 3, True)
    w = m.wall((-30, y1), (-30, y0))
    e = m.wall((-11.6, y0), (-11.6, y1))
    for i, y in enumerate((9.6, 13.2, 16.8, 20.4, 24.0, 27.0)):
        for k, z in enumerate((2.2, 5.8)):
            grouped(m, w, y1-y, z, 2.2, 2.0, 3, (0, 1, 2) if (i*3+k*2) % 7 == 2 else ())
    for i, y in enumerate((5.4, 9.4, 13.4, 25.4, 29.4, 33.4)):
        for k, z in enumerate((2.0, 5.8)):
            grouped(m, e, y-y0, z, 2.2, 2.0, 3, (0, 1) if (i*2+k*3) % 7 == 3 else ())

    # Front block with its street gable, and the cross range beside it.
    a, b, c, r = -29.75, -19.6, -16.6, -25.1
    for x, s in ((a, -1), (b, 1)):
        p = [(x, c, 0), (x, y0, 0), (x, y0, 11.9 if s < 0 else 10.2), (x, c, 11.9 if s < 0 else 10.2)]
        m.quad(*(p if s > 0 else p[::-1]), WALL)
    m.quad((a, c, 11.9), (a+.5, c, 11.9), (a+.5, y0, 11.9), (a, y0, 11.9), TRIM)
    m.quad((a+.5, c, 10.9), (a+.5, y0, 10.9), (a+.5, y0, 11.9), (a+.5, c, 11.9), SHADE)
    m.quad((a+.5, y0, 10.9), (a+.5, c, 10.9), (r, c, 16.15), (r, y0, 16.15), SLATE)
    m.quad((b, c, 9.3), (b, y0, 9.3), (r, y0, 16.15), (r, c, 16.15), SLATE)
    m.beam((r, c, 16.15), (r, y0, 16.15), .08, "8b918d", 4)
    face = [(a, 12.0), (a+1, 12.0), (r, 16.65), (b-.75, 10.6), (b, 10.6)]
    slab(m, face, c, c+.45, WALL, "y")
    slab(m, [(p, z-.1) for p, z in face], y0-.4, y0, WALL, "y", 8.8)
    w = m.wall((a, c), (b, c))
    lancet(m, w, r-a, 5.6, 3.0, 6.0, 4, True, .25)
    grouped(m, w, r-a, 1.4, 3.4, 2.3, 5, (3,))
    for s in (.35, 9.8):
        w.box(s, 0, .7, .5, 8.6, WALL, .15, TRIM)
    side = m.wall((a, y0), (a, c))
    for i, s in enumerate((3.2, 7.8, 12.4)):
        grouped(m, side, s, 2.0, 2.2, 2.0, 3, (0,) if i == 1 else ())
        grouped(m, side, s, 6.6, 2.2, 2.2, 3, (0, 1, 2) if i == 2 else ())
    # Cross range. Its roof runs into the front block.
    yr, s0, n0, x1 = -8.6, -14.1, -4.2, -4.7
    m.quad((b, s0, 0), (x1, s0, 0), (x1, s0, 11.0), (b, s0, 11.0), WALL)
    m.quad((b, s0, 11.0), (x1, s0, 11.0), (x1, s0+.4, 11.0), (b, s0+.4, 11.0), TRIM)
    m.quad((x1, s0+.4, 9.5), (b, s0+.4, 9.5), (b, s0+.4, 11.0), (x1, s0+.4, 11.0), SHADE)
    m.quad((b, s0+.4, 8.95), (x1, s0+.4, 8.95), (x1, yr, 15.3), (b-4.7, yr, 15.3), SLATE)
    m.quad((x1, n0, 9.8), (b, n0, 9.8), (b-4.7, yr, 15.3), (x1, yr, 15.3), SLATE)
    m.beam((b-4.7, yr, 15.3), (x1, yr, 15.3), .08, "8b918d", 4)
    slab(m, [(s0, 11.1), (s0+.9, 11.1), (yr, 15.75), (n0, 10.2)], x1, x1-.45, WALL, "x")
    w = m.wall((b, s0), (x1, s0))
    for i in range(4):
        s = 1.95+3.65*i
        lancet(m, w, s, 5.7, 1.9, 3.9, 3, i == 2)
        grouped(m, w, s, 1.5, 2.2, 2.2, 4, (1, 2) if i == 0 else ())
        w.box(s+1.83, 0, .55, .6, 8.8, WALL, .2, TRIM)
        if m.detail:
            w.panel(s, 4.3, 2.2, .8, SHADE, .05)
    block(m, b-.1, n0, x1, 2.9, 9.4, rail=.4)
    n = m.wall((x1, 2.9), (b, 2.9))
    for i, s in enumerate((1.6, 4.9)):
        for k, z in enumerate((2.0, 5.8)):
            grouped(m, n, s, z, 2.0, 2.0, 3, (0, 2) if i != k else ())


def north_range(m):
    """Plain recreation hall and later offices across the back of the site."""
    def vault(x0, x1, y0, y1, edge, crown, rail):
        r = rectangle((x0+x1)/2, (y0+y1)/2, x1-x0, y1-y0)
        m.prism(r, 0, rail, WALL, cap=False)
        t = .3
        n = rectangle((x0+x1)/2, (y0+y1)/2, x1-x0-2*t, y1-y0-2*t)[::-1]
        m.cap(r, rail, TRIM, [n])
        m.sides(n, edge, n, rail, SHADE)
        ys = [y0+t+(y1-y0-2*t)*i/6 for i in range(7)]
        zs = [edge+(crown-edge)*(1-((i-3)/3)**2) for i in range(7)]
        for i in range(6):
            m.quad((x0+t, ys[i], zs[i]), (x1-t, ys[i], zs[i]), (x1-t, ys[i+1], zs[i+1]), (x0+t, ys[i+1], zs[i+1]), DECK)

    y0, y1 = 38.4, 54.4
    block(m, -31.65, y0, -20.4, y1, 15.65, rail=.7)
    vault(-20.4, -3.9, y0, y1, 13.6, 14.8, 14.85)
    vault(-3.9, 24.7, y0, y1, 10.6, 12.05, 12.1)
    block(m, -21, y1-18.2, -11, y0+.1, 10.0, rail=.3)
    block(m, -11, 35.2, -4.8, y0+.1, 7.4, rail=.4)
    block(m, -4.8, 31.0, -.95, y0+.1, 10.3, rail=.35)
    block(m, -.95, 35.3, 6.5, y0+.1, 10.8, rail=.3)
    block(m, 6.5, 35.3, 14.5, y0+.1, 7.5)
    block(m, 14.5, 35.3, 20.0, y0+.1, 11.2)
    block(m, 20.0, 35.0, 24.6, 39.4, 12.8, rail=.25)
    for x, y, a, b, h, z in ((-27.6, 48.5, 1.6, 1.3, 1.0, 15.6), (-14.8, 43.5, 1.5, 1.2, .9, 14.3),
                             (-10.0, 48.0, 1.7, 1.3, 1.0, 14.5), (20.8, 41.8, 1.8, 2.6, 1.2, 11.4), (21.2, 46, 1.0, 2.2, .9, 11.7)):
        m.box(x, y, z, a, b, h, metal("b4b8b6"), bottom=False)
    e = m.wall((24.7, 39.4), (24.7, y1))
    n = m.wall((24.7, y1), (-31.65, y1))
    w = m.wall((-31.65, y1), (-31.65, y0))
    s = m.wall((-20.4, y0), (-3.9, y0))
    for i in range(3):
        grouped(m, e, 3+4.4*i, 6.6, 2.2, 2.2, 3, (1,) if i == 1 else ())
        grouped(m, w, 3+4.8*i, 6.4, 2.2, 1.9, 3, (0, 1) if i == 0 else ())
        grouped(m, w, 3+4.8*i, 11.6, 2.2, 1.9, 3, (2,) if i == 2 else ())
        grouped(m, s, 3.2+5*i, 11.7, 1.9, 1.3, 2, (0,) if i == 1 else ())
    for i in range(10):
        grouped(m, n, 3+5.6*i, 7.0, 2.3, 2.0, 3, (0, 1, 2) if i in (2, 7) else ())
    for i in range(4):
        grouped(m, n, 31+6.6*i, 11.4, 2.0, 1.5, 3, (1,) if i == 1 else ())


def grounds(m):
    m.quad((-11.4, -2, .04), (-1, -2, .04), (-1, 6, .04), (-11.4, 6, .04), "b9b2a3")
    for x, y, h in ((-8.6, 15.4, 7.2), (-7.9, 7.6, 8.4), (-2.7, 9.2, 4.6), (-5.0, 26.8, 6.4),
                    (26.1, 5.2, 4.8), (26.2, 9.4, 5.6), (26.0, 13.5, 5.6),
                    (-12.0, -16.9, 7.4), (-5.8, -16.7, 7.0), (-2.4, -13.6, 6.4)):
        m.tree(x, y, 0, h, "")
    m.tree(-23.6, -18.4, 0, 11.5, "palm")
    if m.detail:
        for i in range(8):
            m.dome(-28.6+i*1.05, -17.6, 0, .6, .8, "5c7747", 7, 2)
        for x in (18.6, 20.0, 21.4, 22.8, 24.2):
            m.dome(x, -15.6 if x < 22 else -11.4, 0, .6, .8, "5c7747", 7, 2)


def build(m):
    sanctuary(m)
    front(m)
    entrance(m)
    tower(m)
    link(m)
    west_wing(m)
    north_range(m)
    grounds(m)
