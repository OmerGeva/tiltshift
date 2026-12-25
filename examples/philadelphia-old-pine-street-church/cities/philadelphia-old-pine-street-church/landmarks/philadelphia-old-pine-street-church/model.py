"""Old Pine Street Church, 412 Pine Street, Philadelphia.

The origin is the middle of the roof ridge. Pine Street is on the negative Y
side, so +X points west. Extents and heights follow the federal lidar.
"""
from math import cos, pi, sin, tau

from art import ashlar, brick, glass, leaf, metal, standing_seam, warm

PLACE = dict(
    name="Old Pine Street Church",
    at=[-75.14938384, 39.94341091],
    angle=170.42,
    group="attraction",
    view=[1, -2, 7, 20.05, 66, 146],
    detail=60,
    replace=[[[-9.5, -13.95], [9.5, -13.95], [9.5, 13.65], [3.7, 13.65], [3.7, 15.85],
              [-3.7, 15.85], [-3.7, 13.65], [-9.5, 13.65]]],
    lot=dict(ground=[-21, -14.05, 21, 18.5], surface="lawn"),
)

STUCCO = "ebd08a"
TRIM = "f3f0e8"
DENTIL = "dedad0"
ROOF = standing_seam("a9c6b9")
BROWN = ashlar("86694c")
CAP = "66513f"
MARBLE = "c3c4c3"
BASE = "d6d4d4"
BLUE = "2f5273"
IRON = metal("25282b")
PANE = glass("37404f")
LAMP = warm("4a4a50")            # leaded glass by day, lit at night
WALK = brick("99604e")
STONES = ("b9b5aa", "a5a29a", "c8c3b6")

X = 9.35                         # entablature and pilaster faces
WALL = 9.2                       # stucco between the pilasters
PODIUM, PORCH, BACK = -13.95, -10.4, 13.65
FRONT = -13.78                   # face of the portico entablature
DECK = 3.15
BEAM = 11.0                      # underside of the architrave
EAVE, RIDGE, HALF, END = 13.2, 17.2, 10.2, 14.75
PITCH = (RIDGE - EAVE) / HALF
PAIRS = (-8.22, -2.74, 2.74, 8.22)
BAYS = (-5.48, 0, 5.48)
SIDE = (-5.9, 1.86, 9.6)         # side window centres
AXIS = -13.3


def band(m, z, h, out, tint, top=False, bottom=False):
    """One course of the entablature, right around the building."""
    m.box(0, (FRONT + BACK) / 2, z, 2 * (X + out), BACK - FRONT + 2 * out, h, tint,
          top=None if top else False, bottom=bottom)


def entablature(m):
    band(m, BEAM, .27, -.04, TRIM, bottom=True)
    band(m, BEAM + .27, .3, 0, TRIM, bottom=True)
    band(m, 11.57, .13, .1, TRIM, True, True)
    band(m, 11.7, .95, -.02, STUCCO)
    band(m, 12.65, .28, .7, TRIM, bottom=True)
    band(m, 12.93, .27, .9, TRIM, True, True)
    if not m.detail:
        return
    band(m, 12.33, .1, .07, TRIM, True, True)
    n = 40
    for i in range(n):
        x = -X + 2 * X * (i + .5) / n
        m.box(x, FRONT - .11, 12.46, .24, .22, .19, DENTIL, top=False)
    for i in range(58):
        y = FRONT + (BACK - FRONT) * (i + .5) / 58
        for s in (-1, 1):
            m.box(s * (X + .11), y, 12.46, .22, .24, .19, DENTIL, top=False)


