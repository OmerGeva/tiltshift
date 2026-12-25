"""Handlery Union Square Hotel, O'Farrell Street wing (1965 motor inn).

Local metres. X runs along O'Farrell Street, Y points into the block.
Z = 0 is 21.3 m NAVD88, the ground beside the site. See source.json.
"""
from math import cos, pi, sin
from art import ashlar, brick, glass, lit, metal, pavers, water, window

# Survey footprint, in the rotated local frame. Also the replacement mask.
SITE = [[-26.7, -3.8], [-8.3, -4.0], [-8.3, -8.4], [-7.8, -23.1], [14.9, -23.1],
        [14.9, -21.6], [18.5, -21.6], [18.5, 19.7], [-8.3, 20.1], [-8.3, 14.0],
        [-26.7, 13.8]]

PLACE = dict(name="Handlery Union Square Hotel, O'Farrell Wing",
             at=[-122.4090689, 37.7866049], angle=8.88, group="building", order=70,
             view=[2, -10, 11, 19.05, 48, -40], detail=54, replace=[SITE])

BASE = -3          # below the lowest sidewalk
DECK = 5.87        # pool court
PODIUM = 11.73     # low wing roof
ROOF = 26.62       # slab roof
FLOOR = (ROOF - DECK) / 7
SOUTH, NORTH = -23.1, -2.9

WHITE = ashlar("eee8dc")
PLAIN = "d9cfbf"
CREAM = "ecdfc2"
TRIM = "e9e3d7"
IRON = metal("a35c43")
ROSE = "c4a195"
PANE = glass("46565f")
SLAB_ROOF = "dedbd4"
LOW_ROOF = "918883"


