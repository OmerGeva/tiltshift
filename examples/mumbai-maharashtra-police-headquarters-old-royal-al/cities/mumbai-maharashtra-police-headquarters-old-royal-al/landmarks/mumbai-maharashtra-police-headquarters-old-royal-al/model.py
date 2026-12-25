"""Maharashtra Police Headquarters, the former Royal Alfred Sailors' Home, 1876.

Metres. The entrance front faces Wellington Circle on the negative Y side.
Plan extents follow machine-inferred outlines. Heights are storey estimates.
"""
from math import cos, pi, sin, tau

from art import (ashlar, clay, glass, metal, scale, warm)

PLACE = dict(
    name="Maharashtra Police Headquarters",
    at=[72.8332685, 18.9251557],
    angle=-108.3,
    group="attraction",
    view=[0, -2, 11, 18.7, 60, 78],
    detail=70,
    replace=[
        [[-40.8, -13.2], [-26, -13.2], [-26, -8.6], [26, -8.6], [26, -13.2], [44, -13.2],
         [44, -5.6], [39.9, -5.6], [39.9, 2.6], [37, 5.2], [28, 5.2], [28, 2.6], [13.6, 6.6], [4.8, 9.1], [-4.8, 9.1],
         [-13.6, 6.6], [-25.4, 2.8], [-25.4, 15.4], [-35.4, 15.4], [-35.4, 7.2], [-38.8, 7.2], [-38.8, -5.6], [-40.8, -5.6]],
    ],
    lot=dict(ground=[[-42, -14.4], [45.2, -14.4], [45.2, -4.4], [41, -4.4], [41, 6.4], [15, 7.8], [6, 10.2], [-6, 10.2],
                     [-15, 7.8], [-24.2, 7.8], [-24.2, 16.6], [-36.6, 16.6], [-36.6, 8.4], [-40, 8.4], [-40, -4.4], [-42, -4.4]], surface="plaza"),
)

BASALT = ashlar("66706a")
BASE = ashlar("59625d")
BUFF = ashlar("cbbd9f")
TRIM = "cfc2a6"
RED = "9c4a3b"
CREAM = "dccfb4"
TILE = clay("a5553f")
RIDGE = "8a4230"
WOOD = "8a5a42"
SASH = "e6e4da"
SHADE = "2a3032"
PANE = glass("3c4a50")
LAMP = warm("3c4a50")
LOUVRE = "8d8f94"
IRON = metal("33383a")

FRONT, BACK = -7.4, 2.4           # wings
MID, REAR = -6.6, 6.4             # central block
PAV = -8.1                        # entrance pavilion
FIRST, SECOND = 5.3, 10.6         # floor levels
WING, EAVE = 10.9, 17.0           # stone cornices
GABLE, APEX = 22.4, 27.3
OCT = [(-28.4, -9.2), (28.6, -9.2)]
ENDS = [(-37.0, -9.2), (40.6, -9.2)]


def disc(w, s, z, r, tint, out, n):
    c = w.pt(s, z, out)
    p = [w.pt(s + r * cos(tau * i / n), z + r * sin(tau * i / n), out) for i in range(n)]
    for a, b in zip(p, p[1:] + p[:1]):
        w.model.tri(c, a, b, tint)


def voussoirs(w, s, spring, r, thick, out, n=9):
    """A half ring of alternating red and cream stones."""
    def at(q, a):
        return w.pt(s + q * cos(a), spring + q * sin(a), out)
    for i in range(n):
        a, b = pi * i / n, pi * (i + 1) / n
        w.model.quad(at(r, a), at(r + thick, a), at(r + thick, b), at(r, b), CREAM if i % 2 else RED)


