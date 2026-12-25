"""The Villa Casa Casuarina, 1930, with its 1990s south wing and pool garden.

Ocean Drive is on the negative Y side and 11th Street on the negative X side.
Zero height is the Ocean Drive sidewalk. Extents and heights follow the 2024
federal lidar. The courtyard awning is shown half drawn, as it is retractable.
"""
from math import cos, pi, sin, tau

from art import (ashlar, ceramic, circle, clay, glass, leaf, metal, pavers,
                 turf, warm, water)

PLACE = dict(
    name="The Villa Casa Casuarina",
    at=[-80.130611, 25.782],
    angle=78.55,
    group="attraction",
    view=[-8, -1, 4, 19.45, 56, -52],
    detail=60,
    replace=[[-7.6, -14.2, 11.9, 17.9], [-29.2, 8.5, -7.6, 18.4]],
    lot=dict(ground=[-32.2, -21.9, 13.3, 18.9], surface="plaza"),
)

WALL = "efe6d5"
SHADE = "b7a991"
TRIM = "f8f2e6"
TILE = clay("ad5b40")
RIDGE = clay("964530")
CORAL = ashlar("c9b99c")
CORAL2 = ashlar("a89678")
DECK = "a08d7b"
PANE = glass("3d4c57")
LAMP = warm("3d4c57")
IRON = metal("24272b")
WOOD = "5a3425"
GREEN = "4f8a82"
CANVAS = "f6f3ec"
HEDGE = leaf("4c6e3a")
COPPER = metal("925c46")

W, E, S, N = -7.6, 11.9, -14.2, 17.9      # main block walls
CW, CE, CS, CN = -1.6, 5.7, -7.2, 10.2    # courtyard opening
AXIS = 2.05                               # entrance, courtyard and dome
FLOORS = .7, 4.55, 8.05


def slab(m, a, b, c, d, tint=TILE, edge=.16):
    """A tiled plane with its eave from A to B and ridge from C to D."""
    m.quad(a, b, c, d, tint)
    low = [(p[0], p[1], p[2] - edge) for p in (a, b)]
    m.quad(*low, b, a, RIDGE)
    if m.detail:                                  # raised courses of barrel tile
        n = max(2, round(sum(abs(p - q) for p, q in zip(a, b)) / .8))
        for i in range(1, n):
            p = [tuple(u + (v - u) * i / n for u, v in zip(*e)) for e in ((a, b), (d, c))]
            m.wire(*[(x, y, z + .03) for x, y, z in p], .035, "8f4732")


def opening(m, w, s, z, wd, h, lit=False, arch=False, bars=(2, 3), frame=TRIM, out=.03):
    pane = LAMP if lit else PANE
    n = 6 if m.detail else 3
    if arch:
        if m.detail:
            w.arch(s, z - .06, wd + .2, h + .16, frame, out, n)
        w.arch(s, z, wd, h, pane, out + .04, n)
        top = h - wd / 2
    else:
        if m.detail:
            w.panel(s, z - .08, wd + .2, h + .18, frame, out)
        w.panel(s, z, wd, h, pane, out + .04)
        top = h
    if m.detail:
        for i in range(1, bars[0]):
            w.panel(s - wd / 2 + wd * i / bars[0], z, .07, top, frame, out + .07)
        for i in range(1, bars[1] + bool(arch)):
            w.panel(s, z + top * i / bars[1] - .03, wd, .06, frame, out + .075)


def balcony(m, w, s, z, wd, depth=.8, tint=TRIM):
    w.box(s, z - .18, wd, depth, .18, tint, out=depth / 2)
    ends = [(s - wd / 2 + .05, 0), (s - wd / 2 + .05, depth - .05),
            (s + wd / 2 - .05, depth - .05), (s + wd / 2 - .05, 0)]
    for (a, d), (b, f) in zip(ends, ends[1:]):
        m.wire(w.pt(a, z + .98, d), w.pt(b, z + .98, f), .03, IRON)
        if m.detail:
            n = max(1, round((abs(b - a) + abs(f - d)) / .24))
            for i in range(n + 1):
                p, q = a + (b - a) * i / n, d + (f - d) * i / n
                m.wire(w.pt(p, z, q), w.pt(p, z + .98, q), .015, IRON)


def pointed(m, w, s, z, half, spring, tint, out):
    """Two-centred arch, filled."""
    n = 6 if m.detail else 3
    arc = [(s - half + 2 * half * cos(a), z + spring + 2 * half * sin(a))
           for a in [pi / 3 * i / n for i in range(n + 1)]]
    arc += [(2 * s - u, v) for u, v in arc[-2::-1]]
    path = [(s - half, z), (s + half, z)] + arc[:-1] + [(s - half, z + spring)]
    for a, b in zip(path[1:], path[2:]):
        m.tri(w.pt(*path[0], out), w.pt(*a, out), w.pt(*b, out), tint)


def baluster_run(m, a, b, z, h=1.3, n=7):
    """Rooftop balustrade with piers and shallow bowls."""
    w = m.wall(a, b)
    L = w.length
    for i in range(0, n + 1, 1 if m.detail else n):
        s = L * i / n
        w.box(s, z, .34, .34, h, TRIM)
        if m.detail:
            m.column(*w.xy(s), z + h, .12, .22, CORAL, 6, .32)
    w.box(L / 2, z + h - .32, L, .2, .14, TRIM)
    if m.detail:
        k = round(L / .42)
        for i in range(k):
            m.column(*w.xy(L * (i + .5) / k), z, .07, h - .3, TRIM, 4, cap=False)
    else:
        w.panel(L / 2, z, L, h - .3, "d8d0c2", 0)
        m.wall(b, a).panel(L / 2, z, L, h - .3, "d8d0c2", 0)


