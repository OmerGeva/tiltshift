"""Headhouse Square Shambles: the brick market shed and its 1804 head house.

+Y runs up 2nd Street, from Lombard Street to the head house at Pine Street.
Roof planes, extents and heights follow the federal lidar.
"""
from math import cos, pi, sin, tau

from art import (ashlar, brass, brick, circle, glass, lit, metal, pavers,
                 rectangle, setts, shingle, standing_seam, warm)

PLACE = dict(
    name="Headhouse Square Shambles",
    at=[-75.1453503, 39.94262932],
    angle=-9.62,
    group="attraction",
    view=[0, 12, 4, 19.4, 60, 146],
    anchor=[0, 37.8, 24],
    detail=60,
    replace=[[-4.1, -42.1, 4.1, 33.5], [-4.6, 33.5, 4.6, 42.4]],
    lot=dict(ground=[-8, -45.6, 8, 45.6], surface="plaza"),
)

BRICK = brick("a25340")
SHADE = brick("81402f")
PIER = brick("a85b45")
PLINTH = brick("965040")
TRIM = "f1ede3"
WHITE = "ece8de"
PLASTER = "e9e2d1"
MARBLE = ashlar("d8d4c9")
SLATE = shingle("656a70")
COPPER = standing_seam("6fae98")
PATINA = "6fa48f"
SHUTTER = "343d41"
DOOR = "2b302e"
IRON = metal("24282a")
GOLD = brass("d6a63f")
PANE = glass("4a5a64")
LAMP = warm("4a5a64")            # the same glass by day, lit at night
LANTERN = lit("ffcf87")

# Shed
EAVE, SOUTH, NORTH = 4.1, -42.1, 33.5
RIDGE, EDGE = 6.3, 3.36          # roof top at the ridge and at the eave
INNER, OUTER = 2.62, 3.58        # piers, across the aisle
SPRING, CROWN = 3.12, 4.05
PIERS = [SOUTH + .72 + i * 2.385 for i in range(32)]
# Head house
HALF, BACK, FRONT = 4.57, 33.5, 42.4
BELT, CORNICE, WALL, TOP = 4.55, 8.0, 8.66, 12.15
LIP, SLOPE = 5.2, .72            # eave overhang and roof slope
ARCH, ASPRING, ACROWN = 1.5, 2.95, 4.1
CUPOLA = 37.8


def ellipse(half, spring, crown, n):
    """From the east springing over to the west one."""
    return [(half * cos(pi * i / n), spring + (crown - spring) * sin(pi * i / n)) for i in range(n + 1)]


def across(m, y, side, points, tint):
    """A face in a cross plane. Points run counterclockwise seen from the south."""
    p = [(x, y, z) for x, z in points]
    m.quad(*(p if side < 0 else p[::-1]), tint)


def vault(m, half, spring, crown, a, b, n, tint):
    arc = ellipse(half, spring, crown, n)
    for (x, z), (u, w) in zip(arc, arc[1:]):
        m.quad((x, a, z), (x, b, z), (u, b, w), (u, a, w), tint)


def shed(m):
    rise = (RIDGE - EDGE) / EAVE
    for s in (-1, 1):
        p = [(s * EAVE, SOUTH, EDGE), (s * EAVE, NORTH, EDGE), (0, NORTH, RIDGE), (0, SOUTH, RIDGE)]
        m.quad(*(p if s > 0 else p[::-1]), SLATE)
        # White fascia, soffit and the beam that rests on the piers.
        x = s * EAVE
        p = [(x, SOUTH, SPRING + .02), (x, NORTH, SPRING + .02), (x, NORTH, EDGE), (x, SOUTH, EDGE)]
        m.quad(*(p if s > 0 else p[::-1]), TRIM)
        a, b = sorted((s * INNER, s * EAVE))
        m.quad((a, SOUTH, SPRING), (a, NORTH, SPRING), (b, NORTH, SPRING), (b, SOUTH, SPRING), PLASTER)
        for i, y in enumerate(PIERS):
            c = s * (INNER + OUTER) / 2
            m.box(c, y, .85, OUTER - INNER, .62, SPRING - .85, PIER, top=False, bottom=False)
            if m.detail:
                m.box(c, y, .1, OUTER - INNER + .16, .78, .75, PLINTH, bottom=False)
                m.box(c, y, SPRING - .1, OUTER - INNER + .1, .72, .09, TRIM, top=False)
            else:
                m.box(c, y, .1, OUTER - INNER + .16, .78, .75, PLINTH, top=False, bottom=False)
        if m.detail:
            m.beam((s * (EAVE + .05), SOUTH, EDGE - .03), (s * (EAVE + .05), NORTH, EDGE - .03), .06, TRIM, 5)
    n = 14 if m.detail else 6
    vault(m, INNER, SPRING, CROWN, SOUTH, NORTH, n, PLASTER)
    # South gable: plain white boards over one broad arch.
    arc = ellipse(INNER, SPRING, CROWN, n)
    top = lambda x: RIDGE - rise * abs(x)
    y = SOUTH
    for s in (-1, 1):
        p = [(s * EAVE, SPRING), (s * INNER, SPRING), (s * INNER, top(INNER)), (s * EAVE, EDGE)]
        across(m, y, -1, p if s < 0 else p[::-1], WHITE)
    for (x, z), (u, w) in zip(arc, arc[1:]):
        across(m, y, -1, [(u, w), (x, z), (x, top(x)), (u, top(u))], WHITE)
    for s in (-1, 1):
        m.beam((s * EAVE, y - .03, EDGE - .06), (0, y - .03, RIDGE - .06), .09, TRIM, 5 if m.detail else 3)
    m.beam((0, SOUTH, RIDGE + .01), (0, NORTH, RIDGE + .01), .07, metal("7c8284"), 4)
    for i in range(8):
        y = SOUTH + 5 + i * 9.4
        lantern(m, 0, y, 3.25, CROWN)
        m.light(0, y, 1.5, 3.7, "ffc27a")      # kept below the roof