def bay(m, w, s, z, wide, high, kind="open", on=False):
    """One round arch. Open bays are shaded verandas, sash bays have white frames."""
    pane = LAMP if on else {"open": SHADE, "sash": PANE, "louvre": LOUVRE}[kind]
    spring = z + high - wide / 2
    w.arch(s, z, wide, high, pane, .09, 8 if m.detail else 3)
    if not m.detail:
        return
    voussoirs(w, s, spring, wide / 2, .34, .11)
    if kind == "sash":
        w.panel(s, z, .1, high - .05, SASH, .13)
        for q in (.36, .7):
            w.panel(s, z + high * q, wide, .1, SASH, .14)
    if kind == "louvre":
        for i in range(1, 5):
            w.panel(s, z + i * (high - wide / 2) / 5, wide, .09, SASH, .12)


def arcade(m, w, at, z, wide, high, kind="open", lit=(), rail=True):
    """A run of arches with buff piers, a sill or pierced rail, and impost blocks."""
    gap = at[1] - at[0] if len(at) > 1 else wide + 1
    lo, hi = at[0] - gap / 2, at[-1] + gap / 2
    if not m.detail:
        w.panel((lo + hi) / 2, z + high - wide * .55, hi - lo - .3, wide * .2, RED, .05)
    for i, s in enumerate(at):
        bay(m, w, s, z, wide, high, kind, i in lit)
    if m.detail:
        for i in range(len(at) + 1):
            s = lo + i * gap
            w.box(s, z, max(.24, gap - wide - .3), .3, high - wide / 2, BUFF)
            w.box(s, z + high - wide / 2 - .16, max(.4, gap - wide), .42, .24, TRIM)
        if rail:
            w.box((lo + hi) / 2, z + .85, hi - lo, .36, .16, TRIM)
            for s in at:
                w.panel(s, z, wide, .85, "b3a78e", .16)


def oculi(m, w, at, z, r=.5):
    for s in at:
        if m.detail:
            disc(w, s, z, r + .32, CREAM, .06, 12)
            for i in range(0, 12, 2):
                a, b = tau * i / 12, tau * (i + 1) / 12
                w.model.quad(*[w.pt(s + q * cos(t), z + q * sin(t), .075)
                               for q, t in ((r, a), (r + .32, a), (r + .32, b), (r, b))], RED)
        disc(w, s, z, r + (0 if m.detail else .12), SHADE, .09, 10 if m.detail else 5)


def band(m, w, z, h=.3, depth=.3, tint=TRIM):
    w.box(w.length / 2, z, w.length, depth, h, tint)


def parapet(m, w, z, h=1.05):
    """Pierced parapet, with a scalloped top in the close view."""
    w.box(w.length / 2, z, w.length, .34, h, BUFF, out=-.17)
    if m.detail:
        n = max(2, round(w.length / 1.15))
        for i in range(n):
            s = w.length * (i + .5) / n
            disc(w, s, z + h * .52, .2, "6f6a5d", .04, 6)
            w.box(s, z + h, .7, .3, .2, BUFF, out=-.17)


def hip(m, x0, y0, x1, y1, z, top, run=None, over=.7):
    """A hipped tile roof with its ridge along the longer side."""
    x0, y0, x1, y1 = x0 - over, y0 - over, x1 + over, y1 + over
    w, d = x1 - x0, y1 - y0
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    run = run if run is not None else min(w, d) / 2
    hx, hy = max(.12, w / 2 - run), max(.12, d / 2 - run)
    low = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    high = [(cx - hx, cy - hy), (cx + hx, cy - hy), (cx + hx, cy + hy), (cx - hx, cy + hy)]
    m.prism(low, z - .22, z, WOOD, cap=False, bottom=True)
    m.prism(low, z, top, TILE, cap=RIDGE, roof=high)


def gable(m, x, wide, y0, y1, z, top, tint=TILE, end=BASALT, over=.35):
    """A pitched roof with its ridge along Y and closed triangular ends."""
    h = wide / 2
    a, b, c = (x - h, z), (x + h, z), (x, top)
    m.tri((a[0], y0, z), (b[0], y0, z), (x, y0, top), end)
    m.tri((b[0], y1, z), (a[0], y1, z), (x, y1, top), end)
    k = (top - z) / h
    p, q = y0 - over, y1 + over
    lo = z - k * over
    m.quad((x + h + over, p, lo), (x + h + over, q, lo), (x, q, top), (x, p, top), tint)
    m.quad((x - h - over, q, lo), (x - h - over, p, lo), (x, p, top), (x, q, top), tint)
    # Undersides keep the overhang closed from the street.
    m.tri((x + h + over, p, lo), (x, p, top), (x, p, top - .28), WOOD)
    m.tri((x - h - over, p, lo), (x, p, top - .28), (x, p, top), WOOD)


