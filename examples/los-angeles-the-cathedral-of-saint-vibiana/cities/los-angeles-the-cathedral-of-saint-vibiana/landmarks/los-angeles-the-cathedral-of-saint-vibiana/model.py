"""Vibiana, the former Cathedral of Saint Vibiana, 1876 with a 1920s front.

The origin is on the ridge, where the tiled front roof meets the nave. Main
Street is on the negative Y side and the bell tower stands at the far end.
Heights and extents follow the 2023 federal lidar. Metres above the sidewalk.
The attached former rectory and covered court are plain forms on the -X side.
"""
from math import cos, pi, sin, tau

from art import (Paint, ashlar, clay, glass, metal, rectangle,
                 standing_seam, warm, washed)

PLACE = dict(
    name="Vibiana",
    at=[-118.24461302, 34.05056751],
    angle=-128.044,
    group="attraction",
    view=[0, 12, 12, 18.75, 48, 97],
    detail=60,
    replace=[[[-12.6, -10.75], [12.6, -10.75], [12.6, 34.1], [14.2, 34.1], [14.2, 39.4], [12.6, 39.4],
              [12.6, 51.4], [-12.6, 51.4], [-12.6, 39.4], [-14.2, 39.4], [-14.2, 34.1], [-12.6, 34.1]],
             [[-36.2, 30.2], [-26.0, 30.2], [-26.0, 48.0], [-25.4, 48.0], [-25.4, 53.2], [-12.0, 53.2],
              [-12.0, 59.6], [-36.2, 59.6]]],
    lot=dict(ground=[[-13.6, -12.6], [16.7, -12.6], [16.7, -9.4], [15.1, -9.4], [15.1, 52.4], [-11.0, 52.4],
                     [-11.0, 60.4], [-37.0, 60.4], [-37.0, 29.4], [-26.0, 29.4],
                     [-14.6, 14.0], [-13.6, 14.0]], surface="plaza"),
)

LIME = ashlar("dccfb6")           # Indiana limestone front
TRIM = "e9dfca"
SHADE = "b9ab91"
PLINTH = ashlar("b5ab9a")
STUCCO = "eee8da"                 # painted brick of the 1876 body
RIB = "f6f1e6"
SHADOW = "cbc3b3"
TILE = clay("9b5b48")
SEAM = standing_seam("8f989d")
DECK = "a5aaa9"
PANE = glass("39464f")
LAMP = warm("39464f")
DOOR = "33291f"
IRON = metal("3a3c3c")
UNIT = metal("b1b6b5")

FRONT = -10.6                     # street face of the gabled centre
WING = -10.4                      # street face of the lower side bays
HALF = 7.35                       # centre block
SIDE = 12.4                       # aisle and wing walls
BAY = 5.55
REAR = 45.2                       # stepped gable behind the nave
APSE = 51.1                       # low rear rooms
TOWER = 48.05


def both(m, a, b, fn):
    """Run fn on the matching wall on each side. s is measured from the street."""
    for side in (-1, 1):
        if side > 0:
            w = m.wall((SIDE, a), (SIDE, b))
            fn(w, lambda y: y - a, side)
        else:
            w = m.wall((-SIDE, b), (-SIDE, a))
            fn(w, lambda y: b - y, side)


def arched(m, w, s, z, width, h, lit=False, hood=True):
    n = 10 if m.detail else 3
    if m.detail and hood:
        w.arch(s, z + h * .52, width + .95, h * .48 + .48, RIB, .06, n)
    w.arch(s, z, width + .3, h + .15, SHADOW, .09, n)
    w.arch(s, z, width, h, LAMP if lit else PANE, .13, n)
    if m.detail:
        w.panel(s, z, .07, h - .06, RIB, .17)
        for k in (.33, .64):
            w.panel(s, z + h * k, width, .07, RIB, .17)
        w.box(s, z - .2, width + .5, .36, .2, RIB)


def band(m, line, y0, y1, thick, tint, top=None, under=True):
    """A plate that follows an (x, z) line from left to right, y0 to y1."""
    for (a, za), (b, zb) in zip(line, line[1:]):
        m.quad((a, y0, za), (b, y0, zb), (b, y1, zb), (a, y1, za), top or tint)
        if under:
            m.quad((a, y1, za - thick), (b, y1, zb - thick), (b, y0, zb - thick), (a, y0, za - thick), tint)
        m.quad((a, y0, za - thick), (b, y0, zb - thick), (b, y0, zb), (a, y0, za), tint)
        m.quad((b, y1, zb - thick), (a, y1, za - thick), (a, y1, za), (b, y1, zb), tint)
    for (x, z), left in ((line[0], True), (line[-1], False)):
        p = [(x, y1, z - thick), (x, y0, z - thick), (x, y0, z), (x, y1, z)]
        m.quad(*(p if left else p[::-1]), tint)


