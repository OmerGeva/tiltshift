"""Optum Madison Center, 904 7th Avenue. +X runs southeast to Marion Street.

7th Avenue lies on the negative Y side. Heights start at the average grade there.
"""
from math import hypot

from art import (ashlar, along, clear_glass, edges, glass, leaf, metal, pavers, rectangle,
                 standing_seam, warm)

# Upper floors, counterclockwise. The avenue front bends at BEND. A slot at each
# end separates the avenue wing from the taller-edged uphill wing.
WEST, BEND, SOUTH = (-33.6, -16.2), (-10.4, -18.6), (33.3, -13.1)
OUTLINE = [WEST, BEND, SOUTH, (33.3, -6.5), (31.2, -6.5), (31.2, -3.9), (34, -3.9),
           (34, 18.1), (-34, 18.1), (-34, -5.9), (-31.2, -5.9), (-31.2, -8.3), (-33.6, -8.3)]
PAVILION = [(28, -10.6), (38.7, -10.6), (38.7, -3.1), (28, -3.1)]
LOT = [(-35.2, -17.6), (-10.4, -20.2), (11, -18.6), (39.7, -18.2), (42, -10),
       (42, -2), (39.2, 5.2), (35.2, 5.2), (35.2, 18.2), (-35.2, 18.2)]

PLACE = dict(name="Optum Madison Center", at=[-122.32894736, 47.60728093], angle=-58.2,
             view=[2, -2, 17, 18.5, 57, -10], detail=60,
             replace=[OUTLINE[:3] + [(33.3, -10.6), (38.7, -10.6), (38.7, -3.1), (34, -3.1)]
                      + OUTLINE[7:]],
             lot=dict(ground=LOT, surface="plaza"))

SOFFIT, ROOF, PARAPET = 10.5, 38.2, 38.9
STOREY = 3.77
FLOORS = [10.75 + STOREY * k for k in range(8)]
VISION = glass("6b9cb5")
SPANDREL = glass("9cc0d0")
DEEP = glass("3c5b6b")
LEDGE = metal("5a5e63")
FRAME = metal("6a6966")
MULLION = metal("7f97a4")
STONE = ashlar("cbb99f")
COPING = ashlar("ddd0ba")
CONCRETE = "aaa398"
MEMBRANE = "d8d6cf"
SCREEN = standing_seam("b9bdbd")
EQUIPMENT = metal("9ba2a3")
LOUVER = metal("6b6e6d")
OFFICE = ("cfc6a8", "d9c79a", "c3c4b4")


def offset(ring, d):
    """Mitred copy of a counterclockwise ring, positive outward."""
    out = []
    for i, (x, y) in enumerate(ring):
        (a, b), (c, e) = ring[i - 1], ring[(i + 1) % len(ring)]
        ux, uy = x - a, y - b
        vx, vy = c - x, e - y
        p, q = hypot(ux, uy), hypot(vx, vy)
        nx, ny, mx, my = uy / p, -ux / p, vy / q, -vx / q
        k = d / (1 + nx * mx + ny * my)
        out.append((x + (nx + mx) * k, y + (ny + my) * k))
    return out


def ledge(m, ring, z, h, out, tint):
    """Projecting sill around the building. The far view keeps its face."""
    outer = offset(ring, out)
    m.sides(outer, z, outer, z + h, tint)
    if m.detail:
        for (a, b), (c, d) in zip(edges(ring), edges(outer)):
            m.quad((*c, z + h), (*d, z + h), (*b, z + h), (*a, z + h), tint)
            m.quad((*a, z), (*b, z), (*d, z), (*c, z), tint)


def parapet(m, ring, z, top, thick, tint):
    inner = offset(ring, -thick)
    m.sides(ring, z, ring, top, tint)
    for (a, b), (c, d) in zip(edges(ring), edges(inner)):
        m.quad((*a, top), (*b, top), (*d, top), (*c, top), tint)
        m.quad((*d, ROOF), (*c, ROOF), (*c, top), (*d, top), tint)


def balcony_ring():
    """The avenue wing is hollowed out for a stack of balconies beside the bend."""
    length = hypot(BEND[0] - WEST[0], BEND[1] - WEST[1])
    dx, dy = (BEND[0] - WEST[0]) / length, (BEND[1] - WEST[1]) / length
    a, b = along(WEST, BEND, 1 - 6.3 / length), along(WEST, BEND, 1 - .7 / length)
    c, d = (b[0] - dy * 2.3, b[1] + dx * 2.3), (a[0] - dy * 2.3, a[1] + dx * 2.3)
    return [WEST, a, d, c, b] + OUTLINE[1:], [a, b, c, d]


