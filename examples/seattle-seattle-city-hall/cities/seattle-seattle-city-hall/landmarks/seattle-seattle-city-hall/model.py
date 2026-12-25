"""Seattle City Hall, 2003-2005: glass offices, titanium council chamber, terraces.

Fourth Avenue is on the negative Y side, Cherry Street on negative X, James
Street on positive X. Zero is the Fourth Avenue sidewalk. Heights and outlines
follow the 2021 federal lidar. The live map is flat, so the walls that the
hillside covers on the other three streets show as a plain gray foundation.
"""
from math import cos, hypot, sin, tau

from art import (ashlar, brass, ceramic, clear_glass, edges, glass, leaf, metal,
                 pavers, warm, washed)

PLACE = dict(
    name="Seattle City Hall",
    at=[-122.33, 47.6038],
    angle=-58.3,
    group="attraction",
    view=[-5, -4, 15, 18.45, 60, 26],
    detail=60,
    replace=[[[-41.6, -12.6], [-9.7, -12.6], [-9.7, -8.8], [31, -8.8], [31, 36.8], [-41.6, 36.8]]],
    lot=dict(ground=[-43.6, -38.6, 33, 38.6], surface="plaza"),
)

LIME = ashlar("d9c8a9")
LIME_TOP = "ddd0b6"
BASE = ashlar("aaa69c")            # below the real sidewalk
GRANITE = pavers("85888a")
STEP = "8f9294"
STEP_SIDE = "74787a"
PANE = glass("3c5566")
SPANDREL = glass("7e98a8")
CORNER = glass("6d8b99")
LAMP = warm("4a6070")
HALL = glass("33454f")
FRAME = metal("aab4b8")
DARK = metal("4a5254")
WHITE = "e6e9e8"
CANOPY = "a5bcb6"
WOOD = "a87a4c"
COLUMN = "cfcabd"
ROOF = "c9cac6"
RED = washed("8f1c22")
TITANIUM = metal("a3978a")
MEADOW = "93835a"

FLOOR = 13.4                       # lobby, level with Fifth Avenue
TERRACE = 7.1
PLAZA = 1.2
OFFICE = 17.2                      # underside of the office block
SHADES = [20.98, 25.98, 30.22, 34.48, 38.72]
LINES = [27.85, 32.1, 36.35, 40.6]
DECK = 41.7                        # office roof terrace
ROOFTOP = 45.35
W, S, N = -40.6, -12.3, 36.0
E0 = -9.7                          # corner bay
# Concave southeast curtain wall, south to north.
CURVE = [(-8.2, -7), (-8.9, -4), (-9.7, -1), (-10.5, 2), (-11.2, 5), (-11.85, 8), (-12.4, 11), (-12.85, 14),
         (-13.2, 17), (-13.5, 20), (-13.75, 23), (-13.9, 26), (-14, 29), (-14, 32), (-14, 36)]
# Red glass wall below the terrace.
RUBY = [(-23, -37), (-22.4, -33.2), (-21.7, -31.2), (-20.6, -29.2), (-19.3, -27.2), (-17.9, -25.2),
        (-16.2, -23.2), (-12.6, -20.8), (-8, -18.6), (-2, -16.6), (4.3, -15)]


def busy(floor, bay, side):
    """The same scattered rooms are occupied at both levels of detail."""
    return (floor * 7 + bay * 5 + side * 3 + floor * bay) % 11 in (0, 4, 7)


def rise(x):
    """Fifth Avenue sidewalk."""
    return 12.0 + (31 - x) * 2.8 / 72.6


def path(points, n):
    """Even points along a polyline."""
    legs = [hypot(c - a, d - b) for (a, b), (c, d) in zip(points, points[1:])]
    out = []
    for i in range(n + 1):
        t = sum(legs) * i / n
        for k, leg in enumerate(legs):
            if t <= leg + 1e-6 or k == len(legs) - 1:
                f = min(t / leg, 1)
                (a, b), (c, d) = points[k], points[k + 1]
                out.append((a + (c - a) * f, b + (d - b) * f))
                break
            t -= leg
    return out


def fence(m, points, z, tint=FRAME):
    """A light handrail. Glass guards use pane()."""
    if m.detail:
        for a, b in zip(points, points[1:]):
            m.beam((*a, z + 1.05), (*b, z + 1.05), .035, tint, 3)
            n = max(1, round(hypot(b[0] - a[0], b[1] - a[1]) / 2.4))
            for i in range(n):
                x, y = a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n
                m.beam((x, y, z), (x, y, z + 1.05), .03, tint, 3)


def guard(m, a, b, z):
    if m.detail:
        w = m.wall(a, b)
        w.panel(w.length / 2, z, w.length, 1.05, clear_glass("9cc4cb"), 0)
        m.beam((*a, z + 1.07), (*b, z + 1.07), .03, FRAME, 3)