def silhouette(m, line, y0, y1, base, tint):
    """An upright plate: flat bottom, any (x, z) top line, capped along the top."""
    for (a, za), (b, zb) in zip(line, line[1:]):
        if b - a > .001:
            m.quad((a, y0, base), (b, y0, base), (b, y0, zb), (a, y0, za), tint)
            m.quad((b, y1, base), (a, y1, base), (a, y1, za), (b, y1, zb), tint)
        m.quad((a, y0, za), (b, y0, zb), (b, y1, zb), (a, y1, za), tint)
    for (x, z), left in ((line[0], True), (line[-1], False)):
        p = [(x, y1, base), (x, y0, base), (x, y0, z), (x, y1, z)]
        m.quad(*(p if left else p[::-1]), tint)


def disc(m, w, s, z, r, tint, out, n):
    for i in range(n):
        a, b = tau * i / n, tau * (i + 1) / n
        m.tri(w.pt(s, z, out), w.pt(s + r * cos(a), z + r * sin(a), out),
              w.pt(s + r * cos(b), z + r * sin(b), out), tint)


def niche(m, w, s, z, width, h):
    """Empty shell niche. The statues are artwork and are left out."""
    n = 8 if m.detail else 3
    w.arch(s, z, width + .3, h + .15, TRIM, .05, n)
    w.arch(s, z, width, h, SHADE, .09, n)
    if m.detail:
        w.panel(s + width * .3, z, width * .25, h * .78, "a2947b", .12)
        w.box(s, z - .22, width + .5, .5, .22, TRIM)


def door(m, w, s, z, width, h):
    w.panel(s, z, width + .36, h + .18, TRIM, .17)
    w.panel(s, z, width, h, DOOR, .2)
    if m.detail:
        for c in (-.25, .25):
            for i in range(6):
                w.panel(s + c * width, z + .15 + i * h / 6.1, width * .33, h / 8.4, "4d4033", .23)
        w.panel(s, z, .05, h, "17120e", .24)


def pilaster(m, w, s, z, h, width, depth=.16, tint=LIME):
    w.box(s, z, width, depth * 2, h, tint)
    if m.detail:
        w.box(s, z, width + .16, depth * 2 + .14, .32, TRIM)
        w.box(s, z + h - .4, width + .18, depth * 2 + .16, .4, TRIM)


def balusters(m, w, a, b, z, h, out, n):
    """A stone rail with open balusters, or a shaded panel from afar."""
    w.box((a + b) / 2, z, b - a, .3, .16, TRIM, out)
    w.box((a + b) / 2, z + h - .17, b - a, .36, .17, TRIM, out)
    if m.detail:
        for i in range(n):
            x, y = w.xy(a + (b - a) * (i + .5) / n, out)
            m.column(x, y, z + .16, .085, h - .33, TRIM, 5, cap=False)
    else:
        w.box((a + b) / 2, z + .16, b - a, .12, h - .33, SHADE, out, top=False)