def occupied(floor, bay, side):
    return ((floor * 37 + bay * 61 + side * 23 + 11) ** 2 // 7) % 9 in (1, 5)


def room(floor, bay):
    return window(("ffd49a", "ffc887", "ffe0b2")[(floor + bay * 2) % 3])


def rim(m, ring, z, h, tint, t=.32):
    for a, b in zip(ring, ring[1:] + ring[:1]):
        w = m.wall(a, b)
        w.box(w.length / 2, z, w.length, t, h, tint, -t / 2)


def slab(m):
    core = [(-7.8, SOUTH + .45), (14.9, SOUTH + .45), (14.9, -21.6), (18.5, -21.6),
            (18.5, -4.4), (-4, -4.4), (-4, -3.8), (-8.3, -3.8)]
    m.prism(core, BASE, ROOF - .4, PLAIN, cap=False)
    top = [(-7.8, SOUTH), (14.9, SOUTH), (14.9, -21.6), (18.5, -21.6),
           (18.5, NORTH), (-4, NORTH), (-4, -3.8), (-8.3, -3.8)]
    m.prism(top, ROOF - .4, ROOF, WHITE, cap=SLAB_ROOF, bottom=True)
    rim(m, top, ROOF, .85, TRIM)
    # O'Farrell Street has a taller, plain band above the last floor.
    m.box(3.55, SOUTH + .17, ROOF - 1.0, 22.9, .5, 2.02, WHITE)


def street_front(m):
    front = m.wall((-7.8, SOUTH + .45), (14.9, SOUTH + .45))
    bay = front.length / 6
    for i in range(7):
        s = min(max(i * bay, .3), front.length - .3)
        front.box(s, DECK - .3, .6, .5, ROOF - .7 - DECK, WHITE, .23)
    for i in range(6):
        s = (i + .5) * bay
        if not m.detail:
            front.panel(s, DECK + .1, bay - .6, ROOF - 1.1 - DECK, PANE, .04)
        for f in range(7):
            z = DECK + f * FLOOR
            front.panel(s, z + .05, bay - .6, 1.0, ROSE, .1)
            if m.detail:
                front.panel(s, z + 1.05, bay - .6, FLOOR - 1.0, PANE, .05)
                front.box(s, z + 1.05, bay - .6, .16, .09, IRON, .1)
                front.panel(s, z + 1.14, .08, FLOOR - 1.1, TRIM, .12)
            if occupied(f, i, 0):
                front.panel(s - bay * .2, z + 1.2, bay * .34, FLOOR - 1.45, room(f, i), .14)
    # Street storeys: glazed lobby, garage doorway and an open canopy.
    front.box(front.length / 2, DECK - 1.1, front.length, .56, .85, WHITE, .24)
    front.panel(front.length / 2, -1.5, front.length - 1, 6.1, PANE, .04)
    for i in range(7):
        s = min(max(i * bay, .4), front.length - .4)
        front.box(s, BASE, .8, .5, DECK - 1.1 - BASE, WHITE, .23)
    m.box(7.75, -24.75, 2.75, 8.5, 3.2, .55, TRIM, top="6e6a68")
    front.panel(15.5, -1.2, 4.5, 3.1, lit("e9bd84"), .09)
    m.box(16.7, -21.66, -2.2, 2.9, .12, 4.2, glass("343b40"), top=False)
    # The upright sign is a blank shape. No lettering.
    m.box(7.35, SOUTH - .75, 9.2, .34, 1.35, 12.6, metal("a24a40"))
    if m.detail:
        for y in (SOUTH - .06, SOUTH - 1.44):
            m.box(7.35, y, 9.1, .42, .08, 12.8, TRIM)
        for f in range(1, 7):
            w = m.wall((14.9, -21.6), (18.5, -21.6))
            w.panel(1.8, DECK + f * FLOOR + .95, 1.15, 1.45, PANE, .05)
        for u in (4.5, 7.75, 11):
            m.box(u, -24.75, 2.71, .7, 2.2, .04, lit("ffd9a0"))
        m.light(7.75, -25, 2.6, 7, "ffca8c")


def pool_front(m):
    """Seven levels of balconies between full-height fins."""
    back = m.wall((18.5, -4.4), (-4, -4.4))
    bay = back.length / 6
    for i in range(7):
        s = min(max(i * bay, .14), back.length - .14)
        back.box(s, DECK, .28, 1.5, ROOF - .4 - DECK, CREAM, .75)
    for i in range(6):
        s = (i + .5) * bay
        low = 2 if i == 0 else 0           # the east bay rises behind the low wing
        if not m.detail:
            back.panel(s, DECK + low * FLOOR + .1, bay - 1, (7 - low) * FLOOR - .7, PANE, .04)
        for f in range(low, 7):
            z = DECK + f * FLOOR
            if m.detail:
                back.panel(s - .2, z + .1, bay * .56, 2.25, PANE, .05)
            if f:
                back.box(s, z - .2, bay - .28, 1.42, .24, TRIM, .72)
                if m.detail:
                    back.box(s, z + .92, bay - .28, .07, .07, IRON, 1.4)
                    back.box(s, z + .1, bay - .28, .05, .05, IRON, 1.4)
                    back.panel(s, z + .14, bay - .28, .42, IRON, 1.41)
                else:
                    back.panel(s, z + .1, bay - .28, .55, IRON, 1.44)
            if occupied(f, i, 1):
                back.panel(s - .2, z + .15, bay * .4, 2.05, room(f, i), .09)
        if m.detail:
            z = DECK + low * FLOOR
            back.box(s, z, .11, .11, ROOF - .4 - z, IRON, 1.46)


def arcade(m, a, b, n, side):
    """Two-storey gallery. The posts stand on the line a-b."""
    w = m.wall(a, b)
    step = w.length / n
    upper = DECK + 2.93
    w.box(w.length / 2, upper - .25, w.length, 1.6, .3, TRIM, -.8)
    for i in range(n):
        s = (i + .5) * step
        for f, z in enumerate((DECK, upper)):
            if m.detail or i % 2 == 0:
                w.panel(s, z + .12, step * .55, 2.15, PANE, -1.54)
            if occupied(f + 2, i, side):
                w.panel(s, z + .16, step * .42, 2.0, room(f, i), -1.49)
    if not m.detail:
        w.panel(w.length / 2, upper + .05, w.length, .5, IRON, .03)
        for i in range(0, n + 1, 2):
            w.box(i * step, DECK, .16, .16, PODIUM - .33 - DECK, IRON)
        return
    for i in range(n + 1):
        w.box(i * step, DECK, .12, .12, PODIUM - .33 - DECK, IRON)
    w.box(w.length / 2, upper + .92, w.length, .07, .07, IRON)
    w.box(w.length / 2, upper + .1, w.length, .05, .05, IRON)
    spring = PODIUM - .4 - step / 2
    for i in range(n):
        s = (i + .5) * step
        curve = [w.pt(s + step / 2 * cos(pi * k / 6), spring + step / 2 * sin(pi * k / 6))
                 for k in range(7)]
        m.rail(curve, .06, IRON, 4)
        for k in range(5):
            w.panel(s + (k - 2) * step / 5, upper + .13, .09, .8, IRON)
        if i % 2:
            w.panel(i * step, upper + 1.5, .2, .34, lit("ffd59a"), -1.46)
            w.panel(i * step, DECK + 1.6, .2, .34, lit("ffd59a"), -1.46)


def low_wing(m):
    walls = [(-26.7, -3.8), (-5.1, -3.8), (-5.1, 10.9), (14, 10.9), (14, NORTH), (18.5, NORTH),
             (18.5, 19.7), (-8.3, 20.1), (-8.3, 14), (-26.7, 13.8)]
    m.prism(walls, BASE, PODIUM - .33, brick("e6d9bd"), cap=False)
    roof = [(-26.7, -3.8), (-3.5, -3.8), (-3.5, 9.3), (14, 9.3)] + walls[4:]
    m.prism(roof, PODIUM - .33, PODIUM, TRIM, cap=LOW_ROOF, bottom=True)
    m.box(-26.55, 5, PODIUM, .3, 17.5, .5, TRIM)
    # A planted strip and pale party wall close the east side of the pool.
    m.box(15.1, 3.2, PODIUM, 1.9, 11.6, .55, "68794a")
    m.box(17.9, 3.2, PODIUM, .6, 11.6, .5, TRIM)
    m.box(16.4, 14, PODIUM, 3.2, 4, 3.4, PLAIN, top=SLAB_ROOF)

    court = [(-5.1, -4.4), (14, -4.4), (14, 10.9), (-5.1, 10.9)]
    m.cap(court, DECK, pavers("d3c6b1"))
    def basin(d):
        return [(4.6 - d, 1.1 - d), (12.6 + d, 1.1 - d), (12.6 + d, 6 + d), (4.6 - d, 6 + d),
                (3.2 - d, 4.9 + d * .4), (3.2 - d, 2.2 - d * .4)]
    m.prism(basin(.45), DECK, DECK + .1, "9c5a45")
    m.cap(basin(0), DECK + .17, water("35b5c9"))
    arcade(m, (-3.5, 9.3), (14, 9.3), 8, 2)
    arcade(m, (-3.5, NORTH), (-3.5, 9.3), 5, 3)

    planters = [(-1.8, .2), (-1.8, 6.6), (1.4, -1.7), (5.2, -1.7), (9, -1.7), (4.5, 8), (9.2, 8)]
    for i, (x, y) in enumerate(planters):
        m.box(x, y, DECK, 1.1, 1.1, .6, "a7583d")
        m.ellipsoid(x, y, DECK + 1.75, .8, .8, .95, "5c7c45", 7 if m.detail else 5, 4 if m.detail else 3)
    if m.detail:
        for x, y in ((.8, 1.5), (.8, 5.6)):
            m.column(x, y, DECK, .05, 2.4, "4d4a47", 5)
            m.column(x, y, DECK + 2.3, 1.4, .5, "4b4848", 8, .06)
        for i in range(5):
            for y in (-.2, 7.4):
                m.box(4.6 + i * 1.8, y, DECK + .3, .65, 1.7, .1, "b8a78f")
        for x, y in ((-22, 9), (-20.5, 2), (-14, 6), (-13, -1), (0, 15), (3, 15.6), (8, 14)):
            m.box(x, y, PODIUM, .6, .6, .5, metal("c9c8c4"))
        m.light(8, 3.6, DECK + .5, 6, "63d8e8")
        m.light(-2, 3.6, DECK + 2.4, 5, "ffc98d")


def rooftop(m):
    m.box(-6.1, -11.6, ROOF, 4.2, 5.8, 4.29, PLAIN, top=SLAB_ROOF)       # stair and lift
    m.box(.95, -12.7, ROOF, 9.9, 7.2, 3.44, PLAIN, top=SLAB_ROOF)        # penthouse
    m.box(-6.4, -6.2, ROOF, 2.6, 2.7, 2.4, PLAIN, top=SLAB_ROOF)
    m.box(16.9, -19, ROOF, 3.2, 5, 2.48, WHITE, top=SLAB_ROOF)
    m.column(8.3, -11.6, ROOF, .85, .7, metal("cfcdc8"), 10 if m.detail else 6)
    for x, y, w, d in ((-1.8, -12.6, .8, .8), (.4, -11.2, 1.1, .7), (.8, -13.4, 1.1, .7)):
        m.box(x, y, ROOF + 3.44, w, d, .55, metal("6d6c6b"))
    if m.detail:
        m.box(.95, -16.33, ROOF + .1, 1, .08, 2.1, metal("8b5a4b"))
        for x in (3.2, 4.6):
            m.box(x, -11, ROOF + 3.44, .35, .35, .45, metal("a9a8a5"))


def build(m):
    slab(m)
    street_front(m)
    pool_front(m)
    low_wing(m)
    rooftop(m)