def lantern(m, x, y, z, hang):
    m.column(x, y, z, .12, .34, LANTERN, 6, .19)
    m.column(x, y, z + .34, .23, .14, IRON, 6, .05)
    m.beam((x, y, z + .46), (x, y, hang), .02, IRON, 3)


def arched_wall(m, y, side):
    """Ground floor with the open passage, below the marble belt."""
    n = 12 if m.detail else 6
    for a, b in ((-HALF, -ARCH), (ARCH, HALF)):
        across(m, y, side, [(a, 0), (b, 0), (b, BELT), (a, BELT)], BRICK)
    arc = ellipse(ARCH, ASPRING, ACROWN, n)
    for (x, z), (u, w) in zip(arc, arc[1:]):
        across(m, y, side, [(u, w), (x, z), (x, BELT), (u, BELT)], BRICK)
    across(m, y, side, [(-HALF, BELT), (HALF, BELT), (HALF, WALL), (-HALF, WALL)], BRICK)


def sash(m, w, s, z=5.35, width=1.22, h=2.05, lit=False):
    w.panel(s, z - .07, width + .24, h + .14, TRIM, .05)
    w.panel(s, z, width, h, LAMP if lit else PANE, .08)
    w.box(s, z - .19, width + .5, .24, .12, MARBLE)
    # Flat splayed lintel with a raised key.
    a, b = width / 2 + .12, width / 2 + .3
    m.quad(w.pt(s - a, z + h + .07, .05), w.pt(s + a, z + h + .07, .05),
           w.pt(s + b, z + h + .39, .05), w.pt(s - b, z + h + .39, .05), MARBLE)
    if m.detail:
        w.box(s, z + h + .07, .26, .16, .42, MARBLE)
        w.panel(s, z + h / 2 - .035, width, .07, TRIM, .11)
        for i in range(1, 4):
            w.panel(s - width / 2 + width * i / 4, z, .032, h, TRIM, .10)
        for i in (1, 2, 3, 5, 6, 7):
            w.panel(s, z + h * i / 8 - .016, width, .032, TRIM, .105)
    for d in (-1, 1):
        c = s + d * (width / 2 + .4)
        w.box(c, z - .06, .54, .1, h + .12, SHUTTER, out=.06)
        if m.detail:
            for k in range(14):
                if k != 6:
                    w.panel(c, z + .06 + k * .14, .42, .045, "59646a", .125)


def dial(m, w, s, z, r=.62):
    n = 20 if m.detail else 10
    for rad, tint, out in ((r + .1, TRIM, .06), (r, "34474c", .1)):
        for i in range(n):
            a, b = tau * i / n, tau * (i + 1) / n
            m.tri(w.pt(s, z, out), w.pt(s + rad * cos(a), z + rad * sin(a), out),
                  w.pt(s + rad * cos(b), z + rad * sin(b), out), tint)
    if m.detail:
        for i in range(12):
            a = tau * i / 12
            m.beam(w.pt(s + .7 * r * sin(a), z + .7 * r * cos(a), .12),
                   w.pt(s + .92 * r * sin(a), z + .92 * r * cos(a), .12), .02, GOLD, 4)
    for a, k in ((tau * 10.15 / 12, .48), (tau * 9 / 60, .78)):
        m.beam(w.pt(s, z, .14), w.pt(s + k * r * sin(a), z + k * r * cos(a), .14), .022, GOLD, 4)