def dormer(m, x, y, z, wide=2.9, on=False):
    m.box(x, y + 1.7, z, wide, 3.4, 1.6, BASALT, top=False, bottom=False)
    gable(m, x, wide, y, y + 4.2, z + 1.6, z + 3.5, end=CREAM, over=.3)
    w = m.wall((x - wide / 2, y), (x + wide / 2, y))
    w.panel(wide / 2, z + .3, wide * .5, 1.8, LAMP if on else SHADE, .06)


def finial(m, x, y, z, h, r=.16):
    m.column(x, y, z, r * 1.7, h * .22, TRIM, 6 if m.detail else 4)
    m.column(x, y, z + h * .22, r, h * .78, TRIM, 6 if m.detail else 3, upper=.04)
    if m.detail:
        m.box(x, y, z + h * .55, .7, .12, .12, TRIM)
        m.box(x, y, z + h * .55, .12, .7, .12, TRIM)


def tower(m, x, y, half, eave, top, lit, big=None):
    """A pavilion that turns from a square base to an eight-sided lookout."""
    r = half
    sq = [(x - r, y - r), (x + r, y - r), (x + r, y + r), (x - r, y + r)]
    k = r * .5
    octo = [(x - k, y - r), (x + k, y - r), (x + r, y - k), (x + r, y + k),
            (x + k, y + r), (x - k, y + r), (x - r, y + k), (x - r, y - k)]
    m.prism(sq, 0, WING, BASALT, cap=TRIM)
    m.prism(octo, WING, eave, BASALT, cap=False)
    for i, w in enumerate(m.walls(sq)):
        if i == 2:
            continue
        L = w.length
        bay(m, w, L / 2, .5, 2.4, 3.9)
        bay(m, w, L / 2, FIRST + .3, 2.7, 4.4, "sash" if i == 0 else "open", i == big)
        band(m, w, FIRST - .35)
        band(m, w, WING - .3, .4, .4)
        if m.detail:
            w.box(L / 2, FIRST + .95, 2.8, .34, .16, TRIM)
            for s in (.35, L - .35):              # stepped corner buttresses
                w.box(s, 0, .7, .7, 4.4, BASE)
                w.box(s, 4.4, .7, .4, 3.6, BASALT)
    for i, w in enumerate(m.walls(octo)):
        if i in (4, 5):
            continue
        L = w.length
        spots = (L * .3, L * .7) if i % 2 == 0 and m.detail else (L / 2,)
        for s in spots:
            w.arch(s, WING + .9, .62 if len(spots) > 1 else 1., 1.9,
                   LAMP if i in lit else PANE, .06, 5 if m.detail else 2)
        if m.detail:
            band(m, w, WING + .55, .18, .2)
            band(m, w, eave - .45, .3, .3)
            for s in (0, L):
                m.beam(w.pt(s, eave - 1.3, .05), w.pt(s, eave - .1, .85), .07, WOOD, 4)
    out = scale(octo, 1.27, x, y)
    m.prism(out, eave, eave + .2, WOOD, cap=False, bottom=True)
    m.prism(out, eave + .2, top, TILE, cap=RIDGE, roof=scale(octo, .05, x, y))
    finial(m, x, y, top - .1, 1.3, .1)