def front(m):
    w = m.wall((W, S), (E, S))
    x = lambda v: v - W
    split = .8
    for a, b, h in ((W, split, 11.9), (split, E, 10.75)):
        m.quad((a, S, 0), (b, S, 0), (b, S, h), (a, S, h), WALL)
    # Cornice over the higher south half, then the string course.
    w.box(x((W + split) / 2), 11.42, split - W + .2, .5, .2, TRIM, out=.12)
    w.box(x((W + split) / 2), 11.62, split - W + .4, .8, .3, TRIM, out=.2)
    w.box(x((split + E) / 2 + .8), 8.62, E - split - 1.6, .16, .16, TRIM)
    if m.detail:
        w.box(x(-4.6), 5.72, 5.9, .14, .12, TRIM)
        for i in range(24):
            w.box(x(split + .5 + i * .47), 10.42, .13, .6, .16, WOOD, out=.3)
    # Third floor
    for i, u in enumerate((-5.9, -3.45, -1.0)):
        opening(m, w, x(u), 8.35, 1.1, 2.55, i < 2, True, (2, 4))
    balcony(m, w, x(-3.45), 8.35, 6.75, .95)
    opening(m, w, x(AXIS), 8.75, 1.05, 1.8, False, bars=(2, 4))
    for i, u in enumerate((5.1, 6.45, 9.0, 10.3)):
        opening(m, w, x(u), 9.0, .85, 1.28, i in (0, 2), bars=(2, 4))
    # Second floor
    for i, u in enumerate((-6.8, -5.85, -4.9)):
        opening(m, w, x(u), 5.95, .55, 1.35, i == 1, True, (2, 3))
    opening(m, w, x(-1.65), 5.3, 1.35, 1.95, True, bars=(4, 4))
    balcony(m, w, x(-1.65), 5.3, 1.9)
    for u in (5.05, 6.55):
        opening(m, w, x(u), 5.3, 1.1, 2.05, u > 6, True, (2, 4))
    balcony(m, w, x(5.8), 5.3, 3.1)
    for i, u in enumerate((8.8, 10.5)):
        opening(m, w, x(u), 6.0, .95, 1.35, i == 1, bars=(3, 3))
    # Ground floor, behind iron grilles
    for i, u in enumerate((-6.3, -2.6, -1.0, 5.1, 6.7, 9.0, 10.6)):
        opening(m, w, x(u), 1.95, .95, 1.35, i in (1, 5), bars=(3, 3))
        if m.detail:
            for j in range(5):
                m.wire(w.pt(x(u) - .5 + j * .25, 1.75, .2), w.pt(x(u) - .5 + j * .25, 3.5, .2), .018, IRON)
    portal(m, w, x(AXIS))


def portal(m, w, s):
    z = FLOORS[0]
    w.box(s, z, 4.1, .6, 6.7, CORAL, out=.1)
    pointed(m, w, s, z, 1.6, 2.95, CORAL2, .43)
    if m.detail:
        pointed(m, w, s, z, 1.42, 2.95, CORAL, .46)
    pointed(m, w, s, z, 1.2, 2.95, "3c211b", .49)
    w.panel(s, z, 1.5, 2.1, LAMP, .52)
    for side in (-1, 1):
        u = s + side * 1.86
        w.box(u, z, .62, .5, .55, CORAL2, out=.55)
        m.column(*w.xy(u, .55), z + .55, .2, 5.2, CORAL, 8 if m.detail else 4, cap=False)
        w.box(u, 6.35, .55, .55, .4, CORAL2, out=.55)
        w.box(u, 6.75, .8, .8, .7, CORAL, out=.45)
        if m.detail:
            for zz in (2.9, 4.6):
                w.box(u, zz, .5, .5, .14, CORAL2, out=.55)
            w.box(s + side * .75, 6.6, .28, .3, .5, CORAL2, out=.5)
    w.box(s, 7.45, 4.5, 1.0, .28, CORAL2, out=.35)
    w.box(s, 7.73, 4.8, 1.3, .3, CORAL, out=.4)
    balcony(m, w, s, 8.2, 1.6, 1.1, CORAL)
    w.box(s, 6.15, .75, .15, .4, IRON, out=.5)
    m.beam(w.pt(s, 6.4, .55), w.pt(s - .1, 9.1, 1.6), .04, IRON, 4)


