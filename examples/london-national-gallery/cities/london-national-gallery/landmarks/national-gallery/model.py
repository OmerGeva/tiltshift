"""National Gallery, London. Wilkins's 1838 front, the galleries behind it,
the 1975 northern extension and the 1991 Sainsbury Wing.

The origin is on the front wall, at the axis of the great portico. Trafalgar
Square is on the negative Y side. Plan extents follow the generalized Ordnance
Survey outline. Heights and ornament are estimates.
"""
from functools import partial
from math import cos, pi, sin, tau

from art import (ashlar, brick, circle, curtain, edges, glass, leaf, metal,
                 rectangle, shingle, standing_seam, warm)

MAIN = [(-71.49, 0), (70.06, 0), (70.39, 27.74), (73.0, 29.0), (74.5, 31.06), (75, 33.58),
        (74.5, 35.4), (72.24, 37.43), (69.51, 38.87), (70.52, 47.36), (71.54, 73.79), (59.75, 74.48),
        (60.14, 88.06), (-26.13, 97.4), (-27.73, 83.72), (3.29, 77.53), (2.06, 72.75),
        (-34.99, 73.36), (-34.5, 105.91), (-77.55, 106.4), (-78.08, 67.15), (-68.15, 67.06),
        (-68.41, 38.12), (-68.58, 19.88), (-71.19, 19.91)]
WING = [(-77.65, 50.24), (-119.26, 47.72), (-116.97, 10.5), (-110.51, -16.93), (-92.03, -12.73),
        (-87.36, -7.6), (-81.88, 3.03), (-78.2, 5.38), (-77.9, 28.68), (-77.65, 38.1)]

PLACE = dict(
    name="National Gallery",
    at=[-0.12832804, 51.50867223],
    angle=15.205,
    group="attraction",
    view=[-8, 14, 9, 17.9, 58, -32],
    # The outline, then the projecting stone screen of the wing, the porticoes
    # and the link, which the model also draws.
    replace=[MAIN, WING, [(-111.26, -18.13), (-91.5, -13.64), (-86.53, -8.18),
              (-81.11, 2.33), (-77.21, 4.83), (-78.2, 5.38), (-81.88, 3.03),
              (-87.36, -7.6), (-92.03, -12.73), (-110.51, -16.93)],
             [(-10.6, -11.4), (10.6, -11.4), (10.6, 0), (-10.6, 0)],
             [(-42, -4.4), (-22, -4.4), (-22, 0), (-42, 0)], [(22, -4.4), (42, -4.4), (42, 0), (22, 0)],
             [(-79, 27), (-68.6, 27), (-68.6, 37.9), (-79, 37.9)]],
    # The service yard in the northern notch stays outside the lot.
    lot=dict(ground=[(-17.6, -13.9), (17.6, -13.9), (17.6, -8.5), (70.7, -8.5), (71, 27.4), (73.4, 28.5),
                     (75.1, 30.8), (75.6, 33.6), (75, 35.7), (72.6, 37.9), (70.2, 39.2), (71.1, 47.3),
                     (72.2, 74.4), (60.4, 75.1), (60.8, 88.6), (-26.7, 98.1), (-28.4, 83.2), (2.5, 77.1),
                     (1.6, 73.4), (-34.4, 74), (-33.9, 106.5), (-78.1, 107), (-78.7, 66.6), (-68.7, 66.5),
                     (-68, 38.4), (-77, 38.4), (-77, 50.9), (-119.9, 48.3), (-117.6, 10.4), (-111.55, -18.6),
                     (-91.29, -14), (-86.2, -8.41), (-80.81, 2.05), (-76.81, 4.61), (-72.1, 3), (-72.1, -8.5), (-17.6, -8.5)],
             surface="plaza"),
)

STONE = ashlar("ddd5c3")
PALE = "e6dfcf"
TRIM = "d2c9b6"
SHADE = "a79d8b"
BLIND = "b5a88f"
PLINTH = ashlar("cbc2b0")
DECK = "8b9191"
LEAD = standing_seam("8f9b9f")
SKY = standing_seam("a9b5ae")
CROWN = glass("93a39e")
SCALES = shingle("9b9e99")
RIB = "7f837f"
PANE = glass("2f3a42")
LAMP = warm("2f3a42")
BUFF = brick("b39b78")
IRON = metal("22262a")

FLOOR = 3.0                       # portico and wing platforms
SPRING = 11.8                     # underside of the great entablature
CORNICE = 13.7
RAIL = 14.9
DECKZ = 13.3


