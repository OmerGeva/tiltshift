"""Leong San See Temple, 371 Race Course Road. The street is on the negative Y side.

The north-east side hall carries the measured plan. The entrance hall, mirrored
side hall, rear hall, heights and ornament are estimates from public photographs.
"""
from math import cos, pi, sin

from art import ashlar, brass, ceramic, glass, lit, pavers, warm

PLACE = dict(
    name="Leong San See Temple",
    at=[103.8568306, 1.3152129],
    angle=54.27,
    group="attraction",
    view=[0, -6, 3.2, 20.35, 53, -62],
    replace=[[[-12.2, -12.1], [12.2, -12.1], [12.2, 12.1], [-12.2, 12.1]]],
    lot=dict(ground=[-13.2, -15.4, 13.2, 13.1], surface="plaza"),
)

TILE = "c98a37"
RIB = "dda34a"
RED = "b4272c"
MAROON = "8d3345"
CREAM = "eadfa6"
PLASTER = "e6e1d3"
YELLOW = "e2c766"
MARBLE = ashlar("b9bdc0")
STONE = "a7a29b"
DARK = "2b2220"
GILT = brass("c4933f")
JADE = ceramic("4f9a78")
BLUE = ceramic("3f78a4")
CORAL = ceramic("b9574a")

FRONT, RIDGE, BACK = -13.0, -7.2, -1.4   # entrance hall eaves and ridge
MID, END = 2.35, 5.3                     # raised middle roof, outer verge
EAVE = 4.2


def ridge_z(x):
    """Stepped swallowtail ridge, a raised middle between two lower flanks."""
    a = abs(x)
    if a <= MID:
        return 6.72 + .98 * (a / MID) ** 2.4
    return 6.2 + 1.1 * ((a - MID) / (END - MID)) ** 2


def roof_z(x, y, middle):
    """Concave tiled slope. The eaves lift gently toward both verges."""
    t = min(1, abs(y - RIDGE) / (RIDGE - FRONT))
    top = 6.3 if middle else 5.95
    low = EAVE + .16 * (abs(x) / END) ** 3 + (.12 if middle else 0)
    return low + (top - low) * (1 - t) ** 1.28


def slope(m, x0, x1, middle):
    steps = 4 if m.detail else 2
    for y0, y1 in ((FRONT, RIDGE), (RIDGE, BACK)):
        ys = [y0 + (y1 - y0) * i / steps for i in range(steps + 1)]
        for a, b in zip(ys, ys[1:]):
            m.quad((x0, a, roof_z(x0, a, middle)), (x1, a, roof_z(x1, a, middle)),
                   (x1, b, roof_z(x1, b, middle)), (x0, b, roof_z(x0, b, middle)), TILE)
        if m.detail:
            n = max(2, round((x1 - x0) / .37))
            for i in range(n):
                x = x0 + (x1 - x0) * (i + .5) / n
                for a, b in zip(ys, ys[1:]):
                    m.beam((x, a, roof_z(x, a, middle) + .03),
                           (x, b, roof_z(x, b, middle) + .03), .075, RIB, 4)


def ridge(m, x0, x1, thick=.26):
    """An upright ridge band with a red coping that follows the curve."""
    n = 8 if m.detail else 4
    xs = [x0 + (x1 - x0) * i / n for i in range(n + 1)]
    for a, b in zip(xs, xs[1:]):
        za, zb = ridge_z(a), ridge_z(b)
        for side in (-1, 1):
            y = RIDGE + side * thick / 2
            p = [(a, y, 5.7), (b, y, 5.7), (b, y, zb), (a, y, za)]
            m.quad(*(p if side < 0 else p[::-1]), CREAM)
        m.beam((a, RIDGE, za), (b, RIDGE, zb), .15, MAROON, 4)


def tail(m, x, z, way, length=.72, rise=.72):
    """The split, upswept end of a ridge."""
    for dy in (-.1, .1):
        m.beam((x, RIDGE, z), (x + way * length, RIDGE + dy, z + rise), .15, MAROON, 4, r2=.025)