def flanks(m):
    """South face over the garden and the plain north face."""
    w = m.wall((W, N), (W, S))
    s = lambda y: N - y
    m.quad((W, N, 0), (W, S, 0), (W, S, 10.7), (W, N, 10.7), WALL)
    # Higher front bay: shallow gable end
    m.quad((W, -7.8, 10.7), (W, S, 10.7), (W, S, 11.9), (W, -7.8, 11.9), WALL)
    m.tri((W, -7.8, 11.9), (W, S, 11.9), (W, -11.2, 12.95), WALL)
    # Half-timbered bay
    a, b, out = 4.1, 8.4, .85
    w.box(s((a + b) / 2), 7.6, b - a, out, 2.95, WALL, out=out / 2)
    for z in (7.6, 8.55, 10.3):
        w.box(s((a + b) / 2), z, b - a + .05, .1, .18, WOOD, out=out)
    if m.detail:
        for i in range(8):
            w.panel(s(a + (b - a) * i / 7), 7.6, .13, 2.9, WOOD, out + .06)
    for i in range(3):
        opening(m, w, s(a + .95 + i * 1.2), 8.8, .9, 1.4, i == 1, bars=(2, 3), frame=WOOD, out=out + .03)
    for i, y in enumerate((-12, -4.6, -2.4, .4, 2.4)):
        opening(m, w, s(y), 8.35, 1.0, 1.95, i in (0, 3), bars=(2, 4))
    balcony(m, w, s(-12), 8.3, 3.2)
    balcony(m, w, s(-3.5), 8.3, 4.4)
    for i, y in enumerate((-12.6, -11.5, -10.4, -5.6, -3.4, -1.2, 2.6, 5.4)):
        opening(m, w, s(y), 5.2, .95 if i > 2 else .7, 1.9, i in (3, 4, 7), i > 2, (2, 4))
    balcony(m, w, s(-3.4), 5.15, 5.6)
    for i, y in enumerate((-11.5, -7, -4, -1, 2, 5)):
        opening(m, w, s(y), 1.2, 1.15, 2.4, i in (1, 4), True, (2, 4))
    m.quad((E, S, 0), (E, 14.3, 0), (E, 14.3, 10.7), (E, S, 10.7), WALL)
    w = m.wall((E, S), (E, N))
    for k, z in enumerate((1.9, 5.6, 8.8)):
        for i, y in enumerate((-12, -8.6, -5, -1.2, 2.8, 6.6, 9.4, 13)):
            opening(m, w, y - S, z, .95, 1.35, (i * 3 + k * 5) % 7 == 0)
    for y in (-2, 5.6):
        balcony(m, w, y - S, 8.3, 2.7)


def roofs(m):
    # Front, south half: a shallow gable at 13.05 m
    x0, x1 = -8.1, .8
    slab(m, (x0, -14.95, 12), (x1, -14.95, 12), (x1, -11.2, 13.05), (x0, -11.2, 13.05))
    slab(m, (x1, -7.6, 11.95), (x0, -7.6, 11.95), (x0, -11.2, 13.05), (x1, -11.2, 13.05))
    m.beam((x0, -11.2, 13.05), (x1, -11.2, 13.05), .1, RIDGE, 4)
    m.quad((x1, S, 10.7), (x1, -7.8, 10.7), (x1, -11.2, 13), (x1, S, 11.95), WALL)
    # Stair bulkhead: sloping coping north of the chimney
    a, b, y0, y1 = x1, 4.15, -11.9, -7.9
    m.quad((a, y0, 11.3), (b, y0, 11.3), (b, y0, 12.15), (a, y0, 13.3), WALL)
    m.quad((b, y1, 11.3), (a, y1, 11.3), (a, y1, 13.3), (b, y1, 12.15), WALL)
    m.quad((b, y0, 11.3), (b, y1, 11.3), (b, y1, 12.15), (b, y0, 12.15), WALL)
    m.quad((a, y1, 11.3), (a, y0, 11.3), (a, y0, 13.3), (a, y1, 13.3), WALL)
    m.quad((a, y0 - .15, 13.36), (b + .15, y0 - .15, 12.14), (b + .15, y1 + .15, 12.14), (a, y1 + .15, 13.36), TILE)
    # Chimney tower
    m.box(.45, -11, 12.4, 1.15, 1.0, 1.35, WALL, bottom=False)
    m.box(.45, -11, 13.75, 1.35, 1.2, .16, TRIM)
    m.box(.45, -11, 13.91, .92, .82, 1.72, WALL)
    m.box(.45, -11, 15.63, 1.08, .96, .14, TRIM)
    m.box(.45, -11, 15.77, .7, .62, .16, TRIM)
    if m.detail:
        w = m.wall((-.01, -11.41), (.91, -11.41))
        w.arch(.46, 14.1, .5, .75, SHADE, .02, 6)
        w.panel(.46, 15.05, .36, .36, SHADE, .02)
    # Front, north half, turning the corner along the north flank
    slab(m, (x1, -14.95, 10.8), (12.6, -14.95, 10.75), (9.5, -11.75, 11.95), (x1, -11.75, 11.95))
    slab(m, (12.6, -14.95, 10.75), (12.6, 10.7, 10.75), (9.5, 10.7, 11.9), (9.5, -11.75, 11.95))
    m.beam((12.6, -14.95, 10.78), (9.5, -11.75, 11.98), .1, RIDGE, 4)
    slab(m, (-8.3, 10.7, 10.6), (-8.3, -7.7, 10.6), (-5.4, -7.7, 11.85), (-5.4, 10.7, 11.85))
    m.quad((-8.7, 8.6, 10.5), (-8.7, 3.9, 10.5), (-7.6, 3.9, 10.95), (-7.6, 8.6, 10.95), TILE)
    for y in (-2, 5.6):                           # small gables over the north balconies
        for q in (-1, 1):
            p = [(13.3, y + q * 1.5, 10.75), (13.3, y, 11.5), (10.7, y, 11.5), (12.5, y + q * 1.5, 10.75)]
            m.quad(*(p if q < 0 else p[::-1]), TILE)
    for x in (-7.1, 11.3):
        for y in (-5.2, 9.7):
            m.box(x, y, 10.8, .8, .8, .85, TRIM, bottom=False)
    # Roof terraces and their parapets
    for a, y0, b, y1, z in ((-5.4, -7.7, -3.1, 10.8, 11.7), (7.1, -8.4, 9.5, 10.8, 11.7),
                            (4.15, -11.7, 9.5, -8.4, 11.7), (W, 10.8, E, N, 11.9)):
        m.quad((a, y0, z), (b, y0, z), (b, y1, z), (a, y1, z), DECK)
    for x, y0, y1 in ((-5.35, -7.7, 10.7), (9.4, -11.6, 10.7)):
        m.box(x, (y0 + y1) / 2, 11.5, .2, y1 - y0, 1.3, TRIM, bottom=False)
        for i in range(0, 7, 1 if m.detail else 3):
            m.box(x, y0 + (y1 - y0) * i / 6, 11.5, .36, .36, 1.5, TRIM, bottom=False)
    m.box(6.8, -11.6, 11.5, 5.4, .2, 1.3, TRIM, bottom=False)
    for i in range(5 if m.detail else 0):
        m.box(4.3 + 1.28 * i, -11.6, 11.5, .3, .32, 1.55, TRIM, bottom=False)
    baluster_run(m, (-3.1, 10.7), (-3.1, -7.9), 11.75)
    baluster_run(m, (7.1, -8.3), (7.1, 10.7), 11.75)
    # Tiled eaves around the courtyard
    o = [(-3.1, -8.4), (7.1, -8.4), (7.1, 11.2), (-3.1, 11.2)]
    i = [(CW, CS), (CE, CS), (CE, CN), (CW, CN)]
    for k in range(4):
        j = (k + 1) % 4
        slab(m, (*i[j], 11.2), (*i[k], 11.2), (*o[k], 11.75), (*o[j], 11.75))


