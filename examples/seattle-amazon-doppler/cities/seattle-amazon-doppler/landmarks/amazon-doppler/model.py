"""Doppler, 2021 7th Avenue, Seattle. An original rendering from USGS lidar.

X runs along the slabs toward 7th and Westlake, Y toward Lenora Street, and
Virginia Street is on the negative Y side. Zero is the 7th Avenue sidewalk.
"""
from math import hypot
from random import Random
from art import glass, clear_glass, metal, warm, turf, pavers, along, circle, edges

STEP = [(-43.2, -41.3), (20.9, -41.3), (20.9, -14.95), (-43.2, -14.95)]
SLAB = [(-47.6, -52.45), (11.35, -52.45), (11.35, -25.9), (-47.6, -25.9)]
ANNEX = [(-43.3, -72.0), (-22.8, -72.0), (-19, -52.3), (-43.3, -52.3)]
PODIUM = [(-48.1, -72.2), (-14, -72.2), (-10.4, -71.5), (-7.6, -70), (-4.1, -67),
          (3.1, -59), (9.2, -51), (12.4, -47), (13.6, -44), (13.8, -41),
          (13.8, -26), (-48.1, -26)]
HALL = [(-47.9, -.35), (23, -.35), (23, 36.9), (-47.9, 36.9)]
CROWN = [(-44.4, -.2), (19.7, -.2), (22.1, 36.75), (-46.6, 36.75)]

PLACE = dict(
    name="Amazon Doppler",
    at=[-122.3386, 47.6153],
    angle=49,
    view=[-13, -20, 70, 17.05, 60, 202],
    replace=[PODIUM[:10] + [(20.9, -41.3), (20.9, -14.95), (-43.2, -14.95), (-43.2, -26), (-48.1, -26)],
             HALL],
    lot=dict(
        ground=[(-49.3, -73.4), (-13.7, -73.4), (-9.6, -72.6), (-6.7, -71), (-3.2, -67.9),
                (4, -59.8), (13.4, -47.8), (15.2, -42.5), (22.1, -42.5), (22.1, -14.5),
                (24.2, -1), (24.2, 38.1), (-49.3, 38.1)],
        surface="plaza",
    ),
)

FLOOR, FIRST = 3.99, 1.05          # storey height and phase, both from the survey
GLASS = glass("33505c")
DARK = glass("24343f")
BLACK = metal("2b3036")
SPANDREL = "3a4a53"
STONE = "8e8b89"
DECK = "8d9296"
GREEN = ["a8b63a", "4e9660", "3f9f8b", "a8b63a", "4e9660", "c7702f"]
MIXED = ["3f9f8b", "4e9660", "cf9b31", "c7702f", "a8b63a"]
PINK = ["c2478f", "cf79b0", "c2478f", "bd5a40", "8a3b5e"]


def level(n):
    return FIRST + FLOOR * n


def inset(ring, d):
    """Move every edge of a convex counterclockwise ring inward."""
    out = []
    for i, p in enumerate(ring):
        a, b = ring[i - 1], ring[(i + 1) % len(ring)]
        u, v = (p[0] - a[0], p[1] - a[1]), (b[0] - p[0], b[1] - p[1])
        lu, lv = hypot(*u), hypot(*v)
        n1, n2 = (-u[1] / lu, u[0] / lu), (-v[1] / lv, v[0] / lv)
        k = d / (1 + n1[0] * n2[0] + n1[1] * n2[1])
        out.append((p[0] + k * (n1[0] + n2[0]), p[1] + k * (n1[1] + n2[1])))
    return out


def shell(m, ring, z, deck, top, paint, roof, rim=BLACK, width=.45):
    """Walls that rise past a sunken roof as a parapet."""
    inner = inset(ring, width)
    m.prism(ring, z, top, paint, cap=False)
    m.sides(inner[::-1], deck, inner[::-1], top, rim)
    m.cap(inner, deck, roof)
    for (a, b), (c, d) in zip(edges(ring), edges(inner)):
        m.quad((*a, top), (*b, top), (*d, top), (*c, top), rim)


