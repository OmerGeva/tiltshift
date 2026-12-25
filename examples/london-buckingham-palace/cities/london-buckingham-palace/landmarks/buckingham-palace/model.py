"""Buckingham Palace around its quadrangle, with the 1850s ballroom wing.

The origin is the middle of the 108 by 120 m main block. The east front and
the Mall are on the negative Y side, the garden is on the positive Y side.
"""
from math import cos, pi, sin

from art import ashlar, glass, metal, rectangle, shingle, standing_seam, warm

PLACE = dict(
    name="Buckingham Palace",
    at=[-0.142492, 51.501026],
    angle=123.4,
    group="attraction",
    view=[-6, -8, 8, 17.75, 56, -93],
    detail=110,
    replace=[[(-54, -60), (54, -60), (54, 60), (-54, 60)],
             [(-93, 12), (-54, 12), (-54, 60), (-93, 60)],
             [(-96, -38), (-54, -38), (-54, -26), (-96, -26)],
             [(54, -38.6), (94, -38.6), (94, -33), (54, -33)],
             [(54, 52.5), (68, 52.5), (68, 60), (54, 60)]],
    lot=dict(ground=[(-97, -39), (-55, -39), (-55, -61), (55, -61), (55, -39.6),
                     (95, -39.6), (95, -32), (55, -32), (55, 51.5), (69, 51.5),
                     (69, 61), (9, 61), (6, 68.5), (-6, 68.5), (-9, 61), (-94, 61),
                     (-94, 11), (-67, 11), (-67, -25), (-97, -25)], surface="plaza"),
)

PORTLAND = ashlar("e6dcc6")      # 1913 east front
PALE = "f0e8d7"
SHADE = "aaa497"
BATH = ashlar("d0b484")          # Nash and Blore ranges
CREAM = "dec79c"
UMBER = "a68c62"
LEAD = "8f969b"
DECK = "a3a6a5"
SLATE = shingle("6c7178")
SEAM = standing_seam("858d94")
COPPER = standing_seam("9dbd9c")
RED = "a07a70"
PANE = glass("4b5a66")
ROOM = warm("4b5a66")
DARK = "38393b"
POLE = metal("e8e6df")

BAND = 6.7                       # top of the rusticated ground storey
CORNICE = 19.0
RANGE = 16.6                     # eaves of the older ranges


def lit(seed, floor, bay):
    return (seed * 29 + floor * 17 + bay * 23 + bay * bay * 7 + floor * bay * 5) % 13 < 3


def sash(m, w, s, z, width, h, seed, floor, bay, trim=PALE, hood=0):
    on = lit(seed, floor, bay)
    if not (m.detail or on or h > 1.2):
        return                   # the smallest dark panes vanish at a distance
    if m.detail:
        w.panel(s, z - .22, width + .56, h + .5, trim, .05)
    w.panel(s, z, width, h, ROOM if on else PANE, .1)
    if m.detail:
        w.panel(s, z + h * .5 - .05, width, .1, trim, .13)
        if h > 1.6:
            w.panel(s, z, .09, h, trim, .13)
        if hood:
            z += h + .34
            w.box(s, z, width + .9, .5, .2, trim, .2)
            if hood > 1:
                m.tri(w.pt(s - width / 2 - .45, z + .2, .42), w.pt(s + width / 2 + .45, z + .2, .42),
                      w.pt(s, z + .85, .42), trim)


def bays(m, w, n, rows, seed, margin=0., trim=CREAM, skip=()):
    pitch = (w.length - 2 * margin) / n
    for floor, (z, h, width, hood) in enumerate(rows):
        for i in range(n):
            if (floor, i) not in skip:
                sash(m, w, margin + pitch * (i + .5), z, width, h, seed, floor, i, trim, hood)


def block(m, x0, y0, x1, y1, z, top, paint, cap):
    m.box((x0 + x1) / 2, (y0 + y1) / 2, z, x1 - x0, y1 - y0, top - z, paint, top=cap, bottom=False)


def band(m, x0, y0, x1, y1, z, h, out, paint, cap=None):
    block(m, x0 - out, y0 - out, x1 + out, y1 + out, z, z + h, paint, cap or paint)
    if out > .3:                 # the shadowed underside of a cornice
        m.quad((x0 - out, y1 + out, z), (x1 + out, y1 + out, z),
               (x1 + out, y0 - out, z), (x0 - out, y0 - out, z), SHADE)