def courtyard(m):
    """Three galleries around the open court, with the awning half drawn."""
    g = 1.55
    m.quad((CW - g, CS - g, .72), (CE + g, CS - g, .72), (CE + g, CN + g, .72), (CW - g, CN + g, .72), pavers("c9a98b"))
    if m.detail:
        for k in range(4):
            for j in range(9):
                if (k + j) % 2:
                    m.box(CW + .95 + k * 1.8, CS + .95 + j * 1.93, .72, 1.1, 1.1, .02, "8d4f3d", bottom=False)
    ring = [(CW, CS), (CW, CN), (CE, CN), (CE, CS)]
    back = [(CW - g, CS - g), (CW - g, CN + g), (CE + g, CN + g), (CE + g, CS - g)]
    for k in range(4):
        a, b = ring[k], ring[(k + 1) % 4]
        c, d = back[k], back[(k + 1) % 4]
        w, v = m.wall(a, b), m.wall(c, d)
        L, long = w.length, k in (0, 2)
        n = 7 if long else 3
        v.panel(v.length / 2, FLOORS[1], v.length, 6.9, "d5c4a5", 0)
        for z, tint in ((FLOORS[1], TRIM), (FLOORS[2], WOOD)):
            m.quad((*a, z), (*b, z), (*d, z), (*c, z), "a5684c")
            w.panel(L / 2, z - .25, L, .25, tint, 0)
        w.panel(L / 2, .72, L, 3.6, WALL, 0)
        for i in range(n):
            s = L * (i + .5) / n
            w.arch(s, .74, L / n * .74, 2.95, "5b4a3a", .03, 6 if m.detail else 3)
            if m.detail or k == 1:
                opening(m, v, g + s, FLOORS[1] + .1, .95, 2.1, (i + k) % 4 == 1, True, frame=WOOD)
                opening(m, v, g + s, FLOORS[2] + .1, .85, 2.0, (i * 2 + k) % 5 == 2, True, frame=WOOD)
        for i in range(n + 1):
            s = min(max(L * i / n, .14), L - .14)
            if not m.detail and i % 2:
                continue
            w.box(s, FLOORS[1], .28, .28, 3.25, TRIM, out=-.14)
            w.box(s, FLOORS[2], .16, .16, 3.15, WOOD, out=-.1)
        if m.detail:
            for z, tint, r in ((FLOORS[1], TRIM, .05), (FLOORS[2], WOOD, .03)):
                w.box(L / 2, z + .85, L, .14, .1, tint, out=-.1)
                q = round(L / .3)
                for i in range(q):
                    m.wire(w.pt(L * (i + .5) / q, z, -.1), w.pt(L * (i + .5) / q, z + .85, -.1), r, tint)
        else:
            w.panel(L / 2, FLOORS[1], L, .9, "dfd5c4", 0)
            w.panel(L / 2, FLOORS[2], L, .9, "7a5341", 0)
    # Plain basin fountain
    m.column(AXIS, 4.2, .72, 1.25, .45, CORAL2, 8)
    m.column(AXIS, 4.2, 1.17, 1.05, .02, water("4d8c94"), 8)
    m.column(AXIS, 4.2, 1.17, .16, 1.0, CORAL2, 6, cap=False)
    m.column(AXIS, 4.2, 2.1, .2, .25, CORAL2, 8, .75)
    m.light(AXIS, 5.5, 3, 6, "ffc583")
    # Retractable awning on the ocean half
    y0, y1, n = CS - .3, 1.3, 6 if m.detail else 1
    for i in range(n):
        a, b = y0 + (y1 - y0) * i / n, y0 + (y1 - y0) * (i + 1) / n
        mid = (a + b) / 2
        for x, out in ((CW - .2, -1), (CE + .2, 1)):
            for c, d, zc, zd in ((a, mid, .1, 0), (mid, b, 0, .1)) if m.detail else ((a, b, .05, .05),):
                p = [(x, c, 11.5 + zc), (x, d, 11.5 + zd), (AXIS, d, 13.2 + zd), (AXIS, c, 13.2 + zc)]
                p = p if out > 0 else p[::-1]
                m.quad(*p, CANVAS)
                m.quad(*[(x_, y_, z_ - .05) for x_, y_, z_ in p[::-1]], "cfc9bd")
    m.wire((AXIS, y1, 13.25), (AXIS, 11.8, 13.4), .035, metal("9aa0a2"))


