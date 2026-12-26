"""Royal Opera House, Covent Garden: Barry's 1858 theatre, the Floral Hall,
the 1982 west extension and the 1999 ranges on the Piazza and Bow Street.

The plan is written in a street frame. X runs along Bow Street from the
Russell Street corner, Y runs back toward James Street. `build` moves the
finished mesh so the map position sits near the middle of the block.
"""
from math import cos, pi, sin
from zlib import crc32

from art import (along, ashlar, glass, metal, pavers,
                 standing_seam, warm, washed)

CX, CY = 57, 45


def local(points):
    return [[round(x - CX, 2), round(y - CY, 2)] for x, y in points]


# Corners of the block, from the generalized OS outline.
# The James Street side runs about a metre past it to take in the projecting shops.
BLOCK = [(0, 0), (113.4, 0), (112.8, 73), (111.6, 111.4), (75, 113.6), (46.3, 115.2), (41.9, 54.9), (3.8, 57)]
LOT = [(-.4, -.4), (113.8, -.4), (113.2, 73), (112, 111.8), (75, 114), (45.9, 115.6), (41.5, 55.3), (3.4, 57.4)]

PLACE = dict(
    name="Royal Opera House",
    at=[-0.1224, 51.5128235],
    angle=129.43,
    group="attraction",
    view=[8, -22, 14, 18.0, 58, -92],
    detail=60,
    replace=[local(BLOCK)],
    lot=dict(ground=local(LOT), surface="plaza"),
)

CREAM = "ebe2d1"
TRIM = "f4ecdd"
FLOOD = washed("f1e9da")       # floodlit portico columns
SHADE = "d9cfbd"
STONE = ashlar("e0d9c9")
PALE = "e9e3d5"
MODERN = ashlar("cfc9bb")
DARK = "44474a"
OCHRE = "dcb876"
SLATE = standing_seam("646c74")
DECK = "8d9092"
COPPER = standing_seam("7fa793")
IRON = "f0ece2"
STEEL = metal("7c858a")
PANE = glass("3d4a54")
TEAL = glass("5e8f8d")
VAULT = glass("a3bfc6")
ROOM = warm("5a5548")
SHOP = warm("6b5f4b")
HALL = warm("8fa3a4")

N, S = 113.2, 75.6            # side walls of the theatre, 37.6 m apart
FRONT, BACK = 5.5, 111        # portico depth 5.5 m
CORNICE = 22
MID = (N + S) / 2


def busy(*key):
    """Scattered occupied rooms, the same at both detail levels."""
    return crc32(repr(key).encode()) % 9 < 2


def room(*key):
    return ROOM if busy(*key) else PANE


def ringbox(m, x0, y0, x1, y1, z, h, t, tint):
    """Four parapet walls."""
    m.box((x0 + x1) / 2, y0 + t / 2, z, x1 - x0, t, h, tint, bottom=False)
    m.box((x0 + x1) / 2, y1 - t / 2, z, x1 - x0, t, h, tint, bottom=False)
    m.box(x0 + t / 2, (y0 + y1) / 2, z, t, y1 - y0 - 2 * t, h, tint, bottom=False)
    m.box(x1 - t / 2, (y0 + y1) / 2, z, t, y1 - y0 - 2 * t, h, tint, bottom=False)


def urn(m, x, y, z, k=1.0):
    n = 8 if m.detail else 4
    m.lathe(x, y, [(.45 * k, z), (.3 * k, z + .5 * k), (.72 * k, z + 1.2 * k), (.25 * k, z + 1.8 * k),
                   (.3 * k, z + 2.1 * k), (0, z + 2.3 * k)] if m.detail else
            [(.45 * k, z), (.65 * k, z + 1.2 * k), (0, z + 2.3 * k)], TRIM, n)


def paired(m, w, count, s0, s1, key, low=8.2, floors=3):
    """Barry's tall recessed bays, each holding pairs of windows."""
    step = (s1 - s0) / count
    top = 19.4
    for i in range(count):
        s = s0 + step * (i + .5)
        w.panel(s, low, step - 1.7, top - low, SHADE, .06)
        for j in range(3 - floors, 3):
            z = low + .5 + (j - 3 + floors) * 3.7
            for side in (-1, 1):
                w.panel(s + side * step * .165, z, step * .19, 2.35, room(key, i, j, side), .11)
            if m.detail:
                w.panel(s, z - .35, step - 2.1, .16, TRIM, .12)


