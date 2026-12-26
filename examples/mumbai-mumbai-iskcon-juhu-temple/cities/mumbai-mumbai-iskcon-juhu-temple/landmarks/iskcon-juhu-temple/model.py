"""ISKCON Juhu Temple, the marble temple of 1978 at Hare Krishna Land.

The front faces west onto the courtyard and is the negative Y side here, so
+X runs south. The round guest-house towers to the north and the range to the
east are separate buildings and are left out.
"""
from math import cos, hypot, pi, sin

from art import (brass, floodlit, glass, metal, pavers, rectangle, warm)

PLACE = dict(
    name="ISKCON Juhu Temple",
    at=[72.82666409, 19.1129778],
    angle=-88.35,
    group="attraction",
    view=[2, -4, 11, 19.12, 61, 58],
    detail=58,
    replace=[[-22.5, -22.5, 22.5, 22.5]],
    lot=dict(ground=[-23.6, -25.6, 23.6, 23.4], surface="plaza"),
)

MARBLE = "eeeae1"
TRIM = "f8f5ee"
SHADE = "d9d4c9"
JALI = "cfc9bd"
HOLE = "8f8a80"
ROOF = "cbc6bb"
# Floodlit marble is white by day. The tint sets the soft warm light at night.
DOME = floodlit("8c7450")
RIB = floodlit("5f4e39")
WALL = floodlit("866a44")
GOLD = brass("e2ac38")
DARK = glass("39444b")
LAMP = warm("39444b")               # the same pane by day, lit at night
GREEN = glass("6f9d90")
WOOD = "5a3f33"
RED = "b3262c"

FLOOR = 1.08                        # arcade floor above the courtyard
BAND = 6.3
DECK = 6.75
EAVE = 10.35
TOP = 10.8                          # main roof
RAIL = 11.85
FRONT, PORCH, BACK = -19.5, -22.5, 22.5
N, S = -22.5, 22.5
P0, P1 = -20.6, -9.5                # the three-bay porch
INNER = -16.3                       # wall behind the arcade


def rail(m, w, z, rich=True, step=1.06):
    """A pierced marble balustrade between small posts."""
    n = max(1, round(w.length / step))
    w.box(w.length / 2, z, w.length, .12, .86, JALI, .0, TRIM)
    w.box(w.length / 2, z + .86, w.length + .1, .22, .14, TRIM)
    if not m.detail:
        return
    for i in range(n + 1):
        w.box(w.length * i / n, z, .16, .24, 1.12, TRIM)
    if rich:
        for i in range(n):
            s, d = w.length * (i + .5) / n, .27
            for k in (-.21, .21):
                c = z + .44
                m.quad(w.pt(s + k, c - d, .075), w.pt(s + k + .15, c, .075),
                       w.pt(s + k, c + d, .075), w.pt(s + k - .15, c, .075), HOLE)


def eave(m, w, z, out=.95):
    """A sloping stone chajja over a row of brackets."""
    e = .5
    a, b = w.pt(-e, z + .3, 0), w.pt(w.length + e, z + .3, 0)
    c, d = w.pt(w.length + e, z, out), w.pt(-e, z, out)
    m.quad(d, c, b, a, TRIM)
    m.quad(*[(*q[:2], q[2] - .1) for q in (a, b, c, d)], SHADE)
    m.quad((*d[:2], z - .1), (*c[:2], z - .1), c, d, TRIM)
    if m.detail:
        n = round(w.length / 1.6)
        for i in range(n):
            w.box(w.length * (i + .5) / n, z - .28, .2, .5, .34, SHADE, .25)


def pillar(m, x, y, z, h, r=.21):
    if m.detail:
        m.box(x, y, z, .62, .62, .5, TRIM, bottom=False)
        m.column(x, y, z + .5, r, h - .95, MARBLE, 8, r * .86, False)
        m.box(x, y, z + h - .45, .6, .6, .45, TRIM)
    else:
        m.box(x, y, z, .42, .42, h, MARBLE, top=False, bottom=False)


def arcade(m, w, n, z=FLOOR, top=BAND):
    """Cusped arches on slender columns. Openings are really open."""
    bay = w.length / n
    half, spring = bay / 2 - .27, z + 2.75
    k = 12 if m.detail else 6
    for i in range(n):
        s = bay * (i + .5)
        arc = []
        for j in range(k + 1):
            t = pi * j / k
            r = half * (1 if not m.detail or j % 2 == 0 else .9)
            arc.append((s + (r if j not in (0, k) else half) * cos(t),
                        spring + 1.28 * r * sin(t)))
        for (a, za), (b, zb) in zip(arc, arc[1:]):
            m.quad(w.pt(b, zb), w.pt(a, za), w.pt(a, top), w.pt(b, top), MARBLE)
            m.quad(w.pt(a, za), w.pt(b, zb), w.pt(b, zb, -.42), w.pt(a, za, -.42), SHADE)
        for e in (s - bay / 2 + .135, s + bay / 2 - .135):
            w.panel(e, spring, .27, top - spring, MARBLE, 0)
        if m.detail:                # raised strip over each column
            w.box(s - bay / 2, spring + .2, .34, .16, top - spring - .2, TRIM, .03)
    for i in range(n + 1):
        x, y = w.xy(bay * i, -.21)
        pillar(m, x, y, z, spring - z)


