"""Congress Hall, Philadelphia. Courthouse of 1789, lengthened in 1793.

The origin is the middle of the main block. Chestnut Street is on the negative
Y side and Sixth Street on the positive X side. Extents, roof planes and
heights follow the federal lidar. Zero is the Chestnut Street sidewalk.
"""
from math import cos, hypot, pi, sin

from art import (ashlar, brass, brick, circle, edges, glass, metal, pavers,
                 shingle, warm, washed)

PLACE = dict(
    name="Congress Hall",
    at=[-75.15064697, 39.94897584],
    angle=170.7,
    group="attraction",
    view=[0, 0, 7.5, 19.4, 60, 208],
    detail=60,
    replace=[[[-7.7, -14.5], [7.7, -14.5], [7.7, 14.25], [4.35, 14.25], [1.6, 17.0],
              [-1.6, 17.0], [-4.35, 14.25], [-7.7, 14.25]]],
    lot=dict(ground=[[-9.4, -17.3], [9.4, -17.3], [9.4, 16.2], [5.6, 16.2], [3.0, 18.7],
                     [-3.0, 18.7], [-5.6, 16.2], [-9.4, 16.2]], surface="plaza"),
)

BRICK = brick("9c4f40")
STACK = brick("8d483b")
STONE = ashlar("cfc8b9")
TRIM = "eee7d5"
WHITE = washed("f1ede2")
SHADOW = "b9b2a2"
WOOD = shingle("77736c")
LEAD = "858c8e"
DOME = "b9bbb6"
IRON = "e4dcc7"
GOLD = brass("ddb045")
PANE = glass("3c4850")
LAMP = warm("3c4850")                # the same glass by day, lit at night
DOOR = "e4d9b8"

HALF = 7.7                        # side walls
FRONT, FORE, BACK = -14.2, -14.5, 14.25
PAV = 3.9                         # half width of the pedimented centre
OVER = .7                         # cornice projection
EAVE, RIDGE = 12.65, 16.95
HIP0, HIP1 = -6.5, 6.7            # ends of the main ridge
E0, E1, EX = FRONT - OVER, BACK + OVER, HALF + OVER
CUPOLA = -4.15

PLAN = [(-HALF, FRONT), (-PAV, FRONT), (-PAV, FORE), (PAV, FORE), (PAV, FRONT), (HALF, FRONT),
        (HALF, BACK), (4.35, BACK), (1.6, 17.0), (-1.6, 17.0), (-4.35, BACK), (-HALF, BACK)]
SIDES = [-11.2, -7.5, -3.9, -.3, 3.3, 7.2, 11.4]
STACKS = [-5.7, 1.4, 9.6]


def grow(ring, d):
    """Offset an outline outward with mitred corners."""
    out = []
    for i, (x, y) in enumerate(ring):
        (a, b), (e, f) = ring[i - 1], ring[(i + 1) % len(ring)]
        l1, l2 = hypot(x - a, y - b), hypot(e - x, f - y)
        n1, n2 = ((y - b) / l1, (a - x) / l1), ((f - y) / l2, (x - e) / l2)
        k = d / (1 + n1[0] * n2[0] + n1[1] * n2[1])
        out.append((x + (n1[0] + n2[0]) * k, y + (n1[1] + n2[1]) * k))
    return out


def course(m, inner, outer, z, top, tint, cap=True):
    """A projecting band around the whole plan, with its ledges."""
    a, b = grow(PLAN, inner), grow(PLAN, outer)
    m.sides(b, z, b, top, tint)
    for (p, q), (r, s) in zip(edges(a), edges(b)):
        if cap:
            m.quad((*r, top), (*s, top), (*q, top), (*p, top), tint)
        if z > 1 and m.detail:
            m.quad((*p, z), (*q, z), (*s, z), (*r, z), SHADOW)