def theatre(m):
    """The 1858 house and its matching 1982 extension, under one cornice."""
    body = [(S, FRONT), (N, FRONT), (N, BACK), (S, BACK)]
    m.prism(body, 0, 23.4, CREAM, cap=DECK)
    cx, cy, w, d = MID, (FRONT + BACK) / 2, N - S, BACK - FRONT
    m.box(cx, cy, 5.7, w + .7, d + .7, .9, TRIM)
    m.box(cx, cy, 19.8, w + .4, d + .4, .35, TRIM)
    if m.detail:
        m.box(cx, cy, 21.2, w + 1.0, d + 1.0, .3, TRIM)
    m.box(cx, cy, 21.5, w + 1.9, d + 1.9, .5, TRIM)
    ringbox(m, S + .1, FRONT + .1, N - .1, BACK - .1, 23.4, 1.5, .6, CREAM)

    north, west, south = m.wall((N, FRONT), (N, BACK)), m.wall((N, BACK), (S, BACK)), m.wall((S, 73), (S, FRONT))
    paired(m, north, 9, 5.2, 64, 1)
    paired(m, north, 5, 69, 100, 2)
    paired(m, south, 10, 4, 63, 3, low=15.4, floors=1)
    for s in (1.1, 3.6, 65.3, 67.7, 101.4, 103.4):
        north.box(s, 6.6, 1.3, .5, 13.2, TRIM)
    for s in (1.1, 3.3, 34.3, 36.5):
        west.box(s, 6.6, 1.3, .5, 13.2, TRIM)
    for i in range(14):                      # blind and working doors on Floral Street
        s = 8.4 + 6.55 * i if i < 9 else 72.2 + 6.2 * (i - 9)
        north.panel(s, .1, 1.7, 3.3, SHOP if i in (2, 7, 11) else "a2998a", .07)
    if m.detail:
        for z in (1.3, 2.4, 3.5, 4.6):
            for wall in (north, west):
                wall.panel(wall.length / 2, z, wall.length, .07, "bdb29f", .05)
    for i in range(6):                       # James Street: shops, tall round heads, square attic
        s = 6.3 + 5.0 * i
        west.panel(s, .3, 3.9, 4.6, SHOP if i % 2 == 0 else PANE, .4)
        west.box(s, 4.9, 4.4, .9, .5, DARK)
        west.panel(s, 7.6, 3.9, 11.8, SHADE, .06)
        west.arch(s, 8.2, 2.7, 7.2, room(4, i, 0), .11, 8 if m.detail else 4)
        west.panel(s, 16.5, 2.3, 2.2, room(4, i, 1), .11)
        if m.detail:
            for z in (10.2, 12.4, 14.0):
                west.panel(s, z, 2.7, .1, TRIM, .15)
            west.panel(s, 8.2, .1, 7.0, TRIM, .15)

    # Slated gables over the auditorium, then the sawtooth over the rear stage.
    x0, x1 = S + 3, N - 3
    for i in range(6):
        a = 7.5 + 6.2 * i
        b, c = a + 3.1, a + 6.2
        m.quad((x0, a, 23.5), (x1, a, 23.5), (x1, b, 25.9), (x0, b, 25.9), SLATE)
        m.quad((x1, c, 23.5), (x0, c, 23.5), (x0, b, 25.9), (x1, b, 25.9), SLATE)
        for x, order in ((x0, 1), (x1, -1)):
            p = [(x, c, 23.5), (x, a, 23.5), (x, b, 25.9)][::order]
            m.tri(*p, CREAM)
        if m.detail:
            for x in (85, 94.4, 104):        # skylights lie on the slope
                q = [(x - 2, a + .8), (x + 2, a + .8), (x + 2, a + 2.3), (x - 2, a + 2.3)]
                m.quad(*[(u, v, 23.62 + (v - a) * 2.4 / 3.1) for u, v in q], PANE)
    for i in range(5):
        a = 75.5 + 6.6 * i
        m.quad((x0, a, 23.5), (x1, a, 23.5), (x1, a + 1.2, 26.2), (x0, a + 1.2, 26.2), PANE)
        m.quad((x1, a + 6.4, 23.5), (x0, a + 6.4, 23.5), (x0, a + 1.2, 26.2), (x1, a + 1.2, 26.2), SLATE)
        for x, order in ((x0, 1), (x1, -1)):
            p = [(x, a + 6.4, 23.5), (x, a, 23.5), (x, a + 1.2, 26.2)][::order]
            m.tri(*p, CREAM)