def sealion(m, x, y, z, side):
    """A plain upright figure with a pennant, reduced to four soft forms."""
    m.box(x, y, z, .8, .8, .25, TRIM)
    if m.detail:
        m.ellipsoid(x, y + .05, z + .85, .32, .36, .65, CREAM, 6, 4)
        m.ellipsoid(x, y - .1, z + 1.6, .25, .28, .28, CREAM, 6, 4)
        m.ellipsoid(x - side * .1, y + .35, z + .5, .22, .3, .2, CREAM, 5, 3)
    else:
        m.column(x, y, z + .25, .33, 1.55, CREAM, 4, upper=.18)
    m.beam((x + side * .4, y, z + .3), (x + side * .4, y, z + 2.7), .045, IRON, 3)
    for a, b in ((0, 1), (1, 0)):
        p = [(x + side * .4, y, z + 2.65), (x + side * 1.05, y, z + 2.5), (x + side * .4, y, z + 2.3)]
        m.tri(*(p if a else p[::-1]), IRON)


def wings(m):
    for side, inner, outer in ((-1, 13.4, 38.6), (1, 13.4, 39.7)):
        x0, x1 = sorted((side * inner, side * outer))
        m.box((x0 + x1) / 2, (FRONT + BACK) / 2, 0, x1 - x0, BACK - FRONT, WING, BASALT, top=TRIM, bottom=False)
        m.box((x0 + x1) / 2, (FRONT + BACK) / 2 + .7, WING, x1 - x0, BACK - FRONT - 1.4, 1.3, BASALT,
              top=False, bottom=False)
        hip(m, x0 - (0 if side < 0 else 1.5), FRONT + 1.5, x1 + (0 if side > 0 else 1.5), BACK, WING + 1.3, 16.1)
        # From the central block out to the first tower.
        t = abs(OCT[0 if side < 0 else 1][0]) - 3.1
        a, b = sorted((side * inner, side * t))
        w = m.wall((a, FRONT), (b, FRONT))
        L = w.length
        for k, c in enumerate((L * .27, L * .73)):
            pts = [c - 1.95, c, c + 1.95]
            arcade(m, w, pts, .5, 1.45, 3.7, rail=False)
            arcade(m, w, pts, FIRST + .15, 1.45, 3.7, "open", (1,) if (k + side) % 2 else ())
            oculi(m, w, [c - .98, c + .98], FIRST + 4.45, .34)
            dormer(m, a + c, FRONT + .85, WING + 1.0, on=k == 0 and side > 0)
        band(m, w, FIRST - .35)
        band(m, w, WING - .3, .4, .4)
        parapet(m, w, WING + .1)
        # The short recess between the two towers.
        u = abs(ENDS[0 if side < 0 else 1][0]) - 3.3
        a, b = sorted((side * (t + 6.1), side * u))
        if b - a > 2:
            w = m.wall((a, FRONT), (b, FRONT))
            n = 3 if b - a > 5 else 2
            pts = [w.length * (i + .5) / n for i in range(n)]
            arcade(m, w, pts, .5, 1.3, 3.7, rail=False)
            arcade(m, w, pts, FIRST + .15, 1.3, 3.7)
            band(m, w, WING - .3, .4, .4)
            parapet(m, w, WING + .1)
        # Rear veranda, seen over the yard. The north part joins the return wing.
        a, b = (x0, x1) if side > 0 else (-25.6, x1)
        w = m.wall((b, BACK), (a, BACK))
        n = 6 if side < 0 else 14
        pts = [w.length * (i + .5) / n for i in range(n)]
        for z in (.5, FIRST + .15):
            for i, s in enumerate(pts):
                bay(m, w, s, z, 1.3, 3.6, "open", z > 1 and i in (2, 9))
        band(m, w, WING - .3, .4, .4)

    # South flank and the shallow rear bay.
    w = m.wall((39.7, -5.9), (39.7, BACK))
    pts = [w.length * (i + .5) / 4 for i in range(4)]
    arcade(m, w, pts, .5, 1.35, 3.7, rail=False)
    arcade(m, w, pts, FIRST + .15, 1.35, 3.7, "open", (2,))
    band(m, w, WING - .3, .4, .4)
    parapet(m, w, WING + .1)
    m.box(32.5, 3.6, 0, 8.4, 2.9, WING, BASALT, top=TRIM, bottom=False)
    gable(m, 32.5, 8.4, -1.5, 5.05, WING + .1, 15.4)
    w = m.wall((36.7, 5.05), (28.3, 5.05))
    for i in range(3):
        bay(m, w, 1.6 + 2.6 * i, .5, 1.4, 3.7)
        bay(m, w, 1.6 + 2.6 * i, FIRST + .15, 1.4, 3.7, "sash", i == 1)
    band(m, w, WING - .3, .4, .4)

    # The north return, with a cross gable facing the side street.
    m.box(-32.05, 4.7, 0, 13.1, 4.8, WING, BASALT, top=TRIM, bottom=False)
    m.box(-30.4, 11.1, 0, 9.8, 8.2, WING, BASALT, top=TRIM, bottom=False)
    m.box(-30.4, 8.1, WING, 8.4, 12.4, 1.3, BASALT, top=False, bottom=False)
    hip(m, -34.6, .2, -26.2, 14.3, WING + 1.3, 16.1)
    hip(m, -37.8, .2, -33, 6.4, WING + .7, 14.6)
    w = m.wall((-38.6, 7.1), (-38.6, -6.1))
    pts = [w.length * (i + .5) / 6 for i in range(6)]
    arcade(m, w, pts, .5, 1.4, 3.7, rail=False)
    arcade(m, w, pts, FIRST + .15, 1.4, 3.7, "open", (1, 4))
    band(m, w, WING - .3, .4, .4)
    parapet(m, w, WING + .1)
    for a, b, n, lit in (((-35.3, 15.2), (-35.3, 7.1), 4, (2,)), ((-25.5, 15.2), (-35.3, 15.2), 4, (0,)),
                         ((-25.5, BACK), (-25.5, 15.2), 6, (4,))):
        w = m.wall(a, b)
        pts = [w.length * (i + .5) / n for i in range(n)]
        arcade(m, w, pts, .5, 1.35, 3.7, rail=False)
        arcade(m, w, pts, FIRST + .15, 1.35, 3.7, "sash", lit)
        band(m, w, WING - .3, .4, .4)
        parapet(m, w, WING + .1)