def rear(m):
    """Alley face, pergola terraces and the copper observatory dome."""
    m.quad((E, N, 0), (W, N, 0), (W, N, 12.2), (E, N, 12.2), WALL)
    w = m.wall((E, N), (W, N))
    s = lambda x: E - x
    w.box(w.length / 2, 11.35, w.length + .1, .3, .22, TRIM)
    for i, x in enumerate((-6.6, -5.4, -3.4, -2.2, -.6, 4.7, 6.3, 7.5, 9.6, 10.8)):
        opening(m, w, s(x), 8.7, .75, 1.6, i in (1, 6, 8), True, (2, 3))
        if m.detail and i % 2:
            w.box(s(x) + .6, 8.3, 2.1, .4, .35, GREEN, out=.22)
    for i, x in enumerate((-6, -3, 1.2, 2.9, 7.1, 10.1)):
        opening(m, w, s(x), 5.4, 1.0, 1.9, i in (2, 5), bars=(2, 4))
    for x in (-3, 7.1):
        balcony(m, w, s(x), 5.3, 2.0)
        w.box(s(x), 7.5, 1.6, .4, .2, GREEN, out=.2)
    for i, x in enumerate((-6, -1.4, 5.4, 10.1)):
        opening(m, w, s(x), 1.6, 1.1, 1.8, i == 3)
    w.arch(s(AXIS), 0, 1.9, 2.9, "a4523c", .04, 6)
    w.arch(s(AXIS), 0, 1.4, 2.6, "4a2a20", .08, 6)
    # Parapet piers and lattice panels up to the pergola beam
    xs = [-7.45, -5.1, -2.75, 0, 4.1, 6.75, 9.3, 11.75]
    for i, x in enumerate(xs):
        m.box(x, N - .16, 11.9, .34, .34, 2.5 if i != 3 and i != 4 else 1.5, TRIM, bottom=False)
    m.box((W + E) / 2, N - .16, 12.2, E - W, .22, .55, TRIM, bottom=False)
    for a, b in zip(xs[::1], xs[1::1]):
        if a not in (0, -2.75, 4.1):
            w.panel(s((a + b) / 2), 12.75, b - a - .4, 1.6, GREEN, -.1)
        if m.detail:
            w.panel(s((a + b) / 2), 11.98, b - a - .7, .5, "a4523c", .03)
    # South wall of the terrace over the connector
    m.box(W + .12, (10.8 + N) / 2, 10.7, .24, N - 10.8, 2.2, TRIM, bottom=False)
    for x0, x1, y0, y1 in ((-8.0, -2.6, 10.8, 18.0), (6.6, 12.2, 10.8, 14.3)):
        for x in (x0 + .3, x1 - .3):
            m.box(x, (y0 + y1) / 2, 14.3, .22, y1 - y0, .22, TRIM)
            for y in (y0 + .25, y1 - .25):
                m.box(x, y, 11.7, .3, .3, 2.6, TRIM, top=False, bottom=False)
        n = round((y1 - y0) / .5)
        for i in range(n):
            m.box((x0 + x1) / 2, y0 + (y1 - y0) * (i + .5) / n, 14.52, x1 - x0, .14, .16, TRIM, bottom=m.detail)
    # Walled equipment court in the northwest corner
    for x, y, a, b in ((9.25, 14.4, 5.3, .22), (6.7, 16.1, .22, 3.5), (E - .12, 16.1, .24, 3.5)):
        m.box(x, y, 10.7 if x > 11 else 11.9, a, b, 3.0 if x > 11 else 1.8, TRIM, bottom=False)
    m.quad((E, 14.3, 0), (E, N, 0), (E, N, 10.8), (E, 14.3, 10.8), WALL)
    m.box(9.2, 16.1, 11.9, 2, 2, 1.0, metal("a9aeae"), bottom=False)
    m.column(9.2, 16.1, 12.9, .75, .35, metal("777d7e"), 10)
    # Observatory
    m.box(AXIS, 13.9, 11.9, 3.7, 4.1, 3.3, WALL, top=TRIM, bottom=False)
    m.box(AXIS, 16.8, 11.9, 3.2, 1.9, 3.0, WALL, bottom=False)
    n = 24 if m.detail else 10
    m.column(AXIS, 13.9, 15.2, 2.08, .75, "a4523c", n, cap=TRIM)
    m.column(AXIS, 13.9, 15.95, 2.22, .2, COPPER, n)
    m.dome(AXIS, 13.9, 16.12, 2.13, 2.55, COPPER, n, 7 if m.detail else 4)
    f = lambda t, a, r=2.17, h=2.6: (AXIS + r * cos(t) * cos(a), 13.9 + r * cos(t) * sin(a), 16.12 + h * sin(t))
    ribs = 12 if m.detail else 0
    for k in range(ribs):
        for j in range(4):
            m.wire(f(pi / 8 * j, tau * k / 12), f(pi / 8 * (j + 1), tau * k / 12), .03, "6d4336")
    for j in range(3):                            # viewing slot, facing the ocean
        t0, t1 = .3 + .27 * j, .3 + .27 * (j + 1)
        q = [(t0, -.2), (t0, .2), (t1, .2 + .06 * j), (t1, -.2 - .06 * j)]
        m.quad(*[f(t, -pi / 2 + a, 2.24, 2.68) for t, a in q], glass("6b99ad"))
    w = m.wall((AXIS - 1.85, 11.85), (AXIS + 1.85, 11.85))
    opening(m, w, 1.85, 13.3, 1.0, 1.3, True, True)