def flytower(m):
    x0, x1, y0, y1 = 79.6, 109.2, 46, 73
    cx, cy, w, d = (x0 + x1) / 2, (y0 + y1) / 2, x1 - x0, y1 - y0
    m.box(cx, cy, 23.3, w, d, 18.1, CREAM, top=DECK, bottom=False)
    m.box(cx, cy, 26.6, w + .5, d + .5, .5, TRIM)
    m.box(cx, cy, 38.7, w + .4, d + .4, .35, TRIM)
    if m.detail:
        m.box(cx, cy, 40.2, w + 1.1, d + 1.1, .3, TRIM)
    m.box(cx, cy, 40.5, w + 2.0, d + 2.0, .55, TRIM, top=TRIM)
    m.box(cx, cy, 41.05, w - 1, d - 1, .36, DECK, bottom=False)
    ringbox(m, x0, y0, x1, y1, 41.4, 1.1, .6, CREAM)
    for wall in m.walls([(x0, y0), (x1, y0), (x1, y1), (x0, y1)]):
        n = 5
        step = (wall.length - 2.4) / n
        for i in range(n):
            wall.panel(1.2 + step * (i + .5), 28, step - 1.5, 10, SHADE, .06)
        if m.detail:
            for i in range(n + 1):           # plain piers run up to the eaves
                wall.box(1.2 + step * i, 27.1, 1.1, .3, 11.6, TRIM)
                wall.box(1.2 + step * i, 41.05, .9, .5, 1.45, TRIM)
    for x in (x0 + .7, x1 - .7):
        for y in (y0 + .7, y1 - .7):
            m.box(x, y, 41.4, 1.7, 1.7, 1.2, TRIM, bottom=False)
            urn(m, x, y, 42.6, .6)
    if m.detail:
        for x in (87, 94.4, 102):            # smoke vents, inferred
            m.box(x, cy, 41.4, 3.6, 9, .7, STEEL, bottom=False)
    else:
        m.box(cx, cy, 41.4, 18, 9, .6, DECK, bottom=False)


def corinthian(m, x, y):
    n = 14 if m.detail else 6
    m.box(x, y, 6.6, 1.75, 1.75, 1.75, TRIM, bottom=False)
    if m.detail:
        m.lathe(x, y, [(.78, 8.35), (.78, 8.6), (.6, 8.85), (.56, 9.0), (.54, 13), (.47, 17.85)], FLOOD, n)
        m.lathe(x, y, [(.5, 17.85), (.68, 18.35), (.6, 18.4), (.8, 18.9), (.72, 18.95), (.95, 19.15)], TRIM, 8)
    else:
        m.lathe(x, y, [(.62, 8.35), (.48, 17.9), (.9, 19.15)], FLOOD, n)
    m.box(x, y, 19.1, 1.75, 1.75, .25, TRIM)