def offices(m):
    """Four curtain walls. Each street gets its own shading."""
    body = [(W, S), (E0, S), (E0, -7)] + CURVE + [(W, N)]
    m.cap(body[::-1], OFFICE, WOOD)
    # Fourth Avenue: dark horizontal shades over a ribbon of windows.
    w = m.wall((W, S), (E0, S))
    split = 23.6
    m.quad((W, S, OFFICE), (W + split, S, OFFICE), (W + split, S, DECK), (W, S, DECK), SPANDREL)
    m.quad((W + split, S, OFFICE), (E0, S, OFFICE), (E0, S, DECK), (W + split, S, DECK), CORNER)
    m.quad((E0, S, OFFICE), (E0, -7, OFFICE), (E0, -7, DECK), (E0, S, DECK), CORNER)
    pane = split / 8
    for f, z in enumerate(SHADES):
        h = 1.95
        w.panel(split / 2, z - h - .1, split, h, PANE, .04)
        for i in range(8):
            if busy(f, i, 0):
                w.panel((i + .5) * pane, z - h - .02, pane - .16, h - .16, LAMP, .07)
        w.box(split / 2 + .8, z, split + 1.6, 1.75, .16, DARK, out=.9)
        for j, k in enumerate((.55, -.55)):
            if m.detail:
                w.box(split + 2.2 + j, z + k, 4.4 + 2 * j, .5, .1, DARK, out=.3)
        # The corner bay reads as fine horizontal lines, with a few rooms behind.
        for i in range(2):
            if busy(f, i, 5):
                w.panel(split + 1.9 + 3.5 * i, z - h, 3.2, h - .25, LAMP, .04)
    if m.detail:
        for i in range(9):
            w.panel(min(max(i * pane, .06), split - .06), OFFICE, .13 if i % 2 else .22, DECK - OFFICE, FRAME, .1)
        for z in SHADES + [DECK + 1.2]:
            for d in (2.45, 3.1):
                if z - d > OFFICE:
                    w.panel(split / 2, z - d, split, .06, FRAME, .06)
    e = m.wall((E0, S), (E0, -7))
    step = .82 if m.detail else 4.1
    for i in range(1, int((DECK - OFFICE) / step)):
        z = OFFICE + i * step
        w.panel(split + (w.length - split) / 2, z, w.length - split, .09 if m.detail else .2, FRAME, .08)
        e.panel(e.length / 2, z, e.length, .09 if m.detail else .2, FRAME, .05)
    # Curved wall above the planted roof: tall panes between white fins.
    n = 26 if m.detail else 7
    pts = path(CURVE, n)
    rows = [24.0] + LINES + [ROOFTOP + .75]
    for a, b in zip(pts, pts[1:]):
        m.quad((*a, 13), (*b, 13), (*b, DECK), (*a, DECK), PANE)
        m.quad((*a, DECK), (*b, DECK), (*b, rows[-1]), (*a, rows[-1]), SPANDREL)
        m.quad((*b, DECK), (*a, DECK), (*a, rows[-1]), (*b, rows[-1]), SPANDREL)
    fine = path(CURVE, 26)
    for i, (a, b) in enumerate(zip(fine, fine[1:])):
        w = m.wall(a, b)
        for f in range(4):
            if busy(f, i, 2) and i % 2:
                w.panel(w.length / 2, rows[f] + .5, w.length - .14, 2.6, LAMP, .06)
    for a, b in zip(pts, pts[1:]):
        w = m.wall(a, b)
        for z in LINES:
            w.box(w.length / 2, z - .1, w.length + .05, .45, .16, FRAME, out=.2)
    for x, y in pts[1:] if m.detail else pts[1:-1]:
        m.box(x + .16, y, 24, .4, .11 if m.detail else .2, ROOFTOP + 1.3 - 24, WHITE, bottom=False)
    m.box(-8.1, -7, 22.9, .7, .3, ROOFTOP + 1.6 - 22.9, WHITE)
    m.quad((-8.2, -7, 13), (E0, -7, 13), (E0, -7, 46.1), (-8.2, -7, 46.1), SPANDREL)
    m.quad((E0, -6.9, DECK), (-8.2, -6.9, DECK), (-8.2, -6.9, 46.1), (E0, -6.9, 46.1), SPANDREL)
    # Cherry Street: pale glass fins stand out from every pane.
    w = m.wall((W, N), (W, S))
    m.quad((W, N, OFFICE), (W, S, OFFICE), (W, S, DECK), (W, N, DECK), SPANDREL)
    bays = 16
    pane = w.length / bays
    for f, z in enumerate(SHADES):
        w.panel(w.length / 2, z - 2.05, w.length, 2.3, PANE, .04)
        for i in range(bays):
            if busy(f, i, 7):
                w.panel((i + .5) * pane, z - 1.95, pane - .2, 2.1, LAMP, .07)
        w.panel(w.length / 2, z + .3, w.length, .16, FRAME, .08)
        if m.detail:
            for i in range(bays):
                w.box((i + .06) * pane, z - 2.5, .1, .62, 2.9, "b4cbc6", out=.36)
    # Fifth Avenue: a limestone frame around deep square windows.
    w = m.wall((-14, N), (W, N))
    m.quad((-14, N, rise(-14)), (W, N, rise(W)), (W, N, DECK), (-14, N, DECK), LIME)
    pane = w.length / 7
    for f, z in enumerate([OFFICE + 3.4] + SHADES[1:]):
        for i in range(7):
            w.panel((i + .5) * pane, z - 2.75, pane - 1.1, 2.75, LAMP if busy(f, i, 4) and (f + i) % 3 else PANE, .05)
            if m.detail:
                w.box((i + .5) * pane, z - 2.95, pane - .8, .3, .2, LIME_TOP, out=.1)
                w.panel((i + .5) * pane, z - 2.75, .1, 2.75, FRAME, .08)