def dragon(m, x, z, way, size, tint):
    """A generic undulating ceramic ridge ornament, not a copy of the figures."""
    path = [(x - way * size * .62, z + .08), (x - way * size * .28, z + size * .32),
            (x + way * size * .02, z + size * .12), (x + way * size * .3, z + size * .5),
            (x + way * size * .56, z + size * .42)]
    if not m.detail:
        path = [path[0], path[3], path[4]]
    for i, (a, b) in enumerate(zip(path, path[1:])):
        m.beam((a[0], RIDGE, a[1]), (b[0], RIDGE, b[1]), .1, tint, 4, r2=.09)
    if m.detail:
        for a in path[1:4]:
            m.beam((a[0], RIDGE, a[1]), (a[0] - way * .05, RIDGE, a[1] + .22), .06, YELLOW, 3, r2=.01)


def cluster(m, x):
    """The four miniature pavilion groups at the feet of the descending ridges."""
    y = -11.75
    z = roof_z(x, y, False)
    m.column(x, y, z - .1, .16, .5, MAROON, 6)
    m.column(x, y, z + .32, .34, .2, "6f625c", 7, upper=.58)
    m.box(x, y, z + .52, 1.02, .5, .42, "77706a")
    m.box(x, y, z + .94, .74, .4, .3, "8c7f73", top=JADE)
    if m.detail:
        for dx, h, tint in ((-.36, .62, JADE), (0, .82, BLUE), (.36, .62, JADE)):
            m.box(x + dx, y - .04, z + .52, .26, .52, h, "b8a184")
            m.box(x + dx, y - .04, z + .52 + h, .36, .6, .06, tint)
            m.box(x + dx, y - .04, z + .52 + h * .5, .34, .58, .05, CORAL)
        for i in range(4):
            m.box(x - .36 + i * .24, y - .3, z + .54, .12, .12, .26, (CORAL, BLUE, GILT, JADE)[i])
    m.column(x, y, z + 1.24, .19, .5, JADE, 5, upper=.03)
    for way in (-1, 1):
        m.beam((x + way * .36, y, z + 1.1), (x + way * .42, y, z + 1.55), .07, CORAL, 4)
        if m.detail:
            for out in (-.2, .2):
                m.beam((x + way * .42, y, z + 1.42), (x + way * .42 + out, y, z + 1.66), .05, CORAL, 3, r2=.015)


def entrance_roof(m):
    for x0, x1, middle in ((-END, -MID, False), (-MID, MID, True), (MID, END, False)):
        slope(m, x0, x1, middle)
        ridge(m, x0, x1)
        # Red fascia under each eave.
        for y, face in ((FRONT, -1), (BACK, 1)):
            a, b = roof_z(x0, y, middle), roof_z(x1, y, middle)
            p = [(x0, y, a - .26), (x1, y, b - .26), (x1, y, b), (x0, y, a)]
            m.quad(*(p if face < 0 else p[::-1]), RED)
    # Undersides keep the deep eaves closed when seen from the pavement.
    m.quad((-END, BACK, 3.98), (END, BACK, 3.98), (END, FRONT, 3.98), (-END, FRONT, 3.98), "6e2824")
    ys = [FRONT, (FRONT + RIDGE) / 2, RIDGE, (BACK + RIDGE) / 2, BACK]
    for s in (-1, 1):
        # Gable ends, then the short steps beside the raised middle roof.
        for a, b in zip(ys, ys[1:]):
            p = [(s * END, a, 3.95), (s * END, b, 3.95), (s * END, b, roof_z(END, b, False)),
                 (s * END, a, roof_z(END, a, False))]
            m.quad(*(p if s > 0 else p[::-1]), CREAM)
            p = [(s * MID, a, roof_z(MID, a, False)), (s * MID, b, roof_z(MID, b, False)),
                 (s * MID, b, roof_z(MID, b, True)), (s * MID, a, roof_z(MID, a, True))]
            m.quad(*(p if s > 0 else p[::-1]), CREAM)
        tail(m, s * MID, ridge_z(MID), s, .4, .5)
        tail(m, s * END, ridge_z(END), s, .32, .62)
        # Descending ridges run from the main ridge to the ornament groups.
        for x, middle in ((s * (END - .12), False), (s * MID, True)):
            for way in (-1, 1):
                pts = [(x, RIDGE + way * d, roof_z(x, RIDGE + way * d, middle) + .16)
                       for d in ((0, 1.5, 3, 4.6) if m.detail else (0, 2.2, 4.6))]
                m.rail(pts, .17, MAROON, 4)
        cluster(m, s * (END - .3))
        cluster(m, s * (MID + .05))
        dragon(m, s * 1.1, ridge_z(1.1) + .1, -s, 1.0, JADE)
        dragon(m, s * 4.1, ridge_z(4.1) + .1, -s, .95, "d3a544")
    # Pearl at the centre of the ridge.
    z = ridge_z(0)
    m.beam((0, RIDGE, z), (0, RIDGE, z + .3), .06, GILT, 4)
    m.ellipsoid(0, RIDGE, z + .44, .24, .12, .24, "f1ede0", 8, 4)
    if m.detail:
        for i in range(27):
            x = -5.1 + 10.2 * i / 26
            z = roof_z(x, FRONT, abs(x) < MID)
            m.column(x, FRONT + .02, z + .02, .06, .15, "c97f33", 5, upper=.03)
        for i in range(9):
            x = -4.4 + 8.8 * i / 8
            m.column(x, FRONT + .5, roof_z(x, FRONT + .5, abs(x) < MID), .09, .32, JADE, 5, upper=.04)