def front(m, w):
    """Engine doors, fanlights and the marble trim of the passage arch."""
    n = 10 if m.detail else 5
    for d in (-1, 1):
        s = HALF + d * 2.98
        w.panel(s, .04, 2.14, 2.62, TRIM, .06)
        w.box(s, 2.62, 2.3, .22, .12, TRIM)
        w.panel(s, .05, 1.9, 2.45, DOOR, .1)
        if m.detail:
            w.panel(s, .05, .03, 2.45, "111412", .13)
            for e in (-.72, -.24, .24, .72):
                for z, h in ((.2, .95), (1.3, .7), (2.12, .26)):
                    w.panel(s + e, z, .34, h, "434b47", .125)
        fan(m, w, s, 3.18, .7, TRIM, .05, n)
        fan(m, w, s, 3.26, .54, PANE, .09, n)
        if m.detail:
            for i in range(1, 6):
                a = pi * i / 6
                m.beam(w.pt(s + .18 * cos(a), 3.26 + .18 * sin(a), .1),
                       w.pt(s + .54 * cos(a), 3.26 + .54 * sin(a), .1), .018, TRIM, 4)
        w.box(HALF + d * (ARCH + .24), ASPRING - .2, .56, .2, .22, MARBLE)
    if m.detail:
        # Soldier course around the arch.
        inner = ellipse(ARCH, ASPRING, ACROWN, 12)
        outer = ellipse(ARCH + .38, ASPRING, ACROWN + .32, 12)
        for i in range(12):
            q = [inner[i], outer[i], outer[i + 1], inner[i + 1]]
            m.quad(*[w.pt(HALF - x, z, .03) for x, z in q][::-1], brick("b8684e"))
        w.panel(HALF + 2.98, 2.82, .42, .3, "4b3d33", .05)      # blank plaque
    w.box(HALF, ACROWN - .06, .32, .22, BELT - ACROWN + .08, MARBLE)


def fan(m, w, s, z, r, tint, out, n):
    for i in range(n):
        a, b = pi * i / n, pi * (i + 1) / n
        m.tri(w.pt(s, z, out), w.pt(s + r * cos(a), z + r * sin(a), out),
              w.pt(s + r * cos(b), z + r * sin(b), out), tint)


def house(m):
    arched_wall(m, FRONT, 1)
    arched_wall(m, BACK, -1)
    n = 12 if m.detail else 6
    vault(m, ARCH, ASPRING, ACROWN, BACK, FRONT, n, PLASTER)
    for s in (-1, 1):
        x = s * HALF
        p = [(x, BACK, 0), (x, FRONT, 0), (x, FRONT, WALL), (x, BACK, WALL)]
        m.quad(*(p if s > 0 else p[::-1]), BRICK)
        x = s * ARCH
        p = [(x, FRONT, 0), (x, BACK, 0), (x, BACK, ASPRING), (x, FRONT, ASPRING)]
        m.quad(*(p if s > 0 else p[::-1]), SHADE)
    lantern(m, 0, 38, 3.2, ACROWN)
    m.light(0, 38, 1.6, 3.4, "ffc27a")
    # Brick water table, marble belt and white eaves cornice.
    mid, deep = (BACK + FRONT) / 2, FRONT - BACK
    for s in (-1, 1):
        m.box(s * HALF, mid, 0, .16, deep + .14, .62, PLINTH, bottom=False)
        m.box(s * HALF, mid, BELT, .16, deep + .16, .2, MARBLE)
        m.box(s * (HALF + .17), mid, CORNICE, .5, deep + .3, .22, TRIM)
        m.box(s * (HALF + .28), mid, CORNICE + .22, .7, deep + .66, .19, TRIM)
        if m.detail:
            m.beam((s * (LIP + .02), BACK - .35, 8.4), (s * (LIP + .02), FRONT + .35, 8.4), .06, PATINA, 5)
    m.box(0, FRONT, BELT, 2 * HALF, .16, .2, MARBLE)
    walls = {"n": m.wall((HALF, FRONT), (-HALF, FRONT)), "s": m.wall((-HALF, BACK), (HALF, BACK)),
             "e": m.wall((HALF, BACK), (HALF, FRONT)), "w": m.wall((-HALF, FRONT), (-HALF, BACK))}
    front(m, walls["n"])
    # The upper floor is one meeting room. A few of its windows are lit.
    for i, d in enumerate((-3.02, 0, 3.02)):
        sash(m, walls["n"], HALF + d, lit=i != 0)
    for i, d in enumerate((-1.75, 1.75)):
        sash(m, walls["e"], deep / 2 + d, lit=i == 1)
        sash(m, walls["w"], deep / 2 + d, lit=i == 0)
        sash(m, walls["s"], HALF + d * 1.74, lit=False)
    gables(m, walls)
    for s in (-1, 1):
        x = s * 4.25
        m.box(x, CUPOLA, 8.6, .74, .74, 4.12, PIER, bottom=False)
        m.box(x, CUPOLA, 12.68, .86, .86, .17, PLINTH, top="3b3634")
    # Copper roof hatch on the west slope.
    m.prism(rectangle(-.75, CUPOLA + 2.35, .8, .95), 11.2, 11.95, COPPER)