def arched(m, w, s, z=2.5, width=1.45, h=3.45, lit=False, sill=True):
    n = 10 if m.detail else 5
    w.arch(s, z - .06, width + .26, h + .19, TRIM, .05, n)
    w.arch(s, z, width, h, LAMP if lit else PANE, .085, n)
    if not m.detail:
        return
    spring, r = z + h - width / 2, width / 2
    for i in (1, 2, 3):
        w.panel(s - r + width * i / 4, z, .035, spring - z, TRIM, .105)
    for i in range(1, 7):
        w.panel(s, z + (spring - z) * i / 6 - .02, width, .09 if i == 3 else .035, TRIM, .11)
    # Interlaced glazing bars in the head.
    for side in (-1, 1):
        for c, stop in ((-r, .5), (-r / 2, .3)):
            last = None
            for j in range(4):
                a = stop * pi * j / 3
                rad = r if c == -r else r * .75
                p = (s + side * (c + rad * (1 - cos(a)) * .9), spring + rad * sin(a) * .92)
                if last:
                    (x0, z0), (x1, z1) = last, p
                    k = [w.pt(x0 - .017, z0, .1), w.pt(x0 + .017, z0, .1),
                         w.pt(x1 + .017, z1, .1), w.pt(x1 - .017, z1, .1)]
                    m.quad(*k, TRIM)
                last = p
    if sill:
        w.box(s, z - .22, width + .5, .3, .16, STONE)
    w.box(s, z + h + .1, .24, .2, .42, STONE)
    for d in (-1, 1):
        w.panel(s + d * (r + .32), spring - .1, .36, .19, STONE, .04)


def sash(m, w, s, z=8.65, width=1.45, h=2.6, lit=False, sill=True):
    w.panel(s, z - .06, width + .26, h + .19, TRIM, .05)
    w.panel(s, z, width, h, LAMP if lit else PANE, .085)
    if not m.detail:
        return
    for i in range(1, 4):
        w.panel(s - width / 2 + width * i / 4, z, .035, h, TRIM, .105)
    for i in range(1, 6):
        w.panel(s, z + h * i / 6 - .02, width, .09 if i == 3 else .035, TRIM, .11)
    if sill:
        w.box(s, z - .22, width + .5, .3, .16, STONE)
    w.box(s, z + h + .1, .24, .2, .4, STONE)


def doorway(m, w, s, z=.82):
    n = 10 if m.detail else 5
    w.arch(s, z, 2.5, 4.35, STONE, .08, n)
    w.arch(s, z, 1.75, 3.95, SHADOW, .12, n)
    w.arch(s, z + 2.98, 1.6, .9, LAMP, .15, n)
    w.panel(s, z, 1.55, 2.75, DOOR, .15)
    if m.detail:
        w.panel(s, z, .04, 2.75, SHADOW, .17)
        for d in (-.39, .39):
            for low, high in ((.2, .85), (1.0, 1.3), (1.45, 2.2), (2.32, 2.62)):
                w.panel(s + d, z + low, .5, high - low, "d3c8a6", .17)
        for i in range(1, 4):
            a = pi * i / 4
            m.beam(w.pt(s, z + 3.1, .17), w.pt(s + .74 * cos(a), z + 3.1 + .74 * sin(a), .17), .02, TRIM, 3)
        w.box(s, z + 4.25, .34, .4, .62, STONE)
        w.box(s, z + 2.76, 1.7, .4, .2, STONE)
    for d in (-1.06, 1.06):
        w.box(s + d, z + 2.76, .5, .5, .3, STONE)


def steps(m, w, s, rise, count, deep, half):
    for i in range(count):
        d = deep + .28 * i
        w.box(s, 0, 2 * (half + .2 * i), d, rise * (count - i), STONE, out=d / 2)


def body(m):
    m.sides(PLAN, 0, PLAN, 12.3, BRICK)
    course(m, 0, .09, 0, 1.28, STONE)
    course(m, 0, .07, 7.38, 7.68, STONE)
    course(m, 0, .12, 11.72, 12.0, TRIM, cap=False)
    course(m, .1, .36, 12.0, 12.24, TRIM, cap=False)
    course(m, .3, OVER, 12.24, EAVE, TRIM, cap=False)
    if m.detail:
        for a, b in edges(grow(PLAN, .1)):
            w = m.wall(a, b)
            n = round(w.length / .6)
            for i in range(n if w.length > 1 else 0):
                w.box((i + .5) * w.length / n, 12.04, .2, .42, .2, WHITE, out=.24)