def wing(m):
    """South wing, with its loggia over the garden and garage on the alley."""
    x0, x1, y0, y1, ry = -29.2, -11.9, 8.5, 18.4, 13.5
    m.quad((x0, y0, 0), (x1, y0, 0), (x1, y0, 8.3), (x0, y0, 8.3), WALL)
    m.quad((x1, y1, 0), (x0, y1, 0), (x0, y1, 8.45), (x1, y1, 8.45), WALL)
    end = [(x0, y1, 0), (x0, y0, 0), (x0, y0, 8.35), (x0, ry, 10.15), (x0, y1, 8.5)]
    for i in range(1, 4):
        m.tri(end[0], end[i], end[i + 1], WALL)
    slab(m, (x0 - .3, 7.6, 8.1), (x1, 7.6, 8.1), (x1, ry, 10.25), (x0 - .3, ry, 10.25))
    slab(m, (x1, 19, 8.35), (x0 - .3, 19, 8.35), (x0 - .3, ry, 10.25), (x1, ry, 10.25))
    m.beam((x0 - .3, ry, 10.25), (x1, ry, 10.25), .1, RIDGE, 4)
    m.ellipsoid(-18.9, 16.6, 9.15, 1.15, .55, .32, glass("9fb4ba"), 10, 4)
    w = m.wall((x0, y0), (x1, y0))
    a, n = 3.35, 8
    bay = (x1 - x0 - a - .15) / n
    for i in range(n):
        s = a + bay * (i + .5)
        w.arch(s, 5.2, bay * .82, 2.65, "a08a68", .03, 8 if m.detail else 4)
        w.arch(s, 5.2, .85, 2.0, LAMP if i in (1, 4, 5) else PANE, .06, 5 if m.detail else 3)
        w.panel(s, 4.75, bay, .78, CORAL, .1)
        m.column(*w.xy(s - bay / 2, .1), 5.5, .1, 1.55, TRIM, 6 if m.detail else 3, cap=False)
    w.box(a + n * bay / 2, 4.45, n * bay, .3, .25, TRIM)
    bay = (x1 - x0 - a - .15) / 7
    for i in range(7):
        s = a + bay * (i + .5)
        w.arch(s, .05, bay * .74, 3.75, "a08a68", .03, 8 if m.detail else 4)
        w.arch(s, .05, 1.15, 2.7, LAMP if i in (1, 4) else PANE, .06, 5 if m.detail else 3)
        w.box(s - bay / 2, 0, .3, .24, 4.4, TRIM)
    m.light(-22, 7.5, 5.8, 5, "ffc583")
    m.light(-15.5, 7.5, 5.8, 5, "ffc583")
    # Alley face
    w = m.wall((x1, y1), (x0, y1))
    for i, s in enumerate((2.6, 8.2, 14)):
        opening(m, w, s, 5.6, 1.25, 1.95, i == 1, True, (3, 4), frame="9a6a3c")
        for q in (-1.05, 1.05) if m.detail else ():
            w.panel(s + q, 5.6, .65, 1.9, WOOD, .08)
    for s, wd in ((2.6, 3.6), (7, 2.8)):
        w.panel(s, 0, wd, 2.9, "4a261e", .05)
        if m.detail:
            w.panel(s, .1, .06, 2.7, "2f1713", .08)
    w.arch(11, 1.4, 1.1, 2.3, IRON, .06, 5)
    for i in range(26 if m.detail else 0):
        w.box(.4 + i * .66, 8.1, .13, .55, .16, WOOD, out=.28)
    w = m.wall((x0, y1), (x0, y0))
    for s in (2, 4.6):
        opening(m, w, s, 5.4, 1.0, 1.9, s < 3, frame=WOOD)
        opening(m, w, s, 1.7, 1.0, 1.6, False, frame=WOOD)
    balcony(m, w, 3.3, 5.3, 4.2, .9)
    # Taller link to the main block
    a, b, y0, ry = x1, W, 8.7, 13.7
    m.quad((a, y0, 0), (b, y0, 0), (b, y0, 10.6), (a, y0, 10.6), WALL)
    m.quad((b, y1, 0), (a, y1, 0), (a, y1, 10.6), (b, y1, 10.6), WALL)
    end = [(a, y1, 8.3), (a, y0, 8.3), (a, y0, 10.6), (a, ry, 12.1), (a, y1, 10.6)]
    for i in range(1, 4):
        m.tri(end[0], end[i], end[i + 1], WALL)
    slab(m, (a - .25, 8.35, 10.45), (b, 8.35, 10.45), (b, ry, 12.2), (a - .25, ry, 12.2))
    slab(m, (b, 18.8, 10.5), (a - .25, 18.8, 10.5), (a - .25, ry, 12.2), (b, ry, 12.2))
    m.beam((a - .25, ry, 12.2), (b, ry, 12.2), .1, RIDGE, 4)
    m.box((a + b) / 2, 7.8, 0, b - a, 1.8, 7.75, WALL, top=False, bottom=False)
    slab(m, (a - .1, 6.7, 7.8), (b, 6.7, 7.8), (b, 8.7, 8.4), (a - .1, 8.7, 8.4))
    w = m.wall((a, 6.9), (b, 6.9))
    opening(m, w, 2.15, 4.9, 1.0, 1.9, True, True, frame=WOOD)
    opening(m, w, 2.15, .1, 1.3, 2.5, False, True, frame=WOOD)
    w = m.wall((a, y0), (b, y0))
    for s in (1.3, 2.9):
        opening(m, w, s, 8.75, .9, 1.1, s < 2, frame=WOOD)
    w = m.wall((b, y1), (a, y1))
    for z in (5.4, 8.7):
        for s in (1.2, 3.0):
            opening(m, w, s, z, .85, 1.35, z + s < 7)
    # Round tower
    x, y, n = -28.3, 9.7, 20 if m.detail else 10
    m.column(x, y, 0, 2.2, 9.85, WALL, n, cap=False)
    for z, h, r in ((4.5, .18, 2.28), (6.9, .16, 2.28), (8.0, .16, 2.28), (9.5, .3, 2.4)):
        if m.detail or z > 9:
            m.column(x, y, z, r, h, CORAL, n)
    m.column(x, y, 9.8, 2.65, .1, RIDGE, n, cap=False)
    m.column(x, y, 9.9, 2.65, .85, TILE, n, 0)
    for i, a in enumerate((-2.5, -1.75, -1.0, -.25)):
        p = [(x + 2.22 * cos(a + q), y + 2.22 * sin(a + q)) for q in (-.2, .2)]
        w = m.wall(*p)
        opening(m, w, w.length / 2, 5.3, .8, 1.5, i == 2, frame=WOOD, out=.06)
        if i % 2:
            opening(m, w, w.length / 2, 8.4, .6, .7, False, frame=WOOD, out=.06)


