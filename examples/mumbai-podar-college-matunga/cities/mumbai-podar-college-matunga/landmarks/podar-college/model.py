"""R. A. Podar College, 1941. Brown stone, cream plaster and a stepped clock tower.

Local +X runs along the street front, roughly south. The street is on -Y.
"""
from math import cos, pi, sin, tau

from art import ashlar, circle, glass, metal, rectangle, standing_seam, warm, washed

# Outer corner of each roughly 17 by 29 m rear part, from the published footprint.
REAR = [(-9.7, 7), (7.6, 7), (7.6, 10.6), (10.5, 10.6), (10.5, 36.3),
        (-14.2, 36.3), (-14.2, 27.7), (-11.2, 27.7), (-11.2, 24.6), (-9.7, 24.6)]

PLACE = dict(
    name="Podar College",
    at=[72.850258, 19.024665],
    angle=-103.15,
    group="attraction",
    view=[0, 5, 9, 19.15, 58, 46],
    detail=60,
    replace=[[-33, -7.25, 33, 7.25], REAR],
    lot=dict(ground=[(-34, -9.2), (34, -9.2), (34, 8.3), (11.5, 8.3), (11.5, 37.3),
                     (-15.2, 37.3), (-15.2, 26.7), (-12.2, 26.7), (-12.2, 23.6), (-10.7, 23.6),
                     (-10.7, 8.3), (-34, 8.3)], surface="plaza"),
)

STONE = ashlar("a58f7a")
SHADE = ashlar("87735f")
CREAM = "ecdcb8"
TRIM = "f1e5c9"
PANEL = "b29b80"
INNER = "8f8068"
PANE = glass("3d4b4f")
TALL = glass("5c7876")
LAMP = warm("6e6a58")
IRON = metal("2d2c2a")
SHEET = standing_seam("b9bcb8")
ROOF = "a9a59b"
DIAL = washed("f2efe2")

FRONT, BACK = -6.4, 7.2          # wing walls
INSET = -5.2                     # back of the open verandahs
F1, F2, EAVE = 4.4, 8.6, 12.9    # storeys of the street range
RF = 4.1                         # rear storey
TOP = 4 * RF
BAY = 3.12
WING0, WING1 = 4.9, 26.74        # tower side, pavilion side


def occupied(*key):
    """The same few rooms glow at both levels of detail."""
    a = 7
    for k in key:
        a = (a * 31 + k * 17 + 5) % 101
    return a % 9 < 2


def wing(m, side):
    mid, length = side * (WING0 + WING1) / 2, WING1 - WING0
    m.box(mid, (INSET + BACK) / 2, 0, length, BACK - INSET, EAVE, INNER, top=False, bottom=False)
    depth = INSET - FRONT
    y = (FRONT + INSET) / 2

    def strip(z, h, tint, out=0.):
        m.box(mid, y - out / 2, z, length, depth + out, h, tint)

    strip(0, .7, STONE)
    strip(3.7, F1 - 3.7, STONE)
    strip(7.7, 3.0, STONE)               # deep plain wall under the top storey
    strip(7.72, .28, TRIM, .14)
    strip(12.55, EAVE - 12.55, STONE)
    w = m.wall((-WING1, FRONT), (-WING0, FRONT)) if side < 0 else m.wall((WING0, FRONT), (WING1, FRONT))
    for i in range(8):
        s = min(max(i * BAY, .35), length - .35)
        for z, h, wide in ((.7, 3.0, .95), (F1, 3.3, .95), (10.7, 1.85, .6)):
            w.box(s, z, wide, .8, h, STONE, -.4)
        if m.detail and 0 < i < 7:
            w.box(s, 7.05, 1.25, .5, .65, STONE, -.05)
            w.box(s, F1, .7, .3, 2.65, SHADE, .1)
    for i in range(7):
        s = (i + .5) * BAY
        w.box(s, F1, BAY - .95, .22, 1.25, CREAM, -.12)
        for f, z, h in ((0, .7, 2.9), (1, F1 + 1.25, 1.9), (2, 10.7, 1.75)):
            on = occupied(i, f, side + 2)
            w.panel(s, z, BAY - 1.05, h, LAMP if on else PANE, FRONT - INSET + .06)
            if m.detail:
                w.panel(s, z, .1, h, IRON, FRONT - INSET + .1)
        if m.detail:
            w.panel(s, F1 + .3, 1.35, .7, PANEL, .02)
            w.panel(s, F1 + 1.18, BAY - .95, .1, TRIM, .02)
            w.panel(s, .75, BAY - .95, .75, SHADE, -.1)
            for t in (-.55, .55):
                w.panel(s + t, F1 + 2.1, .06, 1.1, IRON, -.9)
    # Light metal roof on a low pitch, carried past the walls.
    a, b, c = side * (WING0 - .8), side * (WING1 + .2), (FRONT + BACK) / 2
    lo, hi = min(a, b), max(a, b)
    m.box((lo + hi) / 2, c, EAVE, hi - lo, BACK - FRONT + 1.5, .16, ROOF)
    y0, y1, z = FRONT - .75, BACK + .75, EAVE + .17
    m.quad((lo, y0, z), (hi, y0, z), (hi, c, z + 1.05), (lo, c, z + 1.05), SHEET)
    m.quad((hi, y1, z), (lo, y1, z), (lo, c, z + 1.05), (hi, c, z + 1.05), SHEET)


