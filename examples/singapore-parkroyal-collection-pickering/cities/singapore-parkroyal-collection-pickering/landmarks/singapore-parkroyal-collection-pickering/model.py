"""Parkroyal Collection Pickering, the 2013 garden hotel facing Hong Lim Park.

The origin is the centre of the middle guest-room wing. The park and Upper
Pickering Street are on the negative Y side, so +X runs west. The office block
to the west is a separate building and is left to the map.
"""
from math import cos, hypot, sin, tau

from art import (curtain, glass, leaf, metal, rectangle, turf,
                 warm, washed, water, window)

WINGS = (-50.9, 0, 50.9)          # centres, from the three roof shapes
HALF = 8.5                        # half of a wing's width
FRONT, BACK = -16.0, 16.0
ROOM0, ROOM1 = 2.6, 9.6           # the slab of rooms joining the wings
WALK = 12.4                       # outer edge of the open rear corridor
DECK = 28.0                       # garden terrace on the podium
SOFFIT = 40.0                     # underside of the wings
STEP = 3.72                       # one guest floor
TOP = 89.0
TERRACE = SOFFIT + 11 * STEP
GARDENS = [SOFFIT + 4 * STEP * i for i in range(3)]
WEST, EAST = 60.6, -60.6

PLACE = dict(
    name="Parkroyal Collection Pickering",
    at=[103.846402, 1.285618],
    angle=151.8,
    group="attraction",
    view=[0, 0, 36, 17.9, 60, 232],
    detail=52,
    replace=[[EAST, -17.5, WEST, 16.5]],
    lot=dict(ground=[EAST - 1, -18.5, WEST + 1, 17.5], surface="plaza"),
)

GLASS = glass("3e5461")
ROOM = window("4a5a5f")
MULLION = metal("8b9a9f")
SPANDREL = metal("59686f")
CONCRETE = "cfccc2"
LIP = washed("d9d5ca")
SHADOW = "6f6c66"
SOFFITS = washed("c9c1b1")
COLUMN = "b3b1aa"
TIMBER = "9a6a45"
GREEN = leaf("5d8a45")
DEEP = leaf("456f3a")
ROOF = "8f9392"
PANELS = glass("26364f")
CAGES = ("c2563c", "b9a545", "5f8596")


def lively(*key):
    """A repeatable scatter in 0..1 for occupied rooms and mullions."""
    v = 17
    for k in key:
        v = (v * 131 + int(k) * 37 + 11) % 9973
    return (v * v % 9973) / 9973


def smooth(points, n):
    """Pass a rounded open curve through the points."""
    if n < 2:
        return list(points)
    out = []
    for i in range(len(points) - 1):
        p = [points[max(0, min(len(points) - 1, i + k))] for k in (-1, 0, 1, 2)]
        for j in range(n):
            t = j / n
            out.append(tuple(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t
                                   + (3 * b - a - 3 * c + d) * t ** 3) for a, b, c, d in zip(*p)))
    return out + [points[-1]]


def inset(curve, by):
    """Move an open curve to its left, keeping its ends on the same walls."""
    out = []
    for i, (x, y) in enumerate(curve):
        a, b = curve[max(0, i - 1)], curve[min(len(curve) - 1, i + 1)]
        dx, dy = b[0] - a[0], b[1] - a[1]
        d = hypot(dx, dy)
        out.append((x if i in (0, len(curve) - 1) else x - dy / d * by, y + dx / d * by))
    return out


def ribbon(m, curve, z, top, tint):
    for a, b in zip(curve, curve[1:]):
        m.quad((*a, z), (*b, z), (*b, top), (*a, top), tint)


def under(m, ring, z, tint):
    """A ceiling, seen from the street."""
    start = len(m.faces)
    m.cap(ring, z, tint)
    m.faces[start:] = [(a, c, b, t) for a, b, c, t in m.faces[start:]]


def facade(m, a, b, z0, floors, bays, seed):
    """Dark glazing with panels that shift from floor to floor."""
    w = m.wall(a, b)
    bay = w.length / bays
    m.quad(w.pt(0, z0), w.pt(w.length, z0), w.pt(w.length, z0 + floors * STEP),
           w.pt(0, z0 + floors * STEP), GLASS)
    for f in range(floors):
        z = z0 + f * STEP
        if m.detail or f % 2 == 0:
            w.panel(w.length / 2, z, w.length, .42, SPANDREL, .07)
        # The same panel rhythm on every wing, with different rooms occupied.
        if m.detail:
            for i in range(bays):
                s = (i + .16 + .25 * int(3 * lively(i, f % 4))) * bay
                w.panel(s, z + .42, .17, STEP - .42, MULLION, .09)
    for f in range(floors):
        for i in range(bays):
            if lively(seed, f, i) < .17:
                w.panel((i + .5) * bay, z0 + f * STEP + .75, bay * .62, 2.35, ROOM, .05)


