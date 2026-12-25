"""Needham Town Common after its 2022 to 2023 renovation.

The origin is near the middle of the Great Lawn. Town Hall is on the positive
Y side and Great Plain Avenue on the negative. The plan follows the 2025 state
orthophoto. The front walls, flagpole and Blue Tree follow the 2021 lidar.
"""
from math import cos, hypot, pi, sin, tau

from art import circle, lit, metal, pavers, rectangle, warm
from details import bench, flag, lamp, shrub

WEST, EAST = (-14.9, -1.5), (18.4, -2.5)          # centers of the two shade structures
SHELTER = (-22.7, 0.8)
SPAN, DEPTH, HIGH = 9.1, 4.1, 3.6

PLACE = dict(
    name="Needham Town Common",
    at=[-71.23648297, 42.28063788],
    group="park",
    view=[0, -2, 2, 18.9, 56, -18],
    detail=70,
    replace=[rectangle(*WEST, DEPTH, SPAN), rectangle(*EAST, DEPTH, SPAN),
             rectangle(*SHELTER, 1.6, 3.8)],
    lot=dict(ground=[(-21.4, 24), (-18, 25.7), (-13, 27.6), (-8, 28.5), (-3, 28.8), (2, 28.8), (7, 28.6), (12, 28), (17, 27),
     (22, 25.6), (24.5, 24.4), (24.6, -23.2), (23, -23.6), (20.9, -25.2), (19, -27.2), (16.6, -28.9),
     (7.3, -29.1), (-10.3, -29.3), (-18, -29.5), (-21.3, -26.8), (-22.9, -24.9), (-25.3, -22.6),
     (-26.2, -22.4), (-25.6, -13.6), (-24.7, -4.6), (-23.6, 5.4), (-22.5, 14.4)],
             surface="plaza"),
)

PAVE = pavers("b3b1ad")
BRICK = pavers("b98472")
WALL = "a4604c"
CAP = "ece7dc"
EDGE = "77777a"
GRASS = "8fbf66"
MULCH = "86654f"
STEEL = "b9b8b2"
IRON = "2e3336"
RED = "c93a36"