def rooftop(m):
    """Terrace, glazed upper floor, glass-and-steel brow, equipment."""
    curve = path(CURVE, 14 if m.detail else 5)
    inner = [(x - .1, y) for x, y in curve]
    m.cap([(W, S), (E0, S), (E0, -7)] + curve + [(W, N)], DECK, ROOF)
    room = [(-37.4, -6), (-12, -6), (-14.4, 5), (-16.6, 33.4), (-37.4, 33.4)]
    m.prism(room, DECK, 45, PANE, cap=False)
    for (a, b), side in zip(edges(room), range(5)):
        w = m.wall(a, b)
        for i in range(int(w.length / 4)):
            if side != 1 and busy(5, i, side):
                w.panel(4 * i + 2, DECK + .3, 3.6, 2.7, LAMP, .05)
    solid = [(-39, -9.6), (-9.2, -9.6)] + [p for p in inner if p[1] > -5 and p[1] < 34] + [(-14.1, 34.4), (-39, 34.4)]
    m.prism(solid, 45, ROOFTOP, FRAME, cap=ROOF, bottom=True)
    # Brow of frosted glass on steel outriggers.
    x0, y0, x1, y1 = -42.45, -14.2, -9.4, 38
    for a, b, c, d in ((x0, y0, x1, -9.6), (x0, -9.6, -39, 34.4), (x0, 34.4, -14.1, y1)):
        m.box((a + c) / 2, (b + d) / 2, 45.12, c - a, d - b, .12, CANOPY)
    n = 14 if m.detail else 0
    for i in range(n):
        x = -41.6 + i * 2.42
        m.box(x, -12, 44.85, .16, 5.4, .27, DARK)
        if x < -14.5:
            m.box(x, 36.3, 44.85, .16, 4, .27, DARK)
    for i in range(18 if m.detail else 0):
        m.box(-40.9, -7.6 + i * 2.42, 44.85, 4, .16, .27, DARK)
    if m.detail:
        for y in (-13.6, -12.6, -11.4):
            m.box(-26, y, 44.72, 32.8, .1, .14, DARK)
        for x in (-41.9, -40.9):
            m.box(x, 12, 44.72, .1, 51, .14, DARK)
    for x in [-40.2, -34.3, -28.4, -22.5, -16.8, -10.2] if m.detail else [-40.2, -28.4, -10.2]:
        m.column(x, -11.9, DECK, .12, 3.2, FRAME, 5, cap=False)
    for y in [-4, 4, 12, 20, 28, 35] if m.detail else [12, 35]:
        m.column(-40.2, y, DECK, .12, 3.2, FRAME, 5, cap=False)
    # Round meeting room, with a ring standing on the roof.
    k = 28 if m.detail else 10
    m.column(-22.9, -4.3, DECK, 6.4, 3.4, SPANDREL, k, cap=False)
    m.column(-22.9, -4.3, ROOFTOP, 6.8, 1.15, FRAME, k, cap=False)
    ring = [(-22.9 + 6.5 * cos(tau * i / k), -4.3 + 6.5 * sin(tau * i / k)) for i in range(k)]
    for (a, b), (c, d) in edges(ring):
        m.quad((c, d, ROOFTOP), (a, b, ROOFTOP), (a, b, 46.5), (c, d, 46.5), FRAME)
        m.quad((a, b, 46.5), (-22.9 + (a + 22.9) * 1.046, -4.3 + (b + 4.3) * 1.046, 46.5),
               (-22.9 + (c + 22.9) * 1.046, -4.3 + (d + 4.3) * 1.046, 46.5), (c, d, 46.5), FRAME)
    # Equipment enclosure and its tall white screen beside the curve.
    m.box(-27.7, 16.15, ROOFTOP, 19, 27.9, 49.65 - ROOFTOP, LIME, top=ROOF, bottom=False)
    m.box(-26.6, 13.6, 49.66, 7.2, 9.6, .5, DARK, top="565b5c")
    for y in (11.3, 15.9):
        for x in (-28.3, -24.9):
            if m.detail:
                m.column(x, y, 50.16, 1.35, .25, FRAME, 14, cap="33383a")
    m.box(-19, 11.9, 49.65, 6.6, 12.8, 3.1, WHITE, top=ROOF, bottom=False)
    m.box(-15.7, 11.8, ROOFTOP, .35, 14.9, 55.15 - ROOFTOP, WHITE, bottom=False)
    if m.detail:
        for i in range(1, 5):
            m.box(-15.5, 11.8, ROOFTOP + 1.95 * i, .04, 14.8, .06, "bfc6c6")
        m.box(-35.4, -4.6, ROOFTOP, 1.1, 1.1, .8, FRAME)
        m.box(-34.6, 27.5, 49.65, 1.4, 1.4, .8, FRAME)