def front(m):
    w = m.wall((-HALF, FORE), (HALF, FORE))
    f = m.wall((-HALF, FRONT), (HALF, FRONT))
    for x, wall in ((-5.85, f), (-2.75, w), (2.75, w), (5.85, f)):
        arched(m, wall, HALF + x, lit=x in (-5.85, 2.75))
        sash(m, wall, HALF + x, lit=x == -2.75)
        if m.detail and abs(x) > 4:
            wall.panel(HALF + x, .35, 1.0, .55, "2f3335", .12)
    sash(m, w, HALF, 8.0, h=3.25, sill=False)
    doorway(m, w, HALF)
    steps(m, w, HALF, .164, 5, 1.1, 1.75)
    # Plain disc. The carved arms are left out.
    n = 16 if m.detail else 8
    ring = [w.pt(HALF + .52 * cos(2 * pi * i / n), 6.35 + .52 * sin(2 * pi * i / n), .1) for i in range(n)]
    for i in range(1, n - 1):
        m.tri(ring[0], ring[i], ring[i + 1], STONE)
    m.light(0, FORE - 1.2, 3.4, 4.5, "ffc987")
    # Wrought iron balcony.
    y, half, floor, rail = FORE - 1.35, 1.9, 7.8, 8.95
    m.box(0, FORE - .68, floor - .1, 2 * half, 1.36, .1, IRON)
    top = [(-half, FORE, rail), (-half, y, rail), (half, y, rail), (half, FORE, rail)]
    m.rail(top, .035, IRON, 4 if m.detail else 3)
    for x in (-half, -1.1, 1.1, half) if m.detail else (-half, half):
        m.beam((x, y, floor - .3), (x, y, rail + .12), .035, IRON, 4)
    if m.detail:
        mid = [(a, b, 8.4) for a, b, _ in top]
        m.rail(mid, .022, IRON, 3)
        m.rail([(a, b, 8.52) for a, b, _ in top], .018, IRON, 3)
        for i in range(1, 24):
            x = -half + 2 * half * i / 24
            m.beam((x, y, floor), (x, y, rail), .013, IRON, 3)
        for side in (-half, half):
            for i in range(1, 8):
                m.beam((side, FORE - 1.35 * i / 8, floor), (side, FORE - 1.35 * i / 8, rail), .013, IRON, 3)
            m.beam((side * .6, FORE, 7.15), (side * .6, FORE - .95, floor - .1), .035, IRON, 4)


def flanks(m):
    glow = {1: (0, 3, 4), -1: (2, 5)}, {1: (2, 6), -1: (0, 3, 4)}
    for side in (-1, 1):
        w = m.wall((side * HALF, FRONT if side > 0 else BACK), (side * HALF, BACK if side > 0 else FRONT))
        for i, y in enumerate(SIDES):
            s = y - FRONT if side > 0 else BACK - y
            if side < 0 and i == 1:
                doorway(m, w, s)
                steps(m, w, s, .205, 4, .5, 1.3)
            else:
                arched(m, w, s, lit=i in glow[0][side])
                if m.detail:
                    w.panel(s, .35, 1.0, .55, "2f3335", .12)
            sash(m, w, s, lit=i in glow[1][side])
        for y in (-13.75, 5.3) if side > 0 else (-13.75,):
            m.beam((side * 7.86, y, .1), (side * 7.86, y, 12.0), .075, TRIM, 5 if m.detail else 3)


def rear(m):
    """The 1793 end: a three-sided bay between two plain windows."""
    ring = PLAN[6:]
    for i, (a, b) in enumerate(zip(ring, ring[1:])):
        w = m.wall(a, b)
        arched(m, w, w.length / 2, lit=i in (1, 2))
        sash(m, w, w.length / 2, lit=i in (2, 4))


def roofs(m):
    a, b, c, d = (-EX, E0, EAVE), (EX, E0, EAVE), (EX, E1, EAVE), (-EX, E1, EAVE)
    n, s = (0, HIP0, RIDGE), (0, HIP1, RIDGE)
    m.tri(a, b, n, WOOD)
    m.quad(b, c, s, n, WOOD)
    m.tri(c, d, s, WOOD)
    m.quad(d, a, n, s, WOOD)
    # Low metal roof over the bay, rising onto the south slope.
    eave = [(x, y, EAVE + .01) for x, y in grow(PLAN, OVER)[7:11]]
    rise = (RIDGE - EAVE) / (E1 - HIP1)
    top = [(x, 14.2, EAVE + .03 + rise * (E1 - 14.2)) for x in (1.7, -1.7)]
    m.tri(eave[0], eave[1], top[0], LEAD)
    m.quad(eave[1], eave[2], top[1], top[0], LEAD)
    m.tri(eave[2], eave[3], top[1], LEAD)
    pediment(m)
    dormer(m, rise)
    for side in (-1, 1):
        for y in STACKS:
            high = 17.3 if side > 0 else 17.55
            m.box(side * 7.23, y, 12.5, .94, 1.5, high - 12.72, STACK, bottom=False, top=False)
            if m.detail:
                m.box(side * 7.23, y, high - .6, 1.04, 1.6, .16, STACK)
            m.box(side * 7.23, y, high - .22, 1.12, 1.68, .22, STONE)