def centre(m):
    """The gabled middle of the Main Street front."""
    m.box(0, (FRONT + .4) / 2, 0, 2 * HALF, .4 - FRONT, 15.6, LIME, top=False, bottom=False)
    wall = [(-HALF, 15.75), (0, 19.1), (HALF, 15.75)]
    silhouette(m, wall, FRONT, .4, 15.55, LIME)
    m.box(0, FRONT, 0, 2 * HALF + .16, .3, 1.35, PLINTH)
    # Tiled roof, with the raking cornice carried on the front.
    roof = [(-7.9, 16.0), (-6.95, 16.12), (0, 19.3), (6.95, 16.12), (7.9, 16.0)]
    band(m, roof, -11.05, .7, .2, TRIM, TILE)
    band(m, [(x, z + .03) for x, z in roof], -11.45, -11.02, .36, TRIM)
    band(m, [(x * .985, z - .33) for x, z in roof], -11.05, FRONT, .3, TRIM)
    if m.detail:
        for side in (-1, 1):
            for i in range(17):
                x = side * (.35 + i * .4)
                m.box(x, -10.87, 18.35 - abs(x) * .457, .16, .26, .2, TRIM)
            for i in range(26):
                m.box(side * 7.5, -10.4 + i * .42, 15.5, .3, .18, .22, TRIM)
        m.beam((0, -11.4, 19.34), (0, .7, 19.34), .1, TILE, 5)
    w = m.wall((-HALF, FRONT), (HALF, FRONT))
    # Main entablature, breaking forward over the paired corner pilasters.
    w.box(HALF, 7.75, 2 * HALF, .3, .85, TRIM)
    w.box(HALF, 8.6, 2 * HALF + .7, 1.0, .3, TRIM)
    for side in (-1, 1):
        w.box(HALF + side * 6.3, 7.75, 2.35, .56, .85, TRIM)
        w.box(HALF + side * 6.4, 8.6, 2.75, 1.36, .32, TRIM)
        w.box(HALF + side * 6.75, 15.4, 2.1, 1.0, .5, TRIM)
        for x, wide in ((6.75, 1.05), (5.5, .8)):
            pilaster(m, w, HALF + side * x, 1.35, 6.4, wide)
            pilaster(m, w, HALF + side * x, 8.92, 6.5, wide, .11)
        niche(m, w, HALF + side * 3.72, 10.35, 1.05, 2.6)
    if m.detail:
        for i in range(37):
            w.box(.2 + i * .397, 8.44, .17, .72, .16, TRIM)
        w.box(HALF, 9.55, 10.0, .16, .16, TRIM)
    # Rose window in a tall blind arch. Tracery is an original plain rosette.
    n = 24 if m.detail else 10
    s = HALF
    w.arch(s, 9.7, 3.75, 6.2, TRIM, .04, 12 if m.detail else 5)
    w.arch(s, 9.7, 3.35, 6.0, LIME, .075, 12 if m.detail else 5)
    disc(m, w, s, 13.95, 1.62, TRIM, .11, n)
    disc(m, w, s, 13.95, 1.32, SHADE, .15, n)
    if m.detail:
        for i in range(12):
            a = tau * i / 12
            disc(m, w, s + .97 * cos(a), 13.95 + .97 * sin(a), .22, PANE, .19, 7)
        w.box(s, 15.55, .4, .5, .85, TRIM)
    disc(m, w, s, 13.95, .68, LAMP, .19, 14 if m.detail else 8)
    # Entrance: paired columns under a pediment.
    door(m, w, s, .55, 2.35, 4.3)
    for side in (-1, 1):
        w.box(s + side * 2.15, 0, 1.95, 1.5, .5, PLINTH)
        for x in (1.72, 2.6):
            cx, cy = w.xy(s + side * x, .42)
            m.column(cx, cy, .5, .33, 4.65, TRIM, 12 if m.detail else 5, .28, cap=False)
            if m.detail:
                m.column(cx, cy, .5, .43, .22, TRIM, 12, .38)
                w.box(s + side * x, 5.0, .76, .76, .2, TRIM, .42)
    w.box(s, .0, 2.4, 1.5, .28, PLINTH)
    w.box(s, 5.15, 6.15, 1.6, .95, TRIM)
    x0 = FRONT
    band(m, [(-3.4, 6.2), (0, 7.6), (3.4, 6.2)], x0 - 1.05, x0, .22, TRIM)
    m.box(0, x0 - .5, 6.0, 6.8, 1.1, .14, TRIM)
    m.tri((-3, x0 - .78, 6.12), (3, x0 - .78, 6.12), (0, x0 - .78, 7.4), LIME)
    m.light(0, FRONT - 1.4, 4.6, 5, "ffd29a")
    # Stone cross at the peak.
    y = -10.6
    m.box(0, y, 19.2, .6, .6, .35, TRIM)
    m.box(0, y, 19.5, .24, .24, 1.85, TRIM)
    m.box(0, y, 20.6, 1.1, .22, .24, TRIM)


