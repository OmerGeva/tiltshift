"""Busch Stadium, St. Louis. Coordinates are local survey metres, z from the field.

Recipe points use the st-louis-sports pack frame and shift to PLACE at the end
of `q`, so each number can be checked against the lidar. See source.json.
"""
from math import atan2, cos, hypot, pi, radians, sin
from art import (along, circle, rectangle, edges, brick, clay, display, glass, lit, metal,
                 pavers, seats, standing_seam, turf, washed, window)
from details import hip

PLACE = dict(name="Busch Stadium", at=[-90.1929091, 38.62259462], angle=0, group="sport",
             order=1, view=[-6, -4, 12, 16.72, 53, 58], detail=110, replace=[])

CX, CY = 95, -45
A = radians(-16)
BRICK = brick("ad5b43")
BRICK2 = brick("96503d")
TRIM = washed("d08f69")
STEEL = metal("38434b")
DARK = "2b3439"
DEEP = "3a4246"
CONC = "cdc6b8"
DECK = pavers("c9c1b2")
ROOF = standing_seam("4b505c")
GLASS = glass("33434b")
RED = "c5383d"
GREEN = "2d5b49"
CREAM = washed("f6efdc")
LAMP = lit("fff3d2")


def q(*p):
    return (p[0]-CX, p[1]-CY, *p[2:])


def ring(points):
    return [q(*p) for p in points]


# Stations run counterclockwise from the left field corner round home plate to right field.
# front row, second deck edge, third deck edge, rear of the seats/canopy inner, canopy outer
LEFT = [
    ((105, 28.8), (106, 30), (107.5, 38), (108, 42), (110, 54)),
    ((86, 32), (75, 39), (73, 48), (71.5, 52), (73, 67)),
    ((76, 4), (73, 38.5), (70, 47.5), (69.5, 51.5), (66, 66)),
    ((57, -12), (28, 2), (25.5, 9), (24, 13), (17, 24)),
]
GATE = [
    ((57, -12), (28, 2), (25, 3.5), (21, 6)),
    ((49, -23), (19, -20), (16, -19), (9, -17)),
    ((43, -40), (13.6, -38), (10.5, -38), (3, -37)),
]
MAIN = [
    ((43, -40), (13.6, -38), (10.5, -38), (3, -37), (-8.6, -34)),
    ((40, -50), (10.5, -50), (7.5, -50), (-.5, -50), (-13, -48)),
    ((38.5, -58), (9, -62), (6, -62), (-1, -65), (-14.4, -64)),
    ((38.5, -66), (10, -75), (7, -75.5), (1, -79), (-12, -82)),
    ((40, -73), (14, -85), (11, -86.5), (6, -92), (-6, -98)),
    ((43, -78), (20, -95), (17.5, -97), (13, -105), (3, -112)),
    ((49, -83), (30, -104), (28.2, -106.5), (23, -115), (15, -123)),
    ((58, -86.5), (40, -109), (38.6, -112), (35, -121), (28, -131)),
    ((72, -89.5), (60, -116), (59, -119), (56, -128), (50, -138)),
    ((92, -96.5), (84, -124), (83.6, -127), (82, -135), (78, -146)),
    ((131, -96), (140, -125.5), (141, -128.5), (143.5, -137), (146, -149.4)),
    ((150, -97.6), (167, -107), (169.6, -109), (177, -112), (188, -121)),
    ((160, -88), (173, -88.5), (176, -89.5), (183.6, -92), (194, -97)),
]


def up(m, a, b, c, d, paint):
    """A face that always looks upward. a-b stays the row direction."""
    if (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0]) < 0:
        a, b, c, d = b, a, d, c
    m.quad(a, b, c, d, paint)


def both(m, a, b, c, d, paint):
    m.quad(a, b, c, d, paint)
    m.quad(d, c, b, a, paint)


def tier(m, a, b, c, d, z, t, paint=RED, aisles=True):
    """a,b front row and c,d behind them. Rows are procedural and aisles are real."""
    a, b, c, d = [q(*p) for p in (a, b, c, d)]
    z, y = z if isinstance(z, tuple) else (z, z)
    up(m, (*a, z), (*b, y), (*d, t), (*c, t), seats(paint))
    if m.detail and aisles:
        span = hypot(c[0]-d[0], c[1]-d[1])
        n = max(1, round(span/8.5))
        for k in range(n):
            u, v = k/n, k/n+1.05/span
            up(m, (*along(a, b, u), z+(y-z)*u+.13), (*along(a, b, v), z+(y-z)*v+.13),
               (*along(c, d, v), t+.13), (*along(c, d, u), t+.13), CONC)


def drop(m, a, b, z, t, paint):
    """Inward vertical face for counterclockwise stations."""
    a, b = q(*a), q(*b)
    m.quad((*b, z), (*a, z), (*a, t), (*b, t), paint)


def push(a, b, d):
    k = d/max(.01, hypot(b[0]-a[0], b[1]-a[1]))
    return along(a, b, k)