def column(m, x, y, z, top, r=.46):
    n = 12 if m.detail else 5
    if m.detail:
        m.box(x, y, z, 2.7 * r, 2.7 * r, .18, PALE, bottom=False)
        m.column(x, y, z + .18, r * 1.28, .26, PALE, n, r * 1.08)
        m.column(x, y, z + .44, r, top - z - 1.54, PALE, n, r * .86, cap=False)
        m.column(x, y, top - 1.1, r * .84, .92, TRIM, 8, r * 1.4, cap=False, phase=pi / 8)
        m.box(x, y, top - .18, 2.8 * r, 2.8 * r, .18, PALE, top=False)
    else:
        m.column(x, y, z, r, top - z, PALE, n, cap=False)


def pilaster(m, w, s, out=0, width=.95):
    if not m.detail:
        x, y = w.xy(s, out)
        m.box(x, y, FLOOR, width, .5, SPRING - FLOOR, PALE, w.angle, top=False, bottom=False)
        return
    w.box(s, FLOOR, width, .5, SPRING - FLOOR - 1, PALE, out)
    w.box(s, SPRING - 1, width + .28, .72, 1, TRIM, out)
    if m.detail:
        w.box(s, FLOOR, width + .3, .74, .4, PALE, out)


def opening(m, w, s, z, width, h, tint, hood=True, bars=True, out=0):
    if m.detail:
        w.panel(s, z - .15, width + .44, h + .37, PALE, out + .05)
    w.panel(s, z, width, h, tint, out + .1)
    if not m.detail:
        return
    if hood:
        w.box(s, z + h + .3, width + .85, .6, .16, PALE, out)
    if bars:
        for i in (1, 2):
            w.panel(s - width / 2 + width * i / 3, z, .06, h, PALE, out + .14)
        w.panel(s, z + h / 2, width, .08, PALE, out + .145)


def bay(m, w, s, k, out=0):
    """A sash below and a blind window above."""
    opening(m, w, s, 3.9, 1.35, 2.35, LAMP if k % 7 in (1, 4) else PANE, out=out)
    opening(m, w, s, 8.75, 1.15, 1.75, BLIND, bars=False, out=out)


def entablature(m, w, a, b, out=0, dentils=True):
    c, d = (a + b) / 2, b - a
    if m.detail:
        w.box(c, SPRING, d, .3, .85, PALE, out)
    w.box(c, CORNICE - .55, d + .5, 1.3, .55, PALE, out)
    if m.detail and dentils:
        n = max(2, round(d / .75))
        for i in range(n):
            w.panel(a + d * (i + .5) / n, CORNICE - .85, .34, .3, TRIM, out + .19)


def balustrade(m, w, a, b, out=0, open_=True):
    c, d = (a + b) / 2, b - a
    w.box(c, CORNICE, d, .45, RAIL - CORNICE, PALE, out)
    if not open_:
        return
    n = max(1, round(d / 3.6))
    for i in range(n):
        s, half = a + d * (i + .5) / n, d / n / 2 - .5
        if m.detail:
            k = max(2, round(2 * half / .5))
            for j in range(k):
                w.panel(s - half + 2 * half * (j + .5) / k, CORNICE + .26, half / k * 1.05, .68, SHADE, out + .27)
        else:
            w.panel(s, CORNICE + .3, 2 * half, .6, "c3baa7", out + .29)


def gable(m, x0, y0, x1, y1, z, eave, ridge, side=LEAD, roof=SKY, hip=0):
    """A rooflight on low walls, with its ridge along the longer side."""
    r = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    m.prism(r, z, eave, side, cap=False)
    if x1 - x0 >= y1 - y0:
        c = (y0 + y1) / 2
        p, q = (x0 + hip, c, ridge), (x1 - hip, c, ridge)
        a, b, c, d = [(*v, eave) for v in r]
    else:
        c = (x0 + x1) / 2
        p, q = (c, y0 + hip, ridge), (c, y1 - hip, ridge)
        d, a, b, c = [(*v, eave) for v in r]
    m.quad(a, b, q, p, roof)
    m.quad(c, d, p, q, roof)
    m.tri(b, c, q, side)
    m.tri(d, a, p, side)
    if m.detail:
        m.beam(p, q, .13, "dde1de", 3)


def octagon(m, x, y, z, r, wall, rise, cap):
    ring = circle(x, y, r, 8, pi / 8)
    m.prism(ring, z, wall, STONE, cap=False)
    for w in m.walls(ring):
        w.panel(w.length / 2, wall - 1.5, w.length * .8, 1.1, CROWN, .06)
    m.prism(circle(x, y, r + .35, 8, pi / 8), wall, wall + .3, PALE, bottom=m.detail)
    m.column(x, y, wall + .3, r + .1, rise, SKY, 8, r * .28, cap=False, phase=pi / 8)
    m.column(x, y, wall + .3 + rise, r * .28, cap, PALE, 8, phase=pi / 8)
    m.column(x, y, wall + .3 + rise + cap, r * .34, cap * .8, LEAD, 8, 0, phase=pi / 8)
    if m.detail:
        for a, b in zip(circle(x, y, r + .1, 8, pi / 8), circle(x, y, r * .28, 8, pi / 8)):
            m.beam((*a, wall + .34), (*b, wall + .34 + rise), .1, "dde1de", 3)


