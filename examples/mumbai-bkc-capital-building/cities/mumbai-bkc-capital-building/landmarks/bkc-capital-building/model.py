"""The Capital, Bandra Kurla Complex, Mumbai. An office slab with a glass egg in its rear face."""
from math import cos, pi, radians, sin, sqrt, tau
from zlib import crc32

import mapbox_earcut as earcut
import numpy as np
from art import glass, metal, pavers, silvered, warm, washed

# Street front (G Block Road) is -Y. The egg looks out over +Y, the south-east side.
NE, SW = -57.7, 57.7
STREET, FORWARD, REAR = -13.7, -24.4, 24.4   # north-east front, south-west front, egg wall
NOTCH, INNER = 8.0, -6.6

PLACE = dict(name="The Capital", at=[72.8619146, 19.0632732], angle=228.025,
             group="attraction", view=[0, 6, 36, 18.0, 60, -66], detail=60,
             replace=[[(NE, STREET), (NOTCH, STREET), (NOTCH, FORWARD), (SW, FORWARD),
                       (SW, REAR), (NE, REAR)]],
             lot=dict(ground=[(NE-.65, STREET-.65), (NOTCH-.65, STREET-.65), (NOTCH-.65, FORWARD-.65),
                              (SW+.65, FORWARD-.65), (SW+.65, REAR+.65), (NE-.65, REAR+.65)],
                      surface="plaza"))

# 6 m ground storey, then eighteen storeys of 3.9 m.
FLOORS = [6+3.9*i for i in range(19)]
ROOF, TOP = FLOORS[-1], 78.6

# Opening: 71 by 46 m ellipse, tilted 20 degrees, high at the south-west end.
CX, CZ, RA, RB, TILT = 3.0, 40.0, 35.5, 23.0, radians(20)
BACK = 10.2

SKIN = glass("6f979b")
SKIN_DEEP = glass("4a6b72")
BASE = glass("3b5459")
FIN = metal("4b5a61")
CAP = metal("b9c5c6")
WHITE = washed("e9e8e1")
INSIDE = "c3c7c4"
TERRACE = "d9dad4"
SHADE = metal("59666a")
LOUVRE = metal("b9aa8e")
DECK = pavers("b9b4a6")
GREEN = "6f8a55"
PLANT = metal("aeb4b2")
EGG = [silvered(c) for c in ("6f8f9f", "86a5b2", "55737f", "9db4bb")]
ROOM = [warm("d9b98a"), warm("c9b797"), warm("e2c28f")]


def smooth(t):
    return t*t*(3-2*t)


def opening(a, k=0.0):
    """A point on the tilted ellipse, k metres outside it."""
    u, v = (RA+k)*cos(a), (RB+k)*sin(a)
    return CX+u*cos(TILT)-v*sin(TILT), CZ+u*sin(TILT)+v*cos(TILT)


def chord(z, k=0.0):
    """West and east limits of the opening at one height, or None."""
    a, b, c, s, d = RA+k, RB+k, cos(TILT), sin(TILT), z-CZ
    p = (c/a)**2+(s/b)**2
    q = 2*d*s*c*(1/a**2-1/b**2)
    r = d*d*((s/a)**2+(c/b)**2)-1
    e = q*q-4*p*r
    return None if e <= 0 else (CX+(-q-sqrt(e))/(2*p), CX+(-q+sqrt(e))/(2*p))


def corner(x, y, r, start, n):
    return [(x+r*cos(start+pi/2*i/n), y+r*sin(start+pi/2*i/n)) for i in range(n+1)]


def street_path(z, n, bend, k=0.0):
    """Outside wall except the flat egg side, counterclockwise from
    the north-east end of the egg wall, round the street, to its south-west end."""
    flare = max(0, 1-z/44)**2
    left, right = 7.5+9*flare, 8.5+8*flare
    r = 4.2
    p = corner(NE+r, REAR-r, r+k, pi/2, bend)
    p += corner(NE+r, STREET+r, r+k, pi, bend)
    p += [(NOTCH-left+left*i/n, STREET-k+(INNER-STREET)*smooth(i/n)) for i in range(n)]
    p += [(NOTCH+right*i/n, INNER-k+(FORWARD-INNER)*smooth(i/n)) for i in range(n+1)]
    p += corner(SW-r, FORWARD+r, r+k, -pi/2, bend)
    p += corner(SW-r, REAR-r, r+k, 0, bend)
    return p