def wing(m, k, x):
    a, b = x - HALF, x + HALF
    ring = [(a, FRONT), (b, FRONT), (b, BACK), (a, BACK)]
    facade(m, ring[0], ring[1], SOFFIT, 12, 6, 10 * k + 1)
    facade(m, ring[1], ring[2], SOFFIT, 12, 9, 10 * k + 2)
    facade(m, ring[2], ring[3], SOFFIT, 12, 6, 10 * k + 3)
    facade(m, ring[3], ring[0], SOFFIT, 12, 9, 10 * k + 4)
    z = SOFFIT + 12 * STEP
    # A blank glazed crown hides the plant.
    m.sides(ring, z, ring, TOP, GLASS)
    inner = rectangle(x, 0, 2 * HALF - .8, BACK - FRONT - .8)
    m.cap(ring, TOP, MULLION, [inner])
    for p, q in zip(inner, inner[1:] + inner[:1]):
        m.quad((*q, TOP - 1.7), (*p, TOP - 1.7), (*p, TOP), (*q, TOP), SPANDREL)
    m.cap(inner, TOP - 1.7, ROOF)
    m.box(x, 5.5, TOP - 1.7, 8, 7, 1.5, CONCRETE, bottom=False)
    for r in range(3):
        m.box(x, -12.5 + 4.1 * r, TOP - 1.7, 12.5, 3.1, .5, PANELS, bottom=False)
    if m.detail:
        for s in (-1, 1):
            m.column(x + 2 * s, 12.5, TOP - 1.7, 1.1, 1.1, "a9adab", 8)
        for i in range(7):
            m.box(a + 2 * HALF * i / 6, FRONT - .05, z, .16, .14, TOP - z, MULLION, bottom=False)
            m.box(a + 2 * HALF * i / 6, BACK + .05, z, .16, .14, TOP - z, MULLION, bottom=False)
    under(m, ring, SOFFIT, SOFFITS)
    # Tall round columns lift the rooms over the terrace.
    for dx in (-6.3, 6.3):
        for y in (-13.6, -5, 4, 13.6):
            m.column(x + dx, y, DECK, .7, SOFFIT - DECK, COLUMN, 8 if m.detail else 4, cap=False)
    m.box(x, 5, DECK, 7.4, 11, SOFFIT - DECK, "8d8880", top=False, bottom=False)
    if m.detail:
        w = m.wall((x - 3.7, -.5), (x + 3.7, -.5))
        for i in range(5):
            for j in range(6):
                w.panel(.74 + 1.48 * i, DECK + 2 * j, 1.36, 1.9,
                        ("a39c91", "77726c", "bdb6aa")[int(3 * lively(k, i, j))], .04)


# Fraction across the opening and depth, one way round. Alternate levels flip.
EDGE = [(0, -15.2), (.09, -15.0), (.14, -12.6), (.115, -9.4), (.15, -5.6), (.24, -3.3),
        (.37, -2.2), (.5, -2.9), (.64, -1.9), (.77, -3.5), (.86, -6.2), (.885, -10),
        (.93, -13.9), (1, -14.6)]


def tray(m, x0, x1, z, level, flip):
    """A planted balcony sweeping from one wing to the next."""
    pts = [(1 - t, y) for t, y in EDGE[::-1]] if flip else EDGE
    pts = [(x0 + (x1 - x0) * t, y + (.55 * sin(9 * t + 2 * level) if 0 < t < 1 else 0)) for t, y in pts]
    n = 3 if m.detail else 1
    outer = smooth(pts, n)
    back = [(x1, ROOM0), (x0, ROOM0)]
    # Three contour layers step in towards the ceiling.
    layers = ((-.15, 1.0, 0), (-.95, -.3, .75), (-1.75, -1.1, 1.5)) if m.detail else ((-1.75, 1.0, 0),)
    for lo, hi, by in layers:
        c = inset(outer, by)
        ribbon(m, c, z + lo, z + hi, LIP)
        under(m, c + back, z + lo, SOFFITS)
    rim = inset(outer, .4)
    for a, b, c, d in zip(outer, outer[1:], rim[1:], rim):
        m.quad((*a, z + 1), (*b, z + 1), (*c, z + 1), (*d, z + 1), CONCRETE)
    m.cap(rim + back, z + .9, GREEN)
    # Low planting in two loose drifts gives the garden depth at any distance.
    for i in range(2, len(EDGE) - 2, 1 if m.detail else 3):
        x, y = pts[i]
        r = 1.0 + .5 * lively(level, i, flip)
        m.column(x + (1.4 if i < 5 else -1.4 if i > 9 else 0) * (-1), y + (2.0 if 4 < i < 10 else .6),
                 z + .85, r, 1.5, DEEP, 6 if m.detail else 4, upper=r * .45)
    for i, h in ((1, 5.2), (4, 6.2), (6, 4.6), (8, 5.4), (11, 6)):
        x, y = pts[i]
        side = -1.9 if i < 5 else 1.9 if i > 9 else 0
        m.tree(x + side, y + (2.2 if side == 0 else .8), z + .9, h, "palm" if i % 2 == 0 else "")