def cupola(m, x, y):
    """Pierced octagonal turret on a terminal pavilion."""
    m.box(x, y, CORNICE, 5, 4.4, 1.9, PALE, bottom=False)
    ring = circle(x, y, 1.55, 8, pi / 8)
    m.prism(ring, 15.6, 18.7, STONE, cap=False)
    for w in m.walls(ring)[::1 if m.detail else 2]:
        w.panel(w.length / 2, 16.1, .72, 2.1, SHADE, .05)
        if m.detail:
            for j in range(4):
                w.panel(w.length / 2, 16.45 + j * .48, .72, .12, PALE, .09)
            w.panel(w.length / 2, 16.1, .1, 2.1, PALE, .1)
    m.prism(circle(x, y, 1.85, 8, pi / 8), 18.7, 19.1, PALE, bottom=m.detail)
    m.dome(x, y, 19.1, 1.5, 1.65, SCALES, 12 if m.detail else 8, 5 if m.detail else 2)
    m.column(x, y, 20.65, .3, .75, PALE, 6, .12)


def small_portico(m, side):
    c = side * 30
    w = m.wall((c - 5.5, 0), (c + 5.5, 0))
    front = 3.2
    for s in (-1, 1):
        m.box(c + s * 3.45, -front / 2 - .45, 0, 4.2, front + .9, FLOOR, PLINTH, bottom=False)
        for o in (2.05, 4.7):
            column(m, c + s * o, -front, FLOOR, SPRING, .44)
            pilaster(m, w, 5.5 + s * o)
        opening(m, w, 5.5 + s * 3.38, 3.9, 1.1, 2.3, PANE)
        opening(m, w, 5.5 + s * 3.38, 8.75, 1, 1.75, BLIND, bars=False)
    n = 9 if m.detail else 2
    for i in range(n):
        d = .55 + (front + .5) * (n - i) / n
        m.box(c, -d / 2, FLOOR * i / n, 2.5, d, FLOOR / n, PLINTH, bottom=False)
    w.panel(5.5, FLOOR, 2.3, 4.3, PALE, .05)
    w.panel(5.5, FLOOR, 1.6, 3.6, LAMP, .1)
    y = -front / 2 - .3
    m.box(c, y, SPRING, 10.7, front + .6, .95, PALE, top=False)
    m.box(c, y - .1, SPRING + .95, 10.4, front + .5, .5, PALE, top=False, bottom=False)
    m.box(c, y - .25, CORNICE - .55, 11.8, front + 1.1, .55, PALE)
    f = m.wall((c - 5.4, -front - .6), (c + 5.4, -front - .6))
    if m.detail:
        for i in range(14):
            f.panel(10.8 * (i + .5) / 14, CORNICE - .85, .34, .3, TRIM, .14)
    for a, b in ((0, 2.8), (8, 10.8)):
        balustrade(m, f, a, b, -.35)
    m.box(c, -front - .2, CORNICE, 5.2, .8, 2.2, PALE, bottom=False)
    m.box(c, -front - .2, 15.9, 5.5, 1.05, .2, PALE)
    for s in (-1, 1):
        m.box(c + s * 5.15, -front / 2, CORNICE, .45, front, RAIL - CORNICE, PALE, bottom=False)
    m.light(c, -2.2, 8.5, 6, "ffcf94")