def fin(m, wall, s, z, h, tint):
    if m.detail:
        a, b = s - .1, s + .1
        for p, q, r, t in ((a, .02, a, .5), (a, .5, b, .5), (b, .5, b, .02)):
            m.quad(wall.pt(p, z, q), wall.pt(r, z, t), wall.pt(r, z + h, t), wall.pt(p, z + h, q), tint)
        m.quad(wall.pt(a, z + h, .5), wall.pt(b, z + h, .5), wall.pt(b, z + h, .02), wall.pt(a, z + h, .02), tint)
    elif h > FLOOR:
        wall.panel(s, z, .42, h, tint, .16)


def facade(m, a, b, lo, hi, seed, tints=None, gap=(1, 3), cladding=0, rooms=.09, module=1.5):
    """Floor bands, staggered fins, opaque panels and a few occupied rooms.

    `lo` and `hi` count storeys. Both detail levels share one random pattern.
    """
    pick = Random(seed)
    wall = m.wall(a, b)
    bays = round(wall.length / module)
    w = wall.length / bays
    for n in range(lo, hi):
        if m.detail or n % 2 == 0:
            wall.panel(wall.length / 2, level(n) - .3, wall.length, .6, SPANDREL, .05)
    if m.detail:
        for i in range(1, bays):
            wall.panel(i * w, level(lo), .09, (hi - lo) * FLOOR - .4, "1f2a31", .035)
    blocked = set()
    if cladding:
        for n in range(lo, hi):
            i = pick.randrange(3)
            while i < bays:
                run = pick.choice((1, 1, 2))
                run = min(run, bays - i)
                if pick.random() < cladding:
                    wall.panel((i + run / 2) * w, level(n) + .3, run * w - .12, FLOOR - .6,
                               pick.choice((STONE, "a19d99", "77777a")), .07)
                    blocked.update((n, j) for j in range(i, i + run))
                i += run + pick.choice((1, 1, 2))
    for n in range(lo, hi):
        for i in range(0, bays - 1, 2):
            if pick.random() < rooms and not {(n, i), (n, i + 1)} & blocked:
                wall.panel((i + 1) * w, level(n) + .45, 2 * w - .35, FLOOR - 1.05, warm("48626d"), .08)
    if tints:
        for i in range(bays + 1):
            n = lo + pick.randrange(gap[1] + 1)
            while n < hi:
                run = min(pick.choice((1, 2, 2, 3, 4)), hi - n)
                fin(m, wall, min(max(i * w, .15), wall.length - .15), level(n) + .1, run * FLOOR - .2, pick.choice(tints))
                n += run + pick.randint(*gap)


def tower(m):
    # Lower slab, on the Lenora side, from the street to its own roof.
    shell(m, STEP, 0, 135.85, 136.55, GLASS, DECK)
    a, b, c, d = STEP
    facade(m, c, d, 1, 34, 11, GREEN, (1, 3))
    facade(m, b, c, 1, 34, 12, MIXED, (2, 5))
    facade(m, (SLAB[1][0], b[1]), b, 1, 34, 13, PINK, (2, 5))
    facade(m, d, (d[0], SLAB[3][1]), 1, 34, 14, MIXED, (2, 6))

    # Taller slab. It hangs out over the podium on a recessed storey.
    m.box(-16.3, -38.7, 16.35, 53.8, 25.4, 4.65, DARK, top=False, bottom=False)
    m.quad(*[(x, y, 21) for x, y in SLAB[::-1]], BLACK)
    shell(m, SLAB, 21, 148.1, 156.7, GLASS, "777d82", metal("59636b"), .3)
    a, b, c, d = SLAB
    facade(m, a, b, 5, 39, 21, PINK, (2, 4))
    facade(m, d, a, 5, 39, 22, None, cladding=.72)
    facade(m, b, c, 34, 39, 23, PINK, (1, 4), rooms=0)
    facade(m, c, d, 34, 39, 24, PINK, (1, 4), rooms=0)
    facade(m, (STEP[0][0], d[1]), d, 5, 34, 25, MIXED, (2, 6), rooms=0, module=2.2)
    # Open frame around the top of the roof screen.
    for p, q in edges(inset(SLAB, .15)):
        n = round(hypot(q[0] - p[0], q[1] - p[1]) / 4.2)
        m.beam((*p, 158.75), (*q, 158.75), .16, BLACK, 4)
        for i in range(n):
            x, y = along(p, q, i / n)
            m.box(x, y, 156.7, .2, .2, 2.05, BLACK, top=False, bottom=False)