def pavilion(m, side):
    """Projecting end stair with paired full-height glazing and a flat parapet."""
    x, w0, w1 = side * 29.87, 6.26, 14.35
    m.box(x, 0, 0, w0, 14.5, w1, STONE, top=ROOF, bottom=False)
    ring = rectangle(x, 0, w0, 14.5)
    for j, w in enumerate(m.walls(ring)):
        w.box(w.length / 2, w1, w.length + .3, .42, .32, TRIM, -.1)
        street, outer = j == 0, j == (1 if side > 0 else 3)
        if street:
            for t in (-.68, .68):
                w.panel(w.length / 2 + t, 3.9, .92, 7.2, CREAM, .04)
                w.panel(w.length / 2 + t, 4.05, .66, 6.9, TALL, .08)
                if m.detail:
                    for k in range(1, 7):
                        w.panel(w.length / 2 + t, 4.05 + k * .98, .66, .07, CREAM, .12)
            w.panel(w.length / 2 + .68 * side, 6.0, .66, 1.85, LAMP, .1)
            w.panel(w.length / 2, 11.9, 1.7, .55, PANE, .05)
            w.panel(w.length / 2, .7, 1.7, 2.4, PANE, .05)
            w.box(w.length / 2, 3.15, 2.5, .7, .16, CREAM, .3)
            if m.detail:
                for k in range(-2, 3):
                    w.panel(w.length / 2 + k * .3, 11.9, .08, .55, CREAM, .09)
        elif outer or j == 2:
            n = 3 if outer else 1
            for f in range(3):
                for i in range(n):
                    s = w.length * (i + .5) / n
                    z = 1.2 + f * 4.25
                    on = occupied(i, f, j, side + 5)
                    if m.detail:
                        w.panel(s, z - .15, 1.75, 2.1, CREAM, .04)
                    w.panel(s, z, 1.45, 1.8, LAMP if on else PANE, .08)


def back_wall(m):
    for lo, hi in ((-WING1, -9.7), (7.6, WING1)):
        w = m.wall((hi, BACK), (lo, BACK))
        n = round(w.length / 3.2)
        for f, z in enumerate((1.1, F1 + 1, F2 + 1)):
            if m.detail:
                w.panel(w.length / 2, z - .32, w.length, .2, TRIM, .04)
            for i in range(n):
                on = occupied(i, f, 11 if lo < 0 else 13)
                w.panel(w.length * (i + .5) / n, z, 2.0, 1.85, LAMP if on else PANE, .05)
                if m.detail:
                    w.panel(w.length * (i + .5) / n, z, .1, 1.85, CREAM, .09)


