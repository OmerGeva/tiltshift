"""Pale granite bays step up all four sides to an open, sloping metal crown."""
from art import ashlar, glass, metal, rectangle, warm, window

PLACE = dict(name="351 Jay Street", at=[-73.98671964, 40.69322652], angle=-1.898,
             group="tower", order=153, detail=84, view=[0, 4, 54, 17.5, 57, -140],
             anchor=[0, 6, 115], replace=[[1.11, -1.97, 9, 9]])

STONE = ashlar("d2c5bb")
COPING = "ddd0c4"
PAVERS = "bba793"
PALE = "d5dadd"
SCREEN = metal("a9b4ba")
STEEL = metal("d3d9db")
PANE = glass("42566a")

# Roof planes in metres. The tower is a cross in plan above its corner blocks.
W, E, S, N = -22.2, 23.2, -27.5, 39.5
CW, CE, CS, CN = -17.2, 18.5, -22.7, 34.9           # inner corners
BW, BE, BS, BN = -6.3, 7.0, -7.9, 20.2              # wide bays
TW, TE, TS, TN = -4.6, 5.6, -6.8, 18.9              # bays at the top floor
RIM = [(-11.2, -16.1), (11.8, -16.1), (11.8, 28.1), (-11.2, 28.1)]

SITE = [(-32.1, -51), (32.4, -51), (32.4, 49.2), (-13.2, 49.2), (-13.2, N), (W, N),
        (W, 31.4), (-32.1, 31.4)]
WINGS = [(W, S), (E, S), (E, -18.6), (32.4, -18.6), (32.4, 30.1), (E, 30.1), (E, N),
         (14.3, N), (14.3, 43.5), (-13.2, 43.5), (-13.2, N), (W, N), (W, 31.4),
         (-32.1, 31.4), (-32.1, -18.6), (W, -18.6)]
CAPS = [(W, S), (E, S), (E, -18.6), (32.4, -18.6), (32.4, 30.1), (E, 30.1), (E, N),
        (W, N), (W, 31.4), (-32.1, 31.4), (-32.1, -18.6), (W, -18.6)]
CROSS = [(CW, S), (CE, S), (CE, CS), (E, CS), (E, CN), (CE, CN), (CE, N), (CW, N),
         (CW, CN), (W, CN), (W, CS), (CW, CS)]
CORE = [(BW, S), (BE, S), (BE, CS), (CE, CS), (CE, BS), (E, BS), (E, BN), (CE, BN),
        (CE, CN), (BE, CN), (BE, N), (BW, N), (BW, CN), (CW, CN), (CW, BN), (W, BN),
        (W, BS), (CW, BS), (CW, CS), (BW, CS)]