def wings(m):
    """Lower side bays that carry the limestone front round each corner."""
    for side in (-1, 1):
        mid = side * (HALF + SIDE) / 2
        m.box(mid, (WING + .4) / 2, 0, SIDE - HALF, .4 - WING, 9.85, LIME, top=DECK, bottom=False)
        m.box(mid, WING, 0, SIDE - HALF + .1, .26, 1.35, PLINTH)
        a, b = sorted((side * HALF, side * SIDE))
        w = m.wall((a, WING), (b, WING))
        c = side * 10.55 - a
        # Cornice, corner piers and roof balustrade.
        w.box(w.length / 2, 9.3, w.length + .2, .6, .5, TRIM)
        for s in (.75, w.length - .3) if side < 0 else (.3, w.length - .75):
            w.box(s, 9.8, 1.0, .5, 1.45, LIME, -.1)
        balusters(m, w, 1.0, w.length - 1.0, 9.85, 1.3, -.1, 9)
        door(m, w, c, .35, 2.05, 3.65)
        niche(m, w, c, 6.15, 1.1, 2.2)
        line = [(c + a + 1.62 * cos(pi - pi * i / 8), 4.65 + .62 * sin(pi * i / 8)) for i in range(9)]
        band(m, line if m.detail else line[::2], WING - .62, WING, .26, TRIM)
        w.box(c, 4.3, 2.9, .3, .3, TRIM)
        if m.detail:
            for d in (-1.35, 1.35):
                w.box(c + d, 3.75, .3, .7, .75, TRIM)
        w.box(c, 0, 2.7, .9, .3, PLINTH)
        # Volute against the nave wall.
        n = 8 if m.detail else 3
        curve = [(HALF + 2.3 * (1 - cos(pi / 2 * i / n)), 13.5 - 2.35 * sin(pi / 2 * i / n)) for i in range(n + 1)]
        curve = [(side * x, z) for x, z in curve]
        silhouette(m, curve[::side], WING + .15, WING + .7, 9.8, LIME)
        # Rooftop unit with its duct through the nave wall.
        m.box(side * 9.7, -2.2, 9.85, 2.1, 3.5, 1.1, UNIT)
        m.box(side * 9.05, 1.6, 9.0, .75, 3.7, 1.85, UNIT)
        m.box(side * 7.9, 3.15, 9.2, 2.2, .75, 1.65, UNIT)

    def flank(w, at, side):
        w.box(at(-5.2), 9.3, 10.6, .5, .5, TRIM)
        for y in (-9.9, -.3):
            w.box(at(y), 9.8, .9, .5, 1.3, LIME, -.15)
        w.box(at(-5.1), 9.8, 8.7, .34, 1.0, LIME, -.15)
        w.box(at(-5.2), 0, 10.5, .2, 1.35, PLINTH)
        for k, y in enumerate((-8.1, -5.1, -2.1)):
            for d in (-.5, .5):
                w.panel(at(y) + d, 6.35, .78, 1.75, TRIM, .05)
                w.panel(at(y) + d, 6.42, .6, 1.6, LAMP if k == 1 and side < 0 else PANE, .09)
            if m.detail:
                w.box(at(y), 6.12, 2.0, .3, .16, TRIM)
            if k != 2 or side > 0:
                w.panel(at(y), 2.6, 1.2, 1.9, TRIM, .05)
                w.panel(at(y), 2.7, .95, 1.7, PANE, .09)
        if side < 0:
            door(m, w, at(-2.1), .55, 1.7, 3.0)
            w.box(at(-2.1), 0, 2.6, 1.5, .5, PLINTH)
    both(m, WING, .4, flank)
    # Garden wall and gate beside the south-west bay.
    m.box(14.35, WING, 0, 3.8, .35, 3.7, LIME, top=TRIM)
    w = m.wall((12.4, WING - .175), (16.25, WING - .175))
    w.arch(1.7, .05, 1.35, 2.5, "3a342b", .05, 8 if m.detail else 4)
    if m.detail:
        w.box(2, 3.62, 3.9, .5, .16, TRIM)