def roof(m):
    for s in (-1, 1):
        p = [(0, -END, RIDGE), (s * HALF, -END, EAVE), (s * HALF, END, EAVE), (0, END, RIDGE)]
        m.quad(*(p if s > 0 else p[::-1]), ROOF)
    for f, wall in ((-1, FRONT), (1, BACK)):
        def face(points, tint):
            m.quad(*(points if f < 0 else points[::-1]), tint)
        t = [(-HALF, wall, EAVE), (HALF, wall, EAVE), (0, wall, RIDGE)]
        m.tri(*(t if f < 0 else t[::-1]), STUCCO)
        # Raking cornice in two steps, clipped by the level cornice.
        for out, depth in ((.97, .34), (.62, .68)):
            y, cut = wall + f * out, HALF - depth / PITCH
            face([(0, y, RIDGE - depth), (cut, y, EAVE), (HALF, y, EAVE), (0, y, RIDGE)], TRIM)
            face([(-cut, y, EAVE), (0, y, RIDGE - depth), (0, y, RIDGE), (-HALF, y, EAVE)], TRIM)
            for s in (-1, 1):
                q = [(0, wall, RIDGE - depth), (s * cut, wall, EAVE), (s * cut, y, EAVE), (0, y, RIDGE - depth)]
                m.quad(*(q if s * f > 0 else q[::-1]), DENTIL)
        if m.detail and f < 0:
            for i in range(15):
                for s in (-1, 1):
                    x = .3 + i * .5
                    m.box(s * x, wall - .1, RIDGE - .94 - PITCH * x, .24, .2, .2, DENTIL, top=False)
    # Two ridge vents and the east chimney.
    for a, b in ((-6.85, -4.15), (5.75, 7.85)):
        m.box(0, (a + b) / 2, RIDGE - .15, .62, b - a, .52, "8f8d86", bottom=False)
        if m.detail:
            for y in (a, b):
                m.box(0, y, RIDGE - .15, .8, .18, .56, TRIM, bottom=False)
    m.box(-8.35, -3.8, 13.5, 1.25, .85, 3.5, "e6dfcb", top=False, bottom=False)
    m.box(-8.35, -3.8, 17.0, 1.45, 1.05, .2, "9a9488")
    if m.detail:
        m.box(-8.35, -3.8, 17.02, .8, .45, .2, "4a4540", bottom=False)


def capital(m, x, y):
    if not m.detail:
        m.lathe(x, y, [(.36, 10.0), (.42, 10.4), (.62, 10.85)], DENTIL, 6)
        m.box(x, y, 10.85, 1.12, 1.12, .15, TRIM, top=False)
        return
    m.lathe(x, y, [(.43, 9.94), (.43, 10.02), (.36, 10.03), (.39, 10.5), (.55, 10.84)], DENTIL, 12)
    for row, (z, h, r, n, w) in enumerate(((10.03, .36, .37, 8, .15), (10.22, .42, .39, 8, .15))):
        for i in range(n):
            a = tau * (i + .5 * row) / n
            c, s = cos(a), sin(a)
            def at(out, side, up):
                return x + out * c - side * s, y + out * s + side * c, up
            m.quad(at(r, -w, z), at(r, w, z), at(r + .1, w, z + h), at(r + .1, -w, z + h), TRIM)
            m.quad(at(r + .1, -w, z + h), at(r + .1, w, z + h),
                   at(r + .24, w * .45, z + h - .07), at(r + .24, -w * .45, z + h - .07), TRIM)
            m.quad(at(r + .24, -w * .45, z + h - .07), at(r + .24, w * .45, z + h - .07),
                   at(r + .1, w, z + h), at(r + .1, -w, z + h), DENTIL)
    for i in range(4):
        a = pi / 4 + i * pi / 2
        m.beam((x + .42 * cos(a), y + .42 * sin(a), 10.5),
               (x + .69 * cos(a), y + .69 * sin(a), 10.8), .07, TRIM, 4, .12)
    m.box(x, y, 10.87, 1.13, 1.13, .13, TRIM, top=False)


def column(m, x, y):
    n = 32 if m.detail else 8
    if m.detail:
        m.box(x, y, DECK, 1.14, 1.14, .1, TRIM, bottom=False)
        m.lathe(x, y, [(.56, DECK + .1), (.57, DECK + .22), (.47, DECK + .3), (.51, DECK + .4), (.44, DECK + .47)], TRIM, 14)
    else:
        m.box(x, y, DECK, 1.06, 1.06, .3, TRIM, bottom=False)
    def ring(r):
        # Alternate radii cut the shaft into shallow flutes.
        return [(x + r * k * cos(tau * i / n), y + r * k * sin(tau * i / n))
                for i in range(n) for k in ((1 if i % 2 else .9) if m.detail else 1,)]
    m.sides(ring(.43), DECK + .3, ring(.37), 9.98, TRIM)
    capital(m, x, y)


def tall(m, w, s, z, width, h, upper, lower, surround=True):
    """Four leaded lights in a white cross-shaped frame."""
    w.panel(s, z, width, h, TRIM, .05)
    pane, rail = (width - .52) / 2, z + h * .6
    for side, d in ((0, -1), (1, 1)):
        at = s + d * (pane / 2 + .09)
        w.panel(at, z + .16, pane, h * .6 - .26, LAMP if lower[side] else PANE, .09)
        w.panel(at, rail + .1, pane, h * .4 - .26, LAMP if upper[side] else PANE, .09)
        if m.detail:
            w.panel(at, z + h * .3, pane, .07, TRIM, .12)
            w.panel(at, z + h * .8, pane, .07, TRIM, .12)
            for k, tint in ((.15, "7d8796"), (.45, "7d8796")):
                e = z + h * k - .14
                m.quad(w.pt(at, e, .11), w.pt(at + .16, e + .16, .11), w.pt(at, e + .32, .11), w.pt(at - .16, e + .16, .11), tint)
    if m.detail:
        w.box(s, z - .18, width + .3, .3, .18, CAP)