def clip(poly, x, y, u, v):
    """Keep the part of a ring on the positive side of a line."""
    out = []
    for p, r in edges(poly):
        a, b = (p[0]-x)*u+(p[1]-y)*v, (r[0]-x)*u+(r[1]-y)*v
        if a >= 0:
            out.append(p)
        if a*b < 0:
            out.append(along(p, r, a/(a-b)))
    return out


def field(m):
    # fence or front row, grass edge and the level part of the field, in matching order
    edge = [(86, 32), (76, 4), (57, -12), (49, -23), (43, -40), (40, -50), (38.5, -58),
            (38.5, -66), (40, -73), (43, -78), (49, -83), (58, -86.5), (72, -89.5),
            (92, -96.5), (131, -96), (150, -97.6), (160, -88), (165, -66), (170.6, -46),
            (167, -22), (157, -1), (136, 20), (110, 29)]
    grass = [(86, 15), (80, 2), (60, -16), (53.5, -25), (46.5, -41), (44, -52), (43, -60),
             (43.5, -69), (45, -73), (48, -77.5), (53, -81), (61, -83.5), (74, -86.5),
             (93, -91.8), (129, -91.3), (146, -91.5), (153.5, -84), (159.5, -65), (164.5, -46),
             (161, -24), (152, -5), (133, 14.5), (108, 24)]
    flat = [(83, 2), (78, -3), (60.5, -17), (54, -26), (48, -41), (46, -52), (45, -60), (45, -69),
            (46.5, -73), (49, -77), (54, -80.5), (61.5, -82.8), (74, -85.8), (93, -90),
            (118, -88), (130, -82), (136, -74), (140, -62), (141, -46), (139, -28), (130, -12),
            (116, -2), (100, 3)]
    # The shared 32 m ground grid cuts across the real sunken field. The rim follows
    # that grid so it stays visible, and the infield remains level.
    rim = [2.9, 1.6, 1.6, 1.6, 1.5, 1.5, 1.5, 1.4, 1.5, 1.5, 1.5, 1.4, 1.4, 1.4, 1.5, 2.7,
           2.9, 2.6, 3.3, 3.7, 3.9, 4, 3.2]
    gz = [2.1, 1.4, 1.4, 1.4, 1.3, 1.3, 1.3, 1.2, 1.3, 1.3, 1.3, 1.2, 1.2, 1.2, 1.3, 2.2,
          2.4, 2.2, 2.7, 3, 3.3, 3.3, 2.6]
    n = len(edge)
    lawn = turf("5b9a48")
    m.cap(ring(flat), 1, lawn)
    dirt = clay("b8694a")
    for i in range(n):
        j = (i+1) % n
        up(m, (*q(*edge[i]), rim[i]), (*q(*edge[j]), rim[j]),
           (*q(*grass[j]), gz[j]), (*q(*grass[i]), gz[i]), dirt)
        up(m, (*q(*grass[i]), gz[i]), (*q(*grass[j]), gz[j]),
           (*q(*flat[j]), 1), (*q(*flat[i]), 1), lawn)
    # Regulation base lines, placed and turned from lidar return intensity.
    hx, hy = 53.8, -66
    a = radians(-17.9)
    def at(u, v):
        return q(hx+u*cos(a)-v*sin(a), hy+u*sin(a)+v*cos(a))
    if m.detail:
        # Alternating mowing bands, clipped to the level grass.
        for k in range(7):
            u = 39+k*9
            band = clip(ring(flat), *at(u, 0), cos(a), sin(a))
            band = clip(band, *at(u+4.5, 0), -cos(a), -sin(a))
            if len(band) > 2:
                m.cap(band, 1.06, turf("65a34f"))
    clay_ = clay("c98458")
    steps = 22 if m.detail else 9
    arc = [at(13.04+28.96*cos(t), 13.04+28.96*sin(t))
           for t in [radians(-30.4+i*150.8/steps) for i in range(steps+1)]]
    m.cap([at(-1.6, -1.6), at(29, -1.6)]+arc[1:-1]+[at(-1.6, 29)], 1.14, clay_)
    m.cap([at(1.6, 1.6), at(25.6, 1.6), at(25.6, 25.6), at(1.6, 25.6)], 1.22, turf("63a34e"))
    m.cap(circle(*at(0, 0), 4, 20 if m.detail else 8), 1.26, clay_)
    m.column(*at(13.04, 13.04), 1.22, 2.74, .26, clay_, 16 if m.detail else 6, 1.4)
    for u, v in ((27.43, 0), (27.43, 27.43), (0, 27.43)):
        m.box(*at(u, v), 1.26, .7, .7, .14, CREAM, a, bottom=False)
    for u, v, pole in ((1, 0, 2.7), (0, 1, 2.9)):
        def strip(d0, z0, d1, z1):
            k = .13
            pts = [(*at(u*d+v*t, v*d+u*t), z) for d, t, z in
                   ((d0, -k, z0), (d1, -k, z1), (d1, k, z1), (d0, k, z0))]
            up(m, *pts, CREAM)
        level, z = (74, 1.3) if u else (72, 1.75)
        strip(4, 1.3, level if u else 60, 1.3)
        if v:
            strip(60, 1.3, level, z)
        strip(level, z, 101.6, pole+.15)
        m.column(*at(u*102, v*102), pole, .16, 14, metal("f1cf4b"), 6)
    # Padded field walls. The outfield runs green between the two corners.
    for i in range(n):
        j = (i+1) % n
        out = 15 <= i <= 21
        z, t = min(rim[i], rim[j]), (2.1 if out else .7)
        drop(m, edge[i], edge[j], z-.4, max(rim[i], rim[j])+t, GREEN if out else "8f3a35")
    # Dugouts on the two base lines.
    for a_, b_ in (((44.6, -36), (50.6, -21)), ((66, -88.8), (82, -93.6))):
        w = m.wall(q(*a_), q(*b_))
        w.box(w.length/2, 1.2, w.length, 2.6, 1.7, DARK, 0, metal("456353"))