def roof(m):
    pale, grey = metal("c9ced0"), metal("9da5aa")
    z = 148.1
    m.box(-18, -34.5, z, 10.2, 13, 9.9, pale, bottom=False)
    m.box(-9.1, -34.5, z, 7.4, 13, 6.85, "d5d8d8", bottom=False)
    m.box(-38.6, -33.7, z, 7, 7.4, 5.1, grey, bottom=False)
    m.box(-29.2, -33.5, z, 11.4, 8.6, 3.4, grey, bottom=False)
    m.box(-3.1, -31, z, 4.2, 5.6, 5, grey, bottom=False)
    m.box(4.4, -34.5, z, 6.2, 9.4, 3.5, grey, bottom=False)
    m.box(-16.3, -43.5, z, 53.4, 6, 3.55, "a9adad", bottom=False)
    # Window-cleaning machine with its arm folded along the roof.
    m.box(-36.9, -43.5, 151.65, 2.2, 3.4, 3.2, "d8d9d5", bottom=False)
    m.box(-28.5, -43.5, 156.55, 18.8, .7, .7, "d8d9d5")
    m.box(-36.9, -43.5, 154.85, 1, 1, 1.9, "d8d9d5", bottom=False)
    for y in (-35.6, -31.8):
        m.column(-38.6, y, z + 5.1, 1.5, .7, BLACK, 12 if m.detail else 6)
    if m.detail:
        for i in range(6):
            m.box(-33.6 + i * 1.75, -33.5, z + 3.4, .9, 7.2, .3, "7d858a", bottom=False)
        for y in (-37.2, -34.4, -31.6):
            m.box(4.4, y, z + 3.5, 5, 1.6, .35, "7d858a", bottom=False)
        for x in (-20.2, -15.8):
            m.box(x, -34.5, 158, 2.4, 9, .25, "aab0b3", bottom=False)
        for x in range(-40, 10, 7):
            m.box(x, -47.6, z, .18, 1.6, 3.4, BLACK, bottom=False)


def podium(m):
    shell(m, PODIUM, 0, 16.35, 17.25, DARK, "9b9a93")
    for i, (a, b) in enumerate(edges(PODIUM[:10])):
        if i > 8 or hypot(b[0] - a[0], b[1] - a[1]) < 2.6:
            continue
        facade(m, a, b, 2, 4, 40 + i, MIXED, (0, 1), rooms=.25)
    facade(m, PODIUM[-1], PODIUM[0], 2, 4, 60, MIXED, (0, 1), rooms=.25)

    # Annex, with a planted terrace on its roof.
    shell(m, ANNEX, 16.35, 68.3, 69.2, GLASS, turf("6c8148"))
    a, b, c, d = ANNEX
    facade(m, a, b, 4, 17, 31, None, cladding=.8)
    facade(m, b, c, 4, 17, 32, MIXED, (3, 7))
    facade(m, d, a, 4, 17, 33, MIXED, (2, 6))
    n = 20 if m.detail else 9
    m.column(-32.5, -62.5, 68.3, 4.6, .1, pavers("cbbda3"), n)
    m.column(-32.5, -55.8, 68.3, 2.9, .12, pavers("d8cdb8"), n)
    for x, y, h in ((-41, -69.6, 2.6), (-37.5, -70, 2.1), (-27, -69.8, 3.1), (-24.8, -65, 2.4),
                    (-41.3, -61, 2.9), (-22.8, -58, 2.2)):
        m.tree(x, y, 68.3, h)
    # Planting behind the curved Westlake edge.
    bed = [(-11, -68.8), (-3.6, -64.6), (3, -57.2), (9, -49.4), (6.6, -48.2), (1, -55.6), (-5.4, -62.6), (-12, -66.6)]
    m.prism(bed, 16.35, 16.75, "6e6a62", cap=turf("647b45"))
    for x, y, h in ((-9.5, -67, 2.4), (-4.6, -63.8, 3.2), (.6, -58.2, 2.7), (4.4, -53.8, 3.3), (7.4, -50, 2.4)):
        m.tree(x, y, 16.75, h)