def centre(m):
    X = 13.4
    m.box(0, (MID + REAR) / 2, 0, 2 * X, REAR - MID, EAVE, BASALT, top=TRIM, bottom=False)
    m.box(0, (MID + REAR) / 2 + .4, EAVE, 2 * X - 1.6, REAR - MID - 2, 1.5, BASE, top=False, bottom=False)
    hip(m, -X + .7, MID + 1, X - .7, REAR - .4, EAVE + 1.5, 23.2, run=6.4)
    for x, on in ((-10.7, False), (-7.1, True), (7.1, False), (10.7, False)):
        dormer(m, x, MID + .5, EAVE + 1.2, 2.7, on)
    for side in (-1, 1):
        a, b = sorted((side * 4.8, side * X))
        w = m.wall((a, MID), (b, MID))
        c = w.length / 2
        pair = [c - 1.9, c + 1.9]
        arcade(m, w, pair, .5, 2.2, 3.9, rail=False)
        arcade(m, w, pair, FIRST + .15, 2.3, 4.1, "open", (0,) if side > 0 else ())
        four = [c + 1.72 * (i - 1.5) for i in range(4)]
        arcade(m, w, four, SECOND + .3, 1.12, 3.3, "sash", (2,) if side < 0 else (0, 3))
        oculi(m, w, [c - 1.72, c, c + 1.72], SECOND + 4.75, .46)
        for z in (FIRST - .35, SECOND - .3):
            band(m, w, z)
        band(m, w, EAVE - .45, .45, .5)
        parapet(m, w, EAVE)
        # Flanks above the wing roofs, then the rear windows.
        w = m.wall((X, MID), (X, REAR)) if side > 0 else m.wall((-X, REAR), (-X, MID))
        pts = [w.length * (i + .5) / 4 for i in range(4)]
        for i, s in enumerate(pts):
            bay(m, w, s, SECOND + 1.9, 1.05, 2.9, "sash", i == (1 if side > 0 else 2))
        band(m, w, EAVE - .45, .45, .5)
        parapet(m, w, EAVE)
        a, b = sorted((side * 4.6, side * X))
        w = m.wall((b, REAR), (a, REAR))
        pts = [w.length * (i + .5) / 4 for i in range(4)]
        for j, z in enumerate((.5, FIRST + .15, SECOND + .3)):
            for i, s in enumerate(pts):
                bay(m, w, s, z, 1.2, 3.5, "sash" if j else "open", (i + 2 * j + side) % 7 == 3)
        band(m, w, EAVE - .45, .45, .5)
        parapet(m, w, EAVE)
        if m.detail:                              # carved corner spouts
            m.beam((side * X, MID, EAVE - .2), (side * (X + 1.2), MID - .5, EAVE + .1), .16, TRIM, 5, .07)