def round_window(m, x, y, z):
    """Moon window with a stone ring and green bamboo-shaped bars."""
    n = 18 if m.detail else 10
    for r, d, tint in ((.68, .02, MAROON), (.55, .045, "7fa08d"), (.46, .07, glass("241d1b"))):
        ring = [(x + r * cos(2 * pi * i / n), y - d, z + r * sin(2 * pi * i / n)) for i in range(n)]
        for a, b in zip(ring, ring[1:] + ring[:1]):
            m.tri((x, y - d, z), a, b, tint)
    if m.detail:
        for dx in (-.28, -.14, 0, .14, .28):
            h = (.44 ** 2 - dx * dx) ** .5
            m.beam((x + dx, y - .1, z - h), (x + dx, y - .1, z + h), .035, "3f7a55", 4)


def lantern(m, x, y, z, r):
    m.ellipsoid(x, y, z, r, r, r * .85, lit("d8432f"), 10 if m.detail else 6, 5 if m.detail else 4)
    if m.detail:
        m.column(x, y, z + r * .8, r * .4, .06, GILT, 6)
        m.beam((x, y, z - r * .8), (x, y, z - r * 1.9), .035, GILT, 4)
        m.beam((x, y, z + r * .8), (x, y, 4.0), .014, DARK, 3)