def body(m):
    """The 1876 nave with its clerestory and buttressed aisles."""
    y0, y1 = .4, REAR - .6
    for side in (-1, 1):
        x = side * 6.45
        p = [(x, y0, 9), (x, y1, 9), (x, y1, 14.5), (x, y0, 14.5)]
        m.quad(*(p if side > 0 else p[::-1]), STUCCO)
        a, b = sorted((side * 6.4, side * (SIDE - .3)))
        za, zb = (9.6, 8.95) if side > 0 else (8.95, 9.6)
        m.quad((a, y0, za), (b, y0, zb), (b, y1, zb), (a, y1, za), DECK)
        if m.detail:
            m.box(side * 6.6, (y0 + y1) / 2, 13.75, .3, y1 - y0, .22, RIB)
            for i in range(74):
                m.box(side * 6.6, y0 + .5 + i * .59, 14.0, .24, .24, .2, RIB)
            for i in range(4):
                m.beam((side * 6.58, 6 + i * 11.1, 9.4), (side * 6.58, 6 + i * 11.1, 14.4), .07, IRON, 4)
    band(m, [(-7.0, 14.45), (-6.4, 14.5), (0, 17.08), (6.4, 14.5), (7.0, 14.45)], y0, y1, .22, RIB, SEAM)
    if m.detail:
        m.beam((0, y0, 17.12), (0, y1, 17.12), .1, metal("727b80"), 5)

    def aisle(w, at, side):
        w.model.quad(w.pt(at(.4), 0), w.pt(at(REAR), 0), w.pt(at(REAR), 9.1), w.pt(at(.4), 9.1), STUCCO) \
            if side > 0 else \
            w.model.quad(w.pt(at(REAR), 0), w.pt(at(.4), 0), w.pt(at(.4), 9.1), w.pt(at(REAR), 9.1), STUCCO)
        length = REAR - .4
        w.box(at(.4 + length / 2), 9.0, length, .5, .55, RIB, -.05)
        w.box(at(.4 + length / 2), 0, length, .24, .7, SHADOW)
        for i in range(9):
            y = .95 + BAY * i if i < 7 else (39.35, 44.9)[i - 7]
            if i == 6:
                continue
            w.box(at(y), 0, .72, .75, 7.6, RIB)
            w.box(at(y), 7.6, .6, .5, 1.45, RIB)
            if m.detail:
                w.box(at(y), 0, .95, 1.0, 1.9, RIB)
        for i in range(6):
            y = .95 + BAY * (i + .5)
            if i == 0:
                w.panel(at(y), 4.3, 1.9, 2.2, SHADOW, .05)
                w.panel(at(y), 4.4, 1.7, 2.0, PANE, .09)
                if m.detail:
                    for k in range(7):
                        w.panel(at(y), 4.5 + k * .27, 1.7, .07, RIB, .13)
            else:
                arched(m, w, at(y), 3.0, 2.0, 4.1, lit=i in ((2, 5) if side < 0 else (1, 4)))
            if m.detail:
                w.box(at(y), 7.95, 3.6, .16, .16, RIB)
                if i:
                    w.box(at(y), 2.45, 3.0, .7, .3, RIB)
                    for d in (-.75, .75):
                        w.panel(at(y) + d, 1.35, .75, .85, SHADOW, .05)
                        w.panel(at(y) + d, 1.42, .55, .7, PANE, .09)
        arched(m, w, at(42.1), 3.0, 2.0, 4.1, lit=side < 0)
        # Side chapel that stands forward of the aisle.
        x = side * (SIDE - .2 + 14.1) / 2
        m.box(x, 36.75, 0, 1.9, 4.75, 9.1, STUCCO, top=DECK, bottom=False)
        m.box(x + side * .1, 36.75, 9.0, 1.95, 5.05, .6, RIB, top=DECK)
        f = side * 14.1
        c = m.wall((f, 34.375), (f, 39.125)) if side > 0 else m.wall((f, 39.125), (f, 34.375))
        arched(m, c, c.length / 2, 3.0, 2.0, 4.1, lit=side > 0)
        for s in (.32, c.length - .32):
            c.box(s, 0, .64, .3, 9.0, RIB)
        if m.detail:
            c.box(c.length / 2, 7.95, 3.2, .16, .16, RIB)
    both(m, .4, REAR, aisle)