def bowl(m):
    for i, (s, t) in enumerate(zip(LEFT, LEFT[1:])):
        tier(m, s[0], t[0], s[1], t[1], ((4, 3.7), (3.7, 2.3), (2.3, 2.3))[i], 5.8, aisles=i == 2)
        s2, t2 = push(s[1], s[3], 2.4), push(t[1], t[3], 2.4)
        drop(m, s2, t2, 5, 14.2, DARK)
        drop(m, s[1], t[1], 13.6, 15.2, STEEL)
        tier(m, s[1], t[1], s[2], t[2], 15.2, 18.4, aisles=i != 1)
        drop(m, s[2], t[2], 18, 23.6, DARK)
        rear, back = along(s[3], s[4], .72), along(t[3], t[4], .72)
        tier(m, s[2], t[2], rear, back, 23.6, 31.4, aisles=i != 1)
        both(m, (*q(*rear), 20.6), (*q(*back), 20.6), (*q(*back), 32.2), (*q(*rear), 32.2), DEEP)
    for s, t in zip(GATE, GATE[1:]):
        tier(m, s[0], t[0], s[1], t[1], 2.3, 5.8)
        drop(m, push(s[1], s[3], 2.4), push(t[1], t[3], 2.4), 5, 14.2, DARK)
        drop(m, s[1], t[1], 13.6, 15.2, STEEL)
        tier(m, s[1], t[1], s[2], t[2], 15.2, 16.6, aisles=False)
        drop(m, s[2], t[2], 16.4, 23.4, DARK)
        tier(m, s[2], t[2], s[3], t[3], 23.4, 27.3)
    for i, (s, t) in enumerate(zip(MAIN, MAIN[1:])):
        tier(m, s[0], t[0], s[1], t[1], (2.2 if i < 11 else 3.4, 2.2 if i < 10 else 3.4), 5.8)
        drop(m, push(s[1], s[3], 2.4), push(t[1], t[3], 2.4), 5, 14.2, DARK)
        drop(m, s[1], t[1], 13.6, 15.2, STEEL)
        tier(m, s[1], t[1], s[2], t[2], 15.2, 16.8, aisles=False)
        drop(m, s[2], t[2], 16.4, 23.1, DARK)
        tier(m, s[2], t[2], s[3], t[3], 23.1, 28.3)
        rear, back = along(s[3], s[4], .7), along(t[3], t[4], .7)
        tier(m, s[3], t[3], rear, back, 29.2, 35.8)
        drop(m, s[3], t[3], 28.2, 29.3, STEEL)
        both(m, (*q(*rear), 27), (*q(*back), 27), (*q(*back), 36.8), (*q(*rear), 36.8), DEEP)
    # Walkway behind the lower seats.
    for part in (LEFT, GATE, MAIN):
        for s, t in zip(part, part[1:]):
            up(m, (*q(*s[1]), 5.75), (*q(*t[1]), 5.75), (*q(*push(t[1], t[3], 2.5)), 5.75),
               (*q(*push(s[1], s[3], 2.5)), 5.75), CONC)
    # Occupied suites sit behind the dark second level, a few rooms at a time.
    rows = [(s, t) for part in (LEFT, GATE, MAIN) for s, t in zip(part, part[1:])]
    for i, (s, t) in enumerate(rows):
        p, r = push(s[2], s[3], -.12), push(t[2], t[3], -.12)
        span = hypot(p[0]-r[0], p[1]-r[1])
        bays = int(span/5)
        for k in range(bays):
            on = (i*7+k*5) % 11 in (0, 4)
            if on or (m.detail and k % 2 == 0):
                a, b = along(p, r, (k+.15)/bays), along(p, r, (k+.75)/bays)
                drop(m, a, b, 18.9, 21.3, window("77644b") if on else GLASS)
    # Stair core where the left field decks turn toward the west gate.
    m.box(*q(25.2, 5.2), 4, 3.4, 6.6, 19.4, DEEP, radians(-16))
    # Closed ends of the grandstand, stepped with the decks.
    for s, z3, top in ((LEFT[0], 23.6, 31.4), (LEFT[-1], 23.6, 31.4), (MAIN[0], 23.1, 35.8),
                       (MAIN[-1], 23.1, 35.8)):
        f, d2, d3, inn, out = [q(*p) for p in s]
        rear = along(inn, out, .71)
        low = 1
        if s in (LEFT[-1], MAIN[0]):
            low = 22
        else:
            both(m, (*f, 1), (*d2, 1), (*d2, 5.7), (*f, 3.6), BRICK2)
            both(m, (*d2, 1), (*d3, 1), (*d3, 17), (*d2, 15.2), BRICK2)
        both(m, (*d3, low), (*rear, low), (*rear, top), (*d3, z3), BRICK2)