def parapet(m, path, z, h, paint, piers=True, loop=False):
    """A low wall that follows the roof edge, with open-looking bays."""
    for a, b in zip(path, path[1:] + (path[:1] if loop else [])):
        w = m.wall(a, b)
        x, y = w.xy(w.length / 2, -.25)
        m.box(x, y, z, w.length, .45, h, paint, w.angle, bottom=False)
        if m.detail and piers:
            n = max(1, round(w.length / 4))
            for i in range(n):
                w.panel(w.length * (i + .5) / n, z + .3, w.length / n - .8, h - .58, SHADE, .02)


def hip(m, x0, y0, x1, y1, z, rise, inset, paint, flat=None):
    ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    top = [(x0 + inset, y0 + inset), (x1 - inset, y0 + inset),
           (x1 - inset, y1 - inset), (x0 + inset, y1 - inset)]
    m.prism(ring, z, z + rise, paint, roof=top, cap=flat or LEAD)


def pediment(m, x, y, back, z, half, rise, paint, inner, roof=None):
    a, b, c = (x - half, y), (x + half, y), (x, y)
    m.tri((*a, z), (*b, z), (*c, z + rise), paint)
    m.quad((x + half, y, z), (x + half, back, z), (x, back, z + rise), (x, y, z + rise), roof or paint)
    m.quad((x - half, back, z), (x - half, y, z), (x, y, z + rise), (x, back, z + rise), roof or paint)
    m.tri((x + half, back, z), (x - half, back, z), (x, back, z + rise), paint)
    k = .74
    m.tri((x - half * k, y - .06, z + rise * .1), (x + half * k, y - .06, z + rise * .1),
          (x, y - .06, z + rise * .84), inner)


def pilaster(m, w, s, z, h, paint, width=1., deep=.45):
    x, y = w.xy(s, deep / 2 - .02)
    m.box(x, y, z, width, deep, h, paint, w.angle, top=False, bottom=False)
    if m.detail:
        w.box(s, z + h - 1.05, width + .34, deep + .3, 1.05, paint, deep / 2)
        w.box(s, z, width + .24, deep + .2, .4, paint, deep / 2)


def arch(m, w, s, width, h):
    n = 10 if m.detail else 5
    w.arch(s, 0, width + 1.1, h + .6, PALE, .09, n)
    w.arch(s, 0, width, h, DARK, .15, n)
    w.panel(s, h * .62, .5, .7, warm("d9b36a"), .2)