def rear(m):
    """Stepped gable, then the low rooms around the foot of the tower."""
    line = [(-12.45, 9.6), (-11.2, 9.7), (-7.1, 11.3), (-7.1, 15.75), (-6.3, 15.75), (-6.3, 15.35),
            (-.05, 17.6), (.05, 17.6), (6.3, 15.35), (6.3, 15.75), (7.1, 15.75), (7.1, 11.3), (11.2, 9.7), (12.45, 9.6)]
    y0, y1 = REAR - .65, REAR
    for (a, za), (b, zb) in zip(line, line[1:]):
        if b - a > .001:
            m.quad((b, y1, 0), (a, y1, 0), (a, y1, za), (b, y1, zb), STUCCO)
            m.quad((a, y0, 8.8), (b, y0, 8.8), (b, y0, zb), (a, y0, za), STUCCO)
            m.quad((a, y0, za), (b, y0, zb), (b, y1, zb), (a, y1, za), RIB)
        else:
            up = zb > za
            p = [(a, y1, za), (a, y0, za), (a, y0, zb), (a, y1, zb)]
            m.quad(*(p if up else [(a, y0, zb), (a, y1, zb), (a, y1, za), (a, y0, za)]), RIB)
    for side in (-1, 1):
        x = side * 12.45
        p = [(x, y1, 0), (x, y0, 0), (x, y0, 9.6), (x, y1, 9.6)]
        m.quad(*(p if side < 0 else p[::-1]), STUCCO)
    if m.detail:
        w = m.wall((12.45, REAR), (-12.45, REAR))
        for i in range(4):
            for side in (-1, 1):
                x, z = 3.6 + i * .7, 16.85 - .36 * (3.6 + i * .7)
                w.box(12.45 + side * x, z - .55, .26, .3, .26, RIB)
        for side in (-1, 1):
            m.beam((side * 11.2, REAR + .06, 8.9), (side * 7.2, REAR + .06, 10.5), .14, RIB, 4)
    m.box(0, (REAR + APSE) / 2, 0, 24.5, APSE - REAR, 5.45, STUCCO, top=DECK, bottom=False)
    # Parapets around the low roof.
    m.box(0, APSE - .15, 5.4, 24.6, .4, 1.0, RIB)
    for side in (-1, 1):
        m.box(side * 12.1, (REAR + APSE) / 2, 5.4, .4, APSE - REAR - .1, 1.0, RIB)
    m.box(-8.5, 46.6, 5.45, 3.0, 1.2, 1.1, UNIT)
    m.box(7.1, 46.7, 5.45, 1.5, 1.2, 1.6, UNIT)
    w = m.wall((12.25, APSE), (-12.25, APSE))
    w.box(12.25, 0, 24.5, .24, .7, SHADOW)
    for k, s in enumerate((2.3, 6.2, 18.3, 22.2)):
        arched(m, w, s, 1.5, 1.2, 2.7, lit=k in (1, 2), hood=False)
    for s in (.3, 4.3, 20.2, 24.2):
        w.box(s, 0, .55, .3, 5.4, RIB)
    for side in (-1, 1):
        x = side * 12.25
        w = m.wall((x, REAR), (x, APSE)) if side > 0 else m.wall((x, APSE), (x, REAR))
        w.panel(w.length / 2, 2.2, 1.3, 1.4, SHADOW, .05)
        w.panel(w.length / 2, 2.3, 1.1, 1.2, PANE, .09)


def square(r):
    return rectangle(0, TOWER, 2 * r, 2 * r)


def octagon(r):
    """Flat faces toward the four fronts. r is the distance to a face."""
    k = r / cos(pi / 8)
    return [(k * cos(pi / 8 + tau * i / 8), TOWER + k * sin(pi / 8 + tau * i / 8)) for i in range(8)]


def ledge(m, ring, r, z, h, tint=RIB):
    m.prism(ring(r), z, z + h, tint, bottom=True)