def portico(m):
    half = 13.2
    x0, x1 = MID - half, MID + half
    cols = [MID + 4.9 * (i - 2.5) for i in range(6)]
    y = 1.05
    # Ground storey, once an open carriageway, now the entrance foyer.
    m.box(MID, 3.2, 0, 2 * half - 1.0, 4.6, 5.7, SHADE, bottom=False)
    for x in cols:
        m.box(x, y, 0, 2.2, 2.1, 1.3, TRIM, bottom=False)
        m.box(x, y, 1.3, 1.95, 1.9, 4.4, CREAM, bottom=False)
        if m.detail:
            for z in (2.1, 2.95, 3.8, 4.65):
                m.box(x, y, z, 2.0, 1.95, .07, "b9ae9c")
    f = m.wall((x0, .9), (x1, .9))
    for i in range(5):
        s = half + 4.9 * (i - 2)
        m.quad(*[(x0 + s + u, .85, z) for u, z in ((-1, .2), (1, .2), (1, 4.7), (-1, 4.7))], SHOP)
        if m.detail:
            f.panel(s, .2, .1, 4.5, "4a3a30", .1)
            f.panel(s, 3.3, 2, .1, "4a3a30", .1)
    m.box(MID, 2.75, 5.7, 2 * half, 5.5, .9, TRIM)
    # Balustrade between pedestals.
    for x in cols:
        corinthian(m, x, y)
    m.box(MID, .75, 7.95, 23, .45, .25, TRIM)
    if m.detail:
        m.box(MID, .75, 6.6, 23, .45, .25, TRIM)
        for i in range(5):
            for k in range(9):
                m.column(cols[i] + 1.15 + k * .325, .75, 6.85, .1, 1.1, TRIM, 5, cap=False)
    else:
        m.box(MID, .8, 6.85, 23, .12, 1.1, SHADE, bottom=False, top=False)
    # Glazed conservatory of 1899 behind the columns, with a curved roof.
    a, b = x0 + 1.2, x1 - 1.2
    arc = [(2.3, 6.7), (2.3, 11.2), (2.8, 12.6), (3.9, 13.6), (5.45, 14)]
    for i, ((ya, za), (yb, zb)) in enumerate(zip(arc, arc[1:])):
        m.quad((a, ya, za), (b, ya, za), (b, yb, zb), (a, yb, zb), PANE if i == 0 else SLATE)
    for i in range(5):                       # some of the bar is lit
        if i in (1, 2, 4):
            c = MID + 4.9 * (i - 2)
            m.quad((c - 1.6, 2.24, 7), (c + 1.6, 2.24, 7), (c + 1.6, 2.24, 10.8), (c - 1.6, 2.24, 10.8), ROOM)
    for x, order in ((a, -1), (b, 1)):
        ring = [(x, ya, za) for ya, za in arc] + [(x, 5.45, 6.7)]
        for p, q in zip(ring, ring[1:]):
            m.tri(*((x, 5.45, 6.7), p, q)[::-order], PANE)
    if m.detail:
        for i in range(16):
            x = a + (b - a) * i / 15
            m.beam((x, 2.2, 6.7), (x, 2.2, 11.2), .06, IRON, 4)
        for z in (8.9, 11.1):
            m.beam((a, 2.2, z), (b, 2.2, z), .07, IRON, 4)
        for x in (a, b):
            m.rail([(x, u, v) for u, v in arc], .09, IRON, 4)
    # Entablature and pediment. The tympanum is plain.
    m.box(MID, 2.95, 19.35, 2 * half - .4, 5.1, 1.85, CREAM)
    m.box(MID, 2.9, 21.2, 2 * half + .6, 5.6, .3, TRIM)
    m.box(MID, 2.75, 21.5, 2 * half + 1.4, 6.2, .5, TRIM)
    e, top = half + .7, 26.2
    m.tri((x0 + .4, .7, 22), (x1 - .4, .7, 22), (MID, .7, 25.6), CREAM)
    for side in (-1, 1):
        p = [(MID + side * e, -.35, 22), (MID, -.35, top), (MID, 6.2, top), (MID + side * e, 6.2, 22)]
        q = [(MID + side * e, -.35, 22), (MID + side * (e - 2), -.35, 22), (MID, -.35, top - .65), (MID, -.35, top)]
        r = [(MID + side * (e - 2), -.35, 22), (MID + side * (e - 2), .7, 22), (MID, .7, top - .65), (MID, -.35, top - .65)]
        m.quad(*p[::-side], SLATE)
        m.quad(*q[::side], TRIM)
        m.quad(*r[::side], SHADE)
    if m.detail:
        for i in range(44):
            m.box(MID + (i - 21.5) * .62, .28, 20.98, .3, .3, .22, TRIM)
    # End bays: niche, blank relief panels and paired pilasters.
    w = m.wall((S, FRONT), (N, FRONT))
    for side in (-1, 1):
        s = 18.8 + side * 15.0
        w.panel(s, 8.7, 2.9, 6.6, TRIM, .07)
        w.arch(s, 9.3, 1.7, 5.0, "a99f8e", .12, 8 if m.detail else 4)
        w.panel(s, 16.0, 2.7, 1.9, SHADE, .08)
        w.panel(s, 18.5, 2.7, .9, SHADE, .08)
        for q in (16.9, 18.15):
            w.box(18.8 + side * q, 6.6, .85, .5, 13.2, TRIM)
        w.panel(s, .1, 2.4, 4.6, "8f8778", .07)
        if m.detail:                          # a plain standing form in each niche
            x, y1 = w.xy(s, .3)
            m.lathe(x, y1, [(.45, 9.4), (.45, 10), (.3, 10.1), (.38, 11.3), (.2, 12.2), (.22, 12.5), (0, 12.7)], TRIM, 6)
    for i in range(5):                        # five small round windows over a plain frieze panel
        c = 18.8 + 4.9 * (i - 2)
        w.panel(c, 17.7, .9, .9, PANE, .1)
    w.panel(18.8, 14.9, 22.5, 2.1, SHADE, .07)
    # Attic pedestals and urns.
    for x in (S + 1.4, S + 4.4, N - 4.4, N - 1.4):
        m.box(x, FRONT + .5, 22, 1.5, 1.2, 3.1, TRIM, bottom=False)
        urn(m, x, FRONT + .5, 25.1)
    for x in (S + .8, N - .8):
        m.box(x, FRONT + 4, 22, 1.4, 1.5, 3.1, TRIM, bottom=False)
        urn(m, x, FRONT + 4, 25.1)
    for x in (cols[1], cols[4]):              # two plain red banners
        m.beam((x, .1, 6.9), (x, -3.2, 9.0), .07, IRON, 4)
        m.quad((x, -.9, 7.5), (x, -3.1, 8.9), (x, -3.1, 5.4), (x, -.9, 5.0), "b3202c")
        m.quad((x + .03, -3.1, 8.9), (x + .03, -.9, 7.5), (x + .03, -.9, 5.0), (x + .03, -3.1, 5.4), "b3202c")
    for x in cols[:-1]:
        m.light(x + 2.45, -.2, 4.2, 5, "ffd6a0")