def great_portico(m):
    # Platform with a flight of steps behind a low wall on each side.
    m.box(0, -6.4, 0, 22.4, 12.8, FLOOR, PLINTH, bottom=False)
    m.box(0, -12.75, FLOOR - .28, 22.8, .5, .28, PALE)
    for s in (-1, 1):
        m.box(s * 11.7, -12, 0, 1.4, 2, FLOOR + .5, PLINTH, bottom=False)
        m.box(s * 14.4, -12.75, 0, 4.4, .5, 1.7, PLINTH, bottom=False)
        m.box(s * 16.4, -12.4, 0, 1, 1.2, 2, PLINTH, bottom=False)
        n = 12 if m.detail else 3
        for i in range(n):
            d = 5.2 * (n - i) / n
            m.box(s * (11.1 + d / 2), -9.6, FLOOR * i / n, d, 5.2, FLOOR / n, PLINTH, bottom=False)
    xs = [1.31, 3.93, 6.55, 9.17]
    for s in (-1, 1):
        for x in xs:
            column(m, s * x, -10.15, FLOOR, SPRING, .48)
        column(m, s * 9.17, -6.2, FLOOR, SPRING, .48)
        for x in (3.93, 6.55):
            column(m, s * x, -1.5, FLOOR, SPRING, .48)
        m.box(s * 9.17, -1.6, FLOOR, 1, 1, SPRING - FLOOR, PALE, top=False)
    w = m.wall((-9.6, 0), (9.6, 0))
    for s in (-1, 1):
        w.panel(9.6 + s * 5.24, FLOOR, 1.7, 4.4, LAMP, .1)
        w.panel(9.6 + s * 5.24, 8.75, 1.2, 1.8, SHADE, .1)
        w.panel(9.6 + s * 7.9, FLOOR, 1.4, 3.6, PANE, .1)
    w.panel(9.6, FLOOR, 3.1, 5.2, PALE, .05)
    w.panel(9.6, FLOOR, 2.4, 4.6, LAMP, .1)
    # Plain frieze. The carved title is left out.
    m.box(0, -5.35, SPRING, 19.5, 10.7, .85, PALE, top=False)
    m.box(0, -5.3, SPRING + .85, 19.2, 10.6, .55, PALE, top=False, bottom=False)
    m.box(0, -5.6, CORNICE - .55, 20.6, 11.4, .55, PALE)
    if m.detail:
        f = m.wall((-9.6, -10.6), (9.6, -10.6))
        for i in range(26):
            f.panel(19.2 * (i + .5) / 26, CORNICE - .83, .34, .28, TRIM, .06)
        for s in (-1, 1):
            g = m.wall((s * 9.6, -10.6), (s * 9.6, 0)) if s > 0 else m.wall((-9.6, 0), (-9.6, -10.6))
            for i in range(14):
                g.panel(10.6 * (i + .5) / 14, CORNICE - .83, .34, .28, TRIM, .06)
    # Pediment with a recessed field and a raking cornice.
    half, y, back, apex = 10.3, -11.3, 3.5, 16.2
    m.tri((-half + .6, y + .7, CORNICE), (half - .6, y + .7, CORNICE), (0, y + .7, apex - .3), STONE)
    for s in (-1, 1):
        a, b = (s * half, y, CORNICE), (0, y, apex)
        lo, hi = (s * (half - 2.2), y, CORNICE), (0, y, apex - .55)
        q = [a, lo, hi, b] if s < 0 else [lo, a, b, hi]
        m.quad(*q, PALE)
        q = [lo, (lo[0], y + .7, lo[2]), (0, y + .7, hi[2]), hi]
        m.quad(*(q if s < 0 else q[::-1]), SHADE)
        q = [a, b, (0, back, apex), (s * half, back, CORNICE)]
        m.quad(*(q if s > 0 else q[::-1]), LEAD)
    for x in (-5.2, 0, 5.2):
        m.light(x, -5.5, 8, 7, "ffcf94")


def dome(m):
    y, r = 7.5, 4.6
    n = 32 if m.detail else 12
    m.box(0, y - .5, DECKZ, 17, 12, 2.3, STONE, top=DECK, bottom=False)
    m.box(0, y - .5, 15.6, 17.3, 12.3, .22, PALE)
    m.column(0, y, 15.6, r + .18, .5, PALE, n)
    m.column(0, y, 16, r, 3.7, STONE, n, cap=False)
    m.lathe(0, y, [(r, 19.4), (r + .5, 19.7), (r + .5, 20), (r + .15, 20.2), (r - .05, 20.25)] if m.detail else
            [(r, 19.4), (r + .5, 19.85), (r - .05, 20.25)], PALE, n)
    for i in range(8):
        a = tau * i / 8 - pi / 2
        c, s = cos(a), sin(a)
        x0, y0 = (r + .02) * c, y + (r + .02) * s
        w = m.wall((x0 + s * .8, y0 - c * .8), (x0 - s * .8, y0 + c * .8))
        if not m.detail:
            w.panel(.8, 16.4, 1, 2.45, SHADE, .3)
            continue
        w.arch(.8, 16.2, 1.5, 2.95, PALE, .04, 8)
        w.arch(.8, 16.4, 1.0, 2.55, SHADE, .09, 8)
        if m.detail:
            for j in range(5):
                w.panel(.8, 16.7 + j * .42, 1, .13, PALE, .13)
            for j in (-.22, .22):
                w.panel(.8 + j, 16.4, .12, 2.15, PALE, .14)
    rise, z = 4.75, 20.2
    m.dome(0, y, z, r - .05, rise, SCALES, n, 9 if m.detail else 4)
    if m.detail:
        for i in range(16):
            a = tau * (i + .5) / 16
            last = None
            for j in range(8):
                t = pi / 2 * j / 8.6
                q = (r + .05) * cos(t)
                p = [(q * cos(a) - e * sin(a), y + q * sin(a) + e * cos(a), z + (rise + .1) * sin(t))
                     for e in (-.17 * cos(t) - .04, .17 * cos(t) + .04)]
                if last:
                    m.quad(last[0], last[1], p[1], p[0], RIB)
                last = p
    m.lathe(0, y, [(1.5, 24.65), (1.35, 25.0), (.95, 25.15)], RIB, 12 if m.detail else 8)
    ring = circle(0, y, .8, 8, pi / 8)
    m.prism(ring, 25.1, 27.4, STONE, cap=False)
    for w in m.walls(ring) if m.detail else ():
        w.panel(w.length / 2, 25.75, .3, 1.35, SHADE, .04)
    m.prism(circle(0, y, 1.02, 8, pi / 8), 27.4, 27.62, PALE, bottom=m.detail)
    m.dome(0, y, 27.62, .85, .75, SCALES, 8, 3)
    m.column(0, y, 28.3, .22, .7, RIB, 6, .06)
    for s in (-1, 1):
        m.light(s * 7.2, 1.8, 17, 3, "d8b080")