def east_front(m):
    block(m, -54, -59, 54, -41, 0, CORNICE, PORTLAND, DECK)
    band(m, -54, -59, 54, -41, BAND, .5, .28, PALE)
    band(m, -54, -59, 54, -41, CORNICE, .75, .75, PALE, DECK)
    # Projecting pavilions, pediments and the attics behind them.
    for x, half, attic, rise in ((-46, 8, 22.4, 2.5), (0, 10, 24., 3.5), (46, 8, 22.4, 2.5)):
        block(m, x - half, -60, x + half, -58.9, 0, CORNICE, PORTLAND, PALE)
        block(m, x - half - .25, -60.28, x + half + .25, -59.2, BAND, BAND + .5, PALE, PALE)
        block(m, x - half - .6, -60.75, x + half + .6, -59.2, CORNICE, CORNICE + .75, PALE, PALE)
        back = -48 if x == 0 else -41.4
        block(m, x - half + .3, -58.7, x + half - .3, back, CORNICE + .7, attic - .4, PORTLAND, DECK)
        block(m, x - half, -59, x + half, back + .3, attic - .4, attic, PALE, DECK)
        pediment(m, x, -60.6, -58.6, CORNICE + .75, half + .5, rise, PALE, "c5beaf")

    rows = [(1.5, 1.7, 1.25, 0), (4.4, 1.15, 1.25, 0), (8.0, 3., 1.5, 2), (13.1, 2.5, 1.45, 1)]
    seed = 1
    for x0, x1, y, n, margin in ((-54, -38, -60, 3, 2.3), (-38, -10, -59, 7, .5), (-10, 10, -60, 3, 4.1),
                                 (10, 38, -59, 7, .5), (38, 54, -60, 3, 2.3)):
        w = m.wall((x0, y), (x1, y))
        pitch = (w.length - 2 * margin) / n
        mid = n // 2
        skip = {(0, mid), (1, mid)}
        bays(m, w, n, rows, seed, margin, PALE, skip)
        seed += 1
        for i in range(n + 1):
            pilaster(m, w, margin + pitch * i, BAND + .5, 9.8, PALE, 1.05, .8 if n == 3 else .4)
        if n == 3:
            for s in (.75, w.length - .75):
                pilaster(m, w, s, BAND + .5, 9.8, PALE, 1.3, .4)
        w.panel(w.length / 2, 17.1, w.length, .32, PALE, .08)
        if m.detail:
            for i in range(n):       # small windows in the frieze
                w.panel(margin + pitch * (i + .5), 17.75, 1.3, .62, DARK, .06)
            for z in (1.2, 2.3, 3.4, 4.2, 5.6):
                w.panel(w.length / 2, z, w.length, .07, SHADE, .03)
        if x0 in (-38, 10):
            arch(m, w, w.length / 2, 3.1, 5.)
        elif x0 == -10:
            arch(m, w, w.length / 2, 3.6, 5.6)
        else:
            w.panel(w.length / 2, 0, 1.7, 3.4, DARK, .1)
    # The central balcony over the main arch.
    m.box(0, -60.9, BAND - .1, 13, 1.7, .35, PALE)
    parapet(m, [(-6.5, -61.75), (6.5, -61.75)], BAND + .25, 1., PALE)

    for x0, x1 in ((-37.9, -9.9), (9.9, 37.9)):
        parapet(m, [(x0, -59.1), (x1, -59.1)], CORNICE + .75, 1.6, PALE)
        parapet(m, [(x1, -40.9), (x0, -40.9)], CORNICE + .75, 1.3, PALE)
        hip(m, x0 + 2.4, -56, x1 - 2.4, -44, CORNICE + .75, 2.2, 3.6, SLATE)
    # Returns of the front and the court side.
    ends = [(1.6, 1.7, 1.3, 0), (4.4, 1.1, 1.3, 0), (8., 3., 1.5, 2), (13.1, 2.5, 1.45, 1)]
    for k, w in enumerate((m.wall((-54, -41), (-54, -59)), m.wall((54, -59), (54, -41)))):
        bays(m, w, 5, ends, 9 + k, 1.2, PALE)
        for s in (.7, 4.3, 13.7, 17.3):
            pilaster(m, w, s, BAND + .5, 9.8, PALE, 1.05, .4)
    w = m.wall((37, -41), (-37, -41))
    bays(m, w, 17, ends, 12, 1.5, PALE, {(0, 8), (1, 8)})
    arch(m, w, 37, 3.6, 5.6)