def entrance_hall(m):
    """Open doorway between stone columns, with a decorated bay on each side."""
    m.box(0, -7.1, 0, 9.7, 9.4, .22, "b9b1a5")
    m.box(0, -12.35, 0, 9.9, 1.15, .14, "aaa49a")
    m.box(0, -12.98, 0, 3.6, .34, .08, "b5aea2")
    y = -11.8
    # Rear and side walls close the hall behind the porch.
    m.box(0, -5.6, .22, 9.7, 7.6, 3.78, PLASTER, top=False, bottom=False)
    for s in (-1, 1):
        x = s * 3.32
        m.box(x, -10.6, .22, 3.05, 2.4, 2.72, PLASTER)
        m.box(x, y - .03, 2.72, 3.12, .14, .2, "cfd0cb")
        m.box(x, -10.55, 2.94, 3.0, 2.2, 1.05, DARK, top=False)
        round_window(m, x, y - .01, 1.62)
        # Corner pier and the full-height granite column by the door.
        m.box(s * 4.78, -11.98, .1, .46, .56, 2.95, MARBLE)
        m.box(s * 4.78, -11.98, 3.05, .62, .7, .16, PLASTER)
        m.box(s * 1.82, -11.95, .1, .3, .3, 3.0, STONE)
        m.box(s * 1.82, -11.95, 3.1, .34, .34, .85, GILT)
        # Coloured panels are blank abstractions of the plaster reliefs.
        m.box(x, y - .03, .34, 2.5, .06, .42, BLUE)
        m.box(x, y - .03, 2.44, 2.8, .06, .2, JADE)
        m.box(x, -11.7, 3.05, 2.6, .12, .38, GILT)
        lantern(m, s * 3.15, -12.55, 3.42, .36)
        if m.detail:
            m.box(s * 1.82, -11.95, .1, .46, .46, .22, "8f8a84")
            for dx in (-1.12, 1.12):
                m.box(x + dx, y - .03, .95, .24, .06, 1.4, MAROON)
            for dx in (-.42, .42):
                m.box(x + dx, y - .07, .38, .05, .05, .34, PLASTER)
            m.box(x, -11.78, 3.22, .06, .06, .4, DARK)
            m.box(x, -11.95, 3.62, 2.9, .3, .1, RED)
            for dx in (-1.1, -.37, .37, 1.1):
                m.box(x + dx, -12.1, 3.7, .2, .7, .22, GILT)
            for way in (-1, 1):
                m.beam((s * 1.82, -12, 3.35), (s * 1.82 + way * .62, -12.05, 3.86), .09, GILT, 4)
            m.column(s * 1.82, -12.5, 3.3, .05, .42, GILT, 6, upper=.15)
            m.box(s * .72, -12.35, .14, .36, .4, .55, "9fa39c")   # blank plinths by the threshold
        # Inner jambs and black timber door posts.
        m.box(s * .78, -9.95, .22, .26, .2, 3.0, "1d1a1b")
        m.box(s * 1.5, -9.8, .22, .5, .14, 3.0, DARK)
    # The deep doorway glows softly behind the posts after dark.
    m.box(0, -9.5, .22, 3.3, .12, 3.5, "33211d")
    m.box(0, -9.62, .75, .8, .06, 1.35, warm("6c3a25"))
    for s in (-1, 1):
        m.box(s * 1.08, -9.62, .95, .2, .06, .95, warm("5a3024"))
    m.box(0, -9.95, .22, 3.4, .16, .2, RED)
    m.box(0, -11.75, 3.38, 3.4, .16, .42, GILT)
    m.box(0, -11.9, 3.1, .56, .1, .74, GILT)     # blank name board
    m.box(0, -11.96, 3.18, .36, .05, .56, "5e2422")
    if m.detail:
        for x in (-1.1, -.55, .55, 1.1):
            m.box(x, -12.1, 3.74, .18, .7, .2, GILT)
        for s in (-1, 1):
            for z in (2.95, 2.55):
                m.ellipsoid(s * .95, -11.6, z, .13, .13, .12, lit("d8432f"), 7, 4)
    m.light(0, -11.2, 2.6, 4.2, "ffb56a")


# Half profile of the undulating, water-form gable, from the centre outward.
GABLE = [(0, 5.72), (.55, 5.66), (1.0, 5.45), (1.22, 5.14), (1.62, 5.12), (2.05, 4.92),
         (2.45, 4.56), (3.3, 4.36)]