def rear(m):
    # Stair hall joining the tower, both wings and the rear block.
    m.box(0, 3.9, 0, 9.8, 6.4, EAVE + 1.35, STONE, top=ROOF, bottom=False)
    m.prism(REAR, 0, TOP, STONE, cap=ROOF)
    for j, w in enumerate(m.walls(REAR)):
        if j == 0:
            continue
        w.box(w.length / 2, TOP, w.length, .3, .9, STONE, -.15, top=TRIM)
        n = max(1, round(w.length / 3.3))
        for f in range(4):
            z = f * RF + 1.15
            if m.detail and w.length > 5:
                w.panel(w.length / 2, z - .4, w.length, .2, TRIM, .04)
                w.panel(w.length / 2, z + 1.95, w.length, .14, TRIM, .04)
            if w.length < 2:
                continue
            for i in range(n):
                on = occupied(i, f, j, 3)
                s = w.length * (i + .5) / n
                w.panel(s, z, min(2.1, w.length / n - .9), 1.85, LAMP if on else PANE, .06)
                if m.detail:
                    w.panel(s, z, .1, 1.85, CREAM, .1)
    m.box(0, 11.2, TOP, 5.6, 4.4, 2.5, CREAM, top=ROOF, bottom=False)
    for x, y in ((-10.9, 32.8), (-8.4, 32.8), (7.4, 33.4)):
        m.column(x, y, TOP + .3, 1.0, 1.7, "3f4344", 10 if m.detail else 6)


def dial(m, w, s, z, r):
    n = 28 if m.detail else 14

    def at(a, d, out):
        return w.pt(s + d * sin(a), z + d * cos(a), out)

    ring = metal("84745c")
    for i in range(n):
        a, b = tau * i / n, tau * (i + 1) / n
        m.tri(at(0, 0, .14), at(b, r, .14), at(a, r, .14), DIAL)
        m.quad(at(a, r, .2), at(b, r, .2), at(b, r + .2, .2), at(a, r + .2, .2), ring)
        m.quad(at(b, r + .2, .2), at(a, r + .2, .2), at(a, r + .2, 0), at(b, r + .2, 0), ring)
    for a, length in ((tau * 10.15 / 12, .55), (tau * 9 / 60, .8)):
        m.beam(at(a, -.15, .24), at(a, r * length, .24), .055, IRON, 4)
    if m.detail:
        for i in range(12):
            a = tau * i / 12
            m.wire(at(a, r * .76, .18), at(a, r * .97, .18), .05, IRON)
            # Six-point tracery in the leaded glass.
            m.wire(at(a, r * (.72 if i % 2 else .4), .17),
                   at(a + tau / 12, r * (.4 if i % 2 else .72), .17), .025, IRON)