def undercroft(m):
    """Below the offices: stone wall, dark glass, and the corner entrance."""
    z0 = TERRACE
    m.quad((W + .8, S + 1.9, z0), (E0, S + 1.9, z0), (E0, S + 1.9, OFFICE), (W + .8, S + 1.9, OFFICE), HALL)
    m.quad((E0, S + 1.9, z0), (E0, -4, z0), (E0, -4, OFFICE), (E0, S + 1.9, OFFICE), HALL)
    m.box(-29.2, S + .3, z0, 20.8, .8, 5.3, LIME, top=LIME_TOP, bottom=False)
    w = m.wall((W + .8, S + 1.9), (E0, S + 1.9))
    for i in range(12 if m.detail else 0):
        w.panel(1.9 * i + .6, 12.4, .12, OFFICE - 12.4, FRAME, .05)
    for i in (1, 4, 5, 8):
        w.panel(1.9 * i + 1.55, 12.5, 1.65, 3.6, LAMP, .04)
    for x in (-37.6, -31.7, -25.8, -19.9):
        m.box(x, S + .9, OFFICE - .85, .7, 2.2, .85, FRAME)
    # Glazed vestibule.
    m.box(-13.9, S + .5, z0, 5.8, 2.9, 8.9, HALL, top=FRAME, bottom=False)
    w = m.wall((-16.8, S - .95), (-11, S - .95))
    for i, k in ((0, 0), (0, 2), (1, 1), (2, 2), (2, 0)):
        w.panel(.97 + 1.93 * i, z0 + .15 + 2.95 * k, 1.75, 2.75, LAMP, .04)
    for z in [z0 + .55 * i for i in range(1, 17)] if m.detail else [z0 + 3, z0 + 6]:
        w.panel(2.9, z, 5.8, .09, FRAME, .1)
    m.box(-13.9, S + .5, 16, 6.2, 3.2, 1.2, DARK)
    # Cherry Street base, stepping up the hill with limestone piers.
    x = W + .6
    m.quad((x, N, 6), (x, S + 1.9, 6), (x, S + 1.9, OFFICE), (x, N, OFFICE), HALL)
    for i in range(9):
        y = S + .7 + i * 5.84
        g = 6.8 + (y - S) * 8 / 48.3
        m.box(W + .55, y, 5.8, 1.1, 1.2, OFFICE - 5.8, LIME, bottom=False)
        if i < 8 and i in (1, 4, 6) and OFFICE - g > 3.4:
            m.wall((x, y + 4.9), (x, y + 1)).panel(1.95, g + 1.2, 3.6, 1.9, LAMP, .05)


def lobby(m):
    """Glass hall under the broad planted roof."""
    x0, x1, y0, y1 = E0, 27.9, -3.6, 32.2
    m.box((x0 + 28.4) / 2, 14, 0, 28.4 - x0, 36.4, FLOOR, LIME, top=LIME_TOP, bottom=False)
    top = 22.9
    hall = [(x0, y0), (x1, y0), (x1, y1), (-14, y1)]
    glow = {0: (0, 3, 4, 8, 12), 1: (2, 5, 6, 10), 2: (1, 4, 9, 11)}
    for side, (a, b) in enumerate(list(edges(hall))[:3]):
        w = m.wall(a, b)
        m.quad((*a, FLOOR), (*b, FLOOR), (*b, top), (*a, top), HALL)
        n = round(w.length / 2.7)
        s = w.length / n
        for i in glow[side]:
            if i < n:
                k = i % 3
                w.panel((i + .5) * s, FLOOR + .15 + 3.15 * k, s - .2, 2.9, LAMP, .04)
        for z in (FLOOR + 3.1, FLOOR + 6.25):
            w.panel(w.length / 2, z, w.length, .14, FRAME, .08)
        for i in range(n + 1) if m.detail else range(0, n + 1, 3):
            w.box(i * s, FLOOR, .13, .24, top - FLOOR, FRAME, out=.12)
    # Roof slab, wood soffit and the frosted glass brim on three sides.
    slab = [(x0, -6.4), (30.2, -6.4), (30.2, 36.2), (-14, 36.2), (-14, 27), (-12.4, 11), (-9.7, -1)]
    m.prism(slab, top, 24.05, FRAME, cap=False)
    m.cap(slab[::-1], top, WOOD)
    m.cap(slab, 24.05, "b9b5a8")
    lawn = [(-9.3, -5.6), (29.3, -5.6), (29.3, 34.6), (-13.8, 34.6), (-13.8, 27), (-12.2, 11), (-9.5, -1)]
    m.cap(lawn, 24.12, MEADOW)
    for a, b, c, d in ((-9.6, -8.9, 32.6, -6.4), (30.2, -6.4, 32.6, 37.95), (-14, 36.2, 30.2, 37.95)):
        m.box((a + c) / 2, (b + d) / 2, top - .12, c - a, d - b, .1, CANOPY)
    if m.detail:
        for i in range(17):
            x = -8.6 + i * 2.42
            m.box(x, -7.6, top - .34, .14, 2.6, .22, DARK)
            m.box(x - 2.5, 37, top - .34, .14, 1.9, .22, DARK)
        for i in range(18):
            m.box(31.35, -5.2 + i * 2.45, top - .34, 2.5, .14, .22, DARK)
        for i in range(9):
            m.box(28.9, -2.6 + i * 4.8, top - .3, 2.4, .3, .3, DARK)
            m.box(-6 + i * 4.2, -5, top - .3, .3, 2.6, .3, DARK)
    k = 10 if m.detail else 5
    for x in (-5, 3.8, 12.6, 21.4, 30):
        m.column(x, -6.1, 7 if x < 25 else 4.6, .33, top - (7 if x < 25 else 4.6), COLUMN, k, cap=False)
    for y in (4, 14.2, 24.4, 34.6):
        z = 4.8 + (y + 8.2) * 7.2 / 45
        m.column(30, y, z, .33, top - z, COLUMN, k, cap=False)
    for x in (-5.6, 1.5, 8.6, 15.7, 22.8):
        m.column(x, 35.5, rise(x), .33, top - rise(x), COLUMN, k, cap=False)
    # Fifth Avenue doors, in a dark portal.
    m.box(1.5, y1 + .5, 13, 7, 1.4, 3.6, DARK)
    w = m.wall((5, y1 + 1.2), (-2, y1 + 1.2))
    for i in (0, 1, 2, 3):
        w.panel(1.1 + 1.6 * i, 13.3, 1.45, 2.4, LAMP, .05)
    # Stone volumes on Fourth Avenue, with the stair passing between them.
    m.box(-4.25, -6.1, TERRACE, 10.9, 4.4, FLOOR - TERRACE, LIME, top=LIME_TOP, bottom=False)
    m.box(8.9, -6.2, TERRACE, 4.2, 5, 18.9 - TERRACE, LIME, top=LIME_TOP, bottom=False)
    m.box(18.7, -6.1, 4, 15.4, 4.4, FLOOR - 4, LIME, top=LIME_TOP, bottom=False)
    w = m.wall((1.2, -4.2), (6.8, -4.2))
    w.panel(2.8, 7.4, 5.6, 4.6, HALL, .03)
    for i in range(3):
        w.panel(.95 + 1.85 * i, 7.5, 1.6, 2.5, LAMP, .06)
    m.box(4, -7, 12.1, 5.6, 5, .22, DARK)
    # Louvered window and the glazed notch at the James Street corner.
    w = m.wall((11, -8.3), (26.4, -8.3))
    w.panel(6, 9, 5.6, 2.6, PANE, .04)
    w.panel(4.6, 9.1, 2.6, 2.4, LAMP, .06)
    for i in range(7 if m.detail else 0):
        w.panel(6, 9.1 + .37 * i, 5.8, .1, FRAME, .1)
    m.box(27.4, -5.9, 4.6, 2, 4, 9.6, SPANDREL, top=FRAME, bottom=False)
    guard(m, (-9.6, -8.2), (1.2, -8.2), FLOOR)
    guard(m, (11, -8.2), (26.4, -8.2), FLOOR)
    guard(m, (6.8, -8.6), (11, -8.6), 18.9)
    m.light(4, -7.5, 11.6, 6, "ffcf96")
    m.light(1.5, 34.8, 14.4, 4.5, "ffcf96")