HX, HR = 63.8, 8.6           # vault centre and radius
HY, HBACK, HZ = 3.4, 36, 15.2


def floral(m):
    """The iron and glass hall, raised on a dark stone base."""
    x0, x1 = 52.0, S
    m.prism([(x0, HY - .5), (x1, HY - .5), (x1, HBACK), (x0, HBACK)], 0, 5.2, DARK, cap=DECK)
    m.prism([(x0, HY), (x1, HY), (x1, HBACK), (x0, HBACK)], 5.2, HZ, IRON, cap=False)
    w = m.wall((x0, HY), (x1, HY))
    for i in range(4):
        w.panel(3 + 5.8 * i, 1.2, 4.2, 2.9, SHOP if i in (1, 2) else PANE, .56)
    for i in range(6):
        s = 2.1 + 3.88 * i
        w.arch(s, 6.2, 2.95, 7.0, HALL if i in (1, 2, 3, 4) else PANE, .08, 8 if m.detail else 4)
        if m.detail:
            for k in range(1, 5):
                w.panel(s - 1.47 + .59 * k, 6.2, .06, 6.5, IRON, .13)
            w.panel(s, 9.0, 2.95, .3, IRON, .14)
            w.panel(s, 13.6, 2.6, .75, PANE, .1)
            w.box(s + 1.94, 5.2, .5, .45, 10, IRON)
    w.box(w.length / 2, HZ - .5, w.length, .8, .5, IRON)
    n = 20 if m.detail else 10

    def at(r, i, y):
        t = pi * i / n
        return (HX + r * cos(t), y, HZ + r * sin(t))
    for i in range(n):
        a, b = i, i + 1
        m.quad(at(HR, a, HBACK), at(HR, b, HBACK), at(HR, b, HY), at(HR, a, HY), VAULT)
        m.quad(at(3.9, a, HY), at(HR, a, HY), at(HR, b, HY), at(3.9, b, HY), VAULT)
        m.tri((HX, HY, HZ), at(3.7, a, HY), at(3.7, b, HY), HALL)
        m.tri((HX, HBACK, HZ), at(HR, b, HBACK), at(HR, a, HBACK), VAULT)
        for r, t in ((HR, .4), (4.15, .5)):   # moulded rims
            y = HY - .3
            m.quad(at(r - t, a, y), at(r + .1, a, y), at(r + .1, b, y), at(r - t, b, y), IRON)
            m.quad(at(r + .1, a, y), at(r + .1, a, HY + .3), at(r + .1, b, HY + .3), at(r + .1, b, y), IRON)
    for i in range(1, 12) if m.detail else range(2, 12, 2):
        t = pi * i / 12
        r0 = 4.1
        c, d = cos(t), sin(t)
        m.beam((HX + r0 * c, HY - .12, HZ + r0 * d), (HX + HR * c, HY - .12, HZ + HR * d), .1, IRON, 4)
        if m.detail:
            m.beam((HX, HY - .1, HZ), (HX + 3.8 * c, HY - .1, HZ + 3.8 * d), .05, IRON, 3)
    ribs = 9 if m.detail else 4
    for j in range(1, ribs + 1):
        y = HY + (HBACK - HY) * j / ribs
        ring = [at(HR + .06, i, y) for i in range(0, n + 1, 2)]
        m.rail(ring, .13, IRON, 4 if m.detail else 3)
    # Glazed lean-to roofs over the aisles.
    for a, b in ((x0, HX - HR), (HX + HR, x1)):
        m.quad((a, HY, HZ), (b, HY, HZ), (b, HBACK, HZ), (a, HBACK, HZ), VAULT)
    # The tall glass slot beside the hall.
    m.prism([(48.4, 1.6), (x0, 1.6), (x0, HBACK), (48.4, HBACK)], 0, 17.6, TEAL, cap=STEEL)
    g = m.wall((48.4, 1.6), (x0, 1.6))
    for z in (4.4, 8.8, 13.2) if m.detail else ():
        g.panel(1.8, z, 3.6, .12, STEEL, .05)