def pediment(m):
    out, half, peak = FORE - OVER, PAV + OVER, 14.95
    fall = (peak - EAVE) / half
    back = E0 + (peak - EAVE) / ((RIDGE - EAVE) / (HIP0 - E0))
    deep = .46                                   # vertical depth of the raking cornice
    m.quad((-half, out, EAVE), (half, out, EAVE), (half - .6, FORE, EAVE + .24), (.6 - half, FORE, EAVE + .24), TRIM)
    m.tri((-half, FORE, EAVE), (half, FORE, EAVE), (0, FORE, peak - .05), BRICK)
    for side in (-1, 1):
        def face(*p):
            m.quad(*(p if side < 0 else p[::-1]), p_tint)
        e = side * half
        p_tint = WOOD
        face((e, out, EAVE), (0, out, peak), (0, back, peak), (e, E0, EAVE))
        p_tint = TRIM
        k = side * (half - deep / fall)
        face((e, out, EAVE), (k, out, EAVE), (0, out, peak - deep), (0, out, peak))
        p_tint = SHADOW
        face((k, out, EAVE), (k, FORE, EAVE), (0, FORE, peak - deep), (0, out, peak - deep))
        if m.detail:
            for i in range(1, 7):
                x = side * i * .56
                m.box(x, FORE - .3, peak - deep - fall * abs(x) - .17, .2, .5, .2, WHITE)
            m.beam((side * (half - .5), FORE - .1, EAVE + .1), (0, FORE - .1, peak - deep - .28), .09, TRIM, 4)
    w = m.wall((-half, FORE), (half, FORE))
    n = 10 if m.detail else 5
    w.arch(half, 12.9, 1.75, .98, TRIM, .04, n)
    w.arch(half, 12.98, 1.4, .74, PANE, .07, n)
    if m.detail:
        for i in range(1, 4):
            t = pi * i / 4
            m.beam(w.pt(half, 13.02, .08), w.pt(half + .68 * cos(t), 13.02 + .68 * sin(t), .08), .02, TRIM, 3)
        w.box(half, 13.8, .22, .24, .34, STONE)


def dormer(m, rise):
    half, y, foot, eave, top, wide = 1.25, 13.75, 13.2, 15.55, 16.25, 1.52
    def back(z):
        return E1 - (z - EAVE) / rise
    w = m.wall((half, y), (-half, y))
    m.quad((half, y, foot), (-half, y, foot), (-half, y, eave), (half, y, eave), WHITE)
    m.tri((wide, y + .25, eave), (-wide, y + .25, eave), (0, y + .25, top), WHITE)
    m.quad((-wide, y + .25, eave), (wide, y + .25, eave), (wide, y, eave), (-wide, y, eave), SHADOW)
    w.arch(half, foot + .16, 1.5, 2.06, LAMP, .05, 10 if m.detail else 5)
    if m.detail:
        w.panel(half, foot + .16, .07, 2.0, TRIM, .08)
        for z in (.6, 1.02, 1.42):
            w.panel(half, foot + z, 1.5, .05, TRIM, .08)
        for d in (-1.02, 1.02):
            w.box(half + d, foot, .3, .16, 2.35, WHITE)
    for side in (-1, 1):
        x, e = side * half, side * wide
        wall = [(x, y, foot), (x, back(eave), eave), (x, y, eave)]
        m.tri(*(wall if side > 0 else wall[::-1]), WOOD)
        slope = [(e, y + .25, eave), (0, y + .25, top), (0, back(top), top), (e, back(eave), eave)]
        m.quad(*(slope[::-1] if side > 0 else slope), WOOD)