def canopy(m, stations, z, h, base):
    """Thin raised roof on an open steel frame, with braced bays along the street side."""
    inner = [q(*s[3]) for s in stations]
    outer = [q(*s[4]) for s in stations]
    n = len(stations)
    for i in range(n-1):
        a, b, c, d = inner[i], inner[i+1], outer[i], outer[i+1]
        up(m, (*a, z+h), (*b, z+h), (*d, z), (*c, z), ROOF)
        m.quad((*c, z-1.1), (*d, z-1.1), (*b, z+h-1), (*a, z+h-1), DEEP)
        m.quad((*b, z+h-1), (*a, z+h-1), (*a, z+h), (*b, z+h), STEEL)
        m.quad((*c, z-1.1), (*d, z-1.1), (*d, z), (*c, z), STEEL)
        span = hypot(c[0]-d[0], c[1]-d[1])
        bays = max(1, round(span/(9 if m.detail else 24)))
        for k in range(bays):
            u, v = k/bays, (k+1)/bays
            o, o2, p = along(c, d, u), along(c, d, v), along(a, b, u)
            m.beam((*o, base), (*o, z-1), .27, STEEL, 4)
            if m.detail:
                m.beam((*o, z-5.6), (*along(o, p, .55), z-1), .17, STEEL, 4)
                mid = along(o, o2, .5)
                m.beam((*o, z-4.3), (*along(o, mid, .5), z-2.1), .15, STEEL, 4)
                m.beam((*along(o, mid, .5), z-2.1), (*along(mid, o2, .5), z-2.1), .15, STEEL, 4)
                m.beam((*along(mid, o2, .5), z-2.1), (*o2, z-4.3), .15, STEEL, 4)
                m.beam((*p, z+h+.06), (*o, z+.06), .1, "666c78", 4)
    for s in (0, n-1):
        a, c = inner[s], outer[s]
        both(m, (*a, z+h-1), (*c, z-1.1), (*c, z), (*a, z+h), STEEL)


def facade(m, a, b, top, grade, n, seed=0):
    """Brick wall with deep, steel-framed openings between regular brick piers."""
    w = m.wall(q(*a), q(*b))
    w.panel(w.length/2, -.6, w.length, top+.6, BRICK, 0)
    w.box(w.length/2, top-.9, w.length+.2, .7, .9, TRIM)
    bay = w.length/n
    head = top-4.6
    for i in range(n):
        s = (i+.5)*bay
        ww = bay-3.1
        w.panel(s, grade+.4, ww, head-grade, GLASS, .1)
        floors = 4
        step = (head-grade)/floors
        for j in range(floors):
            if (i*5+j*3+seed) % 7 == 0:
                w.panel(s+(ww*.22 if j % 2 else -ww*.22), grade+.9+j*step, ww*.3, step*.55,
                        window("8a7352"), .16)
        if m.detail:
            for j in range(1, floors):
                w.box(s, grade+.3+j*step, ww, .3, .45, STEEL, .2)
            for u in (-.25, 0, .25):
                w.panel(s+u*ww, grade+.4, .2, head-grade, STEEL, .2)
            w.box(s, head+.4, ww+.5, .4, .45, TRIM, .1)
            w.panel(s, top-2.9, ww*.92, .55, BRICK2, .08)


def pier(m, x, y, w, d, top, grade, faces, base=-.6):
    """Square gate pier with a tall arched light, stone blocks and a flared cornice."""
    x, y = q(x, y)
    body = rectangle(x, y, w-.8, d-.8, A)
    m.prism(body, base, top-2.1, BRICK, cap=False)
    m.prism(body, top-2.1, top-.7, TRIM, cap=False, roof=rectangle(x, y, w+.6, d+.6, A))
    m.prism(rectangle(x, y, w+.6, d+.6, A), top-.7, top, TRIM, cap="d9d2c5")
    for i in faces:
        wall = m.walls(body)[i]
        c = wall.length/2
        h = top-6-grade
        wall.arch(c, grade+3.4, 4.1, h-1.4, GLASS, .1, 10 if m.detail else 4)
        # Louvred head, two occupied landings and a green entrance canopy.
        wall.panel(c-.9, grade+8+(x+y) % 5, 1.5, 1.5, window("8f7a57"), .17)
        if m.detail:
            for j in range(1, 7):
                wall.box(c, grade+3.4+j*(h-5)/6, 4.1, .2, .22, STEEL, .14)
            for u in (-1, 0, 1):
                wall.panel(c+u, grade+3.4, .13, h-3.6, STEEL, .16)
            for u in (-.36, .36):
                wall.panel(c+u*wall.length, top-5.2, 1.05, 1.05, TRIM, .1)
            wall.box(c, grade+2.8, 5.4, 2.2, .35, GREEN, 1.1)