def balcony(m, w, s, z):
    if m.detail:
        w.box(s, z, 2.1, 1.2, .12, STEEL, out=.6)
        w.panel(s, z + .1, 2.1, 1.0, STEEL, 1.2)
        for d in (-1.05, 1.05):
            m.beam(w.pt(s + d, z + 1.05, 0), w.pt(s + d, z + 1.05, 1.2), .04, STEEL, 4)
    else:
        w.box(s, z, 2.1, 1.0, .8, STEEL, out=.5)


def bow(m):
    """The 1999 corner of Bow Street and Russell Street."""
    ring = [(0, 0), (19.8, 0), (19.8, 7), (26.2, 7), (26.2, 0), (48.4, 0), (48.4, 47.1), (3.3, 49.4)]
    m.prism(ring, 0, 19.6, MODERN, cap=DECK)
    w = m.wall((0, 0), (48.4, 0))
    bays = [2.2 + 4.35 * i for i in range(4)] + [28.6 + 4.35 * i for i in range(5)]
    for a, b in ((0, 19.8), (26.2, 48.4)):
        w.panel((a + b) / 2, 0, b - a, 4.6, DARK, .06)
    for i, s in enumerate(bays):
        w.panel(s, .7, 3, 3.0, SHOP if i in (1, 5, 6) else PANE, .12)
        w.box(s, 6.0, 1.9, .5, 5.6, PALE)
        for z, h in ((6.4, 2.0), (9.1, 2.0)):
            w.panel(s, z, 1.4, h, room(5, i, int(z)), .3)
        w.panel(s, 12.6, 1.3, 1.5, room(6, i), .07)
        w.panel(s, 15.7, 2.0, 2.6, room(7, i), .07)
        balcony(m, w, s, 15.5)
    # Deep recess for the scenery lorries, crossed by glazed bridges.
    r = m.wall((19.8, 7), (26.2, 7))
    r.panel(3.2, 0, 5.6, 5.4, "2e3133", .07)
    for i, z in enumerate((7, 11, 15)):
        m.box(23, 4.2, z, 6.4, 2.2, 2.6, ROOM if i == 1 else TEAL)
    # Russell Street: shops, projecting bays, then oculi.
    v = m.wall((3.3, 49.4), (0, 0))
    v.panel(v.length / 2, 0, v.length, 4.6, DARK, .06)
    n = 12 if m.detail else 6
    for i in range(7):
        s = 4 + 6.9 * i
        v.panel(s, .5, 5.2, 3.3, SHOP if i % 3 != 1 else PANE, .12)
        v.box(s, 6.0, 3.6, .7, 6.6, PALE)
        for j, z in enumerate((6.4, 9.6)):
            v.panel(s, z, 2.9, 2.6, room(8, i, j), .4)
        c = [v.pt(s + 1.05 * cos(2 * pi * k / n), 15.6 + 1.05 * sin(2 * pi * k / n), .09) for k in range(n)]
        for k in range(1, n - 1):
            m.tri(c[0], c[k], c[k + 1], room(9, i))
        v.panel(s, 17.7, 5.2, 1.3, room(10, i), .08)
    # Set-back attic, canopy and hipped studio roof.
    low = [(4.2, 4), (45.5, 4), (45.5, 44.5), (6.8, 46.4)]
    m.prism(low, 19.6, 22.7, OCHRE, cap=False)
    for k, wall in enumerate(m.walls(low)):
        for i in range(6):
            wall.panel(wall.length * (i + .5) / 6, 20.2, 4.6, 1.7, room(11, k, i), .07)
    m.prism([(2.4, 2.2), (46.6, 2.2), (46.6, 46.1), (5.1, 48.2)], 22.7, 23.0, STEEL, bottom=True)
    base = [(4.6, 4.4), (45.1, 4.4), (45.1, 44.1), (7.2, 46)]
    ridge = [(13.5, 14), (36.5, 14), (36.5, 35), (15, 36)]
    m.prism(base, 23.0, 28.2, SLATE, cap=DECK, roof=ridge)
    m.box(25, 25, 28.2, 11, 8, 1.6, STEEL, bottom=False)
    slopes(m, base, ridge, 23.0, 28.2)


def slopes(m, base, ridge, z0, z1, count=4):
    """Rooflights lying on each slope of a hipped roof."""
    for k in range(4):
        a, b = base[k], base[(k + 1) % 4]
        d, c = ridge[k], ridge[(k + 1) % 4]
        for i in range(count if m.detail else 0):
            t = .22 + .56 * i / (count - 1)
            p = []
            for u, v in ((t - .035, .34), (t + .035, .34), (t + .035, .56), (t - .035, .56)):
                x, y = along(along(a, b, u), along(d, c, u), v)
                p.append((x, y, z0 + (z1 - z0) * v + .16))
            m.quad(*p, PANE)