def rear(m, x0, x1, z, level):
    pts = [(x1 - (x1 - x0) * i / 8, BACK - .7 + .75 * sin(2.1 * i + level)) for i in range(9)]
    c = smooth(pts, 2 if m.detail else 1)
    back = [(x0, WALK), (x1, WALK)]
    ribbon(m, c, z - .8, z + 1, LIP)
    under(m, c + back, z - .8, SOFFITS)
    m.cap(c + back, z + 1, GREEN)


def link(m, k, x0, x1):
    """Guest rooms between two wings, the garden trays and the rear corridor."""
    floors = 11
    facade(m, (x0, ROOM0), (x1, ROOM0), SOFFIT, floors, 8, 60 + k)
    m.quad((x1, ROOM1, SOFFIT), (x0, ROOM1, SOFFIT), (x0, ROOM1, TERRACE), (x1, ROOM1, TERRACE), TIMBER)
    m.quad((x0, ROOM0, SOFFIT), (x0, WALK, SOFFIT), (x1, WALK, SOFFIT), (x1, ROOM0, SOFFIT), SOFFITS)
    mid, wide = (x0 + x1) / 2, x1 - x0
    for f in range(floors + 1):
        z = SOFFIT + f * STEP
        m.box(mid, (ROOM1 + WALK) / 2, z - .3, wide, WALK - ROOM1, .36, CONCRETE)
        if f < floors and m.detail:
            m.box(mid, WALK, z + .06, wide, .1, 1.0, SPANDREL, bottom=False)
            for i in range(4):
                if lively(k, f, i) < .4:
                    m.box(x0 + wide * (i + .5) / 4, ROOM1 + .08, z + 2.1, .5, .16, .25, warm("e8cf9e"))
    for i in range(5):
        m.box(x0 + wide * (i + .5) / 5, WALK - .35, SOFFIT, .6, .6, TERRACE - SOFFIT, COLUMN, top=False, bottom=False)
    for i, z in enumerate(GARDENS):
        tray(m, x0, x1, z, i + 3 * k, (i + k) % 2)
        rear(m, x0, x1, z, i + 2 * k)
    # The roof garden sits below the crowns of the wings.
    m.cap([(x0, ROOM0), (x1, ROOM0), (x1, WALK), (x0, WALK)], TERRACE + .08, GREEN)
    m.box(mid, ROOM0 - .5, TERRACE - .7, wide, 1.6, 1.6, LIP)
    for i in range(5):
        m.tree(x0 + wide * (i + .5) / 5, 6 + (i % 2) * 2, TERRACE + .1, 4 + i % 3 * .5, "palm" if i % 2 else "")
    for i in range(4):
        m.column(x0 + wide * (i + .5) / 4, -1.5, DECK, .7, SOFFIT - DECK - 1.7, COLUMN, 8 if m.detail else 4, cap=False)
        m.column(x0 + wide * (i + .5) / 4, 11, DECK, .7, SOFFIT - DECK, COLUMN, 8 if m.detail else 4, cap=False)


def strata(m, layer, back=0.0):
    """One contour of the podium, a rounded block with a wandering edge."""
    n = 3 if m.detail else 2
    x0, x1 = EAST + .4, WEST - .4
    y0, y1 = -17.0, 16.0
    pts = []
    count = 15
    for i in range(count + 1):
        t = i / count
        ease = min(1, min(t, 1 - t) * 9)
        dip = 1.6 * sin(11.3 * t + .55 * layer) + 1.2 * sin(23 * t - .8 * layer + 1)
        pts.append((x0 + 2.2 + (x1 - x0 - 4.4) * t, y0 + back + max(0, 1.3 + dip) * ease))
    front = smooth(pts, n)
    side = back * .35
    ring = front + [(x1 - side, y0 + back + 3), (x1 - side - .5 * (layer % 3), 0), (x1 - side, y1 - 2.5), (x1 - side - 2, y1),
                    *[(x1 - 12 - 12 * j, y1 - .7 + .7 * sin(2.3 * j + .7 * layer)) for j in range(9 if m.detail else 0)],
                    (x0 + side + 2, y1), (x0 + side, y1 - 2.5), (x0 + side + .5 * (layer % 3), 0), (x0 + side, y0 + back + 3)]
    return ring