def portico(m):
    m.box(0, (-13.6 + PORCH) / 2, 0, 18.6, PORCH + 13.6, DECK, BROWN, top=CAP, bottom=False)
    for x in PAIRS:
        a, b = x - 1.36, x + 1.36
        if abs(x) > 5:
            a, b = (x - 1.28, x + 1.36) if x < 0 else (x - 1.36, x + 1.28)
        m.box((a + b) / 2, -12.4, .8, b - a, 3.1, 2.05, BROWN, top=False, bottom=False)
        m.box((a + b) / 2, -12.42, 0, b - a + .1, 3.16, .8, MARBLE, bottom=False)
        for d in (-.67, .67):
            column(m, x + d, AXIS)
    m.box(0, -12.2, 2.85, 19.1, 3.6, .3, CAP)
    w = m.wall((-X, -13.6), (X, -13.6))
    for x in (-5.48, 5.48):
        # Notice boards stay blank.
        w.box(X + x, .95, 1.45, .18, 1.45, TRIM, .06)
        w.panel(X + x, 1.08, 1.17, 1.1, "2c3136", .17)
        m.tri(w.pt(X + x - .82, 2.4, .16), w.pt(X + x + .82, 2.4, .16), w.pt(X + x, 2.72, .16), TRIM)
    w.panel(X, 0, 1.9, 2.6, MARBLE, .04)
    w.panel(X, .06, 1.45, 2.35, BLUE, .08)
    w.panel(X, .06, .04, 2.35, "1c3448", .1)
    if m.detail:
        for d in (-.36, .36):
            for z in (.3, 1.35):
                w.panel(X + d, z, .46, .85, "3b6388", .1)
    # Upper wall, seen between the columns.
    w = m.wall((-WALL, PORCH), (WALL, PORCH))
    for i, x in enumerate(BAYS):
        s = WALL + x
        if x:
            tall(m, w, s, 4.15, 2.45, 5.5, (x > 0, x > 0), (True, x > 0))
        else:
            w.panel(s, DECK, 3.2, 6.5, TRIM, .05)
            w.panel(s, DECK, 2.35, 6.05, BLUE, .09)
            w.panel(s, DECK, .05, 6.05, "1c3448", .11)
            w.panel(s, DECK + 2.95, 2.35, .06, "1c3448", .11)
            if m.detail:
                for d in (-.85, .85):
                    for z in (.8, 2.3, 3.6, 5.2):
                        w.panel(s + d, DECK + z, .4, .13, "1b242c", .12)
        z = 9.8 if x else 9.95
        w.box(s, z + .1, 3.75, .75, .3, TRIM, .3)
        if m.detail:
            w.box(s, z + .4, 4.0, .95, .12, TRIM, .38)
            for d in (-1.55, 1.55):
                w.box(s + d, z - .65, .32, .42, .75, TRIM, .2)
                w.box(s + d, z - .85, .24, .24, .2, DENTIL, .12)
    gaps = [(-6.83, -4.13), (-1.35, 1.35), (4.13, 6.83)]
    for a, b in gaps:
        m.box((a + b) / 2, AXIS, 4.0, b - a - .5, .05, .06, IRON)
        if m.detail:
            m.box((a + b) / 2, AXIS, 3.3, b - a - .5, .05, .05, IRON)
            for i in range(12):
                x = a + .3 + (b - a - .6) * i / 11
                m.box(x, AXIS, DECK, .035, .035, 1.03, IRON, bottom=False)
        x = (a + b) / 2
        m.box(x, -13.65, DECK, 1.9, .5, .48, "8c7a63", bottom=False)
        for d in ((-.6, 0, .6) if m.detail else (0,)):
            m.dome(x + d, -13.65, DECK + .42, .3 if m.detail else .7, .5, leaf("5f7f42"), 7 if m.detail else 5, 3 if m.detail else 2)
    m.light(0, -12, 9.6, 6.5, "ffcf94")
    m.light(-6, -12, 9.6, 5, "ffcf94")
    m.light(6, -12, 9.6, 5, "ffcf94")