def ranges(m):
    """North and south sides of the quadrangle."""
    rows = [(1.3, 2.6, 1.4, 0), (7.0, 3.1, 1.45, 2), (12.4, 1.9, 1.35, 0)]
    for side in (-1, 1):
        x0, x1 = sorted((side * 37, side * 54))
        block(m, x0, -41, x1, 15, 0, RANGE, BATH, DECK)
        band(m, x0, -41, x1, 15, RANGE, .5, .5, CREAM, DECK)
        inner = [(side * 37, -40.8), (side * 37, 14.8)]
        outer = [(side * 54, -40.8), (side * 54, 14.8)]
        parapet(m, inner if side < 0 else inner[::-1], RANGE + .5, 1.1, CREAM)
        parapet(m, outer[::-1] if side < 0 else outer, RANGE + .5, 1.1, CREAM)
        # Raised center of the court front.
        cx = side * 36.4
        block(m, cx - .7, -22, cx + .7, -4, 0, RANGE + .4, BATH, CREAM)
        block(m, side * 38 - 1.8, -21, side * 38 + 1.8, -5, RANGE + .4, RANGE + 2.6, BATH, DECK)
        for a, b, y, n in ((-41, -22, 37, 5), (-22, -4, 35.7, 5), (-4, 15, 37, 5)):
            p, q = (side * y, a), (side * y, b)
            w = m.wall(p, q) if side < 0 else m.wall(q, p)
            bays(m, w, n, rows, 20 + side + n + int(a), .5)
            w.panel(w.length / 2, 5.3, w.length, .5, CREAM, .3)
            if m.detail:             # Doric order along the ground storey
                pitch = (w.length - 1) / n
                for i in range(n + 1):
                    w.box(.5 + pitch * i, 0, .62, .5, 5.3, CREAM, .2)
        w = m.wall(*outer) if side > 0 else m.wall(*outer[::-1])
        bays(m, w, 15, rows, 31 + side, .8)
        w.panel(w.length / 2, 5.5, w.length, .35, CREAM, .12)
        # Long lead roofs with skylights and two rows of chimneys.
        hip(m, side * 45.5 - 5, -39, side * 45.5 + 5, 13, RANGE + .5, 1.4, 2.4, SEAM)
        for i in range(6):
            y = -34 + i * 8.6
            for x in (40.2, 51.3):
                m.box(side * x, y + (2 if x > 45 else 0), RANGE + .5, 1.1, 2.2, 2.7, CREAM, bottom=False)
                if m.detail:
                    for d in (-.6, 0, .6):
                        m.column(side * x, y + d + (2 if x > 45 else 0), RANGE + 3.2, .17, .6, "b98960", 5)


def portico(m):
    """Two-storey entrance portico on the west side of the quadrangle."""
    block(m, -7.4, 4.6, 7.4, 15.1, 0, 6, BATH, CREAM)
    band(m, -7.4, 4.6, 7.4, 15, 5.6, .5, .3, CREAM)
    w = m.wall((-7.4, 4.6), (7.4, 4.6))
    for i in range(3):
        w.panel(2.9 + 4.5 * i, 0, 2.5, 4.6, DARK, .06)
        w.panel(2.9 + 4.5 * i, 3.1, .5, .6, warm("d9b36a"), .12)
    n = 10 if m.detail else 5
    for x in (-6.4, -2.2, 2.2, 6.4):
        m.column(x, 5.7, 6.1, .56, 8.7, CREAM, n, upper=.47)
        if m.detail:
            m.box(x, 5.7, 6.1, 1.35, 1.35, .35, CREAM)
            m.box(x, 5.7, 14.1, 1.4, 1.4, .75, CREAM)
    for x in (-6.4, 6.4):
        m.column(x, 10.4, 6.1, .56, 8.7, CREAM, n, upper=.47)
    m.box(0, 10.1, 14.8, 14.8, 11, 1.6, BATH)
    band(m, -7.4, 4.6, 7.4, 15, 16.4, .4, .5, CREAM)
    pediment(m, 0, 4.1, 21, 16.8, 7.9, 2.9, CREAM, UMBER, COPPER)
    # Glazed carriage canopies on both sides of the entrance.
    for s in (-1, 1):
        x0, x1 = sorted((s * 7.6, s * 36.9))
        m.quad((x0, 9.6, 4.3), (x1, 9.6, 4.3), (x1, 15, 5.7), (x0, 15, 5.7), glass("66757c"))
        m.quad((x0, 15, 5.68), (x1, 15, 5.68), (x1, 9.6, 4.28), (x0, 9.6, 4.28), "59646a")
        m.box((x0 + x1) / 2, 9.6, 4.1, x1 - x0, .25, .4, DARK)
        if m.detail:
            for i in range(8):
                x = x0 + .4 + (x1 - x0 - .8) * i / 7
                m.box(x, 9.6, 0, .22, .22, 4.1, DARK)
                m.beam((x, 9.6, 4.42), (x, 15, 5.82), .07, DARK, 4)