def podium(m):
    # Lobby glazing stands well behind the street colonnade.
    lobby = [(-46, -7.5), (44, -7.5), (44, 6), (-46, 6)]
    m.sides(lobby, .1, lobby, 14, curtain("5c6f73"))
    m.box(0, 11, 0, 112, 9.6, 13.35, "9d988e", bottom=False)
    for x in range(-50, 56, 10):
        m.box(x, BACK + -.12, 1.0, 5, .14, 3.4, "6d6963", bottom=False)
    # Contour layers step out from the lobby to the street edge.
    steps = (8.2, 5.6, 3.2, 1.4, .3, 0, .9, .2, .3) if m.detail else (8.2, 4.2, 1.2, 0, .3)
    height = (DECK - 13.4) / len(steps)
    for i, back in enumerate(steps):
        ring = strata(m, i if m.detail else i * 2, back)
        z = 13.4 + i * height
        lip = height * (.64 if m.detail else .72)
        m.sides(ring, z, ring, z + lip, LIP)
        under(m, ring, z, SOFFITS)
        last = i == len(steps) - 1
        m.cap(ring, z + (height if last else lip), GREEN if last or i > len(steps) * .55 else CONCRETE)
        if last:
            m.sides(ring, z + lip, ring, DECK, LIP)
        else:
            core = rectangle(0, .7 + back / 2, WEST - EAST - 8.5 - back * .7, 26.6 - back)
            m.sides(core, z + lip, core, z + height, SHADOW)
    # Slender round columns along the pavement.
    for i in range(14):
        x = -56 + 112 * i / 13
        m.column(x, -14.2, 0, .72, 18.5, COLUMN, 10 if m.detail else 4, cap=False)
        if m.detail and i % 2:
            m.light(x, -11.5, 9, 7, "ffd9a0")
    if m.detail:
        for i in range(10):
            m.column(-42 + 84 * i / 9, -9.2, 0, .6, 14, COLUMN, 8, cap=False)
    # Covered walk, reflecting pool and street planting.
    m.box(0, -16.7, 3.3, 92, 2.0, .22, metal("555b5c"))
    m.quad((-44, -13, .1), (30, -13, .1), (30, -10.2, .1), (-44, -10.2, .1), water("3f5a5c"))
    for i in range(11):
        m.tree(-46 + 9 * i, -12, .1, 5.2 + i % 3 * .6, "")


def terrace(m):
    """Pools, timber decks and the birdcage cabanas under the raised wings."""
    z = DECK + .06
    for x0, x1 in ((-41, -10), (10, 41)):
        m.quad((x0, -13.4, z), (x1, -13.4, z), (x1, -3, z), (x0, -3, z), TIMBER)
        m.quad((x0 + 2, -12.6, z + .08), (x1 - 3, -12.6, z + .08), (x1 - 3, -8, z + .08), (x0 + 2, -8, z + .08), water("4da0b0"))
    n = 8 if m.detail else 4
    for i, x in enumerate((-37, -26, -15, 15, 26, 37)):
        tint = CAGES[i % 3]
        y = -14.3
        profile = ((1.7, 0), (2.1, 1.7), (1.6, 3.4), (.5, 5.9))
        m.column(x, y, DECK, 2.1, .3, TIMBER, n)
        if m.detail:
            for j in range(n):
                a = tau * j / n
                m.rail([(x + r * cos(a), y + r * sin(a), DECK + .3 + h) for r, h in profile], .07, tint, 3)
        else:
            m.lathe(x, y, [(r, DECK + .3 + h) for r, h in profile], tint, n)
        m.column(x, y, DECK + 6.1, .55, .2, tint, n)
        m.light(x, y, DECK + 2, 4, "ffc987")
    for i in range(9):
        x = -48 + 12 * i
        m.box(x, 9, DECK, 7.5, 2.6, 1.1, DEEP, bottom=False)
    for i in range(12):
        x = -54 + 108 * i / 11
        m.tree(x, 13.2, DECK, 4.5 + i % 3, "palm" if i % 2 else "")
        if i not in (2, 3, 4, 7, 8, 9):
            m.tree(x, -13.5, DECK, 4.2 + i % 2, "palm")


def build(m):
    podium(m)
    terrace(m)
    for k, x in enumerate(WINGS):
        wing(m, k, x)
    for k, (a, b) in enumerate(zip(WINGS, WINGS[1:])):
        link(m, k, a + HALF, b - HALF)