def panes(m, w, n, z, h, width, lit=(), frame=TRIM, sill=True):
    for i in range(n):
        s = w.length * (i + .5) / n
        w.panel(s, z - .12, width + .24, h + .24, frame, .03)
        w.panel(s, z, width, h, LAMP if i in lit else DARK, .07)
        if m.detail:
            w.panel(s, z, .07, h, frame, .1)
            if sill:
                w.box(s, z - .22, width + .4, .3, .12, TRIM, .1)


def tower_ring(r):
    """A square plan with stepped faces, like the ribs of a shikhara."""
    a, b, c = r, r * .9, r * .5
    e = r * .74
    q = [(c, -a), (c, -b), (e, -b), (b, -e), (b, -c), (a, -c)]
    ring = []
    for i in range(4):
        co, si = [(1, 0), (0, 1), (-1, 0), (0, -1)][i]
        ring += [(x * co - y * si, x * si + y * co) for x, y in q]
    return ring


def octagon(r):
    c = r * .52
    return [(c, -r), (r, -c), (r, c), (c, r), (-c, r), (-r, c), (-r, -c), (-c, -r)]


PROFILE = [(0, 1), (.27, .985), (.5, .89), (.7, .745), (.87, .575), (1, .44)]


def shikhara(m, x, y, z, width, body, total, large=False, disc=False):
    """Curved marble spire, ribbed amalaka cushion and gilded kalasha."""
    r = width / 2
    plan = tower_ring if large and m.detail else octagon
    at = lambda q: [(x + u, y + v) for u, v in q]
    prof = PROFILE if m.detail else [PROFILE[i] for i in (0, 2, 3, 5)]
    for (u, a), (v, b) in zip(prof, prof[1:]):
        m.sides(at(plan(r * a)), z + body * u, at(plan(r * b)), z + body * v, DOME)
    if m.detail:                    # carved string courses
        for (u, a) in PROFILE[1:-1]:
            t = .13 if large else .09
            lo, hi = at(plan(r * a + .02)), at(plan(r * a + .1))
            zz = z + body * u
            m.sides(lo, zz - t, hi, zz, RIB)
            m.sides(hi, zz, lo, zz + t, RIB)
    # neck and cushion
    c = z + body
    h = (total - body) * .30
    bulb = [(r * .44, c), (r * .42, c + h * .2), (r * .6, c + h * .38), (r * .62, c + h * .62),
            (r * .42, c + h * .85), (r * .13, c + h)]
    m.lathe(x, y, bulb if m.detail else [bulb[1], bulb[3], bulb[5]], DOME, 14 if m.detail else 8)
    g, tip = c + h, z + total
    k = tip - g
    w = max(.13, r * .125)
    if m.detail:
        rings = 5 if large else 3
        pts = [(w * .7, g)]
        for i in range(rings):
            f = 1.25 - .8 * i / rings
            pts += [(w * f, g + k * .82 * (i + .45) / rings), (w * f * .55, g + k * .82 * (i + 1) / rings)]
        m.lathe(x, y, pts + [(.02, tip)], GOLD, 7)
    else:
        m.column(x, y, g, w * 1.1, k, GOLD, 5, 0)
    if disc:                        # plain gilded wheel, no emblem
        q = [(x + .5 * cos(pi * i / 5), y, tip - .42 + .5 * sin(pi * i / 5)) for i in range(10)]
        for i in range(1, 9):
            m.tri(q[0], q[i], q[i + 1], GOLD)
            m.tri(q[0], q[i + 1], q[i], GOLD)


def flag(m, x, y, z, top):
    m.column(x, y, z, .075, top - z, GOLD, 5)
    a, b, c = (x, y, top - .25), (x, y, top - 1.75), (x + 1.95, y + .5, top - 1.75)
    m.tri(a, b, c, RED)
    m.tri(a, c, b, RED)