def west(m):
    """The state rooms, between the court and the garden."""
    top = 18.4
    block(m, -54, 15, 54, 59, 0, top, BATH, DECK)
    band(m, -54, 15, 54, 59, top, .55, .6, CREAM, DECK)
    w = m.wall((-37, 15), (37, 15))
    rows = [(1.3, 2.7, 1.5, 0), (7.4, 3.9, 1.6, 2), (13.4, 2., 1.4, 0)]
    bays(m, w, 17, rows, 41, 1.5, CREAM, {(f, i) for f in (0, 1, 2) for i in (7, 8, 9)})
    for i in (0, 1, 3, 5, 12, 14, 16, 17):
        pilaster(m, w, 1.5 + 71 / 17 * i, 6.2, 11., CREAM, .9, .5)

    rows = [(1.2, 3., 1.6, 0), (7.4, 4.3, 1.7, 2), (13.9, 2., 1.5, 0)]
    for x in (-47, 47):
        block(m, x - 7, 58.9, x + 7, 60, 0, top, BATH, CREAM)
        block(m, x - 7.6, 58.9, x + 7.6, 60.6, top, top + .55, CREAM, CREAM)
        block(m, x - 6.6, 48, x + 6.6, 59.2, top + .5, top + 2.6, BATH, DECK)
        w = m.wall((x + 7, 60), (x - 7, 60))
        bays(m, w, 3, rows, 47 + x, 1.2)
        for i in range(4):
            pilaster(m, w, 1.2 + 11.6 / 3 * i, 6.3, 10.9, CREAM, .95, .45)
        w.panel(7, 5.7, 14, .5, CREAM, .12)
    for x0, x1, seed in ((-40, -7.4, 51), (7.4, 40, 54)):
        w = m.wall((x1, 59), (x0, 59))
        bays(m, w, 7, rows, seed, .8)
        for i in range(8):
            pilaster(m, w, .8 + (w.length - 1.6) / 7 * i, 6.3, 10.9, CREAM, .85, .35)
        w.panel(w.length / 2, 5.7, w.length, .5, CREAM, .12)
        parapet(m, [(x1, 59.2), (x0, 59.2)], top + .55, 1.4, CREAM)
    for side in (-1, 1):
        a, b = (side * 54, 15), (side * 54, 59)
        w = m.wall(a, b) if side > 0 else m.wall(b, a)
        if side > 0:
            bays(m, w, 11, rows, 58, 1)
        w.panel(w.length / 2, 5.7, w.length, .4, CREAM, .12)

    # The garden bow and its shallow copper dome.
    r, steps = 7.4, 10 if m.detail else 8
    arc = [(r * cos(pi * i / steps), 59 + r * sin(pi * i / steps)) for i in range(steps + 1)]
    m.prism(arc, 0, top, BATH, cap=CREAM)
    ring = [(x * 1.07, 59 + (y - 59) * 1.07) for x, y in arc]
    m.prism(ring, top, top + .6, CREAM)
    m.prism(ring, 5.7, 6.2, CREAM)
    for i, (a, b) in enumerate(zip(arc, arc[1:])):
        w = m.wall(a, b)
        if i % 2:
            for f, (z, h, width, hood) in enumerate(rows):
                sash(m, w, w.length / 2, z, 1.5, h, 61, f, i, CREAM)
        if i:
            m.column(a[0] * 1.03, 59 + (a[1] - 59) * 1.03, 6.2, .42, 11.8, CREAM, 8 if m.detail else 4)
    m.dome(0, 59, top + .6, 6.7, 2.9, COPPER, 20 if m.detail else 10, 5 if m.detail else 3)

    # Raised blocks, long skylights and lead roofs read from the air.
    block(m, -15, 16.2, 15, 25, top + .5, 21.6, BATH, DECK)
    band(m, -15, 16.2, 15, 25, 21.4, .4, .3, CREAM, DECK)
    block(m, -13, 44, 6, 56, top + .5, 22.6, BATH, DECK)
    band(m, -13, 44, 6, 56, 22.4, .45, .35, CREAM, DECK)
    hip(m, -10, 46.5, 3, 53.5, 22.8, .8, 1.6, SEAM)
    hip(m, -36, 28, 36, 39, top + .55, 2.1, 3.4, SEAM, glass("8397a0"))
    for x, y, a, b in ((-28, 21, 18, 8), (28, 21, 18, 8), (-28, 49, 18, 10), (24, 49, 22, 10), (45, 30, 10, 20)):
        hip(m, x - a / 2, y - b / 2, x + a / 2, y + b / 2, top + .55, 1.7, 2.6, SEAM)
    m.box(46, 45, top + .5, 6, 3.2, 2.2, metal("a9c9c5"), top=glass("8fb7b8"))
    m.box(-46, 24, top + .5, 7, 9, 2.4, "d9dcda", bottom=False)
    for x, y in ((-40, 44), (-20, 42), (14, 42), (38, 44), (-40, 18), (39, 18), (51, 20), (51, 40)):
        m.box(x, y, top + .5, 1.3, 2.6, 3., CREAM, bottom=False)