def garden(m):
    """Mosaic court, pool and wall fountain. Event tents are left out."""
    m.box(-15.3, -1.6, 0, 12.4, 17, .06, pavers("cdbfa6"), bottom=False)
    x, y = -15.3, -.6
    for r, z, tint in ((3.3, .08, "7d7468"), (3.0, .1, pavers("dccfb7")), (1.9, .12, "8f8475"), (1.65, .14, pavers("e6dbc6"))):
        m.column(x, y, z - .02, r, .02, tint, 20 if m.detail else 8)
    for q in (-1, 1):
        for p in (-1, 1):
            m.box(x + q * 4.4, y + p * 4.9, .06, 2.8, 3.6, .06, turf("5f8745"), bottom=False)
    # Pool
    a, b, y0, y1 = -25.8, -21.7, -10, 7
    m.box((a + b) / 2, (y0 + y1) / 2, 0, b - a + .6, y1 - y0 + .6, .08, CORAL, bottom=False)
    m.quad((a, y0, .1), (b, y0, .1), (b, y1, .1), (a, y1, .1), water("1f78ad"))
    for wd, d, z, tint in ((3.2, 14.6, .11, "2f9bb8"), (2.8, 14.2, .12, "1d6fa6"), (2.0, 4.6, .13, "c79a45"), (1.6, 4.2, .14, "7f3d33")):
        m.box((a + b) / 2, (y0 + y1) / 2, z - .01, wd, d, .01, ceramic(tint), bottom=False)
    w = m.wall((-26, -8.8), (-26, 5.8))
    L = w.length
    w.box(L / 2, 0, L, .5, 4.1, WALL, out=-.25)
    w.box(L / 2, 4.1, L + .3, .75, .3, CORAL, out=-.25)
    w.box(L / 2, 4.4, 5.2, .5, .5, CORAL, out=-.25)
    for i in range(6):                             # segmental crest, both faces
        p = [(-2.5 + 5 * k / 6, 4.9 + .85 * sin(pi * k / 6)) for k in (i, i + 1)]
        for out in (.0, -.5):
            q = [w.pt(L / 2 + u, v, out) for u, v in ((p[0][0], 4.9), (p[1][0], 4.9), p[1], p[0])]
            m.quad(*(q if out == 0 else q[::-1]), CORAL)
        m.quad(w.pt(L / 2 + p[0][0], p[0][1], 0), w.pt(L / 2 + p[1][0], p[1][1], 0),
               w.pt(L / 2 + p[1][0], p[1][1], -.5), w.pt(L / 2 + p[0][0], p[0][1], -.5), TRIM)
    w.arch(L / 2, .3, 2.5, 3.6, ceramic("5f86a8"), .03, 8 if m.detail else 4)
    w.arch(L / 2, .3, 1.6, 2.9, ceramic("b08a4c"), .06, 8 if m.detail else 4)
    for q in (-1, 1):
        for d in (1.6, 2.1):
            m.column(*w.xy(L / 2 + q * d, .35), .1, .17, 4.0, TRIM, 8 if m.detail else 4, cap=False)
        w.panel(L / 2 + q * 3.6, .9, 1.3, 1.9, ceramic("a08258"), .03)
        w.arch(L / 2 + q * 5.7, .7, 1.2, 2.6, ceramic("5f86a8"), .03, 6 if m.detail else 3)
        for d in (2.75, 4.6, 6.9):
            w.box(L / 2 + q * d, 0, .4, .3, 4.1, CORAL)
    m.light(-23.7, 1.5, .6, 5, "7fd0e6")
    m.light(-23.7, -5, .6, 5, "7fd0e6")
    if m.detail:
        for y in (-7, -2.6, 1.8, 6):
            m.box(-21, y, .06, .6, .6, .9, CORAL2, bottom=False)
            m.lathe(-21, y, [(.12, .96), (.4, 1.45), (.3, 1.75), (.0, 2.0)], CORAL, 8)
    # Garden pavilion, a tiled cone on columns
    x, y = -28.3, -13.5
    m.column(x, y, 0, 2.5, .35, CORAL, 12)
    for i in range(8):
        a = tau * i / 8
        m.column(x + 2 * cos(a), y + 2 * sin(a), .35, .15, 4.9, TRIM, 6 if m.detail else 3, cap=False)
    n = 16 if m.detail else 8
    m.column(x, y, 5.15, 2.15, .4, TRIM, n)
    m.column(x, y, 5.45, 2.5, .1, RIDGE, n, cap=False)
    m.column(x, y, 5.55, 2.5, .85, TILE, n, 0)