def front(m):
    w = m.wall((-71.49, 0), (70.06, 0))
    o = 71.49
    m.box(-.7, -.08, 0, 141.8, .5, FLOOR, PLINTH, bottom=False)
    w.panel(o, 7.9, 141, .22, PALE, .06)
    k = 0
    for s in (-1, 1):
        # The west end is 1.4 m longer in the survey.
        end = 71.35 if s < 0 else 69.95
        c = o + s * 13.15
        for a, b, d in ((10, 16.5, 1.3), (42.7, 50.7, 1.6), (62.2, end + .1, 1.0)):
            w.box(o + s * (a + b) / 2, 0, b - a, d, FLOOR, PLINTH)
        w.box(c, FLOOR, 6.3, .9, SPRING - FLOOR + 1.4, STONE, 0)
        for x in (11, 13.95):
            bay(m, w, o + s * x, k, .45)
            k += 1
        for x in (12.45, 15.6):
            pilaster(m, w, o + s * x, .45)
        for x in (18.7, 22.2, 36.9, 39.3, 41.7, 52.8, 56.2, 59.6):
            bay(m, w, o + s * x, k)
            k += 1
        # Terminal pavilion with coupled pilasters.
        w.box(o + s * 46.7, FLOOR, 7.6, 1.2, SPRING - FLOOR + 1.4, STONE, 0)
        bay(m, w, o + s * 46.7, k, .6)
        k += 1
        for x in (43.6, 45.1, 48.3, 49.8):
            pilaster(m, w, o + s * x, .6)
        mid = (62.4 + end) / 2
        w.box(o + s * mid, FLOOR, end - 62.4, .6, SPRING - FLOOR + 1.4, STONE, 0)
        bay(m, w, o + s * mid, k, .3)
        k += 1
        for x in (63.2, end - .7):
            pilaster(m, w, o + s * x, .3)
        for a, b, out in ((10, 16.3, .45), (16.3, 24.6, 0), (35.4, 42.9, 0), (42.9, 50.5, .6),
                          (50.5, 62.4, 0), (62.4, end, .3)):
            i, j = sorted((o + s * a, o + s * b))
            entablature(m, w, i, j, out)
            balustrade(m, w, i, j, out)
        cupola(m, s * 46.7, 2.4)
        small_portico(m, s)


def long_wall(m, a, b, n, lit=(), tint=PANE):
    """The plainer stone returns."""
    w = m.wall(a, b)
    entablature(m, w, 0, w.length, dentils=False)
    balustrade(m, w, 0, w.length, -.1, open_=False)
    if m.detail:
        w.panel(w.length / 2, 7.9, w.length, .22, PALE, .06)
    for i in range(n):
        s = w.length * (i + .5) / n
        opening(m, w, s, 3.2, 1.3, 2.3, LAMP if i in lit else tint, hood=False, bars=False)
        opening(m, w, s, 8.75, 1.15, 1.75, BLIND, hood=False, bars=False)
    return w