def ballroom(m):
    """Pennethorne's south wing and the low service buildings around it."""
    block(m, -80, 12, -53.9, 30, 0, 14.6, BATH, DECK)
    band(m, -80, 12, -54.6, 30, 14.6, .5, .5, CREAM)
    hip(m, -79.6, 12.4, -55, 29.6, 15.1, 3.4, 6.2, SLATE)
    rows = [(1.3, 2.4, 1.4, 0), (6.4, 2.8, 1.4, 2), (11.2, 1.7, 1.3, 0)]
    bays(m, m.wall((-80, 12), (-54, 12)), 6, rows, 71, 1.4)
    bays(m, m.wall((-80, 30), (-80, 12)), 4, rows, 73, 1.4)

    block(m, -86, 30, -67, 60, 0, 17.4, BATH, DECK)
    band(m, -86, 30, -67, 60, 17.4, .6, .6, CREAM, DECK)
    band(m, -86, 30, -67, 60, 9.6, .4, .25, CREAM)
    hip(m, -85, 31, -68, 59, 18, 3.4, 5.6, SLATE)
    parapet(m, [(-86, 60), (-86, 30), (-67, 30), (-67, 60)], 18, .9, CREAM, loop=True)
    w = m.wall((-86, 60), (-86, 30))
    bays(m, w, 7, [(11.6, 2.9, 1.7, 1)], 75, 3.4)
    w = m.wall((-67, 60), (-86, 60))
    for s in (1.4, 5.6, 13.4, 17.6):
        pilaster(m, w, s, 0, 9.5, CREAM, 1.2, .8)
        pilaster(m, w, s, 10, 7.3, CREAM, 1., .5)
    sash(m, w, 9.5, 11.2, 3.2, 4., 77, 1, 1, CREAM, 1)

    block(m, -93, 30, -86, 60, 0, 6.4, BATH, SEAM)
    band(m, -93, 30, -86.3, 60, 6.4, .4, .25, CREAM, DECK)
    bays(m, m.wall((-93, 60), (-93, 30)), 8, [(1.9, 2.5, 1.4, 0)], 79, 1)
    block(m, -67, 30, -54, 60, 0, 13.2, BATH, DECK)
    hip(m, -64.5, 33, -57, 46, 13.2, 2.2, 2.6, SEAM, glass("8397a0"))
    m.box(-60.5, 52, 13.2, 7, 6, 2., "d9dcda", bottom=False)
    bays(m, m.wall((-54, 60), (-67, 60)), 3, [(1.3, 2.8, 1.5, 0), (7.4, 3.4, 1.5, 1)], 81, 1)

    # Low range along the south side, behind the forecourt colonnade.
    block(m, -66, -26.1, -53.9, 12, 0, 5.2, BATH, DECK)
    band(m, -66, -26, -54.4, 12, 5.2, .5, .2, CREAM, DECK)
    bays(m, m.wall((-66, 12), (-66, -26)), 9, [(1.4, 2.2, 1.3, 0)], 83, 1)
    m.box(-60, -8, 5.7, 5, 14, 1.1, glass("8397a0"), bottom=False)
    m.box(-60.5, 6, 5.7, 6, 7, 2.4, CREAM, top=DECK, bottom=False)