def pane(key, j, k):
    """The same scattered rooms glow at both scales."""
    n = (key*73 + j*151 + k*197 + (j*k*31) + (k//3+j)*key*11) % 29
    return window("5b6f80") if n in (3, 17) else warm("56616b") if n == 9 else PANE


def openings(w, key, a, b, z, h, floors, count, width, *, tall=.52, pale=()):
    """Punched windows in a run from a to b. Selected columns get pale spandrels."""
    step = (b-a)/count
    for k in range(count):
        s = a+(k+.5)*step
        for j in range(floors):
            sill = z+(j+.25)*h
            w.panel(s, sill, width, h*tall, pane(key, j, k), .07)
            if k in pale and j < floors-1:
                w.panel(s, sill+h*tall, width, h*(1-tall), PALE, .06)


def coping(m, ring, z, skip=()):
    for i, w in enumerate(m.walls(ring)):
        if i not in skip:
            w.panel(w.length/2, z-.5, w.length, .5, COPING, .12)


def podium(m):
    m.prism(SITE, -3.4, 18.8, STONE, PAVERS)
    for i, w in enumerate(m.walls(SITE)):
        if i == 0:                                 # shared with the older block
            continue
        n = max(1, round(w.length/6.3))
        step = w.length/n
        door = 8 if i == 7 else None
        for k in range(n):
            s = (k+.5)*step
            if door is not None and k in (3, 4):
                continue
            w.panel(s, .2, step-1.7, 6.2, warm("51473f") if (k+i) % 4 == 1 else glass("35424e"), .07)
            w.panel(s, 8.4, min(3.7, step-1.7), 3.2, pane(i+31, 0, k), .07)
            for side in (-1, 1):
                w.panel(s+side*1.2, 14, 1.55, 2.5, pane(i+37, side, k), .07)
            if m.detail:
                w.panel(s, 8.4, .14, 3.2, STEEL, .12)
                w.panel(s, 4.4, step-1.7, .22, STEEL, .12)
                w.panel(s, 13.72, 4.2, .28, COPING, .16)
        if m.detail:
            for k in range(n+1):
                s = min(max(k*step, .84), w.length-.84)
                if door is None or k != 4:
                    w.panel(s, -.3, 1.6, 1.3, "9a6353", .1)
            w.panel(w.length/2, 7.15, w.length, .2, "b8a89b", .09)
        if door is not None:                       # tall lobby screen on Jay Street
            s = 4*step
            w.panel(s, .1, 9.4, 12.2, glass("48606f"), .1)
            w.panel(s, .3, 8.8, 3.1, warm("75624e"), .13)
            w.box(s, 12.3, 10.8, 1.1, 1.8, metal("626d75"), .55)
            if m.detail:
                for k in range(6):
                    w.panel(s-4.7+k*1.88, .1, .18, 12.2, STEEL, .2)
                for z in (3.4, 5.7, 8, 10.2):
                    w.panel(s, z, 9.4, .18, STEEL, .18)
    coping(m, SITE, 18.8)


def wings(m):
    m.prism(WINGS, 18.8, 25.9, STONE, PAVERS)
    m.prism(CAPS, 25.9, 27.3, STONE, PAVERS)
    for i, w in enumerate(m.walls(WINGS)):
        n = max(1, round(w.length/3.1))
        openings(w, i+3, 0, w.length, 18.5, 4.1, 2, n, 1.55, tall=.56,
                 pale=range(n) if i in (3, 8, 13) else ())
    coping(m, CAPS, 27.3)
    coping(m, WINGS, 25.9, [i for i in range(16) if i not in (7, 8, 9)])


def tower(m):
    base = [(W, S), (E, S), (E, N), (W, N)]
    m.prism(base, 27.3, 36.2, STONE, PAVERS)
    for i, w in enumerate(m.walls(base)):
        openings(w, i+20, 0, w.length, 27.3, 4.45, 2, round(w.length/3), 1.75)
    coping(m, base, 36.2)

    m.prism(CROSS, 36.2, 76.5, STONE, PAVERS)
    m.prism(CORE, 76.5, 97.7, STONE, "a4aaa4")
    joints = {0: (BW, BE, CW, 1), 3: (BS, BN, CS, 1), 6: (BE, BW, CE, -1), 9: (BN, BS, CN, -1)}
    for i, w in enumerate(m.walls(CROSS)):
        if i not in joints:
            openings(w, i+40, 0, w.length, 36.2, 4.03, 10, 1, 1.9)
            continue
        a, b, start, sign = joints[i]
        a, b = (a-start)*sign, (b-start)*sign
        side = 3 if i in (0, 6) else 5
        mid = 5 if i in (0, 6) else 9
        openings(w, i+40, .3, a-.3, 36.2, 4.03, 10, side, 1.85)
        openings(w, i+50, a+.3, b-.3, 36.2, 4.03, 10, mid, 1.75, pale=range(1, mid-1, 2))
        openings(w, i+60, b+.3, w.length-.3, 36.2, 4.03, 10, side, 1.85)
        for s in (a, b):                           # shadow joints beside each bay
            w.panel(s, 36.2, .42, 39.8, "77706b", .1)
    coping(m, CROSS, 76.5, (0, 3, 6, 9) if not m.detail else ())

    for i, w in enumerate(m.walls(CORE)):
        bay = i % 5 == 0
        n = (5 if i in (0, 10) else 9) if bay else max(1, round(w.length/3.6))
        openings(w, i+80, .3, w.length-.3, 76.5, 4.24, 5, n, 1.75 if bay else 2.6,
                 pale=range(1, n-1, 2) if bay else ())
    coping(m, CORE, 97.7)

    for j, (x0, x1, y0, y1) in enumerate([(TW, TE, S, -15.5), (11, E, TS, TN),
                                          (TW, TE, 27.5, N), (W, -10.5, TS, TN)]):
        ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
        m.prism(ring, 97.7, 104.4, STONE, PAVERS)
        for i, w in enumerate(m.walls(ring)):
            if i == (j+2) % 4:
                continue                           # buried in the crown
            n = max(2, round(w.length/3.3))
            step = w.length/n
            for k in range(n):
                w.panel(step*(k+.5), 98.7, 2.5, 4.5, pane(j+91, i, k), .07)
                if m.detail:
                    w.panel(step*(k+.5), 98.7, .13, 4.5, STEEL, .12)
                    w.panel(step*(k+.5), 101.6, 2.5, .13, STEEL, .12)
        coping(m, ring, 104.4)


def crown(m):
    """A sloping screen around an open well of cooling plant."""
    (x0, y0), (x1, y1) = RIM[0], RIM[2]
    skirt = [(x0-3.2, y0-3.2), (x1+3.2, y0-3.2), (x1+3.2, y1+3.2), (x0-3.2, y1+3.2)]
    inner = [(x0+.9, y0+.9), (x1-.9, y0+.9), (x1-.9, y1-.9), (x0+.9, y1-.9)]
    m.sides(skirt, 97.7, RIM, 113.2, SCREEN)
    m.cap(RIM, 113.2, STEEL, [inner])
    m.sides(inner[::-1], 108.5, inner[::-1], 113.2, "7f898e")
    m.cap(inner, 108.5, "666e72")
    for x, y, w, d, top in [(.4, 9.4, 11.8, 16.8, 112.7), (2.1, -10, 6.6, 6.1, 112.3),
                            (6.1, 22.7, 7.2, 7.4, 112.5)]:
        m.box(x, y, 108.5, w, d, top-108.5, "a7a9a6", bottom=False)
    fans = [(x, y) for x in (-8, 8.7) for y in (-1.5, 3, 7.5, 12, 16.5)]
    fans += [(-7.6, 23.3), (-2.4, 23.3), (-7, -10.5)]
    if not m.detail:
        return
    for x, y in fans:
        m.column(x, y, 108.5, 1.85, 2.4, "8d979b", 12)
        m.column(x, y, 110.9, 1.5, .1, "3f484d", 12)
        m.column(x, y, 111, .42, .16, STEEL, 6)
    for i in range(4):                             # ribs on the metal slopes
        a, b, c, d = skirt[i], skirt[(i+1) % 4], RIM[i], RIM[(i+1) % 4]
        n = 14 if i % 2 == 0 else 24
        for k in range(n+1):
            t = k/n
            m.beam((a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t, 97.7),
                   (c[0]+(d[0]-c[0])*t, c[1]+(d[1]-c[1])*t, 113.2), .07, STEEL, 3)
    z = 113
    for a, b in [((-10.3, -8), (-2, -15.2)), ((10.9, -8), (2.6, -15.2)),
                 ((-10.3, 20), (-2, 27.2)), ((10.9, 20), (2.6, 27.2)),
                 ((-10.3, -5.6), (10.9, -5.6)), ((-10.3, 18.7), (10.9, 18.7))]:
        m.beam((*a, z), (*b, z), .2, STEEL, 4)


def terraces(m):
    """Plant on the south podium. Railings follow the public edges."""
    screen = rectangle(-.4, -40.1, 30.3, 6.6)
    m.prism(screen, 18.8, 23.3, STONE, "8d8f8c")
    m.box(-.4, -34, 18.8, 11, 3.5, 3.2, "d6d9d8", bottom=False)
    m.box(26, -27, 18.8, 3, 11.5, 2.8, "d6d9d8", bottom=False)
    m.box(-22.4, -38.8, 18.8, 9.4, 3, 2.7, "b9b2a7", bottom=False)
    if not m.detail:
        return
    for x, y in ((18.5, -39.5), (21.5, -39.5), (24.5, -39.5), (19, -44), (22.5, -44)):
        m.box(x, y, 18.8, 2, 2.4, 1.9, "c9cecf", bottom=False)
    for path, z in [([(-31.8, -18.9), (-31.8, -50.7)], 18.8),
                    ([(32.1, -50.7), (32.1, -18.9)], 18.8),
                    ([(32.1, 30.4), (32.1, 48.9), (-12.9, 48.9), (-12.9, 43.8)], 18.8),
                    ([(-21.9, 31.1), (-31.8, 31.1), (-31.8, -18.3), (-22.5, -18.3)], 27.3),
                    ([(23.5, -18.3), (32.1, -18.3), (32.1, 29.8), (23.5, 29.8)], 27.3)]:
        m.rail([(*p, z+.95) for p in path], .06, STEEL, 3)


def build(m):
    podium(m)
    wings(m)
    tower(m)
    crown(m)
    terraces(m)