def street_level(m):
    """Lobby and shop fronts, with only some bays lit, below glass canopies."""
    pick = Random(7)
    base = inset(HALL, 1.2)
    fronts = [(PODIUM[-1], PODIUM[0]), (PODIUM[0], PODIUM[1]), (PODIUM[4], PODIUM[5]), (PODIUM[5], PODIUM[6]),
              (STEP[1], STEP[2]), (STEP[2], STEP[3]), (base[1], base[2]), (base[2], base[3]), (base[3], base[0])]
    for a, b in fronts:
        wall = m.wall(a, b)
        n = max(2, round(wall.length / 4.6))
        w = wall.length / n
        for i in range(n):
            if pick.random() < .42:
                wall.panel((i + .5) * w, .5, w - .5, 3.5, warm("6a6a62"), .06)
            if m.detail:
                wall.box(i * w + .15, 0, .28, .3, 4.9, BLACK, .06)
        if a not in base:
            wall.box(wall.length / 2, 4.75, wall.length, .3, .5, BLACK, .1)
    canopy = glass("668a8d")
    for x, y, z, w, d in ((-49, -49, 7.4, 1.7, 46), (-31, -73, 7.1, 34, 1.5), (21.8, -28, 6.6, 1.7, 26)):
        m.box(x, y, z, w, d, .2, canopy)
    for i in range(1, 7):
        wall = m.wall(PODIUM[i], PODIUM[i + 1])
        wall.box(wall.length / 2, 7.1, wall.length + .5, 1.5, .2, canopy, .76)


def hall(m):
    """Five-storey meeting center with a lawn on its roof."""
    base = inset(HALL, 1.2)
    m.prism(base, 0, 7, DARK, cap=False)
    m.quad(*[(*p, 7) for p in HALL[::-1]], "9c6544")
    m.prism(HALL, 7, 20.5, glass("2f4957"), cap=BLACK)
    shell(m, CROWN, 20.5, 25.05, 25.7, DARK, turf("5f7d3e"), width=.7)
    m.prism([(-46.0, 36), (-45.4, 24.5), (-34.5, 36)], 25.05, 25.12, turf("8b9550"))
    m.box(-36, 28, 25.05, 4, 4, 2.15, "d9dad4", bottom=False)
    pick = Random(5)
    for a, b in edges(HALL):
        wall = m.wall(a, b)
        n = round(wall.length / 4.6)
        w = wall.length / n
        for z, h in ((7.0, .7), (20.05, .5)):
            wall.panel(wall.length / 2, z, wall.length, h, BLACK, .06)
        for z in ((12.2, 13.6, 15, 16.4, 17.8) if m.detail else (12.2, 15, 17.8)):
            if m.detail:
                wall.box(wall.length / 2, z, wall.length, .5, .16, BLACK, .25)
            else:
                wall.panel(wall.length / 2, z, wall.length, .3, BLACK, .1)
        for i in range(n):
            for z, h in ((8.0, 3.8), (16.7, 3.1)):
                if pick.random() < .2:
                    wall.panel((i + .5) * w, z, w - .35, h, warm("4a606b"), .04)
            if m.detail:
                wall.panel(i * w + .1, 7.7, .14, 12.4, BLACK, .05)
    for a, b in edges(CROWN):
        wall = m.wall(a, b)
        n = round(wall.length / 3.1)
        for i in range(n if m.detail else 0):
            wall.panel((i + .5) * wall.length / n, 21.1, wall.length / n - .25, 3.9, glass("4a6573"), .05)


def passage(m):
    """Glass roof and footbridge between the meeting center and the tower."""
    m.box(-13, -7.7, .02, 66, 13.6, .08, pavers("a39f98"), bottom=False)
    m.box(-24.2, -.9, 25.05, 18.2, 6.2, 3.2, metal("4a5359"))
    m.box(-15, -8.95, 27.55, 37.2, 9.1, .1, clear_glass("a4c4c8"))
    for i in range(7):
        x = -33.3 + 6.08 * i
        end = -.2 if x > -15 else -4.05     # the western beams stop at the link roof
        m.box(x, (end - 13.6) / 2, 27.7, .3, end + 13.6, .6, BLACK)
        if i % 2 == 0:
            m.box(x, -12.9, 0, .5, .5, 27.7, BLACK, top=False, bottom=False)
    for y in (-13.2, -8.6, -4.6) if m.detail else (-13.2,):
        m.box(-15, y, 27.68, 37.4, .22, .3, BLACK)
    m.box(6, -7.6, 13, 3, 14.6, .45, BLACK)
    for x in (4.55, 7.45):
        m.box(x, -7.6, 13.45, .1, 14.6, 1.25, glass("6f8f94"))


def build(m):
    tower(m)
    roof(m)
    podium(m)
    street_level(m)
    hall(m)
    passage(m)