def galleries(m):
    m.prism(MAIN, 0, DECKZ, STONE, cap=DECK)
    long_wall(m, MAIN[1], MAIN[2], 7, (1, 5))
    long_wall(m, MAIN[9], MAIN[10], 6, (2,))
    long_wall(m, MAIN[8], MAIN[9], 2)
    long_wall(m, MAIN[21], MAIN[22], 7, (3,))
    long_wall(m, MAIN[24], MAIN[0], 5, (2,))
    # Rounded staircase bay on St Martin's Place.
    for a, b in zip(MAIN[2:8], MAIN[3:9]):
        w = m.wall(a, b)
        if m.detail:
            w.box(w.length / 2, CORNICE - .55, w.length + .3, .8, .55, PALE)
            w.box(w.length / 2, CORNICE, w.length, .4, RAIL - CORNICE, PALE)
        else:
            w.box(w.length / 2, CORNICE - .55, w.length, .5, RAIL - CORNICE + .55, PALE)
        w.panel(w.length / 2, 3.2, w.length * .45, 3, PANE, .06)
    # Front range: grey clerestory roofs with glazed crowns.
    for s in (-1, 1):
        for a, b in ((17.5, 25.5), (26, 43), (51, 67.8)):
            r = rectangle(s * (a + b) / 2, 8.2, b - a, 10.5)
            t = rectangle(s * (a + b) / 2, 8.2, b - a - 3, 6.4)
            m.prism(r, DECKZ, 16.5, LEAD, cap=False, roof=t)
            m.cap(t, 16.5, CROWN)
            if m.detail:
                for i in range(int((b - a - 3) / 3) + 1):
                    x = s * (a + b) / 2 - (b - a - 3) / 2 + 3 * i
                    m.beam((x, 5, 16.53), (x, 11.4, 16.53), .08, "dde1de", 3)
    # Central hall and the ranks of top-lit rooms.
    gable(m, -5.5, 15.5, 5.5, 44, DECKZ, 15.4, 17.4, hip=2)
    rows = [(9, 17, 24, 25), (-24, 17, -9, 25), (-24, 28, -9, 36), (-52, 27, -41.5, 45), (-66, 27, -54, 45),
            (9, 28, 22, 44), (49, 17, 67, 25), (50, 26, 68, 37), (-66, 48, -38, 56), (-66, 59, -38, 67),
            (-34, 40, -9, 48), (-34, 51, -9, 59), (-34, 62, -6, 70), (-4, 48, 22, 57), (-4, 60, 24, 69),
            (27, 54, 49, 62), (27, 64, 64, 71)]
    for i, (a, b, c, d) in enumerate(rows):
        gable(m, a, b, c, d, DECKZ, 14.7 + .3 * (i % 3), 16.5 + .35 * (i % 3), hip=1.6)
    # The Barry Rooms: an octagon at the crossing of four arms.
    gable(m, 24.5, 34, 47.5, 43, DECKZ, 15.2, 17, hip=1)
    gable(m, 31.5, 26.5, 40.5, 51.5, DECKZ, 15.2, 17, hip=1)
    octagon(m, 36, 38.5, DECKZ, 6.4, 18.2, 2.8, .8)
    octagon(m, -33, 31, DECKZ, 4.2, 16.4, 1.7, .5)
    # Vaulted roof behind the west end.
    n = 8 if m.detail else 5
    arc = [(-60 + 6 * cos(pi * i / n), 14.2 + 3 * sin(pi * i / n)) for i in range(n + 1)]
    m.box(-60, 20.6, DECKZ, 12, 11, .9, LEAD, top=False, bottom=False)
    for (a, za), (b, zb) in zip(arc, arc[1:]):
        m.quad((b, 15.1, zb), (a, 15.1, za), (a, 26.1, za), (b, 26.1, zb), standing_seam("c0c6c3"))
        m.tri((-60, 15.1, 14.2), (a, 15.1, za), (b, 15.1, zb), LEAD)
        m.tri((-60, 26.1, 14.2), (b, 26.1, zb), (a, 26.1, za), LEAD)
    # Open belvedere, a ventilation tower toward the northeast.
    x, y = 57, 48
    m.box(x, y, DECKZ, 4.4, 4.4, 4.7, STONE, top=False, bottom=False)
    m.box(x, y, 18, 4.9, 4.9, .3, PALE)
    for a in (-1, 1):
        for b in (-1, 1):
            m.box(x + a * 1.75, y + b * 1.75, 18.3, .9, .9, 2.9, STONE, top=False, bottom=False)
    m.box(x, y, 21.2, 4.8, 4.8, .8, PALE)
    # Plant.
    white = "b4b8b4"
    for x, y, a, b, h in ((-14, 21, 5, 2, 2.4), (46, 47, 4, 5, 2.2), (-36, 62, 3, 9, 2.8), (24.5, 48, 4, 4, 2.4),
                          (-46, 21, 9, 5, 2.6), (-7, 54, 3.4, 8, 2.6)):
        m.box(x, y, DECKZ, a, b, h, white, bottom=False)
    # Flag on the west portico, as in recent photographs.
    m.beam((-30, -.6, CORNICE), (-30, -.6, 25), .09, "e8e8e4", 5, .05)
    for y, turn in ((-.62, 1), (-.58, -1)):
        def cloth(x0, x1, z0, z1, tint, lift=0):
            v = [(-29.9 + x0, y - lift * turn, z0), (-29.9 + x1, y - lift * turn, z0),
                 (-29.9 + x1, y - lift * turn, z1), (-29.9 + x0, y - lift * turn, z1)]
            m.quad(*v[::turn], tint)
        cloth(0, 2.8, 23.2, 24.7, "27376a")
        cloth(0, 2.8, 23.75, 24.15, "eeeeea", .02)
        cloth(1.15, 1.65, 23.2, 24.7, "eeeeea", .025)
        cloth(0, 2.8, 23.84, 24.06, "b5313c", .04)
        cloth(1.27, 1.53, 23.2, 24.7, "b5313c", .045)