LAWNS = [
    # The Great Lawn, with the terrace cut into its north end.
    [(-9.4, 11.1), (-8, 11.5), (-6, 10.9), (-4.2, 9.8), (-3.2, 7.9), (-1.9, 6.2), (0.5, 5.4), (3, 5.5),
     (4.6, 6.8), (5.9, 8.6), (7.4, 9.6), (10, 10.6), (11, 10.4), (11.8, 8.4), (12.6, 4.9), (12.9, 0.4),
     (12.4, -5.6), (11, -10.9), (9.1, -15.6), (6, -20.1), (3, -22.1), (0, -22.7), (-3, -22.3), (-5.8, -20.5),
     (-8.8, -16.6), (-10.5, -12.1), (-11.5, -6.6), (-11.8, -1.6), (-11.5, 3.4), (-10.7, 7.4)],
    # A crescent between the terrace and the seat wall.
    [(-7.1, 14.1), (-6.5, 15.4), (-5, 17), (-3, 18.1), (-0.8, 18.6), (2, 18.6), (5, 18.2), (7.5, 17),
     (9, 15.3), (9.3, 13.9), (8.4, 13.1), (6.4, 12.6), (5.3, 12.8), (4.7, 13.8), (3.2, 14.9), (1, 15.3),
     (-1, 14.8), (-2.9, 13.4), (-3.9, 12.7), (-5.6, 13)],
    # Two lawns facing Town Hall.
    [(-18.3, 23.8), (-15.2, 24.9), (-13, 25.9), (-8, 27), (-1.6, 27.5), (-1.6, 22.6), (-5.4, 19.8),
     (-7, 20.6), (-8.2, 19.4), (-9, 17.4), (-10, 15.9), (-11.5, 16.2), (-13.2, 17.6), (-15.6, 20.5)],
    [(4.6, 27.4), (7, 27.4), (12, 27), (17.5, 25.7), (21.4, 24.3), (19.8, 21.1), (17, 17.9), (14.5, 15.6),
     (12.7, 14.8), (11.3, 15.8), (10.7, 17.2), (8, 20.2), (4.6, 22.7)],
    # The planted sides.
    [(-22, 20.7), (-20.3, 21.1), (-18.5, 19.6), (-16, 16.2), (-14, 14.6), (-12.4, 14.1), (-11.5, 12.6),
     (-11.7, 10.9), (-12.9, 8.4), (-13.6, 7), (-14, 3.4), (-17.9, 3.4), (-18.3, -5.6), (-18.9, -8.6),
     (-17.6, -10.8), (-13.7, -10.7), (-13.7, -12.6), (-14.3, -15.1), (-15.8, -16.7), (-18, -15.1),
     (-20.7, -17.8), (-19.4, -19.8), (-20, -21.2), (-22.9, -24), (-25.2, -21.9), (-25.9, -21.5),
     (-25.2, -11.6), (-24.3, -1.6), (-23.2, 7.4), (-22.5, 14.4)],
    [(24.5, 21.8), (23.2, 21.9), (22.1, 19.7), (19.5, 16.6), (16.9, 14.8), (14.4, 13.1), (13.2, 12.1),
     (13.4, 10.4), (14.2, 7.9), (14.8, 5.2), (15.6, 2), (20.6, 2), (20.6, -7), (15.5, -7), (14.4, -8.8),
     (13.3, -11.6), (13, -13.6), (13.6, -15.6), (15.3, -17.6), (17.7, -16.2), (20, -19), (17.9, -21.3),
     (20.3, -24.4), (22.6, -23.2), (24.5, -23)],
    # The corner lawns behind the front walls.
    [(-13, -18), (-11.5, -17.9), (-9.6, -20.3), (-7.5, -23.1), (-6.9, -25.2), (-9, -26.6), (-12.3, -28.6),
     (-18, -28.6), (-20.2, -26.2), (-18.5, -23.8), (-16, -21.6)],
    [(11.3, -18.1), (12.6, -19.9), (14.4, -22.1), (16.5, -24.4), (18.4, -26), (16.3, -28), (10, -28.2),
     (7.5, -27.5), (5.3, -26.2), (6, -24.6), (8, -22.1), (9.8, -19.6)],
]
BEDS = [
    [(-18, 23.8), (-15.3, 24.7), (-15.1, 22.8), (-16.2, 21.2)],
    [(-4.9, 27.1), (-1.8, 27.3), (-1.8, 24.5), (-3, 24.5), (-4.3, 25.5)],
    [(4.8, 27.2), (8.8, 27.1), (7, 25.2), (4.8, 23.4)],
    [(17.6, 25.5), (21.1, 24.2), (20.4, 22.2), (19.3, 21.2), (18, 23.4)],
    [(-21.8, 20.5), (-20.3, 20.9), (-19, 20.3), (-18.8, 19.5), (-21.8, 18.8)],
    [(24.3, 21.6), (23.3, 21.7), (22.4, 19.8), (22.7, 19.2), (24.3, 18.8)],
    [(-13.9, 6.8), (-17.5, 6.4), (-17.9, 3.6), (-14.2, 3.6)],
    [(-18.5, -2.6), (-20, -5.6), (-22, -7), (-20.8, -10.6), (-19, -15.1), (-18, -15.3), (-15.8, -16.5),
     (-14.5, -15), (-13.9, -12.6), (-13.9, -10.9), (-17.4, -11), (-19.1, -8.6), (-18.5, -5.6)],
    [(-25.4, -18.6), (-23, -18.7), (-20.7, -18.1), (-19.6, -19.8), (-20.2, -21.2), (-22.9, -23.8),
     (-25.2, -21.7)],
    [(-19.9, -26), (-18.5, -24), (-15.2, -23), (-14.8, -25.6), (-14.9, -28.4), (-18, -28.4)],
    [(15.4, 6), (20, 5.4), (22, 4.4), (21.8, 2.8), (20.5, 2.1), (16.6, 2.1), (15.6, 4.1)],
    [(15.6, -7.2), (19.7, -7.2), (18.8, -8.4), (17, -9.1), (15.5, -8.7)],
    [(20, -19.4), (22, -20.4), (24.3, -20.3), (24.3, -22.9), (22.6, -23), (20.6, -24.1), (18.1, -21.3)],
    [(14.5, -22.4), (16.4, -24.6), (18.1, -25.9), (16.2, -27.8), (12.5, -27.9), (12.4, -26.1), (13.2, -23.9)],
]
# x, y, height and habit. Positions from the orthophoto. Species are not known tree by tree.
TREES = [
    (-6.5, 23.6, 5.6, "hornbeam"), (9.4, 24.3, 5.6, "hornbeam"),
    (-11.1, 22.8, 3.0, "cypress"), (14.1, 22.7, 3.0, "cypress"),
    (-19.8, 14.7, 4.6, "crabapple"), (-16.9, 10.4, 6.2, "maple"), (-19.4, 5.8, 4.2, "crabapple"),
    (-20.6, -0.4, 5.0, "maple"), (-21.5, -13.2, 5.2, "elm"), (-15.6, -13.6, 5.0, "maple"),
    (-12.9, -21.2, 5.8, "elm"), (-9.2, -24.7, 5.8, "elm"),
    (22.5, 13.8, 4.6, "crabapple"), (17.8, 9.4, 6.2, "maple"), (22, -1.8, 4.6, "crabapple"),
    (21.6, -8.6, 4.6, "crabapple"), (17, -11.6, 5.8, "elm"), (22.2, -15.5, 5.2, "elm"),
    (11.1, -22.3, 5.8, "elm"), (7.8, -25.8, 5.8, "elm"),
]
BLUE = (0.8, -12.5)
TERRACE = (1, 10.4)
PEACE = (-16.2, -8)
POLE = (-1.45, -27.3)
LAMPS = [(-6.8, 26.5), (9.7, 26.9), (-22.7, 6.4), (-24, -5.2), (-24.8, -17.1), (23.8, 6.9), (23.8, -5.3),
     (23.8, -18.4)]