def gables(m, walls):
    south, north = BACK - .35, FRONT + .35
    for s in (-1, 1):
        x = s * LIP
        z = TOP - SLOPE * LIP
        p = [(x, south, z), (x, north, z), (0, north, TOP), (0, south, TOP)]
        m.quad(*(p if s > 0 else p[::-1]), SLATE)
        lo = [(x, south, z - .2), (x, north, z - .2), (0, north, TOP - .2), (0, south, TOP - .2)]
        m.quad(*(lo[::-1] if s > 0 else lo), TRIM)
    m.beam((0, south, TOP + .01), (0, north, TOP + .01), .07, metal("7c8284"), 4)
    for y, side in ((BACK, -1), (FRONT, 1)):
        p = [(-HALF, y, WALL), (HALF, y, WALL), (0, y, TOP - .1)]
        m.tri(*(p if side < 0 else p[::-1]), BRICK)
        # Horizontal cornice with its copper weathering, then the raking cornice.
        m.box(0, y + side * .08, CORNICE, 2 * HALF + .1, .3, .22, TRIM)
        m.box(0, y + side * .17, CORNICE + .22, 2 * LIP, .36, .19, TRIM)
        across(m, y + side * .34, side, [(-LIP, 8.4), (LIP, 8.4), (LIP - .16, 8.5), (-LIP + .16, 8.5)], COPPER)
        q = [(-LIP + .2, y + side * .34, 8.42), (LIP - .2, y + side * .34, 8.42),
             (LIP - .5, y + side * .02, 8.58), (-LIP + .5, y + side * .02, 8.58)]
        m.quad(*(q if side < 0 else q[::-1]), COPPER)
        for s in (-1, 1):
            for depth, out in ((.24, .36), (.46, .2)) if m.detail else ((.42, .36),):
                a, b = (s * LIP, TOP - SLOPE * LIP), (0, TOP)
                p = [(a[0], a[1] - depth), (b[0], b[1] - depth), b, a]
                across(m, y + side * out, side, p if s < 0 else p[::-1], TRIM)
                u = [(a[0], y, a[1] - depth), (a[0], y + side * out, a[1] - depth),
                     (0, y + side * out, TOP - depth), (0, y, TOP - depth)]
                m.quad(*(u if s * side < 0 else u[::-1]), TRIM)
    dial(m, walls["n"], HALF, 10.0)
    dial(m, walls["s"], HALF, 10.0)


def octagon(r):
    return circle(0, CUPOLA, r / cos(pi / 8), 8, pi / 8)