def planted_roof(m):
    """Curved skylight, council chamber and the small plant room."""
    edge = [(.3, -5.2), (-1.3, 1), (-3.3, 7), (-5.3, 13), (-7.1, 19), (-8.7, 25), (-10.2, 31), (-11, 34.6)]
    edge = path(edge, 14 if m.detail else 5)
    for (a, b), (c, d) in zip(edge, edge[1:]):
        m.quad((a - 2.3, b, 24.55), (a, b, 24.55), (c, d, 24.55), (c - 2.3, d, 24.55), glass("8ba3af"))
        m.quad((a, b, 24.1), (c, d, 24.1), (c, d, 24.55), (a, b, 24.55), FRAME)
        m.quad((c - 2.3, d, 24.1), (a - 2.3, b, 24.1), (a - 2.3, b, 24.55), (c - 2.3, d, 24.55), FRAME)
        if m.detail:
            m.box(a - 1.15, b, 24.55, 2.3, .09, .07, FRAME)
    a, b = edge[0]
    m.quad((a - 2.3, b, 24.1), (a, b, 24.1), (a, b, 24.55), (a - 2.3, b, 24.55), FRAME)
    # Chamber: a leaning titanium sail whose rim climbs toward Fifth Avenue.
    sail = [(13.6, 1), (12.9, 3), (12.1, 5), (11.6, 7), (11.1, 9), (10.75, 11), (10.45, 13), (10.35, 15),
            (10.6, 17), (11.1, 19), (12, 20.7), (13.2, 22), (15, 23.2)]
    sail = path(sail, 16 if m.detail else 7)

    def rim(y):
        return 28.8 + (y - 1) * .302

    def out(p, d):
        x, y = p[0] - 18.5, p[1] - 11
        r = hypot(x, y)
        return p[0] + x / r * d, p[1] + y / r * d

    def roof(y):
        return 26.75 + (y - 3.5) * .163
    for p, q in zip(sail, sail[1:]):
        a, b = out(p, .75), out(q, .75)
        m.quad((*b, 24.4), (*a, 24.4), (*p, rim(p[1])), (*q, rim(q[1])), TITANIUM)
        a2, b2 = out(p, -.3), out(q, -.3)
        m.quad((*a2, 26), (*b2, 26), (*b2, rim(q[1])), (*a2, rim(p[1])), TITANIUM)
        m.quad((*q, rim(q[1])), (*p, rim(p[1])), (*a2, rim(p[1])), (*b2, rim(q[1])), TITANIUM)
        # Sloped glass at the foot of the sail lights the wall inside.
        c, d = out(p, 2.2), out(q, 2.2)
        m.quad((*d, 24.2), (*c, 24.2), (*a, 24.75), (*b, 24.75), glass("7f98a5"))
        if m.detail:
            for k in range(1, 7):
                u, v = [(e[0] + (g[0] - e[0]) * k / 7, e[1] + (g[1] - e[1]) * k / 7, 24.4 + (rim(g[1]) - 24.4) * k / 7)
                        for e, g in ((out(p, .79), out(p, .04)), (out(q, .79), out(q, .04)))]
                m.beam(u, v, .022, "7d766d", 3)
    for p, face in ((sail[0], 1), (sail[-1], -1)):
        a, b = out(p, .75), out(p, -.3)
        z = rim(p[1])
        q = [(*a, 24.4), (*b, 24.4), (*b, z), (*p, z)]
        m.quad(*(q if face > 0 else q[::-1]), TITANIUM)
    plate = [p for p in sail if 3 <= p[1] <= 22.6]
    plate = [out(p, -.2) for p in plate]
    lo, hi = plate[0][1], plate[-1][1]
    ring = [(24.6, lo), (24.6, hi)] + plate[::-1]
    for i in range(1, len(ring) - 1):
        m.tri(*[(x, y, roof(y)) for x, y in (ring[0], ring[i], ring[i + 1])], "d5d3cc")
    for a, b in (((plate[0][0], lo), (24.6, lo)), ((24.6, hi), (plate[-1][0], hi))):
        w = m.wall(a, b)
        z = roof(a[1])
        m.quad((*a, 24.1), (*b, 24.1), (*b, z), (*a, z), HALL)
        w.panel(w.length / 2, z - .3, w.length, .3, FRAME, .05)
        w.panel(w.length * .4, 24.5, 2.2, z - 25.1, LAMP, .04)
        for i in range(1, 8 if m.detail else 1):
            w.panel(w.length * i / 8, 24.1, .1, z - 24.2, FRAME, .06)
    y0, y1 = .8, 24.6
    for x, flip in ((24.55, 1), (25.35, 0)):
        q = [(x, y0, 24.1), (x, y1, 24.1), (x, y1, 32.7), (x, y0, 29)]
        m.quad(*(q[::-1] if flip else q), TITANIUM)
    m.quad((24.55, y0, 29), (25.35, y0, 29), (25.35, y1, 32.7), (24.55, y1, 32.7), TITANIUM)
    m.quad((24.55, y0, 24.1), (25.35, y0, 24.1), (25.35, y0, 29), (24.55, y0, 29), TITANIUM)
    m.quad((25.35, y1, 24.1), (24.55, y1, 24.1), (24.55, y1, 32.7), (25.35, y1, 32.7), TITANIUM)
    m.box(22.1, 32.1, 24.1, 6, 4.1, 1.5, DARK, top="7c8180", bottom=False)
    m.box(17.6, 32.6, 24.1, 1.6, 2, 1.1, FRAME, bottom=False)
    if m.detail:
        for x in (20.8, 23.2):
            m.column(x, 32, 25.6, .32, .9, FRAME, 8)