def upright(m, outline, y, tint, holes=()):
    """Fill an outline in the plane of the egg wall, facing +Y."""
    pts = outline+[p for h in holes for p in h]
    ends = np.cumsum([len(outline)]+[len(h) for h in holes], dtype=np.uint32)
    tri = earcut.triangulate_float64(np.array(pts, dtype=np.float64), ends).reshape(-1, 3)
    for t in tri:
        a, b, c = (pts[i] for i in t)
        if (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0]) > 0:
            b, c = c, b
        m.tri((a[0], y, a[1]), (b[0], y, b[1]), (c[0], y, c[1]), tint)


def rear_panel(m, x, z, w, h, tint, y):
    m.quad((x+w/2, y, z), (x-w/2, y, z), (x-w/2, y, z+h), (x+w/2, y, z+h), tint)


def shell(m):
    n, bend = (6, 4) if m.detail else (3, 2)
    levels = [0, 6, 13.8, 21.6, 33.3, 45, TOP] if m.detail else [0, 6, 21.6, 45, TOP]
    for z, top in zip(levels, levels[1:]):
        a, b = street_path(z, n, bend), street_path(top, n, bend)
        tint = BASE if z == 0 else SKIN
        for p, q, s, t in zip(a, a[1:], b, b[1:]):
            m.quad((*p, z), (*q, z), (*t, top), (*s, top), tint)
    k = 48 if m.detail else 24
    hole = [opening(tau*i/k, .1) for i in range(k)]
    e = 4.2
    upright(m, [(NE+e, 6), (SW-e, 6), (SW-e, TOP), (NE+e, TOP)], REAR, SKIN, [hole])
    upright(m, [(NE+e, 0), (SW-e, 0), (SW-e, 6), (NE+e, 6)], REAR, BASE)
    # Parapet and roof.
    ring = street_path(TOP, n, bend)
    inner = street_path(TOP, n, bend, -.7)
    inner = [(x, min(y, REAR-.7)) for x, y in inner]
    m.cap(inner, ROOF, DECK)
    for i in range(len(ring)):
        j = (i+1) % len(ring)
        m.quad((*ring[i], TOP), (*ring[j], TOP), (*inner[j], TOP), (*inner[i], TOP), CAP)
        m.quad((*inner[j], ROOF), (*inner[i], ROOF), (*inner[i], TOP), (*inner[j], TOP), CAP)


def fins(m):
    """The paired sun-shade lines that wrap every storey and stop at the ring."""
    n, bend = (5, 3) if m.detail else (3, 2)
    out = .62 if m.detail else .12
    e = 4.2
    for i, f in enumerate(FLOORS):
        for dz, h in (((-.42, .2), (.62, .2)) if m.detail and i < 18 else ((-.5, .85),)):
            z = f+dz
            path = street_path(z, n, bend, out)
            wall = street_path(z, n, bend)
            cut = chord(z+h/2, 1.1)
            parts = [(path, wall)]
            flat = [(NE+e, SW-e)] if not cut else [(NE+e, cut[0]), (cut[1], SW-e)]
            for a, b in flat:
                parts.append(([(b, REAR+out), (a, REAR+out)], [(b, REAR), (a, REAR)]))
            for edge, back in parts:
                for p, q, s, t in zip(edge, edge[1:], back, back[1:]):
                    m.quad((*p, z), (*q, z), (*q, z+h), (*p, z+h), FIN)
                    if m.detail:
                        m.quad((*p, z+h), (*q, z+h), (*t, z+h), (*s, z+h), FIN)


def scatter(*key):
    """An even, repeatable value from 0 to 99 for one bay."""
    return crc32(repr(key).encode()) % 100


def rooms(m):
    """A few occupied offices, the same bays at both detail levels."""
    for f in range(1, 18):
        z = FLOORS[f]+1.05
        cut = chord(z+1.1, 3.2)
        for i in range(24):
            key = scatter("rear", f, i)
            x = -50.6+i*4.4
            if key < 12 and not (cut and cut[0]-2 < x < cut[1]+2):
                rear_panel(m, x, z, 3.7, 2.05, ROOM[key % 3], REAR+.07)
            key = scatter("street", f, i)
            if key < 12:
                for lo, hi, y in ((-52, -10, STREET), (26, 52, FORWARD)):
                    if lo < x < hi:
                        m.quad((x-1.85, y-.07, z), (x+1.85, y-.07, z),
                               (x+1.85, y-.07, z+2.05), (x-1.85, y-.07, z+2.05), ROOM[key % 3])
        for i in range(7):
            for side, x, lo, hi in ((-1, NE, -8, 18), (1, SW, -18, 18)):
                y = -16+i*5.3
                if scatter("end", side, f, i) < 10 and lo < y < hi:
                    a, b = y-1.8*side, y+1.8*side
                    x2 = x+.07*side
                    m.quad((x2, a, z), (x2, b, z), (x2, b, z+2.05), (x2, a, z+2.05), ROOM[i % 3])