def piazza_range(m, a, b, inner_a, inner_b, bays, key, closed):
    """Portland stone range: Tuscan arcade, two floors and an open loggia."""
    w = m.wall(a, b)
    step = w.length / bays
    deep = 7.6
    back = [w.xy(0, -4.6), w.xy(w.length, -4.6), w.xy(w.length, -deep), w.xy(0, -deep)]
    ring = [a, b, inner_b, inner_a]
    m.prism(back, 0, 5.4, PALE, cap=False)
    m.prism(ring, 5.4, 16.9, STONE, cap="b9b2a4", bottom=True)
    floor = [w.xy(0, 0), w.xy(w.length, 0), w.xy(w.length, -4.6), w.xy(0, -4.6)]
    m.cap(floor, .1, pavers("a9a59b"))
    w.box(w.length / 2, 5.4, w.length, .5, .7, PALE)
    w.box(w.length / 2, 8.7, w.length, .35, .25, PALE)
    w.box(w.length / 2, 16.0, w.length, .9, .35, PALE)
    inner = m.wall(w.xy(0, -4.6), w.xy(w.length, -4.6))
    n = 12 if m.detail else 6
    for i in range(bays):
        s = step * (i + .5)
        w.panel(s, 6.6, step * .55, 1.7, "8c8271", .06)
        w.panel(s, 9.5, 1.45, 1.7, room(key, i, 0), .06)
        w.panel(s, 12.1, 1.45, 2.9, room(key, i, 1), .06)
        inner.panel(s, .4, step * .72, 3.9, SHOP, .08)
        if m.detail:
            inner.box(s, 4.3, step * .8, .5, .4, DARK)
            for z, h in ((9.5, 1.7), (12.1, 2.9)):
                w.panel(s, z, .1, h, "b99a5c", .1)
                w.box(s, z - .22, 1.8, .3, .16, PALE)
            w.panel(s, 13.9, 1.45, .1, "b99a5c", .1)
            w.panel(step * i + .02, 8.95, .9, 7.0, PALE, .05)
    for i in range(bays + 1):
        s = min(max(step * i, .75), w.length - .75)
        x, y = w.xy(s, -.7)
        if i in (0, bays) and closed[i // bays]:
            w.box(s, 0, 1.6, 1.5, 5.4, STONE, out=-.7)
        else:
            m.column(x, y, 0, .54, 5.4, STONE, n, .46, cap=False)
            if m.detail:
                m.box(x, y, 0, 1.35, 1.35, .3, PALE, w.angle, bottom=False)
                m.box(x, y, 5.0, 1.3, 1.3, .4, PALE, w.angle)
        w.box(s, 16.9, .95, .95, 2.75, STONE, out=-.6)
    # Loggia: rear wall, slender rail and a copper roof sloping to the Piazza.
    rear = m.wall(w.xy(0, -5.4), w.xy(w.length, -5.4))
    m.quad(rear.pt(0, 16.9), rear.pt(rear.length, 16.9), rear.pt(rear.length, 20.7), rear.pt(0, 20.7), OCHRE)
    for i in range(bays):
        rear.panel(step * (i + .5), 17.1, step * .62, 2.4, room(key + 1, i), .07)
    if m.detail:
        m.beam(w.pt(0, 17.85, -.6), w.pt(w.length, 17.85, -.6), .05, STEEL, 4)
    lo, hi, k = 19.65, 21.2, .28
    end = w.length - 5.9 if closed[1] else w.length + .6      # stop at the corner tower
    p = [w.pt(-.6, lo, .9), w.pt(end, lo, .9), w.pt(end, hi, -deep), w.pt(-.6, hi, -deep)]
    q = [(x, y, z + k) for x, y, z in p]
    m.quad(*q, COPPER)
    m.quad(*p[::-1], "6f4433")
    for i in range(4):
        j = (i + 1) % 4
        m.quad(p[i], p[j], q[j], q[i], COPPER)
    for i in range(1, bays, 2):
        x, y = w.xy(step * (i + .5), -1.2)
        m.light(x, y, 4.0, 4.5, "ffcf94")
    return w


def piazza(m):
    a, b, c = (46.5, 114.4), (41.9, 54.9), (3.8, 57)
    piazza_range(m, a, b, (54.1, 113.9), (49.5, 54.5), 14, 20, (True, False))
    piazza_range(m, b, c, (49.5, 47.1), (3.4, 49.4), 9, 30, (False, True))
    # Hipped corner where the two loggia roofs meet, and its rear walls.
    e, f, g, h = (41.3, 54.3), (49.5, 54.9), (49.5, 47.1), (41.5, 47.5)
    m.tri((*e, 19.9), (*g, 21.46), (*f, 21.46), COPPER)
    m.tri((*e, 19.9), (*h, 21.46), (*g, 21.46), COPPER)
    m.quad((*g, 16.9), (*f, 16.9), (*f, 21.46), (*g, 21.46), OCHRE)
    m.quad((*h, 16.9), (*g, 16.9), (*g, 21.46), (*h, 21.46), OCHRE)
    # Arched end of the arcade on James Street, and a blank carved panel above.
    w = m.wall((54.1, 113.9), a)
    w.box(.6, 0, 1.2, 1.2, 5.4, STONE, out=-.6)
    w.arch(3.9, 5.4, 4.6, 2.3, "8c8271", .06, 10 if m.detail else 5)
    w.panel(3.9, 10.2, 3.2, 3.6, PALE, .06)
    # Corner tower toward Russell Street with an empty sign panel.
    m.prism([(3.3, 49.2), (9.6, 49), (9.9, 57), (3.7, 57.3)], 16.9, 22.6, MODERN, cap=DECK)
    t = m.wall((3.7, 57.3), (3.3, 49.2))
    t.box(4, 9.2, 3.4, .5, 10.5, metal("565c60"), out=.45)


def james(m):
    """Modern block, recessed link and the studio floors behind the Piazza."""
    core = [(48.6, 36), (S, 36), (S, 108.6), (54.1, 110), (49.5, 54.5), (48.6, 47.2)]
    m.prism(core, 0, 19.4, MODERN, cap=DECK)
    face = [(70.4, 109), (70.4, 112.6), (54.1, 113.8), (54.1, 109)]
    m.prism(face, 0, 19.4, MODERN, cap=DECK)
    w = m.wall(face[1], face[2])
    w.panel(w.length / 2, 0, w.length, 4.8, DARK, .06)
    for i in range(2):
        w.panel(4.2 + 8 * i, .4, 6.6, 3.7, SHOP, .12)
    for i in range(4):
        s = 2.1 + 4.05 * i
        for j, z in enumerate((6.0, 9.1, 12.2)):
            w.panel(s, z, 1.4, 1.9, room(40, i, j), .07)
            if m.detail:
                w.panel(s, z + 2.05, 1.4, .45, PALE, .07)
        w.panel(s, 15.6, 2.2, 2.6, room(41, i), .07)
        balcony(m, w, s, 15.4)
    k = m.wall((S, 108.6), (70.4, 109))
    for z in (6.5, 10, 13.5):
        for s in (1.6, 3.4):
            k.panel(s, z, 1, 1.9, room(42, int(z), int(s)), .07)
    # Terrace, attic and top-lit ballet studios.
    attic = [(57.5, 40), (74.6, 40), (74.6, 104), (61, 105), (57.5, 60)]
    m.prism(attic, 19.4, 23.2, OCHRE, cap=False)
    for wall, n in ((m.wall(attic[3], attic[4]), 8), (m.wall(attic[2], attic[3]), 3)):
        for i in range(n):
            wall.panel(wall.length * (i + .5) / n, 20, wall.length / n * .7, 2.2, room(43, n, i), .07)
    m.prism([(55.6, 38.6), (75.2, 38.6), (75.2, 106), (59.6, 107), (55.6, 60)], 23.2, 23.5, STEEL, bottom=True)
    for i in range(4):                         # one hipped lantern for each studio
        y = 42.5 + 15.6 * i
        x = 59 + max(0, i - 1) * .9
        base = [(x, y), (74, y), (74, y + 13.4), (x, y + 13.4)]
        top = [(x + 4.4, y + 4.4), (69.6, y + 4.4), (69.6, y + 9), (x + 4.4, y + 9)]
        m.prism(base, 23.5, 26.4, SLATE, cap=PANE, roof=top)
        if m.detail:
            m.box((x + 74) / 2, y + 6.7, 26.4, .2, 4.6, .15, STEEL)


def build(m):
    theatre(m)
    flytower(m)
    portico(m)
    floral(m)
    bow(m)
    james(m)
    piazza(m)
    # Move from the street frame to the map position.
    m.faces = [(*((x - CX, y - CY, z) for x, y, z in f[:3]), f[3]) for f in m.faces]
    m.lights = [(x - CX, y - CY, *rest) for x, y, *rest in m.lights]