def north(m):
    """Northern extension of 1975 and the northwest galleries."""
    ext = [(3.3, 77.6), (59.3, 75.2), (59.7, 87.7), (-25.7, 96.9), (-27.2, 84.1)]
    m.prism(ext, DECKZ, 16.4, ashlar("c9c1b1"), cap=DECK)
    gable(m, 6, 79.4, 56, 86, 16.4, 17.2, 18.4, hip=1.5)
    gable(m, -23, 85.2, 3, 91.8, 16.4, 17.2, 18.4, hip=1.5)
    w = m.wall((60.14, 88.06), (-26.13, 97.4))
    for z, h in ((4.6, .3), (12.7, .35), (16.05, .35)):
        w.box(w.length / 2, z, w.length, .4, h, PALE)
    if not m.detail:
        w.panel(w.length / 2, 13.6, w.length - 1, 1.5, PANE, .08)
    for i in range(16):
        s = w.length * (i + .5) / 16
        w.panel(s, .8, 3.7, 3.1, LAMP if i in (3, 4, 10) else PANE, .08)
        if m.detail:
            w.panel(s, 13.6, 3.6, 1.5, PANE, .08)
        if m.detail:
            w.box(s + w.length / 32, 4.9, .3, .3, 7.8, PALE)
            w.panel(s, .8, .1, 3.1, IRON, .12)
    for a, b, n in ((MAIN[11], MAIN[12], 3), (MAIN[13], MAIN[14], 3)):
        w = m.wall(a, b)
        w.row(n, 4.8, 2.2, 1.6, PANE, out=.08)
    # Northwest block.
    m.prism([(-34.8, 74), (-34.8, 105.6), (-77.2, 106.1), (-77.7, 67.5), (-68.5, 67.5), (-68.5, 74)],
            DECKZ, 14.6, STONE, cap=DECK)
    for a in (-74.5, -62.5, -50):
        gable(m, a, 77, a + 10, 103, 14.6, 15.6, 17.4, hip=1.6)
    for a, b, n in ((MAIN[18], MAIN[19], 10), (MAIN[19], MAIN[20], 9), (MAIN[17], MAIN[18], 7)):
        w = m.wall(a, b)
        w.box(w.length / 2, 14.2, w.length + .3, .7, .4, PALE)
        w.panel(w.length / 2, 7.9, w.length, .25, PALE, .06)
        for i in range(n):
            s = w.length * (i + .5) / n
            opening(m, w, s, 2.2, 1.5, 2.8, LAMP if i in (2, 6) else PANE, hood=False)
            opening(m, w, s, 9, 1.4, 2.2, LAMP if i == 4 else PANE, hood=False, bars=False)