def curve(m, points, top, grade):
    for i, (a, b) in enumerate(zip(points, points[1:])):
        w = m.wall(q(*a), q(*b))
        w.panel(w.length/2, -.6, w.length, top+.6, BRICK, 0)
        w.panel(w.length/2, top-.9, w.length, .9, TRIM, .12)
        w.panel(w.length/2, grade+1, w.length*.62, top-grade-6, GLASS, .1)
        if m.detail:
            for j in (1, 2, 3):
                w.box(w.length/2, grade+1+j*(top-grade-6)/4, w.length*.62, .2, .35, STEEL, .16)
        if i % 2:
            w.panel(w.length*.45, grade+7.4, w.length*.22, 2, window("8a7352"), .2)


def shell(m):
    south = [(-20.3, -24.5), (-33.8, -73), (-37.6, -83), (-40, -98), (-39, -108), (-35, -117),
             (-28, -125), (-20, -130), (-12, -128.4), (47, -145.2), (54, -147), (79, -154),
             (87, -156.9), (144.5, -174), (155, -181), (166, -181), (175, -176.5), (181, -169.5),
             (185, -162), (187.6, -156), (203.4, -101)]
    m.cap(ring(south+[along(s[3], s[4], .69) for s in MAIN[::-1]]), 27.2, DECK)
    north = [(112, 62.5), (54, 78.3), (47, 82), (40, 82.4), (30, 80), (21, 73), (15.5, 65),
             (8.5, 52), (-2.6, 21)]
    m.cap(ring(north+[along(s[3], s[4], .71) for s in LEFT[::-1]]), 20.7, DECK)
    plaza = [(17, 24), (5, 21), (-6.5, 9), (-13.5, -13.5), (-20.5, -28.5), (-8.6, -34), (3, -37),
             (9, -17), (21, 6), (24, 13)]
    m.cap(ring(plaza), 27.2, DECK)
    a, b = q(17, 24), q(-2.6, 21)
    both(m, (*a, 20), (*b, 20), (*b, 27.2), (*a, 27.2), BRICK2)
    # Street fronts.
    facade(m, south[0], south[2], 28, 3.2, 4, 1)
    curve(m, south[3:8], 28, 1.2)
    facade(m, south[8], south[9], 31, .8, 5, 3)
    facade(m, south[10], south[11], 31, .4, 2, 5)
    facade(m, south[12], south[13], 31, .8, 5, 2)
    curve(m, south[14:19], 28, 4.8)
    facade(m, south[19], south[20], 28, 5.4, 4, 4)
    facade(m, (112, 62.5), (54, 78.3), 24.5, 6.3, 5, 6)
    curve(m, north[2:7], 24.6, 5.5)
    facade(m, north[7], north[8], 24.5, 4.8, 3, 3)
    # Raised roofs over the street-side rooms.
    for a, b, d, z, t in (((-10, -128.6), (45, -144.2), 8.5, 27.2, 31),
                          ((56, -147.2), (77, -153), 8.5, 27.2, 31),
                          ((89, -157), (142, -172.8), 8.5, 27.2, 31),
                          ((111, 62.3), (56, 77.3), 9.5, 20.7, 24.1)):
        w = m.wall(q(*a), q(*b))
        w.box(w.length/2, z, w.length, d, t-z, BRICK2, -d/2, "cdc9bf")
    for x, y, w, d, z, t, a in ((-27, -107, 11, 12, 27.2, 30.9, -.3),
                                (165, -167, 15, 13, 27.2, 30.8, .55),
                                (128, -154.5, 14.5, 5.5, 27.2, 30.3, -.03),
                                (41, 56, 20, 14, 20.7, 24.1, .72),
                                (26, 40, 11, 7, 20.7, 23.8, .72)):
        x, y = q(x, y)
        m.box(x, y, z, w, d, t-z, BRICK2, a, top="c5c4bd")
        if m.detail:
            m.box(x, y, t, w*.3, d*.3, .1, "9da3a4", a)
    # Rear cores behind the main canopy.
    for x, y, a in ((-16, -55, 1.4), (-16, -71, 1.5), (-13.5, -83, 1.9), (-9.5, -94, 2.),
                    (-3, -106, 2.2)):
        m.box(*q(x, y), 27.2, 8, 3.6, 3.7, DEEP, a)
    west, southside, east, northside = 3, 0, 1, 2
    for p in ((49, 76, 10.8, 11, 32, 5.9, (northside,)), (14, 60, 11.5, 10.5, 32, 5, (west,)),
              (-.7, 14.5, 14, 12, 35.9, 4.7, (west, southside, northside)),
              (-12.5, -22.5, 14, 13, 35.9, 4.2, (west, northside, southside)),
              (-33, -89, 13, 13, 32, 1.6, (west,)), (-15.6, -124, 10.6, 12, 32, .6, (southside,)),
              (50.6, -143.6, 10.8, 11, 32, .3, (southside,)),
              (83, -153, 10.8, 11, 32, .2, (southside,)),
              (148.6, -176.6, 11, 13, 32, 3.8, (southside,)),
              (182.5, -157, 11, 11, 32.2, 5, (east,)),
              (204, -92.4, 14, 13, 35.7, 6.3, (east, northside, southside)),
              (118.3, 56.7, 12.4, 12, 33.6, 7.2, (northside, east))):
        pier(m, *p)