def colonnade(m, x0, x1, y0, y1, n, paint=CREAM):
    """Single-storey Doric screens on either side of the forecourt."""
    block(m, x0, y0 + 2.4, x1, y1, 0, 5., BATH, DECK)
    block(m, x0, y0, x1, y1, 5., 6., paint, DECK)
    m.quad((x0, y1, 5), (x1, y1, 5), (x1, y0, 5), (x0, y0, 5), SHADE)
    band(m, x0, y0, x1, y1, 6., .35, .3, paint, DECK)
    mid = (x0 + x1) / 2
    block(m, mid - 3.4, y0 - .3, mid + 3.4, y1, 6.2, 7.3, paint, DECK)
    for i in range(n + 1):
        x = x0 + .7 + (x1 - x0 - 1.4) * i / n
        if m.detail:
            m.column(x, y0 + .6, 0, .46, 5., paint, 8, upper=.4, cap=False)
        else:
            m.box(x, y0 + .6, 0, .8, .8, 5., paint, top=False, bottom=False)
    w = m.wall((x0, y0 + 2.4), (x1, y0 + 2.4))
    for i in range(1, n, 2):
        w.panel(.7 + (x1 - x0 - 1.4) * (i + .5) / n, 1.1, 1.3, 2.4, ROOM if i % 5 == 1 else PANE, .06)


def conservatory(m):
    """Nash's pavilion at the north end of the garden terrace."""
    block(m, 55.6, 54, 66.4, 59, 0, 5.6, glass("60717a"), SEAM)
    block(m, 54, 52.5, 68, 60, 5.6, 6.7, CREAM, SEAM)
    m.quad((54, 60, 5.6), (68, 60, 5.6), (68, 52.5, 5.6), (54, 52.5, 5.6), SHADE)
    for x in (54.8, 59, 63.2, 67.2):
        for y in (53.3, 59.2):
            m.column(x, y, 0, .45, 5.6, CREAM, 8 if m.detail else 4, cap=False)
    hip(m, 55, 53.3, 67, 59.3, 6.7, 1.2, 2.2, glass("8397a0"))


def rooftop(m):
    # Plant rooms and chimney stacks behind the east parapet.
    for x, y, a, b, h in ((-33, -42.8, 4.6, 2.8, 4.), (33, -42.8, 4.6, 2.8, 4.), (-14, -43, 3.6, 3, 3.6),
                          (14, -43, 3.6, 3, 3.6), (-46, -45, 5, 4, 3.9), (46, -45, 5, 4, 3.9)):
        m.box(x, y, CORNICE + .75, a, b, h, PALE, top=DECK, bottom=False)
    x, y, tip = 0, -52, 37.
    m.beam((x, y, 23.6), (x, y, tip), .17, POLE, 6)
    m.column(x, y, tip, .32, .4, "d9b24c", 6)
    # Union Flag, reduced to its crosses.
    long, tall, z = 4.6, 2.5, tip - 2.8
    for side in (-1, 1):
        def flag(a0, a1, b0, b1, paint, lift):
            p = [(x - .2 - a, y + side * lift, z + b) for a, b in ((a0, b0), (a1, b0), (a1, b1), (a0, b1))]
            m.quad(*(p[::-1] if side < 0 else p), paint)
        flag(0, long, 0, tall, "27376b", .02)
        for sign in (-1, 1):         # diagonals
            for lift, t, paint in ((.035, .26, "f0eee8"), (.045, .09, "b9293a")):
                b0, b1 = (0, tall) if sign > 0 else (tall, 0)
                c = [(0, b0 + sign * t), (0, b0), (t * 1.8, b0), (long, b1 - sign * t), (long, b1), (long - t * 1.8, b1)]
                q = [(x - .2 - a, y + side * lift, z + b) for a, b in c]
                for i in range(1, 5):
                    m.tri(*((q[0], q[i], q[i + 1]) if side * sign < 0 else (q[0], q[i + 1], q[i])), paint)
        for lift, t, paint in ((.05, .42, "f0eee8"), (.08, .25, "b9293a")):
            flag(long / 2 - t, long / 2 + t, 0, tall, paint, lift)
            flag(0, long, tall / 2 - t, tall / 2 + t, paint, lift + .01)


def build(m):
    m.box(0, -13, 0, 74, 56, .14, RED, bottom=False)
    east_front(m)
    ranges(m)
    west(m)
    portico(m)
    ballroom(m)
    colonnade(m, -96, -54, -38, -26, 12)
    colonnade(m, 54, 94, -38.6, -33, 11)
    conservatory(m)
    rooftop(m)
    for x in (-24, 0, 24):
        m.light(x, -62, 4, 9, "ffc680")
    for x in (-24, 24):
        m.light(x, -14, 4, 10, "ffc680")
    m.light(0, 3, 3.6, 8, "ffc680")