def front(m):
    # Courtyard steps follow the arcade and wrap the porch.
    for i in range(4):
        h, d = FLOOR * (i + 1) / 4, 1.9 - .47 * i
        # The porch side owns its returns, the long flight stops short of the south bays.
        m.box((P0 + P1) / 2, (PORCH - d + INNER) / 2, 0, P1 - P0 + 1.1 * (1 - i / 4), INNER - PORCH + d, h,
              MARBLE, top=SHADE if i < 3 else TRIM, bottom=False)
        m.box((P1 + 8) / 2, (FRONT - d + INNER) / 2, 0, 8 - P1, INNER - FRONT + d, h - .004,
              MARBLE, top=SHADE if i < 3 else TRIM, bottom=False)
    m.box((8 + S) / 2, (FRONT + INNER) / 2, 0, S - 8, INNER - FRONT, FLOOR - .008, MARBLE, bottom=False)
    m.box((N + P0) / 2, (FRONT + INNER) / 2, 0, P0 - N, INNER - FRONT, FLOOR - .008, MARBLE, bottom=False)

    long = m.wall((P1, FRONT), (S, FRONT))
    porch = m.wall((P0, PORCH), (P1, PORCH))
    south = m.wall((P1, PORCH), (P1, FRONT))
    north = m.wall((P0, FRONT), (P0, PORCH))
    edge = m.wall((N, FRONT), (P0, FRONT))
    arcade(m, long, 10)
    arcade(m, porch, 3)
    arcade(m, south, 1)
    arcade(m, north, 1)
    arcade(m, edge, 1)

    # Arcade back wall, its framed panels (left blank) and doors.
    back = m.wall((N, INNER), (S, INNER))
    m.quad(back.pt(0, FLOOR), back.pt(45, FLOOR), back.pt(45, BAND), back.pt(0, BAND), WALL)
    for i in range(12):
        s = 3.4 + i * 3.45
        door = i in (1, 3, 6)
        back.panel(s, FLOOR + (0 if door else .9), 2.0, 2.9 if door else 1.9, WOOD, .04)
        back.panel(s, FLOOR + (.1 if door else 1.05), 1.66, 2.6 if door else 1.6,
                   LAMP if door else "8a7a66", .08)
    # Marble dado and shutters under the four southern bays.
    w = m.wall((9.9, FRONT + .5), (S, FRONT + .5))
    w.panel(w.length / 2, FLOOR, w.length, 1.5, SHADE, 0)
    w.panel(w.length / 2, FLOOR + 1.5, w.length, .12, TRIM, .05)

    # Ceiling of the arcade, gallery deck and the main eaves.
    for z0, z1 in ((BAND - .02, DECK), (EAVE, TOP)):
        m.box((N + S) / 2, (FRONT + INNER) / 2, z0, S - N, INNER - FRONT, z1 - z0, TRIM, top=ROOF)
        m.box((P0 + P1) / 2, (PORCH + FRONT) / 2, z0, P1 - P0, FRONT - PORCH, z1 - z0, TRIM, top=ROOF)
        for w in (long, porch, south, north, edge):
            eave(m, w, z0 + .05, .6 if z0 < 8 else .85)

    # Open upper gallery.
    rail(m, long, DECK)
    for i in range(11):
        x, y = long.xy(long.length * i / 10, -.3)
        pillar(m, x, y, DECK, EAVE - DECK, .19)
    up = m.wall((P1, INNER), (S, INNER))
    m.quad(up.pt(0, DECK), up.pt(up.length, DECK), up.pt(up.length, EAVE), up.pt(0, EAVE), MARBLE)
    panes(m, up, 10, DECK + .9, 1.75, 1.5, (2, 7), WOOD, False)

    # Glazed upper room of the porch.
    for w, n in ((porch, 3), (south, 1), (north, 1)):
        m.quad(w.pt(0, DECK), w.pt(w.length, DECK), w.pt(w.length, EAVE), w.pt(0, EAVE), MARBLE)
        bay = w.length / n
        for i in range(n):
            s = bay * (i + .5)
            w.panel(s, DECK + .22, bay - .75, 3.0, TRIM, .03)
            w.panel(s, DECK + .34, bay - .98, 2.76, GREEN, .07)
            if m.detail:
                w.box(s - bay / 2 + .2 * (i == 0), DECK, .4, .16, EAVE - DECK, TRIM, .06)
    m.quad(edge.pt(0, DECK), edge.pt(edge.length, DECK), edge.pt(edge.length, EAVE), edge.pt(0, EAVE), MARBLE)
    panes(m, edge, 1, DECK + 1.3, 1.1, .8)

    for w in (long, porch, south, north, edge):
        rail(m, w, TOP)
    for x in (-15, -4, 7, 18):
        m.light(x, FRONT + 1.6, 4.9, 5.2, "ffd49a")
    m.light(-15, PORCH + 1, 4.9, 4.5, "ffd49a")