def body(m):
    mid, long = (PORCH + BACK) / 2, BACK - PORCH
    m.box(0, mid, 2.95, 2 * WALL, long, BEAM - 2.95, STUCCO, top=False, bottom=False)
    m.box(0, mid, 0, 2 * WALL + .1, long + .1, 2.7, BASE, top=False, bottom=False)
    m.box(0, mid, 2.7, 2 * WALL + .3, long + .3, .25, "a99c8d")

    def pier(x, y, w, d):
        m.box(x, y, 0, w + .06, d + .06, 2.7, BASE, top=False, bottom=False)
        m.box(x, y, 2.95, w, d, BEAM - 2.95, STUCCO, top=False, bottom=False)
        m.box(x, y, 10.45, w + .16, d + .16, .55, TRIM, top=False)
        if m.detail:
            m.box(x, y, 10.3, w + .06, d + .06, .07, TRIM)
            m.box(x, y, 10.72, w + .3, d + .3, .28, TRIM, top=False)
            m.box(x, y, 2.95, w + .16, d + .16, .26, TRIM, bottom=False)
    for s in (-1, 1):
        for y in (PORCH + .55, BACK - .55):
            pier(s * (X - .65), y, 1.3, 1.4)
        w = m.wall((s * WALL, PORCH if s > 0 else BACK), (s * WALL, BACK if s > 0 else PORCH))

        def along(y):
            return y - PORCH if s > 0 else BACK - y
        for i, y in enumerate(SIDE):
            for d in (-2.15, 2.15):
                pier(s * (X - .2), y + d, .4, .75)
            # The sanctuary is lit unevenly, bay by bay.
            lit = [(1, 1, 1, 0), (0, 0, 1, 1), (1, 0, 0, 0)][(i + (s > 0)) % 3]
            tall(m, w, along(y), 4.35, 2.15, 5.3, lit[:2], lit[2:])
            for k, d in enumerate((-.7, .7)):
                w.panel(along(y) + d, .75, 1.1, 1.6, TRIM, .08)
                w.panel(along(y) + d, .85, .9, 1.4, LAMP if (i, k) == (1, s > 0) else PANE, .11)
                if m.detail:
                    w.panel(along(y) + d, 1.53, .9, .05, TRIM, .13)
                    w.panel(along(y) + d, .85, .05, 1.4, TRIM, .13)
        w.panel(along(-8.75), .05, 1.05, 2.2, BLUE, .09)
        for y in (-3.05, 7.0):
            m.box(s * (WALL + .22), y, .1, .1, .1, 12.4, "4a3f3a", top=False)
    # Rear projection behind the pulpit.
    m.box(0, 14.7, 0, 7.3, 2.2, 10.15, STUCCO, top=False, bottom=False)
    m.box(0, 14.75, 10.15, 7.75, 2.5, .25, TRIM, top=ROOF)


def grounds(m):
    for s in (-1, 1):
        m.box(s * 10.95, 1.9, 0, 2.9, 31.6, .06, WALK, bottom=False)
        m.box(s * 16.4, -13.5, 0, 8.4, .42, .45, MARBLE, bottom=False)
        for z in (.75, 1.45):
            m.box(s * 16.4, -13.5, z, 8.4, .05, .06, IRON)
        for x in (9.75, 12.1):
            m.box(s * x, -13.5, 0, .22, .22, 1.95, IRON, bottom=False)
        # Gates stand open on the walks.
        if m.detail:
            for i in range(25):
                m.column(s * (12.35 + i * .337), -13.5, .45, .028, 1.25, IRON, 3, upper=.012, cap=False)
            for z in (.3, 1.5):
                m.box(s * 10.9, -13.5, z, 2.2, .05, .06, IRON)
            for i in range(8):
                m.column(s * (10.05 + i * .25), -13.5, .1, .026, 1.6, IRON, 3, cap=False)
        m.column(s * 12.7, -9.4, 0, .07, 2.9, IRON, 5, cap=False)
        m.lathe(s * 12.7, -9.4, [(.13, 2.9), (.21, 3.35), (.05, 3.6)], warm("e9e2cc"), 6)
        m.light(s * 12.7, -9.4, 3.2, 4.5, "ffc98a", True)
        for r in range(4):
            for c in range(9):
                k = (r * 7 + c * 5 + (s > 0) * 3) % 11
                if k in (0, 6) or not m.detail and k % 3:
                    continue
                m.box(s * (13.7 + r * 1.9 + .1 * (k % 3)), -10.6 + c * 2.8 + .13 * k, 0,
                      .12, .55 + .04 * (k % 5), .7 + .07 * k, STONES[k % 3], bottom=False)
    for x, y, h in ((-17.5, 1, 17), (18.4, 12, 16), (-6.6, 17, 14)):
        m.tree(x, y, 0, h, "sycamore")


def build(m):
    portico(m)
    body(m)
    entablature(m)
    roof(m)
    grounds(m)