def side_hall(m, s):
    """Narrow 7.0 by 24.1 m hall. A curved gable rises behind the street eave."""
    cx, w = s * 8.7, 6.5
    front, back, gable = -11.45, 11.8, -9.85
    m.box(cx, (front + gable) / 2, 0, w, gable - front, 3.42, MARBLE, top=False)
    m.box(cx, (gable + back) / 2, 0, w, back - gable, 3.95, PLASTER, top=False)
    m.box(cx, front - .04, 2.62, w + .08, .16, .13, PLASTER)
    m.box(cx, front - .05, 2.76, w, .1, .34, "a9c4bd")
    m.box(cx, front - .05, 3.12, w + .1, .2, .24, PLASTER)
    # Street eave.
    x0, x1 = cx - 3.4, cx + 3.4
    m.quad((x0, -12.05, 3.42), (x1, -12.05, 3.42), (x1, gable, 4.4), (x0, gable, 4.4), TILE)
    m.box(cx, -12.02, 3.2, 6.8, .1, .22, RED)
    for x, way in ((x0, -1), (x1, 1)):
        p = [(x, -12.05, 3.2), (x, gable, 3.2), (x, gable, 4.4), (x, -12.05, 3.42)]
        m.quad(*(p if way > 0 else p[::-1]), CREAM)
    if m.detail:
        for i in range(18):
            x = x0 + 6.8 * (i + .5) / 18
            m.beam((x, -12.05, 3.45), (x, gable, 4.43), .075, RIB, 4)
            m.column(x, -12.04, 3.44, .055, .13, "c97f33", 5, upper=.03)
    # Matching gables at the street and the rear, with a green and pink coping.
    points = [(-a, z) for a, z in GABLE[:0:-1]] + GABLE
    if not m.detail:
        points = [p for i, p in enumerate(points) if i % 2 == 1 or i in (0, len(points) - 1)]
    for y, face in ((gable, -1), (back, 1)):
        for (a, za), (b, zb) in zip(points, points[1:]):
            for q, out in ((y + face * .12, face), (y - face * .12, -face)):
                p = [(cx + a, q, 3.9), (cx + b, q, 3.9), (cx + b, q, zb), (cx + a, q, za)]
                m.quad(*(p if out < 0 else p[::-1]), YELLOW if out == face else CREAM)
            m.beam((cx + a, y, za), (cx + b, y, zb), .15, JADE, 4)
            if m.detail and face < 0:
                m.beam((cx + a * .95, y - .15, za - .22), (cx + b * .95, y - .15, zb - .22), .07, "c98784", 4)
    m.box(cx, gable - .16, 4.78, .56, .1, .42, PLASTER)
    m.box(cx, gable - .21, 4.84, .4, .06, .3, BLUE)
    # Roof between the gables.
    ya, yb, top = gable + .1, back - .1, 5.12
    for way in (-1, 1):
        ex = cx + way * 3.4
        p = [(ex, ya, 3.98), (ex, yb, 3.98), (cx, yb, top), (cx, ya, top)]
        m.quad(*(p if way > 0 else p[::-1]), TILE)
        m.box(cx + way * 3.36, (ya + yb) / 2, 3.8, .08, yb - ya, .16, RED)
        if m.detail:
            for i in range(44):
                y = ya + (yb - ya) * (i + .5) / 44
                m.beam((ex, y, 4.0), (cx, y, top + .02), .07, RIB, 3)
    m.beam((cx, ya, top + .08), (cx, yb, top + .08), .16, MAROON, 4)
    # Close the narrow joint with the central halls.
    m.box(s * 5.15, .25, 0, .64, 23.1, 3.9, PLASTER)
    # Street bays. One gated opening beside the main hall, red shutters, an end door.
    f = front - .02
    m.box(s * 6.3, f, .1, 1.2, .1, 2.3, RED)
    m.box(s * 6.3, f - .05, .14, .98, .06, 2.16, glass("2a211f"))
    m.box(s * 8.75, f, .95, 1.3, .1, 1.35, RED)
    for dx in (-.3, .3):
        m.box(s * 8.75 + dx, f - .05, 1.05, .5, .05, 1.15,
              warm("7d5a3c") if s > 0 and dx < 0 else glass("33302f"))
    m.box(s * 11.1, f, .1, 1.15, .1, 2.2, RED)
    m.box(s * 11.1, f - .05, .14, .92, .06, 2.0, "7c2023")
    if m.detail:
        for i in range(6):
            m.box(s * 6.3 - .4 + i * .16, f - .1, .14, .025, .03, 2.16, "50463c")
        for z in (.75, 1.5):
            m.box(s * 6.3, f - .1, z, .98, .03, .04, "50463c")
        for dx, tint in zip((-2.4, -1.2, .1, 1.4, 2.6), (JADE, CORAL, BLUE, GILT, JADE)):
            m.box(cx + dx, front - .11, 2.82, .9, .04, .22, tint)
    # Plain, estimated openings on the long wall and at the rear.
    for i, y in enumerate((-7, -3, 1, 5, 9)):
        m.box(cx + s * (w / 2 + .02), y, 1.25, .06, 1.1, 1.3, RED)
        m.box(cx + s * (w / 2 + .05), y, 1.35, .05, .9, 1.1, warm("76573f") if i == 2 else glass("39393a"))
    m.box(cx, back + .02, 1.3, 1.3, .06, 1.2, glass("39393a"))