def gate(m):
    """The west entrance: a bridge-like steel arch and two galleries between brick piers."""
    w = m.wall(q(-6.9, 8.6), q(-13.2, -15.5))
    L = w.length
    c = L/2
    # Recessed concourse wall and doors.
    w.box(c, 0, L+4, .5, 27, BRICK2, -7.5)
    w.box(c, 13.9, L+1, 7.4, .4, DARK, -3.7)
    for i in range(7):
        s = (i+.5)*L/7
        w.panel(s, 4.7, L/7-.8, 4.1, window("a78a5d") if i in (1, 3, 5) else GLASS, -7.1)
        w.panel(s, 20.4, L/7-1.1, 4.4, window("8a7352") if i in (2, 6) else GLASS, -7.1)
    for z, h in ((18.9, 1.1), (26.2, 1.2)):
        w.box(c, z, L+1, 1.1, h, STEEL, .1)
    n = 10
    def arch(t, dz=0):
        u = 2*t-1
        return 9.2+dz+6.4*(1-u*u)
    for i in range(n+1):
        s = i*L/n
        w.box(s, arch(i/n, 1.4), .38, .4, 26.4-arch(i/n, 1.4), STEEL, .1)
    steps = 20 if m.detail else 6
    for off in ((0, 1.5) if m.detail else (.6,)):
        for i in range(steps):
            m.beam(w.pt(L*i/steps, arch(i/steps, off), .3),
                   w.pt(L*(i+1)/steps, arch((i+1)/steps, off), .3), .27 if m.detail else .6, STEEL, 4)
    if m.detail:
        for i in range(steps):
            t = i/steps
            m.beam(w.pt(L*t, arch(t, 1.5*(i % 2)), .3),
                   w.pt(L*(t+1/steps), arch(t+1/steps, 1.5*(1-i % 2)), .3), .13, STEEL, 4)
        for i in range(n):
            a, b = i*L/n, (i+1)*L/n
            for z in (17.9, 25.2):
                m.beam(w.pt(a, z, .2), w.pt((a+b)/2, z+.9, .2), .13, STEEL, 4)
                m.beam(w.pt((a+b)/2, z+.9, .2), w.pt(b, z, .2), .13, STEEL, 4)
            m.beam(w.pt(a, 21.1, .4), w.pt(b, 21.1, .4), .07, STEEL, 4)
        for s in (L*.2, L*.5, L*.8):
            m.light(*w.pt(s, 8.5, -3), 9, "ffc98a")
    # Rooftop pavilion with plain green end canopies. Its real sign is left out.
    x, y = q(-1.7, -4)
    m.box(x, y, 27.2, 13, 20, 3.4, BRICK2, A, top=metal("8f5b49"))
    for v in (-10.5, 10.5):
        hip(m, *q(-6+sin(-A)*v, -2.6+cos(A)*v), 29.4, 3.4, 3.4, 1.3, metal("2d5b49"))


def tower(m, x, y, dx, dy, base, pole=0):
    """Twin latticed legs, an arched tie and two lamp banks. The banks face the field."""
    x, y = q(x, y)
    a = atan2(dy, dx)
    c, s = cos(a), sin(a)
    # The face normal (s,-c) must point to the middle of the field.
    if -x*s+y*c < 0:
        a += pi
        c, s = -c, -s
    def at(u, v, z):
        return (x+u*c+v*s, y+u*s-v*c, z)
    for side in (-1, 1):
        mid = side*5.7
        for u in (-.8, .8):
            for v in ((-1.1, 1.1) if m.detail else (0,)):
                m.beam(at(mid+u, v, base), at(mid+u, v, 59.4), .2 if m.detail else .32, STEEL,
                       4 if m.detail else 3)
        z = base+2.4
        k = 0
        while z < 48.5:
            if m.detail:
                for v in (-1.1, 1.1):
                    m.beam(at(mid-.8, v, z), at(mid+.8, v, z), .12, STEEL, 4)
                    m.beam(at(mid-.8, v, z-2.4), at(mid+.8, v, z), .08, STEEL, 3)
                m.beam(at(mid-.8, -1.1, z), at(mid-.8, 1.1, z), .1, STEEL, 3)
            elif k % 5 == 0:
                m.beam(at(mid-.8, 0, z), at(mid+.8, 0, z), .3, STEEL, 3)
            z += 2.4
            k += 1
        head = side*5.1
        if m.detail:
            for i in range(7):
                zz = 50.2+i*1.36
                m.box(*at(head, 1.2, zz-.42), 4.4, .3, .16, STEEL, a)
                for j in range(5):
                    u = head-1.8+j*.9
                    p = [at(u-.33, 1.55, zz-.28), at(u+.33, 1.55, zz-.28),
                         at(u+.33, 1.45, zz+.5), at(u-.33, 1.45, zz+.5)]
                    m.quad(*p, LAMP)
                    m.quad(*p[::-1], DEEP)
        else:
            for i in range(4):
                p = [at(head-2.1, 1.5, 50+i*2.4), at(head+2.1, 1.5, 50+i*2.4),
                     at(head+2.1, 1.5, 51+i*2.4), at(head-2.1, 1.5, 51+i*2.4)]
                m.quad(*p, LAMP)
                m.quad(*p[::-1], DEEP)
        m.box(*at(head, 0, 59.5), 4.6, 3.2, .5, STEEL, a)
    for z in (48.8, 58.6):
        m.box(*at(0, 0, z), 14.4, 2.6 if z < 50 else 1, .4, STEEL, a)
    pts = [(-4.8, 45.6), (-3.2, 47.4), (0, 48.4), (3.2, 47.4), (4.8, 45.6)]
    for (u, z), (v, t) in zip(pts, pts[1:]):
        m.beam(at(u, 0, z), at(v, 0, t), .2, STEEL, 4)
    if pole:
        m.beam((*q(192.5, -94.2), 59.8), (*q(192.5, -94.2), pole), .1, STEEL, 4)