def recess(m):
    k = 48 if m.detail else 24
    ring = [tau*i/k for i in range(k)]
    lip = REAR+.95
    for a, b in zip(ring, ring[1:]+[tau]):
        i0, i1, o0, o1 = opening(a, -.75), opening(b, -.75), opening(a, .85), opening(b, .85)

        def at(p, y):
            return p[0], y, p[1]
        m.quad(at(o1, lip), at(o0, lip), at(i0, lip), at(i1, lip), WHITE)
        m.quad(at(o0, lip), at(o1, lip), at(o1, REAR), at(o0, REAR), WHITE)
        m.quad(at(i1, lip), at(i0, lip), at(i0, REAR-4.4), at(i1, REAR-4.4), INSIDE)
        m.quad(at(i1, REAR-4.4), at(i0, REAR-4.4), at(i0, BACK), at(i1, BACK), SHADE)
    upright(m, [opening(a, -.7) for a in ring], BACK, SKIN_DEEP)
    # Sky lobby glazing closes the foot of the opening.
    west, east = chord(21.6, -.8)
    arc = [opening(pi+tau*i/k, -.8) for i in range(k)]
    foot = [(west, 21.6)]+[p for p in arc if p[1] < 21.5]+[(east, 21.6)]
    upright(m, foot, REAR-1.1, glass("5e9aa6"))
    lo, hi = foot[-1], foot[0]
    m.quad((lo[0], REAR-1.1, lo[1]), (hi[0], REAR-1.1, hi[1]), (hi[0], BACK, hi[1]),
           (lo[0], BACK, lo[1]), INSIDE)
    # Open terraces step down the north-east side, with a short set at the upper south-west.
    for i, z in enumerate(FLOORS[4:15]):
        cut = chord(z, -.9)
        if not cut:
            continue
        spans = [(cut[0], min(cut[0]+9.5, CX-6))]
        if z > 44:
            spans.append((max(cut[1]-6, CX+12), cut[1]))
        for a, b in spans:
            if b-a < 1.5:
                continue
            m.box((a+b)/2, (BACK+REAR-3.4)/2, z-.45, b-a, REAR-3.4-BACK, .75, TERRACE)
            if m.detail:
                rear_panel(m, (a+b)/2, z+.3, b-a, .95, glass("7fa3a8"), REAR-3.5)
            if i % 3 == 1:
                rear_panel(m, (a+b)/2, z+.8, min(4, b-a), 1.9, ROOM[0], BACK+.1)
    m.light(CX-14, REAR-3, 23, 9, "ffd9a0")