def ribbon(m, path, z, h, width, tint, cap):
    """A low wall along a line of points, with a projecting stone cap."""
    for (a, b), (c, d) in zip(path, path[1:]):
        n = hypot(c - a, d - b)
        u, v = (d - b) / n, (a - c) / n
        for w, lo, hi, color in ((width, z, z + h - .13, tint), (width + .14, z + h - .13, z + h, cap)):
            r = [(a - u * w / 2, b - v * w / 2), (a + u * w / 2, b + v * w / 2),
                 (c + u * w / 2, d + v * w / 2), (c - u * w / 2, d - v * w / 2)]
            m.prism(r, lo, hi, color)


def arc(x, y, r, a, b, n):
    return [(x + r * cos(a + (b - a) * i / n), y + r * sin(a + (b - a) * i / n)) for i in range(n + 1)]


def ground(m):
    m.cap(PLACE["lot"]["ground"], .145, PAVE)
    # Brick underfoot: the walk along the drive, the central approach and the terrace.
    walk = [(-21.4, 24), (-18, 25.7), (-13, 27.6), (-8, 28.5), (-3, 28.8), (2, 28.8), (7, 28.6), (12, 28), (17, 27),
     (22, 25.6), (24.5, 24.4)]
    inner = [(24.5, 21.6), (21.5, 23.8), (17, 25.4), (12, 26.5), (7, 27), (2, 27.1), (-3, 27), (-8, 26.5),
     (-13, 25.4), (-18.4, 23.4), (-21.4, 20.6)]
    m.cap(walk[::-1] + inner[::-1], .175, BRICK)
    m.cap([(-0.1, 20.4), (3, 20.4), (3, 27), (-0.1, 27)], .175, BRICK)
    x, y = TERRACE
    m.cap(circle(x, y, 2.9, 24 if m.detail else 12), .175, BRICK)
    # The brick band behind the memorial.
    m.cap([(-12.4, -29.2), (-10.3, -29.3), (7.3, -29.1), (9.9, -29), (6.8, -27.3), (3, -26.3), (-1.5, -25.9),
     (-6, -26.3), (-9.5, -27.6)], .175, BRICK)
    for lawn in LAWNS:
        m.prism(lawn, .05, .21, EDGE, GRASS)
    for bed in BEDS:
        m.prism(bed, .15, .27, MULCH)
    # The play surface keeps its place without the sculpture that stands on it.
    m.prism(circle(*PEACE, 2.7, 20 if m.detail else 10), .15, .3, "9c7a5c", "a98763")
    for x, y in ((-18, -17.2), (17.9, -18.4)):
        m.cap(rectangle(x, y, 3.3, 3.3, pi / 4), .24, PAVE)