def outfield(m):
    # Bullpens in both corners.
    for pts, zs in (([(112.6, 29), (137, 21), (139, 27.6), (114.4, 35)], (3.3, 4.1, 4.7, 3.8)),
                    ([(165.3, -73), (171.5, -75.5), (179.4, -51.6), (172, -49)], (2.9, 3.5, 4.4, 3.5))):
        r = [(*p, z) for p, z in zip(ring(pts), zs)]
        up(m, *r, turf("5b9a48"))
        for a, b in edges(r):
            both(m, (*a[:2], 1), (*b[:2], 1), (*b[:2], b[2]+1.7), (*a[:2], a[2]+1.7), GREEN)
        for t in (.1, .9):
            x, y, z = along(along(r[0], r[3], .5), along(r[1], r[2], .5), t)
            m.column(x, y, z-.2, 1.5, .36, clay("c98458"), 8)
    for a, b, c, d, z, t in (((114.4, 36), (139, 28.5), (117, 47), (142, 42), 5.8, 8.8),
                             ((139, 28.5), (138, 20.5), (142, 42), (152, 37), 5.9, 8.8),
                             ((138, 20.5), (157, -.8), (152, 37), (167.5, 9), 5.6, 8.9),
                             ((170, -21.5), (172.5, -47), (182, -14.5), (187, -53), 5.4, 7.6),
                             ((182, -14.5), (187, -53), (193.3, -14.3), (198.4, -52), 9, 12.6),
                             ((180, -52.5), (172.5, -76.5), (198.4, -55), (191, -79), 5.4, 12),
                             ((172.5, -76.5), (160.8, -88.2), (191, -79), (187, -91), 5, 12)):
        tier(m, a, b, c, d, z, t)
    drop(m, (187, -53), (182, -14.5), 6.5, 9.4, DARK)
    # Grass batter's eye below the centre field pavilion.
    up(m, (*q(157.5, -1), 5.2), (*q(169.7, -21), 5.2), (*q(182, -13), 8.6), (*q(168.5, 6), 8.6),
       turf("487f3e"))
    for a, b, z in (((187, -91), (191, -79), 12.4), ((191, -79), (198.4, -55), 12.4),
                    ((198.4, -52), (193.3, -14.3), 13)):
        both(m, (*q(*a), 4), (*q(*b), 4), (*q(*b), z), (*q(*a), z), BRICK2)
    for p, t in ((((182, -14.5), (193.3, -14.3)), 12.6), (((187, -53), (198.4, -53)), 12.6)):
        a, b = q(*p[0]), q(*p[1])
        both(m, (*a, 4), (*b, 4), (*b, t), (*a, 9), BRICK2)
    # Pavilions and roof deck beyond centre field.
    for x, y, w, d, eave, h, a in ((183, 0, 22, 9.5, 17.6, 2.1, radians(-61)),
                                   (170, 16.5, 11.5, 10.5, 14, 1.9, radians(-42))):
        x, y = q(x, y)
        m.box(x, y, 6, w-1.6, d-1.6, eave-6, BRICK2, a, top=False)
        m.box(x, y, eave, w, d, .4, STEEL, a, top=metal("355f50"))
        m.box(x, y, eave+.4, w*.6, d*.5, h-.4, metal("44705f"), a)
        for i, w_ in enumerate(m.walls(rectangle(x, y, w-1.6, d-1.6, a))):
            k = max(2, round(w_.length/3.6))
            for j in range(k):
                w_.panel((j+.5)*w_.length/k, 11, w_.length/k-.8, 2.4,
                         window("73624a") if (i+j*2) % 5 == 0 else GLASS, .1)
    m.prism(ring([(204.5, -50.5), (214.6, -15), (201, -10)]), 4, 17, BRICK2,
            cap=metal("8d8377"))
    # Scoreboards face home plate. The screens are blank colour fields.
    for a, b, z, t, main in (((195.8, -14.2), (201.4, -50), 15.4, 31, True),
                             ((197, -57), (190.8, -79), 16.4, 31, False)):
        w = m.wall(q(*b), q(*a))
        if w.xy(0, 1)[0] > w.xy(0, 0)[0]:
            w = m.wall(q(*a), q(*b))
        L = w.length
        w.box(L/2, z, L, 2.6, t-z, STEEL, -.6)
        for i in range(5):
            s = L*(i+.5)/5
            m.beam(w.pt(s, 5, -1), w.pt(s, z, -1), .4, STEEL, 4)
        parts = ((.5, .44, .12, .82, "35718f"), (.13, .2, .12, .82, "7a3038"), (.87, .2, .12, .82, "2c4a5c")) \
            if main else ((.5, .92, .42, .5, "2c5268"), (.5, .92, .08, .28, "6f3036"))
        for u, ww, v, hh, color in parts:
            w.panel(L*u, z+(t-z)*v, L*ww, (t-z)*hh, display(color), .75)
        if main:
            m.beam(w.pt(L*.36, 31, -.4), w.pt(L*.5, 34.6, -.4), .3, STEEL, 4)
            m.beam(w.pt(L*.64, 31, -.4), w.pt(L*.5, 34.6, -.4), .3, STEEL, 4)
            m.beam(w.pt(L*.5, 31, -.5), w.pt(L*.5, 37.4, -.5), .3, STEEL, 4)
            if m.detail:
                w.clock(L*.5, 34.6, 2.1, .2, face=washed("f6efdc"))
            else:
                w.box(L*.5, 32.8, 3.8, .4, 3.8, CREAM, .1)
        if m.detail:
            back = m.wall(w.b, w.a)
            for i in range(8):
                back.box(L*(i+.5)/8, z, .3, .4, t-z, DEEP, 2.1)
            for zz in (z+4, z+8, z+12):
                back.box(L/2, zz, L, .3, .3, DEEP, 2.1)
    # Low concourse buildings and gates along the north and east streets.
    for x, y, w, d, t, g, a in ((197, 25.6, 47, 8, 14, 7.6, -29.3), (165, 44.5, 20, 7, 12.3, 7.6, -13),
                                (135, 52, 11, 5, 10.8, 7.2, -15), (220, -38, 46, 7.6, 13.2, 6.6, 74),
                                (211.8, -74, 20, 6.6, 11.3, 6.2, 76)):
        x, y = q(x, y)
        r = rectangle(x, y, w, d, radians(a))
        m.prism(r, 4, t-.6, BRICK, cap=False)
        m.prism(rectangle(x, y, w+.6, d+.6, radians(a)), t-.6, t, TRIM, cap=metal("6b7072"))
        for k, wall in enumerate(m.walls(r)):
            if k % 2:
                continue
            n = max(2, round(w/5.5))
            for i in range(n):
                on = (i*3+k) % 7 == 1
                wall.panel((i+.5)*w/n, g+.5, w/n-1.5, max(1.8, t-g-2.6),
                           window("8f7853") if on else GLASS, .08)
    with m.drape():
        m.cap(ring([(109, 55), (107, 31), (113, 29.5), (117, 47), (134, 44.5), (150, 39.5), (163, 26), (169, 10), (190, -9),
                    (201, -9), (214, -13), (223, -16), (222, 9), (176, 36), (152, 45), (126, 53), (118, 56)]),
              .12, pavers("c4b5a2"))
        m.cap(ring([(206, -52), (215, -18), (218, -18), (208, -66), (207, -84), (197, -84), (185, -90),
                    (174, -88), (161, -88.5), (165, -73), (171, -49), (187, -53), (199, -56)][::-1]),
              .12, pavers("c4b5a2"))


def pennants(m):
    """Plain cloth flags on the canopy edge."""
    for i in (1, 3, 5, 7, 9, 10, 11):
        x, y = q(*MAIN[i][4])
        m.beam((x, y, 40), (x, y, 45.6), .1, CREAM, 3)
        both(m, (x, y, 43.8), (x+2.5, y+.5, 43.9), (x+2.5, y+.5, 45.2), (x, y, 45.4),
             washed(("c5383d", "f3ead6", "3d5877")[i % 3]))


def build(m):
    field(m)
    bowl(m)
    canopy(m, LEFT, 34.6, .3, 20.7)
    canopy(m, MAIN, 40, 1, 27.2)
    shell(m)
    gate(m)
    outfield(m)
    pennants(m)
    for p in ((8.9, 11.1, .33, .94, 27.2), (-2.8, -25.8, .3, .95, 27.2), (114.8, 48.6, .97, -.23, 7),
              (50.4, -134.6, .96, -.29, 27.2), (88.3, -144.7, 1, -.04, 27.2),
              (193.6, -89.1, .29, .96, 7, 62.9)):
        tower(m, *p)