def flight(m, y0, z0, y1, z1, left, right):
    """Stairs down toward Fourth Avenue between two walls."""
    n = round((z0 - z1) / .16) if m.detail else 1
    for i in range(n):
        a, b = y0 + (y1 - y0) * i / n, y0 + (y1 - y0) * (i + 1) / n
        z = z0 + (z1 - z0) * (i + 1) / n
        if m.detail:
            m.quad((left(a), a, z), (right(a), a, z), (right(a), a, z + (z0 - z1) / n),
                   (left(a), a, z + (z0 - z1) / n), STEP_SIDE)
            m.quad((left(b), b, z), (right(b), b, z), (right(a), a, z), (left(a), a, z), STEP)
        else:
            m.quad((left(b), b, z1), (right(b), b, z1), (right(a), a, z0), (left(a), a, z0), STEP)


def terraces(m):
    front, back = RUBY, [(4.3, -8), (-42.6, -8)]
    m.cap([(-42.6, -37)] + front + back, TERRACE, GRANITE)
    # Red glass, with a pale coping and a lighter row of doors.
    for i, (a, b) in enumerate(zip(front, front[1:])):
        w = m.wall(a, b)
        m.quad((*a, PLAZA if i else 0), (*b, PLAZA), (*b, TERRACE - .4), (*a, TERRACE - .4), RED)
        w.box(w.length / 2, TERRACE - .4, w.length + .1, .5, .5, LIME_TOP)
        w.panel(w.length / 2, 4.1, w.length, .1, DARK, .05)
        n = max(1, round(w.length / 1.25))
        for k in range(n if m.detail else 0):
            w.panel(w.length * (k + .5) / n, PLAZA, .07, TERRACE - .4 - PLAZA, DARK, .04)
        if i in (4, 7, 8):
            w.panel(w.length / 2, PLAZA + .05, 1.1, 2.7, LAMP, .06)
    fence(m, front, TERRACE + .1)
    # Street face: glass lift lobby and the red doors under the pergola.
    m.quad((-42.6, -37, 0), (-23, -37, 0), (-23, -37, TERRACE), (-42.6, -37, TERRACE), LIME)
    w = m.wall((-42.6, -37), (-23, -37))
    w.panel(12.6, 0, 12, 3.9, RED, .05)
    for i in range(9 if m.detail else 0):
        w.panel(6.6 + 1.5 * i, 0, .1, 3.9, DARK, .09)
    for i in (1, 2, 5):
        w.panel(7.35 + 1.5 * i, .1, 1.3, 2.5, LAMP, .08)
    m.box(-39.6, -35.2, 0, 5, 4.6, 12.2, SPANDREL, top=FRAME, bottom=False)
    for a, b in (((-42.1, -37.5), (-37.1, -37.5)), ((-37.1, -37.5), (-37.1, -32.9)), ((-42.1, -32.9), (-42.1, -37.5))):
        w = m.wall(a, b)
        for z in (3.9, 7.1, 9.8):
            w.panel(w.length / 2, z, w.length, .16, FRAME, .05)
        for s in (1.65, 3.3) if m.detail else ():
            w.panel(s, 0, .1, 12.2, FRAME, .06)
    m.wall((-42.1, -37.5), (-37.1, -37.5)).panel(2.5, 4.2, 1.5, 2.7, LAMP, .05)
    # Pergola of steel blades along Cherry Street.
    for x in (-42.2, -35.4):
        for y in (-30.5, -24.6, -18.7, -13.6) if m.detail else (-30.5, -13.6):
            m.box(x, y, TERRACE, .26, .26, 6.1, FRAME, top=False, bottom=False)
        m.box(x, -25.2, 13.1, .22, 24.6, .3, FRAME)
    for i in range(30 if m.detail else 9):
        m.box(-38.9, -37 + i * (.82 if m.detail else 2.95), 13.4, 8.2, .12 if m.detail else .45, .24, FRAME)
    # Cherry Street wall and the grade beside the offices.
    m.quad((-42.6, -8, 0), (-42.6, -37, 0), (-42.6, -37, TERRACE), (-42.6, -8, TERRACE), BASE)
    # Fountain court.
    m.cap([(-23, -37.4), (15, -37.4), (11, -29.8), (4.3, -15)] + front[::-1][1:], PLAZA, GRANITE)
    m.quad((-23, -37.4, 0), (15, -37.4, 0), (15, -37.4, PLAZA), (-23, -37.4, PLAZA), STEP_SIDE)
    m.quad((-23, -37, 0), (-23, -37.4, 0), (-23, -37.4, PLAZA), (-23, -37, PLAZA), STEP_SIDE)
    m.quad((15, -37.4, 0), (11, -29.8, 0), (11, -29.8, PLAZA), (15, -37.4, PLAZA), STEP_SIDE)
    water = [(-17, -36.2), (4, -36.2), (4.5, -33.4), (-3, -31.4), (-15, -33)]
    m.cap(water, PLAZA + .04, glass("4a565c"))
    fence(m, [(-22.6, -37.2), (14.4, -37.2)], PLAZA)
    if m.detail:
        for x, y in ((-12, -25.6), (-6, -23), (0, -20.6)):
            m.box(x, y, PLAZA, 3.4, .55, .45, WOOD, angle=.4)
        for x, y in ((-9.8, -26.5), (-3.8, -22.4), (-3, -27.6), (3.2, -21.6), (7.6, -29.3)):
            m.tree(x, y, PLAZA, 4.6, "Acer")
        for x, y in ((-30, -15), (-22, -15)):
            m.tree(x, y, TERRACE, 4.2, "Acer")
    # Grand stair in three flights.
    def left(y):
        return 4.3 if y > -15 else 4.3 + (-15 - y) * 6.7 / 14.8 if y > -29.8 else 11 + (-29.8 - y) * .526

    def right(y):
        return 14 if y > -19.01 else 18.5 + (-21.5 - y) * 6 / 9.5 if y > -31 else 24.5 + (-31 - y)
    m.cap([(4.3, -10.5), (14, -10.5), (14, -3.9), (1, -3.9), (1, -8.1), (4.3, -8.1)], 7.4, GRANITE)
    flight(m, -10.5, 7.4, -19, 4.2, left, right)
    m.cap([(left(-21.5), -21.5), (31.5, -21.5), (31.5, -14.5), (14, -14.5), (14, -19), (left(-19), -19)], 4.2, GRANITE)
    flight(m, -21.5, 4.2, -30, PLAZA, left, right)
    m.cap([(left(-31.3), -31.3), (right(-31.3), -31.3), (right(-30), -30), (left(-30), -30)], PLAZA, GRANITE)
    flight(m, -31.3, PLAZA, -34.7, .02, left, right)
    m.cap([(15, -37.4), (29.8, -37.4), (29.8, -36.3), (right(-34.7), -34.7), (left(-34.7), -34.7)], .02, STEP)
    # Limestone cheek wall, sweeping down with the stair.
    cheek = [(4.3, -15, 7.6), (6.1, -19, 5.6), (8.4, -24, 5), (10, -27.6, 4), (11, -29.8, 2.3)]
    for (a, b, z), (c, d, t) in zip(cheek, cheek[1:]):
        m.quad((c, d, 0), (a, b, 0), (a, b, z), (c, d, t), LIME)
        m.quad((a - .7, b, 0), (c - .7, d, 0), (c - .7, d, t), (a - .7, b, z), LIME)
        m.quad((a - .7, b, z), (c - .7, d, t), (c, d, t), (a, b, z), LIME_TOP)
    m.quad((10.3, -29.8, 0), (11, -29.8, 0), (11, -29.8, 2.3), (10.3, -29.8, 2.3), LIME)
    if m.detail:
        for x0, x1 in ((9.4, 17.6),):
            for (ya, za), (yb, zb) in zip(((-10.5, 7.4), (-19, 4.2), (-21.5, 4.2), (-30, 1.2)),
                                          ((-19, 4.2), (-21.5, 4.2), (-30, 1.2), (-31.3, 1.2))):
                xa, xb = x0 + (x1 - x0) * (-10.5 - ya) / 20.8, x0 + (x1 - x0) * (-10.5 - yb) / 20.8
                fence(m, [(xa, ya), (xb, yb)], (za + zb) / 2) if za == zb else m.beam((xa, ya, za + 1), (xb, yb, zb + 1), .035, FRAME, 3)
                for i in range(4 if za != zb else 0):
                    f = i / 4
                    x, y, z = xa + (xb - xa) * f, ya + (yb - ya) * f, za + (zb - za) * f
                    m.beam((x, y, z - .1), (x, y, z + 1), .03, FRAME, 3)
    # Planted wedge at the corner. Its stone face is left blank.
    bed = [(18.5, -21.5), (24.5, -31), (29.8, -36.3), (31.5, -35.6), (31.5, -21.5)]
    m.prism(bed, 0, 4.55, LIME, cap=LIME_TOP)
    hedge = leaf("4d6a3a")
    m.prism([(20.4, -22.4), (25.4, -30.4), (30, -35.2), (30.7, -34.9), (30.7, -22.4)], 4.56, 5.0, leaf("66794a"))
    for x, y, w, d, h in ((23.2, -25, 1.8, 5, 2.3), (27.6, -23.3, 5, 1.3, 1.3), (28.6, -31, 1.8, 4, 1.4)):
        m.box(x, y, 4.9, w, d, h, hedge, angle=.55 if d > 3 else 0, bottom=False)
    m.box(22.5, -11.35, 0, 17, 6.3, 7.4, LIME, top=leaf("66794a"), bottom=False)
    m.box(20.5, -13.6, 7.4, 12, 1.4, 1.3, hedge, bottom=False)
    if m.detail:
        m.tree(17.6, -11.2, 7.4, 3.9, "Acer")
        m.tree(22.6, -11, 7.4, 3.6, "Acer")
    # Flagpole.
    x, y = 26, -12.2
    m.beam((x, y, 7.4), (x, y, 20.4), .11, WHITE, 5, .06)
    m.dome(x, y, 20.4, .16, .2, brass("d9b95a"), 6, 2)
    stripes = [("b23a3f", 18.2, 18.6), ("eeeeea", 18.6, 19), ("b23a3f", 19, 19.4), ("eeeeea", 19.4, 19.8), ("b23a3f", 19.8, 20.2)]
    for tint, a, b in stripes:
        for s in (-.02, .02):
            q = [(x, y + s, a), (x + 3, y + s, a), (x + 3, y + s, b), (x, y + s, b)]
            m.quad(*(q if s < 0 else q[::-1]), tint)
    for s in (-.05, .05):
        q = [(x, y + s, 19), (x + 1.2, y + s, 19), (x + 1.2, y + s, 20.2), (x, y + s, 20.2)]
        m.quad(*(q if s < 0 else q[::-1]), "2f4472")