def planting(m):
    for x, y, h, kind in TREES:
        m.tree(x, y, .17, h, kind)
        if m.detail:
            m.cap(circle(x, y, .85, 10), .24, MULCH)
    x, y = BLUE
    m.cap(circle(x, y, 2.3, 16 if m.detail else 8), .24, MULCH)
    m.tree(x, y, .17, 9.6, "oak")
    greens = ("5f8f4c", "78a04f", "4f7d4a", "a9a65a")
    for k, bed in enumerate(BEDS):
        cx, cy = sum(p[0] for p in bed) / len(bed), sum(p[1] for p in bed) / len(bed)
        for i, (x, y) in enumerate(bed):
            if m.detail or i % 3 == 0:
                shrub(m, x + (cx - x) * .3, y + (cy - y) * .3, .27, .38 + .08 * ((i + k) % 3),
                      greens[(i + k) % 4], 7 if m.detail else 5)


def shade(m, x, y, side):
    """Steel shade structure. Its open long side faces the lawn."""
    for a in (-1, 1):
        for b in (-1, 1):
            m.box(x + a * 1.55, y + b * 3.9, .05, .2, .2, HIGH - .3, STEEL)
        m.box(x + a * 1.55, y, HIGH - .3, .16, SPAN - .1, .26, STEEL)
    n = 23 if m.detail else 8
    for i in range(n):
        m.box(x, y - SPAN / 2 + SPAN * (i + .5) / n, HIGH - .04, DEPTH, .13 if m.detail else .4, .12, STEEL,
              bottom=m.detail)
    m.light(x, y, HIGH - .5, 6.5, "ffd29a")
    if not m.detail:
        return
    # A hanging bench swing on the outer side, and a picnic table.
    u = x + side * 1.45
    m.box(u, y + 1.6, .52, .5, 1.6, .07, "8a5f47")
    m.box(u + side * .24, y + 1.6, .6, .07, 1.6, .46, "8a5f47")
    for b in (.85, 2.35):
        m.beam((u, y + b, .6), (u, y + b, HIGH - .3), .02, IRON, 3)
    table(m, x - side * .1, y - 1.7, pi / 2, "9a5b45")


def table(m, x, y, a, tint):
    def at(u, v):
        return x + u * cos(a) - v * sin(a), y + u * sin(a) + v * cos(a)
    m.box(*at(0, 0), .8, 1.9, .8, .07, tint, a)
    for v in (-.72, .72):
        m.box(*at(0, v), .5, 1.9, .28, .06, tint, a)
    for u in (-.6, .6):
        m.box(*at(u, 0), .14, .09, 1.45, .4, tint, a)
        m.box(*at(u, 0), .5, .09, .5, .32, tint, a)


def chair(m, x, y, a):
    """A low, red lawn chair, facing the angle a."""
    def at(u):
        return x + u * cos(a), y + u * sin(a)
    m.box(*at(0), .13, .6, .62, .26, RED, a)
    m.box(*at(-.32), .3, .1, .62, .72, RED, a)
    for s in (-.34, .34):
        m.box(x - s * sin(a), y + s * cos(a), .39, .62, .12, .16, RED, a)


def seating(m):
    # Brick seat wall with a pier at each end, at the head of the central walk.
    x, y = (1.45, 9.8)
    ribbon(m, arc(x, y, 9.75, pi / 2 + .22, pi / 2 - .22, 6 if m.detail else 3), .05, .55, .45, WALL, CAP)
    for s in (-1, 1):
        a = pi / 2 - s * .29
        m.box(x + 9.75 * cos(a), y + 9.75 * sin(a), .05, 1.25, 1.1, .95, WALL, a - pi / 2)
        m.box(x + 9.75 * cos(a), y + 9.75 * sin(a), 1.0, 1.4, 1.25, .13, CAP, a - pi / 2)
    for (x, y), a in (((-18, -17.2), pi / 4), ((17.9, -18.4), -pi / 4)):
        if m.detail:
            table(m, x, y, a, RED)
        else:
            m.box(x, y, .5, 1.9, 1.7, .3, RED, a)
    if not m.detail:
        return
    for x, y, a in ((-8.4, 18.8, pi * .28), (10.7, 18.6, -pi * .28),
                    (-9.2, -21.2, -pi * .3 + pi), (8.3, -21.9, pi * .28 + pi),
                    (-13.4, 5.1, pi / 2), (15.3, 4.4, -pi / 2)):
        bench(m, x, y, .1, 1.9, a)
    for cx, cy, a in ((-10, 16.4, pi * .7), (-8.2, 6.8, pi * .75), (12.6, 16.4, pi * .55),
                      (11.7, 5.4, pi * .8), (1, 8.8, -pi / 2)):
        for i in (-1, 0, 1):
            t = a + i * .62
            chair(m, cx + 1.35 * cos(t), cy + 1.35 * sin(t), t + pi)