def porch_spires(m):
    """Three open kiosks in a row, each under its own spire."""
    y = PORCH + 1.95
    for i in range(3):
        x = P0 + (P1 - P0) * (i + .5) / 3
        for u in (-1.12, 1.12):
            for v in (-1.12, 1.12):
                m.box(x + u, y + v, TOP, .56, .56, 2.15, TRIM, top=False, bottom=False)
        for w in m.walls(rectangle(x, y, 2.8, 2.8)):
            w.panel(w.length / 2, TOP + 1.7, 1.7, .45, TRIM, 0)
            if m.detail:
                w.arch(w.length / 2, TOP + .5, 1.3, 1.45, HOLE, -.5, 6)
        m.box(x, y, TOP, 1.8, 1.8, 2.1, SHADE, top=False, bottom=False)
        m.prism(rectangle(x, y, 3.45, 3.45), TOP + 2.12, TOP + 2.42, TRIM, roof=rectangle(x, y, 2.9, 2.9), bottom=True)
        shikhara(m, x, y, TOP + 2.42, 2.75, 3.7, 6.3)


def body(m):
    """Rear mass and the roofs that carry the main spires."""
    z = TOP
    m.box(0, (INNER + BACK) / 2, 0, S - N, BACK - INNER, z, MARBLE, top=ROOF, bottom=False)
    sides = [m.wall((S, INNER), (S, BACK)), m.wall((S, BACK), (N, BACK)), m.wall((N, BACK), (N, INNER))]
    ends = [m.wall((S, FRONT), (S, INNER)), m.wall((N, INNER), (N, FRONT))]
    for w in ends:
        m.quad(w.pt(0, 0), w.pt(w.length, 0), w.pt(w.length, z), w.pt(0, z), MARBLE)
    for j, w in enumerate(sides):
        n = round(w.length / 4.2)
        panes(m, w, n, 2.3, 2.2, 1.7, (2,) if j == 0 else (1, 6))
        panes(m, w, n, 7.5, 1.7, 1.7, (6,) if j == 0 else (4,))
    for w in sides + ends:
        if m.detail:
            w.box(w.length / 2, BAND, w.length, .3, .3, TRIM, .1)
        eave(m, w, EAVE + .05, .7)
        rail(m, w, z, False, 2.1)

    # Stepped sanctum block, long axis from front to back.
    x = 1.0
    m.box(x, 0, z, 5.6, 29.2, 2.1, MARBLE, top=ROOF, bottom=False)
    m.box(x, 0, z, 7.0, 20.6, 4.7, MARBLE, top=ROOF, bottom=False)
    for w in m.walls(rectangle(x, 0, 7.0, 20.6)):
        w.box(w.length / 2, z + 4.45, w.length + .2, .24, .27, TRIM, .05)
        if m.detail:
            w.box(w.length / 2, z + 2.2, w.length + .1, .2, .2, TRIM, .04)
        if w.length > 10:
            for s in (4.3, 6.2, 14.4, 16.3):
                w.panel(s, z + 1.2, 1.35, .5, DARK, .05)
            for s in (.5, 6.9 + .35, 13.7 - .35, 20.1):
                w.box(s, z, .8, .24, 4.45, TRIM, .03)

    b = z + 4.7
    shikhara(m, x, 0, b, 5.9, 10.2, 15.0, True, True)
    for s in (-1, 1):
        shikhara(m, x, 6.25 * s, b, 5.1, 8.9, 13.3, True, True)
        shikhara(m, x, 12.2 * s, z + 2.1, 4.3, 8.0, 12.0, True)
        flag(m, x + 1.3, 6.25 * s + .3, b + 8.2, b + 14.9)
        # Four small spires run south along each side of the sanctum.
        for i in range(4):
            u, v = 1.6 + 4.3 * i, 17.1 * s
            m.box(u, v, z, 3.1, 3.1, .4, TRIM, bottom=False)
            shikhara(m, u, v, z + .4, 2.8, 4.1, 6.4)
        for u in (-4.6, 6.6):
            m.light(u, 5 * s, b + 1, 6, "fff0d8")
    flag(m, x + 1.4, .3, b + 9.4, b + 17.0)

    # Pyramidal roof lantern on the hall, north of the sanctum.
    px = -9.5
    m.box(px, 0, z, 4.6, 4.6, 1.9, TRIM, top=False, bottom=False)
    for w in m.walls(rectangle(px, 0, 4.6, 4.6)):
        w.row(2, z + .5, 1.05, 1.4, DARK, .4)
    steps = 6 if m.detail else 3
    for i in range(steps):
        d = 5.5 * (1 - i / steps) + .35
        m.box(px, 0, z + 1.9 + 2.4 * i / steps, d, d, 2.4 / steps, TRIM, bottom=False)
    m.column(px, 0, z + 4.3, .26, .55, TRIM, 6, 0)


def build(m):
    # Broken-marble courtyard paving at the foot of the steps.
    m.box(0, -1.1, 0, 47.2, 49, .03, pavers("c9c2b4"), bottom=False)
    body(m)
    front(m)
    porch_spires(m)