def cupola(m):
    def stage(r, a, b, tint=WHITE, cap=True, bottom=False):
        m.prism(octagon(r), a, b, tint, cap=None if cap else False, bottom=bottom)
    stage(1.78, 9.6, 12.35, cap=False)
    stage(1.92, 12.35, 12.52, TRIM, bottom=True)
    stage(1.62, 12.52, 13.2, cap=False)
    stage(1.78, 13.2, 13.4, TRIM, bottom=True)
    stage(1.46, 13.4, 15.72, cap=False)
    stage(1.58, 15.6, 15.72, TRIM, bottom=True)
    stage(1.52, 15.72, 16.0, cap=False)
    stage(1.68, 16.0, 16.14, TRIM, bottom=True)
    stage(1.84, 16.14, 16.3, TRIM, bottom=True)
    n = 8 if m.detail else 5
    for w in m.walls(octagon(1.46)):
        s = w.length / 2
        w.arch(s, 13.46, .86, 2.06, TRIM, .03, n)
        w.arch(s, 13.46, .7, 1.96, "272c2e", .06, n)
        w.panel(s, 15.02, .8, .07, TRIM, .09)
        if m.detail:
            for i in range(10):
                w.panel(s, 13.54 + i * .145, .66, .04, "5a6365", .08)
            for i in range(1, 6):
                a = pi * i / 6
                m.beam(w.pt(s, 15.08, .07), w.pt(s + .33 * cos(a), 15.08 + .33 * sin(a), .07), .012, "6b7375", 3)
            w.box(s, 15.42, .16, .14, .2, TRIM)
            x, y = w.xy(0, -.02)
            m.column(x, y, 13.4, .13, 2.2, WHITE, 6, cap=False)
    # Ribbed copper dome with eight flat sides.
    steps = 6 if m.detail else 4
    ring = [(1.62 * cos(t) + .1, 16.3 + 1.3 * sin(t)) for t in (pi / 2 * i / steps * .93 for i in range(steps + 1))]
    for (r, a), (q, b) in zip(ring, ring[1:]):
        m.prism(octagon(r), a, b, COPPER, cap=False, roof=octagon(q))
    m.cap(octagon(ring[-1][0]), ring[-1][1], COPPER)
    k = 8 if m.detail else 5
    m.column(0, CUPOLA, 17.5, .16, .72, WHITE, k)
    m.column(0, CUPOLA, 18.2, .3, .12, WHITE, k)
    m.column(0, CUPOLA, 18.32, .24, .62, PATINA, k, .04)
    m.beam((0, CUPOLA, 18.8), (0, CUPOLA, 23.2), .035, IRON, 5 if m.detail else 3)
    m.ellipsoid(0, CUPOLA, 19.64, .24, .24, .24, GOLD, k, 6 if m.detail else 4)
    m.ellipsoid(0, CUPOLA, 22.75, .09, .09, .13, GOLD, 5, 4)
    # Swallowtail vane and arrow, drawn from both sides.
    z = 21.4
    flag = [(-1.25, z - .02), (-1.0, z + .14), (-1.25, z + .32), (-.05, z + .3), (-.05, z)]
    for side in (-1, 1):
        y = CUPOLA + side * .012
        for a, b, c in ((1, 4, 3), (1, 0, 4), (1, 3, 2)):
            p = [(flag[i][0], y, flag[i][1]) for i in (a, b, c)]
            m.tri(*(p if side < 0 else p[::-1]), GOLD)
        p = [(.62, y, z + .02), (.95, y, z + .15), (.62, y, z + .28)]
        m.tri(*(p if side < 0 else p[::-1]), GOLD)
    m.beam((0, CUPOLA, z + .15), (.7, CUPOLA, z + .15), .025, GOLD, 4)


def square(m):
    """The paved island inside the measured curbs: brick walks and cobbled sides."""
    red = "8f4a40"
    walk, stone = pavers("b07a66"), setts("b5ab9b")
    for x, y, w, d, tint in ((0, -44.15, 15.6, 2.5, walk), (0, -4.7, 7.9, 76.4, walk), (0, 39.45, 15.6, 11.9, walk),
                             (-5.875, -4.7, 3.85, 76.4, stone), (5.875, -4.7, 3.85, 76.4, stone)):
        m.box(x, y, 0, w, d, .1, tint, bottom=False)
    for s in (-1, 1):
        x, y = s * 5.6, 44.2
        m.column(x, y, 0, .11, 2.2, red, 6)
        m.column(x, y, 2.2, .05, .95, IRON, 5)
        m.column(x, y, 3.15, .13, .42, LANTERN, 4, .22)
        m.column(x, y, 3.57, .27, .24, IRON, 4, .06)
        m.light(x, y, 3.4, 3.4, "ffcb8a", True)
    for x in (-7.4, -4.4, 0, 4.4, 7.4):
        m.column(x, 45, 0, .1, 1.05, red, 6)
    if m.detail:
        for s in (-1, 1):
            for i in range(28):
                m.column(s * 7.5, -41 + i * 2.6, 0, .1, 1.0, red, 5)
    # Measured trees still standing in the 2025 photo, set in to keep roots on the paving.
    for x, y, h in ((-6.5, -36.5, 11), (-6.5, -25.5, 9), (-6.5, 1.5, 10), (6.5, -19, 7.5), (6.5, -11.5, 9),
                    (6.5, 13.8, 11), (6.5, 29.8, 15)):
        m.tree(x, y, -.05, h, "sycamore")


def build(m):
    shed(m)
    house(m)
    cupola(m)
    square(m)