def wing(m):
    """Sainsbury Wing. Its pilasters crowd together toward the old building."""
    walls = [STONE] * len(WING)
    walls[0] = walls[1] = BUFF                       # north and Whitcomb Street
    walls[7] = walls[8] = curtain("26343b")          # glazed stair on Jubilee Walk
    for (a, b), tint in zip(edges(WING), walls):
        m.quad((*a, 0), (*b, 0), (*b, 14.7), (*a, 14.7), tint)
    m.cap(WING, 14.7, DECK)
    m.box(-77.95, 21, 14.7, .5, 34, .2, "4d585c")
    faces = [m.wall(a, b) for a, b in edges(WING)]
    corner, south, angled, screen, end = faces[2], faces[3], faces[4], faces[5], faces[6]
    for w in (corner, south, angled, screen, end):
        w.box(w.length / 2, CORNICE - .5, w.length + .3, .9, .5, TRIM)
        w.box(w.length / 2, 14.6, w.length + .1, .5, .55, PALE)
        w.panel(w.length / 2, SPRING, w.length, .16, PALE, .06)
    # Dark porches cut in the stone screen.
    south.panel(3.3, 0, 3.6, 5.2, PANE, .08)
    south.panel(13, 0, 9, 5.2, LAMP, .08)
    angled.panel(3.6, 0, 4.8, 5.2, LAMP, .08)
    screen.panel(3.1, 0, 2.7, 5.2, LAMP, .08)
    screen.panel(7.2, 0, 2.1, 5.2, PANE, .08)
    if m.detail:
        for i in range(1, 6):
            south.panel(8.5 + 1.5 * i, 0, .09, 5.2, IRON, .12)
        for i in range(1, 4):
            angled.panel(1.2 + 1.2 * i, 0, .09, 5.2, IRON, .12)
    x, y = south.xy(6.9, .15)
    m.box(x, y, 0, 1.6, 1.6, 3, PLINTH, south.angle, bottom=False)
    column(m, x, y, 3, SPRING, .46)
    for w, places in ((angled, (6.4,)), (screen, (.9, 5.3, 8.9, 10.2, 11.2)), (end, (.5, 1.6, 2.7, 3.7))):
        for s in places:
            w.box(s, 0, 1.15, .7, 3, PLINTH)
            pilaster(m, w, s, .05, .85)
    for w, s in ((south, 3.3), (south, 13), (angled, 3.6), (screen, 3.1), (screen, 7.1)):
        opening(m, w, s, 8.75, 1.4, 1.9, "cfc6b3", bars=False)
    # Pall Mall East corner: square openings and tall gridded windows.
    for i in range(6):
        s = 3 + i * 4.3
        corner.panel(s, .3, 2.6, 3.6, LAMP if i in (1, 4) else PANE, .08)
        corner.panel(s, 5, 2.6, 4.4, LAMP if i == 2 else PANE, .08)
        if m.detail:
            corner.panel(s, 5, .14, 4.4, PALE, .12)
            corner.panel(s, 7.7, 2.6, .14, PALE, .125)
    west, back = faces[1], faces[0]
    for w, n in ((west, 8), (back, 8)):
        w.box(w.length / 2, 14.3, w.length, .4, .5, PALE)
        w.panel(w.length / 2, 5, w.length, .3, PALE, .06)
        for i in range(n):
            s = w.length * (i + .5) / n
            w.panel(s, 1.2, 2.2, 2.5, LAMP if i in (2, 5) else PANE, .08)
            if i % 2:
                w.panel(s, 7, 1.7, 2.6, PANE, .08)
    if m.detail:
        for w in (faces[7], faces[8]):
            for i in range(1, int(w.length / 2.4)):
                w.panel(2.4 * i, 0, .1, 14.7, IRON, .06)
    # Roof lanterns above three parallel suites of rooms.
    for a, y0, y1 in ((-89.5, 2, 45), (-101.5, -8, 44), (-113.5, 12, 43)):
        gable(m, a, y0, a + 9.4, y1, 14.7, 16.3, 17.9, hip=2.5)
    m.box(-84.5, 22, 14.7, 6, 14, 2, metal("9ba4a5"), bottom=False)
    # Round link over Jubilee Walk, open below.
    n = 16 if m.detail else 8
    m.prism(circle(-73.2, 33, 5.9, n, pi / n), 4.6, 12.2, STONE, cap=DECK, bottom=True)
    if m.detail:
        m.prism(circle(-73.2, 33, 6.2, n, pi / n), 11.7, 12.25, PALE, cap=DECK, bottom=True)
    m.column(-73.2, 33, 12.2, 3.6, 1.5, SKY, n, 0, cap=False)
    for x in (-76.3, -70.1):
        m.column(x, 28.6, 0, .5, 4.6, STONE, 10 if m.detail else 6, cap=False)
    m.light(-73.2, 30, 4, 5, "ffcf94")


def grounds(m):
    """Lawns and railings between the porticoes."""
    for a, b in ((-71.5, -36.2), (-23.8, -17.7), (17.7, 23.8), (36.2, 70)):
        m.box((a + b) / 2, -4.9, 0, b - a, 5.4, .12, leaf("6b8752"), bottom=False)
        if m.detail:
            m.beam((a, -2, 1.25), (b, -2, 1.25), .05, IRON, 3)
            n = round((b - a) / 1.5)
            for i in range(n + 1):
                x = a + (b - a) * i / n
                m.beam((x, -2, .1), (x, -2, 1.3), .04, IRON, 3)
            for i in range(round((b - a) / 4)):
                m.dome(a + 2 + 4 * i, -1.2, .1, .75, .9, leaf("56723f"), 6, 2)


def build(m):
    if not m.detail:
        # Undersides never show from a distance.
        m.box = partial(m.box, bottom=False)
    galleries(m)
    front(m)
    great_portico(m)
    dome(m)
    north(m)
    wing(m)
    grounds(m)