def front(m):
    """Brick walls, gateways and the memorial on Great Plain Avenue."""
    for path in ([(-26.6, -22.4), (-25.4, -22.7), (-23.6, -24.8)], [(-21.2, -26.9), (-18.4, -29.3), (-15.3, -29.5)],
                 [(12.7, -28.9), (16.4, -28.7), (18.6, -27)], [(20.9, -25.1), (22.8, -23.9), (24.7, -23.8)]):
        ribbon(m, path, 0, .95, .42, WALL, CAP)
    for (x, y), a in (((-22.4, -25.9), -pi / 4), ((19.75, -26.1), pi / 4)):
        m.cap(circle(x, y, 1.15, 16 if m.detail else 8), .175, BRICK)
        # A slim metal arch between two piers.
        for s in (-1, 1):
            m.box(x + s * 1.2 * cos(a), y + s * 1.2 * sin(a), 0, .5, .5, 1.15, WALL, a)
            m.box(x + s * 1.2 * cos(a), y + s * 1.2 * sin(a), 1.15, .62, .62, .13, CAP, a)
        n = 10 if m.detail else 5
        p = [(x - 1.05 * cos(pi * i / n) * cos(a), y - 1.05 * cos(pi * i / n) * sin(a), 1.9 + 1.05 * sin(pi * i / n))
             for i in range(n + 1)]
        p = [(*p[0][:2], 1.28)] + p + [(*p[-1][:2], 1.28)]
        for q, r in zip(p, p[1:]):
            m.beam(q, r, .06, IRON, 4)
    # A shallow curved wall steps up behind the flagpole.
    x, y = POLE
    curve = [(x - 9 + 18 * i / 12, y + .75 - 2.1 * ((i - 6) / 6) ** 2) for i in range(13)]
    m.cap([(x - 8.7, y - 1.35)] + [(a, b - .1) for a, b in curve[1:-1]] + [(x + 8.7, y - 1.35)], .18, "dedad0")
    ribbon(m, curve[::1 if m.detail else 2], 0, .5, .4, CAP, CAP)
    ribbon(m, curve[5:8], 0, 1.35, .55, CAP, CAP)
    for s in (-1, 1):
        ring = [(x + s * 3.8, y - 1.15), (x + s * 6.4, y - 1.15), (x + s * 5.9, y - .75), (x + s * 3.8, y - .2)]
        m.prism(ring if s > 0 else ring[::-1], .15, .5, "6f9a50")
    flag(m, x, y, .1, 16.8, .85)
    m.light(x, y - .6, 1.6, 4.5, "ffe2b4")


def shelter(m):
    """The bus shelter that backs onto the west lawn."""
    x, y = SHELTER
    for a in (-.65, .65):
        for b in (-1.6, 1.6):
            m.box(x + a, y + b, .05, .1, .1, 2.35, IRON)
    m.box(x, y, 2.4, 1.6, 3.8, .16, "e6e8e6")
    if m.detail:
        m.box(x, y, 2.56, 1.1, 3.4, .14, "eef0ee")
        m.box(x + .45, y, .5, .35, 2.6, .07, "9aa0a2")
    m.light(x, y, 2.2, 3.2, "fff0cf")


def lights(m):
    for x, y in LAMPS:
        if m.detail:
            lamp(m, x, y, .13, 4.2, IRON)
        else:
            m.column(x, y, .13, .08, 3.9, IRON, 4)
            m.light(x, y, 4.1, 8, "ffcb8a", True)
    x, y = TERRACE
    m.light(x, y, 3.2, 7.5, "ffcf91")
    # Small lights set in the paving around the Great Lawn.
    lawn = LAWNS[0]
    for i in range(1, len(lawn), 2):
        a, b = lawn[i]
        if m.detail:
            m.column(a * 1.02, b * 1.01, .15, .09, .05, warm("d8d2c0"), 6)
        m.light(a * 1.02, b * 1.01, .3, 1.5, "ffd79c", True)


def build(m):
    ground(m)
    planting(m)
    shade(m, *WEST, -1)
    shade(m, *EAST, 1)
    seating(m)
    front(m)
    shelter(m)
    lights(m)