def cupola(m):
    k, turn = 1 / cos(pi / 8), pi / 8
    def octagon(r):
        return circle(0, CUPOLA, r * k, 8, turn)
    def tier(r, z, top, tint=WHITE, upper=None, cap=True):
        m.prism(octagon(r), z, top, tint, None if cap else False, None if upper is None else octagon(upper))
    tier(1.6, 15.9, 17.72, cap=False)
    tier(1.85, 17.72, 17.95)
    if m.detail:
        tier(1.95, 16.75, 16.95, tint=LEAD)
        tier(1.72, 17.5, 17.72, cap=False)
    floor, spring, head = 17.95, 19.72, 20.42
    n = 8 if m.detail else 4
    r = .37
    for a, b in edges(octagon(1.45)):
        w = m.wall(a, b)
        c = w.length / 2
        for lo, hi in ((0, c - r), (c + r, w.length)):
            w.panel((lo + hi) / 2, floor, hi - lo, head - floor, WHITE, 0)
            # The inner side of each pier, seen through the opposite arches.
            m.quad(w.pt(hi, floor, -.24), w.pt(lo, floor, -.24), w.pt(lo, head, -.24), w.pt(hi, head, -.24), WHITE)
        for s, flip in ((c - r, 0), (c + r, 1)):
            p = [w.pt(s, floor), w.pt(s, floor, -.24), w.pt(s, spring, -.24), w.pt(s, spring)]
            m.quad(*(p[::-1] if flip else p), SHADOW)
        arc = [(c - r * cos(pi * i / n), spring + r * sin(pi * i / n)) for i in range(n + 1)]
        for (x0, z0), (x1, z1) in zip(arc, arc[1:]):
            m.quad(w.pt(x0, z0), w.pt(x1, z1), w.pt(x1, head), w.pt(x0, head), WHITE)
            m.quad(w.pt(x1, z1, -.24), w.pt(x0, z0, -.24), w.pt(x0, head, -.24), w.pt(x1, head, -.24), WHITE)
            if m.detail:
                m.quad(w.pt(x0, z0), w.pt(x0, z0, -.24), w.pt(x1, z1, -.24), w.pt(x1, z1), SHADOW)
        if m.detail:
            w.box(c, spring + r, .13, .12, .2, WHITE)
            for s in (.13, w.length - .13):
                w.box(s, spring - .06, .26, .14, .1, WHITE)
    m.cap(octagon(1.45)[::-1], head, SHADOW)
    tier(1.55, head, 20.62, cap=False)
    m.prism(octagon(1.75), 20.62, 20.78, WHITE, bottom=True)
    m.prism(octagon(2.0), 20.78, 20.92, WHITE, bottom=True)
    dome = [(1.96, 20.92), (1.62, 21.22), (1.45, 21.6), (1.2, 22.02), (.86, 22.36), (.56, 22.52)]
    if not m.detail:
        dome = [dome[i] for i in (0, 1, 3, 5)]
    for (r0, z0), (r1, z1) in zip(dome, dome[1:]):
        tier(r0, z0, z1, DOME, r1, cap=False)
    tier(.62, 22.5, 22.66)
    tier(.4, 22.66, 23.0, DOME, .16, cap=False)
    tier(.18, 23.0, 23.6, DOME, .05, cap=False)
    # Gilded ball and arrow vane.
    m.beam((0, CUPOLA, 23.5), (0, CUPOLA, 26.85), .045, GOLD, 5 if m.detail else 3, .02)
    if m.detail:
        m.ellipsoid(0, CUPOLA, 24.4, .27, .27, .27, GOLD, 10, 6)
    else:
        m.ellipsoid(0, CUPOLA, 24.4, .27, .27, .27, GOLD, 6, 3)
    z = 25.7
    m.beam((-.85, CUPOLA, z), (.8, CUPOLA, z), .035, GOLD, 4 if m.detail else 3)
    m.beam((.72, CUPOLA, z), (1.08, CUPOLA, z), .14, GOLD, 4, .01)
    for flip in (1, -1):
        tail = [(-1.0, CUPOLA, z - .2), (-.3, CUPOLA, z - .14), (-.3, CUPOLA, z + .14), (-1.0, CUPOLA, z + .2)]
        m.quad(*tail[::flip], GOLD)


def build(m):
    m.cap(PLACE["lot"]["ground"], .02, pavers("9a6a58"))
    body(m)
    front(m)
    flanks(m)
    rear(m)
    roofs(m)
    cupola(m)