def pavilion(m):
    H = 4.7
    y1 = 8.7
    m.box(0, (PAV + y1) / 2, 0, 2 * H, y1 - PAV, GABLE, BASALT, top=False, bottom=False)
    w = m.wall((-H, PAV), (H, PAV))
    c = H
    # Entrance porch and its balcony.
    m.box(0, PAV - 1.1, 0, 7.4, 2.2, FIRST - .1, BASALT, top=TRIM, bottom=False)
    p = m.wall((-3.7, PAV - 2.2), (3.7, PAV - 2.2))
    bay(m, p, 3.7, .15, 2.7, 4.3, "open", True)
    for s in (1.15, 6.25):
        bay(m, p, s, .5, 1.1, 3.1)
    for a, b in (((-3.7, PAV), (-3.7, PAV - 2.2)), ((-3.7, PAV - 2.2), (3.7, PAV - 2.2)), ((3.7, PAV - 2.2), (3.7, PAV))):
        parapet(m, m.wall(a, b), FIRST - .1, .95)
    # Tripled arch under one broad hood on the first floor.
    w.arch(c, FIRST + .2, 5.2, 4.7, CREAM, .05, 12 if m.detail else 5)
    if m.detail:
        voussoirs(w, c, FIRST + 2.3, 2.3, .4, .08, 15)
    for i in (-1, 0, 1):
        bay(m, w, c + 1.5 * i, FIRST + .3, 1.1, 3.0, "open", i == 1)
    disc(w, c, FIRST + 3.85, .42, SHADE, .1, 8 if m.detail else 5)
    four = [c + 1.78 * (i - 1.5) for i in range(4)]
    arcade(m, w, four, SECOND + .3, 1.2, 3.4, "sash", (1, 2))
    oculi(m, w, [c - 1.78, c, c + 1.78], SECOND + 4.8, .48)
    for z, h, d in ((FIRST - .35, .3, .3), (SECOND - .3, .3, .3), (EAVE - .45, .45, .5), (GABLE - .75, .75, .4)):
        band(m, w, z, h, d)
    five = [c + 1.36 * (i - 2) for i in range(5)]
    w.panel(c, EAVE + .5, 7.2, 4.0, BUFF, .04)
    arcade(m, w, five, EAVE + .6, .82, 3.5, "louvre", (), rail=False)
    # A blank panel keeps the place of the modern sign.
    w.box(c, GABLE - .98, 5.6, .16, .62, "46606e", out=.36)
    for a, b in (((H, PAV), (H, y1)), ((-H, y1), (-H, PAV))):
        s = m.wall(a, b)
        band(m, s, GABLE - .5, .5, .4)
    w = m.wall((H, y1), (-H, y1))
    for j, z in enumerate((.6, FIRST + .3, SECOND + .4, EAVE + .8)):
        for i, s in enumerate((H - 2.4, H, H + 2.4)):
            bay(m, w, s, z, 1.3, 3.4, "sash", (i, j) in ((0, 1), (2, 2)))
    for z in (FIRST - .3, SECOND - .3, EAVE - .4, GABLE - .5):
        band(m, w, z)

    # Roof, front gable with its raised stone rim, wave crockets and corner piers.
    gable(m, 0, 2 * H, PAV + .5, y1, GABLE, APEX - .5, over=.3)
    m.box(0, PAV + .25, GABLE, 2 * H + .3, 1.1, .5, BUFF)
    f0, f1 = PAV - .25, PAV + .7
    lo, hi = GABLE + .5, APEX
    A, B, T = (-H + .7, lo), (H - .7, lo), (0, hi)
    m.tri((A[0], f0 + .3, lo), (B[0], f0 + .3, lo), (0, f0 + .3, hi), "a99b80")
    m.tri((B[0], f1, lo), (A[0], f1, lo), (0, f1, hi), BUFF)
    for sx in (-1, 1):
        e, i = (sx * (H - .6), lo), (sx * (H - 1.75), lo)
        top, inn = (0, hi + .25), (0, hi - .95)
        face = [(e[0], f0, e[1]), (top[0], f0, top[1]), (inn[0], f0, inn[1]), (i[0], f0, i[1])]
        m.quad(*(face if sx < 0 else face)[::(-1 if sx < 0 else 1)], TRIM)
        up = [(e[0], f0, e[1]), (e[0], f1, e[1]), (0, f1, top[1]), (0, f0, top[1])]
        m.quad(*up[::(1 if sx > 0 else -1)], TRIM)
        low = [(i[0], f0, i[1]), (0, f0, inn[1]), (0, f0 + .3, inn[1]), (i[0], f0 + .3, i[1])]
        m.quad(*low[::(1 if sx > 0 else -1)], TRIM)
        n = 7 if m.detail else 4
        for j in range(n):
            t = (j + .6) / (n + .3)
            x, z = e[0] * (1 - t), lo + (hi + .25 - lo) * t
            if m.detail:                          # curled wave crests
                yy = (f0 + f1) / 2
                m.beam((x, yy, z - .1), (x + sx * .16, yy, z + .5), .15, TRIM, 4, .12)
                m.beam((x + sx * .16, yy, z + .5), (x + sx * .5, yy, z + .42), .12, TRIM, 4, .05)
            else:
                m.box(x + sx * .1, (f0 + f1) / 2, z, .35, .3, .5, TRIM, bottom=False)
        m.box(sx * (H - .1), PAV + .25, GABLE, 1.3, 1.3, 2.3, BUFF)
        m.box(sx * (H - .1), PAV + .25, GABLE + 2.3, 1.55, 1.55, .25, TRIM)
        sealion(m, sx * (H - .1), PAV + .25, GABLE + 2.55, sx)
    # The 1870s relief is reduced to a seated figure and two low flanking swells.
    r = f0 + .3
    m.ellipsoid(0, r, lo + 1.3, .55, .22, 1.15, CREAM, 6 if m.detail else 4, 4 if m.detail else 2)
    if m.detail:
        m.ellipsoid(0, r - .05, lo + 2.5, .3, .22, .33, CREAM, 6, 4)
        for sx in (-1, 1):
            m.ellipsoid(sx * 1.25, r, lo + .75, .6, .2, .6, CREAM, 6, 4)
            m.ellipsoid(sx * 2.2, r, lo + .35, .6, .18, .3, CREAM, 6, 3)
    finial(m, 0, PAV + .2, APEX + .1, 1.9, .24)
    m.beam((0, PAV + .2, APEX + 1.9), (0, PAV + .2, 30.8), .06, IRON, 4 if m.detail else 3)
    finial(m, 0, y1 - .1, APEX - .6, 1.8, .2)

    # Flagpole on the balcony, with the tricolour hanging still.
    fy = PAV - 1.7
    m.beam((0, fy, FIRST), (0, fy, 17.6), .07, "d8d8d2", 4 if m.detail else 3, .05)
    for z, tint in ((16.6, "e58a34"), (15.8, "eeeee6"), (15.0, "2f7d49")):
        m.box(.62, fy, z, 1.1, .05, .8, tint, top=False, bottom=False)


def build(m):
    centre(m)
    wings(m)
    for i, (x, y) in enumerate(OCT):
        tower(m, x, y, 3.1, 14.5, 18.2, (0,) if i else (1, 7))
    for i, (x, y) in enumerate(ENDS):
        tower(m, x, y, 3.1, 14.5, 18.2, (3, 1) if i else (0,), 0 if i == 0 else None)
    pavilion(m)