def rear_hall(m):
    """A quieter gabled hall behind the entrance roof. Its form is estimated."""
    m.box(0, 0, 0, 9.7, 3.8, 3.7, PLASTER, top="b8ab9b")
    m.box(0, 6.75, 0, 9.9, 10.1, 4.0, PLASTER, top=False)
    y0, y1, yr = 1.4, 12.05, 6.72
    n = 3 if m.detail else 2
    def z(y):
        return 4.05 + 2.0 * (1 - abs(y - yr) / (yr - y0)) ** 1.2 if y0 < y < y1 else 4.05
    for a0, a1 in ((y0, yr), (yr, y1)):
        ys = [a0 + (a1 - a0) * i / n for i in range(n + 1)]
        for a, b in zip(ys, ys[1:]):
            m.quad((-5.15, a, z(a)), (5.15, a, z(a)), (5.15, b, z(b)), (-5.15, b, z(b)), TILE)
            for s in (-1, 1):
                p = [(s * 5.0, a, 3.9), (s * 5.0, b, 3.9), (s * 5.0, b, z(b)), (s * 5.0, a, z(a))]
                m.quad(*(p if s > 0 else p[::-1]), CREAM)
            if m.detail:
                for i in range(28):
                    x = -5 + 10 * (i + .5) / 28
                    m.beam((x, a, z(a) + .03), (x, b, z(b) + .03), .075, RIB, 3)
    for y in (y0, y1):
        m.box(0, y, 3.84, 10.3, .1, .22, RED)
    xs = [-5.2, -3.4, 0, 3.4, 5.2]
    for a, b in zip(xs, xs[1:]):
        m.beam((a, yr, 6.1 + .2 * (abs(a) / 5.2) ** 3), (b, yr, 6.1 + .2 * (abs(b) / 5.2) ** 3), .2, MAROON, 4)
    for x in (-3.2, 0, 3.2):
        m.box(x, 11.83, 1.1 if x else .1, 1.4, .08, 1.5 if x else 2.4, RED)
        m.box(x, 11.89, 1.2 if x else .2, 1.16, .05, 1.3 if x else 2.2, glass("35302e"))


def forecourt(m):
    m.box(0, -13.75, 0, 26, 3.3, .05, pavers("c1b3a2"), bottom=False)
    y = -15.15
    for s in (-1, 1):
        m.box(s * 3.0, y, 0, .4, .4, 2.35, "c9c5ba")
        for z in (.35, 1.75):
            m.box(s * 8.0, y, z, 9.4, .06, .07, "c1973a")
        n = 40 if m.detail else 12
        for i in range(n):
            m.box(s * (3.35 + 9.3 * i / (n - 1)), y, .1, .06 if m.detail else .1, .05, 1.95, "d0a640")
        # Two poles with plain flags, no emblems.
        m.column(s * 3.6, -14.6, .05, .045, 6.5, "d8dadb", 6)
        m.quad((s * 3.6, -14.6, 5.9), (s * 3.6 + .95, -14.5, 5.75), (s * 3.6 + .95, -14.5, 6.05), (s * 3.6, -14.6, 6.2), "f2efe9")
        m.quad((s * 3.6, -14.6, 6.2), (s * 3.6 + .95, -14.5, 6.05), (s * 3.6 + .95, -14.5, 6.35), (s * 3.6, -14.6, 6.5), "c8343a")
        for lo, tint in ((5.9, "f2efe9"), (6.2, "c8343a")):
            m.quad((s * 3.6 + .95, -14.5, lo - .15), (s * 3.6, -14.6, lo), (s * 3.6, -14.6, lo + .3),
                   (s * 3.6 + .95, -14.5, lo + .15), tint)
        if m.detail:
            for x in (2.45, 5.0):
                m.column(s * x, -13.35, .05, .2, .42, "8d4a35", 8, upper=.27)
                m.dome(s * x, -13.35, .42, .36, .75, "557a41", 8, 3)
    # Thin paved strip around the halls, within the lot.
    m.box(0, .45, 0, 25.6, 25.1, .04, "b7b0a5", bottom=False)


def build(m):
    entrance_hall(m)
    entrance_roof(m)
    rear_hall(m)
    for s in (-1, 1):
        side_hall(m, s)
    forecourt(m)