def occupied(face, floor, bay):
    """Small groups of rooms, repeated exactly in both views."""
    group = (face * 7 + floor * 13 + (bay // 3) * 5 + (bay // 3) * floor * 3) % 23
    return group < 4 and (bay * 5 + floor * 3 + face) % 7 < 4


def tower(m):
    hollow, pocket = balcony_ring()
    low, high = FLOORS[2], FLOORS[6] + .7
    m.sides(OUTLINE, SOFFIT, OUTLINE, low, SPANDREL)
    m.sides(hollow, low, hollow, high, SPANDREL)
    m.sides(OUTLINE, high, OUTLINE, ROOF, SPANDREL)
    m.cap(OUTLINE, ROOF, MEMBRANE)
    m.cap(pocket, low, CONCRETE)
    m.quad(*[(*p, high) for p in pocket[::-1]], CONCRETE)
    for k in range(3, 7):
        z = FLOORS[k] if k < 6 else None
        if z:
            slab = offset(pocket, -.02)
            m.prism(slab, z, z + .32, CONCRETE, bottom=True)
    # Dark timber-toned lining, with one lit door on alternate levels.
    a, b, c, d = pocket
    for p, q in ((d, c), (a, d), (c, b)):
        lining = m.wall(p, q)
        lining.panel(lining.length / 2, low, lining.length - .02, high - low, "755f50", .03)
    back = m.wall(d, c)
    for k in range(2, 6):
        back.panel(back.length * .5, FLOORS[k] + .35, 4.2, 2.6, DEEP, .06)
        if k in (3, 5):
            back.panel(back.length * .66, FLOORS[k] + .4, 1.5, 2.4, warm("d8bd86"), .1)
    if m.detail:
        a, b = pocket[:2]
        for z in [low] + [FLOORS[k] + .32 for k in (3, 4, 5)]:
            rail = m.wall(a, b)
            rail.panel(rail.length / 2, z, rail.length, 1.05, clear_glass("9fc0cc"), -.12)
            rail.box(rail.length / 2, z + 1.05, rail.length, .08, .08, FRAME, -.12)

    for i, face in enumerate(m.walls(OUTLINE)):
        slot = face.length < 3 and i not in (2,)
        count = max(1, round(face.length / 1.5))
        bay = face.length / count
        for k in range(7):
            z, h = FLOORS[k] + 1.5, STOREY - 1.5
            hole = i == 0 and 2 <= k <= 5
            width = face.length - (6.3 if hole else 0)
            face.panel(width / 2, z, width - .06, h, DEEP if slot else VISION, .04)
            for j in range(count):
                s = bay * (j + .5)
                if s + bay / 2 > width + .05:
                    continue
                if slot:
                    lit = i in (4, 10) and (k * 5 + i) % 7 < 3
                else:
                    lit = occupied(i, k, j)
                if lit:
                    face.panel(s, z + .08, bay - .16, h - .16, warm(OFFICE[(j + k) % 3]), .08)
        if m.detail and not slot:
            for j in range(1, count):
                s = bay * j
                spans = [(SOFFIT, PARAPET - .9)]
                if i == 0 and s > face.length - 6.4:
                    spans = [(SOFFIT, low), (high, PARAPET - .9)]
                for z0, z1 in spans:
                    face.panel(s, z0, .13, z1 - z0, MULLION, .2)

    # Paired horizontal sills give the glass its strongest rhythm.
    for k, z in enumerate(FLOORS):
        ring = hollow if 2 < k < 6 else OUTLINE
        ledge(m, ring, z, .2, .3, LEDGE)
        if k < 7:
            ledge(m, ring, z + 1.25, .17, .25, LEDGE)
    parapet(m, offset(OUTLINE, .32), 38, PARAPET, .45, metal("8d9093"))

    # A darker frame turns down the outer corners of the uphill wing.
    for x, s in ((34, 1), (-34, -1)):
        m.box(x + s * .04, 17.78, 7.4, .72, .8, PARAPET - 7.4 + .06, FRAME)
        m.box(x + s * .08, 7.1, 37.5, .8, 21.36, 1.5, FRAME)


def rooftop(m):
    main = [(-7.3, -5.2), (10, -3.6), (10, 9.3), (-7.3, 9.3)]
    m.prism(main, ROOF, 43.6, SCREEN, cap=MEMBRANE)
    m.prism([(-18.3, -2.7), (-16, -2.7), (-16, -5.4), (-7.3, -5.2), (-7.3, 4.7), (-18.3, 4.7)],
            ROOF, 41.3, SCREEN, cap=MEMBRANE)
    m.box(-17.9, 1.6, 41.3, .5, 6, .8, SCREEN)
    # The southeast yard is open to the sky inside its screen.
    yard = [(10, -3.55), (21.6, -2.5), (21.6, 9.3), (10, 9.3)]
    for a, b in list(edges(yard))[:3]:
        wall = m.wall(a, b)
        wall.box(wall.length / 2, ROOF, wall.length, .3, 3.9, SCREEN, -.15)
    m.box(16.4, 2.6, ROOF, 3.6, 7, 4, EQUIPMENT)
    m.box(11.6, 2.4, ROOF, 2.6, 5.4, 3, EQUIPMENT)
    if m.detail:
        ledge(m, main, 43.35, .3, .1, FRAME)
        for y in (.8, 4.4):
            m.column(16.4, y, 42.2, 1.25, .35, LOUVER, 12)
            m.column(16.4, y, 42.56, .95, .02, "3c4347", 12)
        m.box(12.8, 7.4, ROOF, 3, 1.4, 3.4, EQUIPMENT)
        m.box(4, 1, 43.6, 1.6, 1.6, .6, EQUIPMENT)
        m.box(-12.5, 1.3, 41.3, 2.2, 1.6, .7, EQUIPMENT)
        for x in (-26, 26):
            m.box(x, 6, ROOF, .9, .9, .5, EQUIPMENT)


def base(m):
    # Lobby and lower offices sit back behind a colonnade on 7th Avenue.
    room = [(-33.3, -12.7), (-10.8, -15), (28.6, -10.1), (31, -10.1), (31, -3.9), (33.9, -3.9),
            (33.9, 18), (-33.9, 18), (-33.9, -5.9), (-33.3, -5.9)]
    m.prism(room, 0, SOFFIT, STONE, cap=False)
    m.cap(OUTLINE[::-1], SOFFIT, "7b7a77")
    walls = m.walls(room)
    for i in (0, 1):
        face = walls[i]
        count = round(face.length / 2.2)
        step = face.length / count
        for z, h in ((.25, 4.45), (5.65, 4.4)):
            face.panel(face.length / 2, z, face.length - .3, h, DEEP, .05)
            for j in range(count):
                if (j * 5 + i * 3 + int(z)) % 11 < 3:
                    face.panel(step * (j + .5), z + .1, step - .2, h * .62, warm("d8bd86"), .1)
        if m.detail:
            for j in range(1, count):
                face.panel(step * j, .25, .12, 9.8, MULLION, .14)
            for z in (3.1, 8.2):
                face.panel(face.length / 2, z, face.length - .3, .12, MULLION, .17)
        shelf = face.length - (3.8 if i else 0)
        face.box(shelf / 2, 4.95, shelf, 1.9, .4, LEDGE, .95)
    # Eight piers, set just inside the glass line.
    for x in (-31.8, -22.5, -12.6, -3.7, 5.2, 14.1, 23, 31.4):
        t = (x + 33.6) / 23.2 if x < BEND[0] else (x - BEND[0]) / 43.7
        a, b = (WEST, BEND) if x < BEND[0] else (BEND, SOUTH)
        y = along(a, b, t)[1] + 1.05
        m.box(x, y, 0, 1.25, 1.25, SOFFIT, CONCRETE, top=False, bottom=False)
        if m.detail:
            m.box(x, y, 5, 1.4, 1.4, .3, "beb7ab")

    # Uphill wing, both ends and the service side.
    for i, start in ((5, 0), (6, 0), (7, 0)):
        face = walls[i]
        face.panel(face.length / 2, 7.4, face.length - 1, 2.4, VISION, .06)
        n = round(face.length / 3)
        for j in range(n):
            if (j * 4 + i) % 9 < 2:
                face.panel(face.length * (j + .5) / n, 7.55, face.length / n - .3, 2.1,
                           warm(OFFICE[j % 3]), .1)
        if m.detail:
            for j in range(1, n):
                face.panel(face.length * j / n, 7.4, .1, 2.4, MULLION, .13)
            face.box(face.length / 2, 7.15, face.length, .3, .22, COPING, .08)
    face = walls[5]
    face.panel(10.4, 3.3, 8.4, 2.7, LOUVER, .08)
    if m.detail:
        for j in range(6):
            face.box(10.4, 3.5 + j * .42, 8.4, .12, .1, "8b8d8a", .13)
    face = walls[6]
    for s, w in ((12, 6.5), (24, 5), (47, 8)):
        face.panel(s, .15, w, 3.7, LOUVER, .08)
        if m.detail:
            for j in range(5):
                face.panel(s, .8 + j * .62, w, .07, "8b8d8a", .12)
    face = walls[7]
    for s in (5.5, 12, 18.5):
        face.panel(s, .7, 4.4, 4.6, DEEP, .07)
        if m.detail:
            for d in (-.75, .75):
                face.panel(s + d, .7, .1, 4.6, MULLION, .11)


def entrance(m):
    # Tall glazed lobby at Marion Street and 7th Avenue.
    m.box(28.7, -9.3, 0, 7.5, 3.6, 8.05, STONE, top=COPING)
    glazed = [(32.45, -10.6), (38.7, -10.6), (38.7, -3.1), (32.45, -3.1)]
    m.prism(glazed, 0, 7.75, glass("7397a3"), cap=MEMBRANE)
    ledge(m, glazed, 7.6, .42, .12, FRAME)
    m.cap(offset(glazed, .12), 8.02, MEMBRANE)
    for i, face in enumerate(m.walls(glazed)[:3]):
        n = max(3, round(face.length / 1.55))
        step = face.length / n
        for j in range(n):
            for r, (z, h) in enumerate(((.12, 2.4), (2.67, 2.2), (5.02, 2.4))):
                if (i + j + r) % 3 and r < 2:
                    face.panel(step * (j + .5), z, step - .14, h, warm("dca25c"), .05)
        if m.detail:
            for j in range(n + 1):
                face.panel(min(max(step * j, .06), face.length - .06), 0, .12, 7.6, MULLION, .1)
            for z in (2.52, 4.9):
                face.panel(face.length / 2, z, face.length, .12, MULLION, .13)
    m.box(40.1, -6.7, 2.6, 2.9, 5, .24, metal("8b9192"))
    for y in (-8.9, -4.5):
        m.box(41.3, y, 0, .14, .14, 2.6, FRAME)
    m.light(40.2, -6.7, .9, 2.6, "ffc98a")
    if m.detail:
        m.box(38.86, -6.7, .02, .16, 2.3, 2.3, FRAME)
        for y in (-7.25, -6.15):
            m.box(38.97, y, .08, .06, .94, 2.1, clear_glass("b9d2d4"))

    # Raised planted terrace retained by stone along the avenue.
    terrace = [(11.6, -17), (37.9, -17), (37.9, -11.3), (28.7, -11.3), (11.6, -13.6)]
    m.prism(terrace, 0, 1.5, STONE, cap=pavers("b9b0a1"))
    m.box(24.75, -16.8, 1.5, 26.3, .4, .28, COPING)
    m.box(37.7, -14.05, 1.5, .4, 5.1, .28, COPING)
    m.box(36.6, 1.9, 0, 4.4, 5.2, 1.5, STONE, top="6d7a55")
    m.box(30.4, -15.6, 1.5, 11.8, 1.5, .3, leaf("5d7a4c"))
    m.box(17.6, -15.8, 1.5, 9, 1.2, .3, leaf("5d7a4c"))
    if m.detail:
        for j in range(9):
            m.ellipsoid(25.3 + j * 1.28, -15.6, 2.05, .62, .6, .5, leaf("4f7044" if j % 2 else "678653"), 6, 4)
        for j in range(4):
            m.ellipsoid(35.5 + (j % 2) * 2, .6 + (j // 2) * 2.5, 1.9, .8, .8, .7, leaf("56774a"), 6, 4)


def build(m):
    m.prism(LOT, .02, .08, pavers("bcb8af"))
    base(m)
    tower(m)
    rooftop(m)
    entrance(m)