def tower(m):
    # Tall base with corner buttresses.
    m.prism(square(2.95), 0, 12.7, STUCCO, cap=False)
    for sx in (-1, 1):
        for sy in (-1, 1):
            x, y = sx * 2.75, TOWER + sy * 2.75
            m.box(x, y, 0, 1.0, 1.0, 11.0, RIB, bottom=False)
            m.box(x, y, 11.0, .8, .8, 1.5, RIB)
    ledge(m, square, 3.28, 12.35, .3)
    m.prism(square(3.15), 12.65, 13.25, RIB, cap=False, roof=square(2.72))
    m.prism(square(2.68), 13.2, 17.1, STUCCO, cap=False)
    ledge(m, square, 2.86, 16.85, .2)
    ledge(m, square, 3.05, 17.05, .3)
    m.prism(square(2.56), 17.3, 20.1, STUCCO, cap=False)
    ledge(m, square, 2.8, 19.85, .22)
    ledge(m, square, 3.2, 20.07, .36)
    for i, w in enumerate(m.walls(square(2.95))):
        s = w.length / 2
        if i != 0:
            arched(m, w, s, 6.7, 1.45, 3.9, lit=i == 2)
        if i == 2:
            arched(m, w, s, 1.2, 1.3, 2.9, hood=False)
        if m.detail and i != 0:
            w.box(s, 5.95, 4.6, .3, .2, RIB)
    for i, w in enumerate(m.walls(square(2.68))):
        for d in (-.85, .85):
            w.panel(w.length / 2 + d, 14.6, .8, 1.5, SHADOW, .04)
            w.panel(w.length / 2 + d, 14.75, .5, 1.2, "8e887c", .08)
        if m.detail:
            w.box(w.length / 2, 14.15, 4.9, .14, .14, RIB)
            for k in range(9):
                w.box(.45 + k * (w.length - .9) / 8, 16.45, .2, .3, .38, RIB)
    for w in m.walls(square(2.56)):
        s = w.length / 2
        n = 18 if m.detail else 6
        disc(m, w, s, 18.6, .92, RIB, .05, n)
        disc(m, w, s, 18.6, .62, "5a5c5a", .09, n)
        for d in (-1.95, 1.95):
            w.box(s + d, 17.35, .8, .18, 2.5, RIB)
        if m.detail:
            for k in range(-3, 4):
                w.panel(s, 18.57 + k * .16, 1.12 - .09 * k * k, .06, "a5a69f", .12)
            for k in range(11):
                w.box(.3 + k * (w.length - .6) / 10, 19.6, .18, .34, .26, RIB)
    # Flared skirt from the square to the eight-sided belfry.
    low, high = 3.02, octagon(2.62)
    corner = 2.0
    base = [(low, -corner), (low, corner), (corner, low), (-corner, low),
            (-low, corner), (-low, -corner), (-corner, -low), (corner, -low)]
    base = [(x, TOWER + y) for x, y in base]
    top = high[-1:] + high[:-1]
    m.prism(base, 20.43, 21.8, STUCCO, cap=False, roof=top)
    ledge(m, octagon, 2.82, 21.75, .3)
    # Open belfry.
    m.cap(octagon(2.5), 22.06, SHADOW)
    ring, half, sill, spring, crown = octagon(2.55), .6, 22.05, 24.6, 26.05
    n = 6 if m.detail else 3
    for w in m.walls(ring):
        s, d = w.length / 2, -.42
        q = lambda a, za, b, zb, out: m.quad(w.pt(a, za, out), w.pt(b, za, out), w.pt(b, zb, out), w.pt(a, zb, out), RIB)
        for a, b in ((0, s - half), (s + half, w.length)):
            q(a, sill, b, crown, 0)
            m.quad(w.pt(b, sill, d), w.pt(a, sill, d), w.pt(a, crown, d), w.pt(b, crown, d), SHADOW)
        for x, flip in ((s - half, 1), (s + half, -1)):
            p = [w.pt(x, sill, 0), w.pt(x, sill, d), w.pt(x, spring, d), w.pt(x, spring, 0)]
            m.quad(*p[::flip], SHADOW)
        arc = [(s - half * cos(pi * k / n), spring + half * sin(pi * k / n)) for k in range(n + 1)]
        for (a, za), (b, zb) in zip(arc, arc[1:]):
            m.quad(w.pt(a, za, 0), w.pt(b, zb, 0), w.pt(b, crown, 0), w.pt(a, crown, 0), RIB)
            m.quad(w.pt(b, zb, d), w.pt(a, za, d), w.pt(a, crown, d), w.pt(b, crown, d), SHADOW)
            m.quad(w.pt(a, za, 0), w.pt(a, za, d), w.pt(b, zb, d), w.pt(b, zb, 0), SHADOW)
        w.box(s, 22.75, 1.2, .16, .13, RIB, -.15)
        if m.detail:
            for k in range(5):
                x, y = w.xy(s - .48 + k * .24, -.15)
                m.column(x, y, sill, .055, .7, RIB, 5, cap=False)
            for e in (.24, w.length - .24):
                w.box(e, 24.45, .46, .2, .2, STUCCO, .02)
        else:
            w.panel(s, sill, 1.2, .7, SHADOW, -.15)
    m.cap(octagon(2.5)[::-1], 26.0, Paint("f3cf8e", 71))
    m.column(0, TOWER, 22.06, .22, 1.0, washed("e9b865"), 8)
    m.light(0, TOWER, 24.6, 7, "ffc36a")
    ledge(m, octagon, 2.72, 26.0, .5)
    ledge(m, octagon, 2.95, 26.5, .28)
    ledge(m, octagon, 3.2, 26.78, .32)
    if m.detail:
        for w in m.walls(octagon(2.72)):
            for k in range(6):
                w.box(.2 + k * (w.length - .4) / 5, 26.28, .16, .34, .22, RIB)
    m.prism(octagon(2.72), 27.1, 27.6, RIB)
    # Eight-sided dome with raised ribs, then the lantern.
    curve = [(2.58, 27.6), (2.55, 28.4), (2.4, 29.2), (2.1, 30.0), (1.68, 30.75), (1.2, 31.35), (1.0, 31.55)]
    curve = curve if m.detail else curve[::2]
    for (r, z), (q, t) in zip(curve, curve[1:]):
        m.prism(octagon(r), z, t, STUCCO, cap=False, roof=octagon(q))
    if m.detail:
        for i in range(8):
            m.rail([(*octagon(r + .01)[i], z) for r, z in curve], .07, SHADOW, 4)
    m.prism(octagon(1.25), 31.45, 32.3, RIB, roof=octagon(.98))
    ledge(m, octagon, 1.02, 32.25, .15)
    m.prism(octagon(.52), 32.4, 34.1, "8d8778", cap=False)
    for i, (x, y) in enumerate(octagon(.76)):
        m.column(x, y, 32.4, .13, 1.75, RIB, 6 if m.detail else 3, cap=False)
    ledge(m, octagon, .95, 34.1, .2)
    ledge(m, octagon, 1.12, 34.3, .2)
    m.prism(octagon(.9), 34.5, 35.35, STUCCO, roof=octagon(.42))
    m.prism(octagon(.42), 35.35, 35.75, RIB)
    m.lathe(0, TOWER, [(.3, 35.7), (.34, 35.95), (.16, 36.2), (.12, 36.35), (0, 36.55)], RIB, 8 if m.detail else 5)