def hillside(m):
    """Foundation faces up to the real sidewalk line on the three steep streets."""
    a, b = 4.8, 12.0
    m.quad((31, -8.2, 0), (31, 36.8, 0), (31, 36.8, b), (31, -8.2, a), BASE)
    # Garage opening, brought down from its real level to the map's flat street.
    w = m.wall((31, -8.2), (31, 36.8))
    w.panel(28.7, 0, 6.6, 3.9, LIME_TOP, .04)
    w.panel(28.7, 0, 6, 3.5, "2f3437", .07)
    for i in range(1, 6 if m.detail else 1):
        w.panel(28.7, .58 * i, 6, .07, DARK, .1)
    m.quad((28.4, -8.2, a), (31, -8.2, a), (31, 36.8, b), (28.4, 36.8, b), GRANITE)
    m.quad((28.4, -8.2, 0), (31, -8.2, 0), (31, -8.2, a), (28.4, -8.2, a), BASE)
    m.quad((31, 36.8, 0), (-41.6, 36.8, 0), (-41.6, 36.8, rise(-41.6)), (31, 36.8, rise(31)), BASE)
    m.quad((-41.6, 32.2, rise(-41.6)), (31, 32.2, rise(31)), (31, 36.8, rise(31)), (-41.6, 36.8, rise(-41.6)), GRANITE)
    m.quad((-41.6, 36.8, 0), (-41.6, -12.3, 0), (-41.6, -12.3, 6.8), (-41.6, 36.8, 14.8), BASE)
    m.quad((-41.6, -12.3, 6.8), (-40, -12.3, 6.8), (-40, 36.8, 14.8), (-41.6, 36.8, 14.8), GRANITE)


def build(m):
    offices(m)
    rooftop(m)
    undercroft(m)
    lobby(m)
    planted_roof(m)
    terraces(m)
    hillside(m)