def egg(m):
    """Diagrid shell. Poles lie on its long axis and only the open side is drawn."""
    n, rows = (22, 18) if m.detail else (9, 8)
    a, b, depth, lean = 25.0, 15.4, 12.2, radians(24)
    ex, ez, ey = CX+3.6, CZ-2.4, REAR-11.4

    def at(i, j):
        t = pi*(j/rows-.5)
        s = -.12*pi+1.24*pi*(i+.5*(j % 2))/n
        u, v = a*sin(t), b*cos(t)*cos(s)
        return (ex+u*cos(lean)-v*sin(lean), ey+depth*cos(t)*sin(s),
                ez+u*sin(lean)+v*cos(lean))

    def face(p, q, r, tint):
        g = [(p[i]+q[i]+r[i])/3-(ex, ey, ez)[i] for i in range(3)]
        x, y = [q[i]-p[i] for i in range(3)], [r[i]-p[i] for i in range(3)]
        w = (x[1]*y[2]-x[2]*y[1], x[2]*y[0]-x[0]*y[2], x[0]*y[1]-x[1]*y[0])
        if sum(c*d for c, d in zip(w, g)) < 0:
            q, r = r, q
        m.tri(p, q, r, tint)

    for j in range(rows):
        odd = j % 2
        for i in range(n):
            tone = EGG[(i//2*3+j//2*5+(i//2)*(j//2)) % 4]
            other = EGG[((i+1)//2*3+j//2*5+1) % 4] if m.detail else tone
            if odd:
                face(at(i, j), at(i, j+1), at(i+1, j+1), tone)
                face(at(i, j), at(i+1, j), at(i+1, j+1), other)
            else:
                face(at(i, j), at(i+1, j), at(i, j+1), tone)
                face(at(i+1, j), at(i, j+1), at(i+1, j+1), other)


def egg_rooms(m):
    """Small lit panes just outside the shell, shared by both detail levels."""
    lean = radians(24)
    for t0, s0 in ((-.62, .42), (-.35, .30), (-.1, .56), (.12, .36), (.3, .62), (.55, .45), (-.2, .70)):
        def at(t, s):
            u, v = 25.3*sin(t), 15.7*cos(t)*cos(pi*s)
            return (CX+3.6+u*cos(lean)-v*sin(lean), REAR-11.4+12.6*cos(t)*sin(pi*s),
                    CZ-2.4+u*sin(lean)+v*cos(lean))
        a, b, c, d = at(t0, s0-.035), at(t0+.09, s0), at(t0, s0+.035), at(t0-.09, s0)
        m.quad(d, c, b, a, ROOM[0])


def louvres(m):
    """Pale plant-room screens scattered round the opening and at the service end."""
    screens = [(12, 66.9, 34, 2.4), (40, 60, 6, 2.7), (45, 48.3, 7, 2.7), (43.5, 36.6, 6, 2.7),
               (-23, 52.2, 6, 2.7), (-37, 40.5, 6, 2.7), (-42, 28.8, 6, 2.7), (43, .5, 20, 5)]
    for x, z, w, h in screens:
        rear_panel(m, x, z, w, h, LOUVRE, REAR+.13)
        if m.detail:
            for i in range(1, int(h/.6)):
                rear_panel(m, x, z+i*.6, w, .12, SHADE, REAR+.19)


def ground(m):
    m.cap([(x, y) for x, y in PLACE["lot"]["ground"]], .06, pavers("aaa69b"))
    # Lobby canopy: a faceted glass apron falling from the notch to one foot.
    n = 10 if m.detail else 5
    arc = [(NOTCH-14+27*i/n, -15.2-7.6*smooth(i/n), 11.8*(1-(i/n)**2.4)+.1) for i in range(n+1)]
    head = [(NOTCH-7+13*i/n, INNER-1.2-1.5*abs(2*i/n-1)**2, 16.5-3*i/n) for i in range(n+1)]
    sheet = silvered("7ea2a6")
    for a, b, c, d in zip(arc, arc[1:], head, head[1:]):
        m.quad(a, b, d, c, sheet)
        m.quad(c, d, b, a, SHADE)
        m.beam(a, b, .22, CAP, 5 if m.detail else 3)
        if m.detail:
            m.wire(a, c, .09, CAP)
            m.wire(b, c, .07, CAP)
    # Shopfront piers and occupied lobby bays.
    for x0, x1, y in ((-51, -11, STREET), (27, 51, FORWARD)):
        count = round((x1-x0)/8)
        for i in range(count+1):
            x = x0+(x1-x0)*i/count
            if m.detail:
                m.box(x, y-.12, .06, .9, .5, 5.5, CAP, bottom=False)
            if i < count and i % 2 == 0:
                c = x+(x1-x0)/count/2
                m.quad((c-2.3, y-.07, .7), (c+2.3, y-.07, .7), (c+2.3, y-.07, 3.9),
                       (c-2.3, y-.07, 3.9), ROOM[1])
        m.light((x0+x1)/2, y-.8, 3, 9, "ffd6a0")
    for i in range(9):
        x = -50+i*9
        if m.detail:
            m.box(x, REAR+.12, .06, .7, .4, 5.5, CAP, bottom=False)
        if i in (1, 4, 6):
            rear_panel(m, x+4.5, .7, 5, 3.2, ROOM[1], REAR+.07)
    m.light(NOTCH, -14, 5, 11, "ffdca8")


def roofscape(m):
    """Low plant and terraces kept inside the parapet. Layout is an estimate."""
    z = ROOF
    m.column(37, 2, z+.02, 10.5, .5, metal("a9a59b"), 28 if m.detail else 12, cap=pavers("918f88"))
    for x, y, w, d, h, c in ((4, 9, 20, 15, 2.3, PLANT), (-16, 9, 13, 11, 2.0, PLANT),
                             (-33, 13, 9, 8, 1.7, PLANT), (-33, 1, 9, 8, 1.7, PLANT)):
        m.box(x, y, z, w, d, h, c, top=metal("c9cdc9"), bottom=False)
    for x, y, w, d in ((-47, 5, 9, 28), (-20, -6, 24, 6), (21, -16, 9, 6)):
        m.box(x, y, z, w, d, .45, SHADE, top=GREEN, bottom=False)
    if m.detail:
        for i in range(6):
            m.column(-2.5+i*2.6, 9, z+2.3, .95, .08, SHADE, 10)
        for i in range(4):
            m.box(-20+i*2.7, 9, z+2.0, 1.5, 7, .25, SHADE, bottom=False)


def build(m):
    shell(m)
    fins(m)
    rooms(m)
    recess(m)
    egg(m)
    egg_rooms(m)
    louvres(m)
    ground(m)
    roofscape(m)