def grounds(m):
    # Boundary wall and piers along 11th Street and the garden side of Ocean Drive
    m.box(-30.9, -6.2, 0, .3, 28.4, 1.35, WALL, top=CORAL, bottom=False)
    m.box(-20.9, -20.4, 0, 19.9, .3, 1.35, WALL, top=CORAL, bottom=False)
    spots = [(-30.9, -20.4 + 4.73 * i) for i in range(7)] + [(-30.9 + 5 * i, -20.4) for i in range(1, 5)]
    for x, y in spots if m.detail else spots[::3]:
        m.box(x, y, 0, .6, .6, 1.75, CORAL, bottom=False)
    for a, b in ([(p, q) for p, q in zip(spots[:7], spots[1:7])] + [(spots[0], spots[7])] +
                 [(p, q) for p, q in zip(spots[7:], spots[8:])]):
        m.wire((*a, 2.1), (*b, 2.1), .035, IRON)
        k = 9 if m.detail else 0
        for i in range(1, k):
            p = [a[0] + (b[0] - a[0]) * i / k, a[1] + (b[1] - a[1]) * i / k]
            m.wire((*p, 1.35), (*p, 2.2), .02, IRON)
    m.box(-19, -18.9, 0, 14, 1.6, 2.1, HEDGE, bottom=False)
    m.box(-29.6, -2, 0, 1.3, 15, 1.7, HEDGE, bottom=False)
    m.box(-15.5, -13.2, 0, 9, 1.4, 1.5, HEDGE, bottom=False)
    # Entrance terrace, steps and lattice screen
    t = FLOORS[0]
    m.box(1.2, -17.3, 0, 22.9, 6.2, t, CORAL, top=pavers("cbb898"), bottom=False)
    for i in range(4):
        m.box(AXIS, -20.4 - .16 * (i + 1), 0, 6.4, .32 * (i + 1), t - .14 * (i + 1), CORAL, bottom=False)
    for a, b in ((-10.1, -1.3), (5.4, 12.5)):
        w = m.wall((a, -20.25), (b, -20.25))
        v = m.wall((b, -20.2), (a, -20.2))
        n = round((b - a) / 2.2)
        for q in (w, v):
            q.panel(q.length / 2, t, q.length, 1.75, "555b61", 0)
        for i in range(n + 1):
            w.box(w.length * i / n, t, .22, .22, 2.1, IRON)
        if m.detail:
            for i in range(round(w.length / .55)):
                s = .55 * i
                for q in (0, .55):
                    m.wire(w.pt(s + q, t + .1, .04), w.pt(s + .55 - q, t + 1.7, .04), .025, "2b2f34")
        m.box((a + b) / 2, -21, 0, b - a - 1.2, .9, 1.0, HEDGE, bottom=False)
    for x in (-1.15, 5.25):
        m.box(x, -20.25, 0, 1.05, .8, 1.9, WALL, top=CORAL, bottom=False)
        m.box(x, -20.25, 1.9, .8, .6, 1.3, IRON, bottom=False)
        m.column(x, -21.35, 0, .42, .75, clay("c07a45"), 10, .58)
        m.tree(x, -21.35, .7, 3.6, "palm")
    # Cafe umbrellas
    for x, y in ((-7.4, -16.9), (-4.5, -17.3), (-1.6, -16.8), (5.4, -17.0), (8.2, -16.8)):
        m.column(x, y, 2.45, 1.45, .6, CANVAS, 6, 0)
        m.beam((x, y, t), (x, y, 2.95), .04, WOOD, 3)
    # Palms, at the crowns seen in the survey
    for x, y, h in ((-29.7, 5.2, 10.5), (-29.6, 1.0, 11.5), (-29.7, -3.4, 11), (-29.6, -7.6, 10.5),
                    (-24, -15.2, 11.5), (-13.2, -15.6, 12), (-21.6, -18.9, 10.5), (-16.6, -18.2, 11),
                    (-11.6, -19.2, 9.5), (11, -16.6, 11)):
        m.tree(x, y, 0, h, "palm")
    m.light(AXIS, -16, 3.6, 6, "ffc583")
    m.light(-4.5, -16.5, 2, 5, "ffbf84")
    m.light(8, -16.5, 2, 5, "ffbf84")


def build(m):
    front(m)
    flanks(m)
    roofs(m)
    courtyard(m)
    rear(m)
    wing(m)
    garden(m)
    grounds(m)