def tower(m):
    y, back = -7.95, .9
    # Masonry shoulders step inward behind an unbroken cream centre strip.
    stages = [(0, 9.8, 0), (F1 + .95, 9.5, .1), (11.0, 9.1, .25), (14.0, 8.6, .45), (17.2, 8.0, .7)]
    for i, (z, wide, d) in enumerate(stages):
        top = stages[i + 1][0] if i < 4 else 19.7
        m.box(0, (y + back) / 2, z, wide, back - y - 2 * d, top - z, STONE, bottom=False)
    c = (y + back) / 2
    # Chamfered corners under the lantern.
    ring = [(sx, c + sy) for sx, sy in ((-2.2, -3.6), (2.2, -3.6), (3.6, -2.2), (3.6, 2.2),
                                        (2.2, 3.6), (-2.2, 3.6), (-3.6, 2.2), (-3.6, -2.2))]
    m.prism(ring, 19.7, 20.9, STONE, cap=ROOF)
    front = m.wall((-4.9, y), (4.9, y))
    mid = 4.9
    for t in (-3.35, 3.35):
        front.box(mid + t, F1 - .35, 3.2, .5, 1.3, TRIM, -.05)
    # Lower stone panel in its cream surround, then the tall upper strip.
    front.box(mid, F1 - .35, 4.0, .5, 8.55, TRIM, .02)
    front.panel(mid, F1 - .3, 3.3, 8.0, STONE, .3)
    front.panel(mid, 5.4, 1.1, 6.1, TALL, .35)
    front.panel(mid, 7.45, 1.1, 1.2, LAMP, .37)
    front.box(mid, 12.6, 3.3, 1.4, 8.35, CREAM, -.55)
    front.panel(mid, 13.75, 1.15, 3.0, TALL, .2)
    dial(m, m.wall((-4.9, y - .15), (4.9, y - .15)), mid, 18.65, 1.0)
    front.box(mid, 20.95, 3.3, .3, .75, CREAM, 0)
    if m.detail:
        for k in range(1, 6):
            front.panel(mid, 5.4 + k * 1.02, 1.1, .07, CREAM, .4)
        for k in (1, 2):
            front.panel(mid, 13.75 + k, 1.15, .07, CREAM, .24)
        front.panel(mid, 21.05, 2.3, .46, IRON, .17)
        for k in range(6):
            front.panel(mid - .95 + .38 * k, 21.05, .11, .46, CREAM, .2)
            front.panel(mid - .95 + .38 * k, 21.22, .26, .11, CREAM, .21)
    for w in m.walls(rectangle(0, c, 9.1, back - y - .5))[1:]:
        s = w.length / 2
        w.box(s, 14.0, 3.1, 1.4, 6.95, CREAM, -.55)
        w.panel(s, 15.1, 1.0, 3.0, TALL, .18)
        w.box(s, 20.95, 3.1, .3, .75, CREAM, 0)
    # Eight-sided lantern, broad flat eave and shallow dome.
    ph = pi / 8
    m.column(0, c, 20.9, 2.35, 2.7, glass("2f3432"), 8, cap=False, phase=ph)
    for i in range(8):
        a = tau * i / 8 + ph
        for d in (-.17, .17):
            m.box(2.95 * cos(a + d), c + 2.95 * sin(a + d), 20.9, .36, .42, 2.7, CREAM, a, top=False, bottom=False)
    m.column(0, c, 20.9, 3.12, .65, CREAM, 8, phase=ph)
    m.column(0, c, 23.55, 3.2, .32, CREAM, 8, upper=4.55, cap=False, phase=ph)
    m.cap(circle(0, c, 3.2, 8, ph)[::-1], 23.55, CREAM)
    m.column(0, c, 23.87, 4.55, .42, "cdb691", 8, cap=TRIM, phase=ph)
    m.column(0, c, 24.29, 3.3, .6, CREAM, 8, upper=2.95, phase=ph)
    m.dome(0, c, 24.85, 2.75, 1.25, TRIM, 24 if m.detail else 12, 5 if m.detail else 3)
    m.column(0, c, 26.05, .16, .75, IRON, 6, upper=.02)
    m.light(0, y - 1, 18.6, 4.5, "ffe3b0")


def entrance(m):
    w = m.wall((-4.9, -7.95), (4.9, -7.95))
    w.panel(4.9, .12, 4.5, 3.1, PANE, .05)
    w.panel(4.9, 2.2, 4.5, .12, IRON, .1)
    w.box(4.9, 3.22, 6.2, .75, .75, TRIM, .3)      # lintel, lettering left out
    w.box(4.9, 4.1, 3.7, .3, .85, CREAM, .43)      # blank name board
    m.box(0, -8.45, 0, 5.2, 1.0, .13, "b9ad9a", bottom=False)
    if m.detail:
        for i in range(15):
            w.panel(4.9 - 2.1 + .3 * i, .12, .05, 3.05, IRON, .09)
    m.light(0, -9, 2.8, 6, "ffcf94")


def build(m):
    m.box(0, -.45, 0, 67.6, 17.2, .07, "b3aa9b", bottom=False)
    m.box(-1.85, 22.6, 0, 26.4, 28.9, .06, "b3aa9b", bottom=False)
    for side in (-1, 1):
        wing(m, side)
        pavilion(m, side)
    back_wall(m)
    rear(m)
    tower(m)
    entrance(m)
    # A few of the narrow garden trees and palms, short enough to show the bays.
    for x, h, kind in ((-25.2, 7.5, "palm"), (-12.6, 8.5, "palm"), (12.6, 8, "palm"), (25.2, 7.5, "palm")):
        m.tree(x, -8.2, .05, h, kind)