def rectory(m):
    """Former rectory and covered court, joined to the church and kept plain."""
    wall, cap, roof = "dedbd2", "ece9e1", "c9c8c2"

    def block(x0, x1, y0, y1, z, rim=.5, base=0):
        x, y, w, d = (x0 + x1) / 2, (y0 + y1) / 2, x1 - x0, y1 - y0
        m.box(x, y, base, w, d, z - base, wall, top=roof, bottom=False)
        if rim:
            for side in (-1, 1):
                m.box(x + side * (w / 2 - .15), y, z, .3, d, rim, cap, bottom=False)
                m.box(x, y + side * (d / 2 - .15), z, w - .6, .3, rim, cap, bottom=False)

    block(-36.0, -28.9, 30.3, 59.3, 13.9)
    block(-28.9, -26.1, 30.3, 35.6, 13.4, .4)
    block(-28.9, -26.2, 35.6, 48.1, 10.1, .4)
    block(-28.9, -25.5, 48.1, 53.0, 12.0, 0)
    block(-28.9, -23.1, 53.0, 59.3, 13.85, 0)
    block(-23.1, -17.9, 53.4, 59.3, 10.7, 0)
    block(-17.9, -12.1, 53.3, 59.5, 7.15, .4)
    block(-33.9, -26.6, 48.0, 54.0, 17.05, .3, 12.0)
    block(-28.1, -26.3, 47.9, 50.9, 19.9, 0, 17.0)
    block(-27.3, -26.1, 57.2, 59.2, 15.9, 0, 13.8)
    # Low translucent roof over the dining court, highest along its middle.
    sheet = "d9dad5"
    band(m, [(-26.2, 4.7), (-24.2, 4.9), (-21.0, 5.9), (-18.4, 4.75), (-15.4, 4.75)], 33.0, 52.0, .15, sheet)
    m.box(-13.95, 46.2, 3.3, 2.9, 11.6, .3, sheet)
    for y in (33.2, 39.4, 45.6, 51.8) if m.detail else ():
        for x in (-24.2, -18.4, -15.6):
            m.box(x, y, 0, .22, .22, 4.6, IRON, top=False, bottom=False)
    # Three even storeys toward Second Street, then the garden end and rear.
    street = m.wall((-36.0, 59.3), (-36.0, 30.3))
    garden = m.wall((-36.0, 30.3), (-26.1, 30.3))
    back = m.wall((-23.1, 59.3), (-36.0, 59.3))
    for w, n, lamps in ((street, 9, (1, 5, 12, 16, 20)), (garden, 3, (4,)), (back, 4, (2, 9))):
        for k in range(3 * n):
            s, z = w.length * (k % n + .5) / n, 1.5 + 4.1 * (k // n)
            if m.detail:
                w.panel(s, z - .1, 1.45, 2.2, cap, .04)
            w.panel(s, z, 1.2, 2.0, LAMP if k in lamps else PANE, .08)
            if m.detail:
                w.panel(s, z + .97, 1.2, .07, cap, .12)


def build(m):
    centre(m)
    wings(m)
    body(m)
    rear(m)
    tower(m)
    rectory(m)
