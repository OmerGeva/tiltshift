"""Daphne Cockwell Centre for Health Sciences, 51 Dockside Drive, Toronto.

Local +Y runs up Dockside Drive, away from the lake. The park is on +X.
Plan corners follow City Planning record 2779. Levels are visual estimates
fitted inside its 37.7 m height.
"""
from math import tau
from art import convex_parts, edges, glass, metal, pavers, turf, warm, window

BASE = [(-31.4, -39.3), (-12.4, -39.3), (-12.4, -33.7), (-4.2, -33.7),
        (-4.3, -44.6), (15.8, -44.6), (27.5, 37.3), (1.8, 37.3),
        (1.8, 36.8), (-12.2, 36.8), (-12.2, 37.9), (-31.4, 37.9)]

PLACE = dict(
    name="Daphne Cockwell Centre for Health Sciences",
    at=[-79.3655, 43.6440], angle=26, group="attraction",
    view=[0, -2, 14, 18.2, 60, -82], detail=60,
    replace=[BASE],
    lot=dict(ground=[(-32.6, -40.5), (-5.5, -40.5), (-5.5, -45.8), (16.9, -45.8),
                     (28.9, 38.4), (-11, 38.4), (-11, 39.1), (-32.6, 39.1)],
             surface="plaza"),
)

WHITE = metal("e3e7e8")
RIB = metal("c5cccf")
STEEL = metal("9ca8ad")
DARK = glass("2f4149")
PODIUM = glass("6a8c8b")
FRIT = glass("a3b5b9")
MULLION = metal("73868b")
SOFFIT = "9a714e"
RED = "8e2f2c"
SEDUM = turf("77824f")
DECK = pavers("b9b5aa")
GRAVEL = "a9aaa3"
PANEL = glass("5d7891")
ROOMS = (window("8fa09a"), window("9aa79c"), warm("a39a86"))

FLOORS = [0, 5, 9.5, 13.8, 17.4, 22, 26.6, 30.4]


def occupied(i, j, seed, share):
    """The same rooms stay lit in both versions."""
    return (i * 37 + j * 61 + (i // 3) * 23 + seed * 17) % 100 < share


def rooms(m, a, b, levels, bay, seed, share=34, frame=MULLION, out=0, lift=.3, drop=.55, split=1, red=0):
    """Lit rooms and glazing bars on an existing dark glass wall."""
    w = m.wall(a, b)
    n = max(1, round(w.length / bay))
    step = w.length / n
    for j, (low, high) in enumerate(zip(levels, levels[1:])):
        for i in range(n):
            if occupied(i, j, seed, share):
                w.panel((i + .5) * step, low + lift, step * .95, high - low - lift - drop,
                        ROOMS[(i + j) % 3], out + .05)
            elif red and (i * 5 + j * 3) % red == 0:
                w.panel((i + .5) * step, low + lift, step * .95, high - low - lift - drop, RED, out + .05)
        if j:
            w.panel(w.length / 2, low - .22, w.length, .44, frame, out + .09)
    if m.detail:
        for i in range(n * split + 1):
            w.panel(min(max(i * step / split, .08), w.length - .08), levels[0], .13,
                    levels[-1] - levels[0], frame, out + .12)


def ribs(m, a, b, z, top, gap=1.15, out=.04):
    if m.detail:
        w = m.wall(a, b)
        n = round(w.length / gap)
        for i in range(n):
            w.panel((i + .5) * w.length / n, z, .2, top - z, RIB, out)


def rim(m, ring, z, h, tint, t=.35):
    for a, b in edges(ring):
        w = m.wall(a, b)
        w.box(w.length / 2, z, w.length, t, h, tint, -t / 2)


def rect(x0, y0, x1, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def slab(m, x0, y0, x1, y1, z, h, tint):
    m.box((x0 + x1) / 2, (y0 + y1) / 2, z, x1 - x0, y1 - y0, h, tint)


def solar(m, x0, x1, y0, y1, z, pitch, depth, tint=PANEL):
    n = int((y1 - y0) / pitch)
    for i in range(n):
        y = y0 + (i + .5) * pitch
        m.quad((x0, y - depth / 2, z), (x1, y - depth / 2, z),
               (x1, y + depth / 2, z + .55), (x0, y + depth / 2, z + .55), tint)


def podium(m):
    ground = [(-12.4, -33), (-2.6, -33), (-2.6, -41.8), (13.4, -41.8),
              (24.4, 35.6), (-12.4, 35.6)]
    m.prism(ground, 0, 4.7, DARK, cap=False)
    body = [(-12.4, -33.7), (-4.2, -33.7), (-4.3, -44.6), (15.8, -44.6),
            (27.5, 37.3), (1.8, 37.3), (1.8, 36.8), (-12.4, 36.8)]
    m.prism(body, 4.7, 14.3, PODIUM, cap=DECK, bottom=True)
    levels = [4.7, 9.5, 14.0]
    for k, (a, b) in enumerate(edges(body)):
        if k == 7 or k == 5:
            continue
        rooms(m, a, b, levels, 3, 3 + k, 38, split=2)
        w = m.wall(a, b)
        w.box(w.length / 2, 13.85, w.length, .3, .55, STEEL, 0)
    for k, (a, b) in enumerate(edges(ground)):
        if k in (0, 5):
            continue
        rooms(m, a, b, [.1, 4.6], 4.1, 11 + k, 36, lift=.3, drop=.5, red=4)
    n = 9
    for i in range(n):
        t = (i + .5) / n
        m.column(14.6 + 11.5 * t, -43 + 79 * t, 0, .36, 4.7, "bdbbb3", 8 if m.detail else 4, cap=False)
    for x in (-1.2, 5.5):
        m.column(x, -43.3, 0, .36, 4.7, "bdbbb3", 8 if m.detail else 4, cap=False)
    # Terrace guard in front of the white volume.
    m.wall((22.8, 5), (27.1, 36.9)).panel(16, 14.4, 32, 1.05, FRIT, 0)
    m.wall((27.1, 36.9), (22.8, 5)).panel(16, 14.4, 32, 1.05, FRIT, 0)


def bar(m):
    """The long loft beside Corus Quay, with window ribbons in white metal."""
    x0, y0, x1, y1 = -31.4, -39.3, -12.4, 37.9
    ring = rect(x0, y0, x1, y1)
    m.prism(ring, 0, 34.8, WHITE, cap=GRAVEL)
    rim(m, ring, 34.8, 2.5, WHITE)
    west = ((x0, y1), (x0, y0))
    south = ((x0, y0), (-18.4, y0))
    north = ((-22.4, y1), (x0, y1))
    for k, (a, b) in enumerate((west, south, north)):
        w = m.wall(a, b)
        n = round(w.length / 3.2)
        step = w.length / n
        for j, (low, high) in enumerate(zip(FLOORS, FLOORS[1:])):
            sill, h = (.35, high - low - 1.2) if j == 0 else (low + 1.05, high - low - 1.95)
            w.panel(w.length / 2, sill, w.length - .5, h, DARK, .05)
            for i in range(n):
                if occupied(i, j, 5 + k * 9, 31):
                    w.panel((i + .5) * step, sill + .12, step * .84, h - .24, ROOMS[(i + j) % 3], .09)
            if m.detail:
                for i in range(n + 1):
                    w.panel(min(max(i * step, .3), w.length - .3), sill, .14, h, STEEL, .12)
        ribs(m, a, b, 30.6, 37.2, 1.3)
    # Glass stair at the lake corner, wrapping onto the entrance court.
    for k, (a, b) in enumerate((((-18.4, y0), (x1, y0)), ((x1, y0), (x1, -31.5)))):
        w = m.wall(a, b)
        w.panel(w.length / 2, .2, w.length, 37, PODIUM, .07)
        rooms(m, a, b, FLOORS + [34, 37.2], 2, 21 + k, 24, out=.06)
    # Crossing stairs behind the north glass, then the solid lift bay.
    w = m.wall((x1, y1), (-22.4, y1))
    w.panel(3.6, .2, 7.2, 33.6, DARK, .05)
    for low, high in zip(FLOORS, FLOORS[1:]):
        m.beam(w.pt(.5, low + .5, .12), w.pt(6.7, high + .3, .12), .2, "dcdedb", 4)
        if m.detail:
            m.beam(w.pt(6.7, low + .5, .12), w.pt(.5, high + .3, .12), .2, "dcdedb", 4)
            w.panel(3.6, high - .1, 7.2, .35, STEEL, .16)
    w.panel(8.6, .2, 2.2, 36.6, RIB, .05)
    # Open roof plant and the solar field inside the metal screen.
    solar(m, -30.2, -21.6, -37.5, 13.2, 36.1, 2.02, 1.35)
    slab(m, -19.8, -26, -17.6, 13, 34.8, 2.45, "e9ebe8")
    slab(m, -16.6, -25, -15.7, 10, 34.8, 1.7, STEEL)
    for y in (-22, -9, 4):
        slab(m, -21.2, y, -19.8, y + 2, 34.8, 1.9, "d3d7d5")
    slab(m, -17.9, -38.8, -12.9, -32.4, 34.8, 2.3, SEDUM)
    slab(m, -28.6, 24.6, -21.2, 31.4, 34.8, 2.2, "ccd2d2")
    for y in (26.3, 29.7):
        m.column(-24.9, y, 37, 1.35, .28, "485257", 12 if m.detail else 8)
    slab(m, -17.4, 17, -13.6, 21.6, 34.8, 2.6, glass("5b7f9d"))
    slab(m, -17.6, 30.5, -14.6, 34, 34.8, 1.8, "dfe1dd")
    if m.detail:
        for y in (26.3, 29.7):
            for i in range(3):
                m.box(-24.9, y, 37.29, 2.4, .22, .05, "aeb8ba", tau * i / 6)
        for y in range(-36, 37, 6):
            m.beam((-31, y, 36.9), (-29.6, y, 34.9), .09, STEEL, 4)
        for x, y in ((-27, 22), (-19, 25), (-27, 34)):
            slab(m, x, y, x + 2.6, y + 1, 34.8, 1, STEEL)


def loft(m):
    """The recessed terrace floor, atrium and stepped green roofs."""
    recess = [(-12.4, -33.7), (-2.2, -33.7), (-1.8, -37), (13.6, -37),
              (17.7, -8.7), (18.3, 7.7), (18.3, 36), (-12.4, 36)]
    m.prism(recess, 14.3, 17.1, DARK, cap=False)
    for k in (1, 2, 3, 4, 5):
        a, b = recess[k], recess[(k + 1) % 8]
        rooms(m, a, b, [14.3, 17.1], 2.7, 31 + k, 45, lift=.3, drop=.45)
    body = [(-12.4, -33.7), (-2.6, -33.7), (.7, -10.5), (18.3, -10.5),
            (18.3, 7.7), (18.3, 36), (-12.4, 36)]
    m.prism(body, 17.1, 30.8, DARK, cap=False)
    levels = [17.1, 22, 26.6, 30.8]
    # Some unlit bays show the dark red atrium wall.
    rooms(m, (18.3, -10.5), (18.3, 7.7), levels, 2.3, 41, 42, red=3)
    # The climbing stair seen through the east glass.
    m.beam((18.6, -4, 15), (18.6, 7, 21.4), .32, "d8cfc0", 4)
    m.beam((18.6, -5, 22.6), (18.6, 6.5, 26.6), .32, "d8cfc0", 4)
    rooms(m, (-12.4, -33.7), (-2.6, -33.7), [14.3] + levels, 3.2, 45, 34)
    rooms(m, (-2.6, -33.7), (.7, -10.5), [28.4, 30.7], 3.2, 47, 38, lift=.2, drop=.3)
    rooms(m, (.7, -10.5), (18.3, -10.5), [28.4, 30.7], 2.9, 49, 38, lift=.2, drop=.3)
    # Broad roof above the terrace, with a timber underside.
    roof = [(-12.4, -34.2), (-2.2, -34.2), (1.1, -12.2), (21, -12.2),
            (21, 7.7), (5.8, 7.7), (5.8, 24.3), (5.8, 36.8), (-12.4, 36.8)]
    m.prism(roof, 30.8, 31.7, STEEL, cap=SEDUM)
    m.cap(roof[::-1], 30.78, SOFFIT)
    solar(m, -11.4, -4, -32.5, -7, 31.95, 2.05, 1.3, metal("aebdc7"))
    solar(m, -3.8, -.6, -20, -7, 31.95, 2.05, 1.3, metal("aebdc7"))
    solar(m, 7.6, 12.6, -11, 6.5, 31.95, 2.05, 1.3, metal("aebdc7"))
    solar(m, 13.2, 19.4, -10, 6.5, 31.95, 2.05, 1.3, metal("aebdc7"))
    # Metal penthouse with its own green roof and long service box.
    upper = rect(-12.4, -6.3, 5.8, 24.3)
    m.prism(upper, 31.7, 35.5, WHITE, cap=SEDUM)
    rim(m, upper, 35.5, .5, WHITE)
    for a, b in ((upper[0], upper[1]), (upper[2], upper[3])):
        ribs(m, a, b, 31.8, 36, 1.3)
    slab(m, -7.5, 13.8, .5, 16.8, 35.5, 1.2, "ecebe5")
    rim(m, rect(-1.4, -6, 5.5, 9.2), 35.5, .7, STEEL)
    if m.detail:
        for x, y in ((-8, 18.5), (-9, 9), (-7, 5), (-6, 1), (-4, 6)):
            m.column(x, y, 35.5, .25, 1.1, STEEL, 6)
        for i in range(4):
            slab(m, -7.2 + 1.95 * i, 14.1, -5.7 + 1.95 * i, 16.5, 36.7, .06, "c4c4bb")
        m.rail([(-10, 2, 35.8), (-9.4, -2, 35.8), (-6, -5.4, 35.8)], .4, "d9dbd6", 4)
    a, b = (1.8, 36), (-12.4, 36)
    rooms(m, a, b, [14.3] + levels, 3, 53, 32)


def library(m):
    """The two-storey glass box reaches past the podium at the lake corner."""
    box = [(-4.8, -42.5), (15.3, -45.3), (21.4, -2.6), (1.3, .3)]
    m.prism(box, 16.9, 27.2, FRIT, cap=DECK, bottom=True)
    for k, (a, b) in enumerate(edges(box)):
        if k == 2:
            continue
        rooms(m, a, b, [17.4, 22.3, 27.1], 2.65 if k != 3 else 3.2, 61 + k, 40,
              metal("b4c0c4"), lift=.6, drop=.95, split=2)
        w = m.wall(a, b)
        w.box(w.length / 2, 16.85, w.length, .3, .7, metal("aab6ba"), .05)
        w.box(w.length / 2, 27.05, w.length, .3, .35, metal("aab6ba"), .05)
    # Guard, planting and timber path around the roof terrace.
    guard = [(-4.7, -42.3), (15.1, -45), (19.8, -12.4), (1.1, -12.4)]
    # The loft wall closes the west side beyond the entrance court.
    for a, b in list(edges(guard))[:2] + [((-3.2, -34.4), guard[0])]:
        w = m.wall(a, b)
        w.box(w.length / 2, 27.4, w.length, .1, 1.05, FRIT, -.1)
        if m.detail:
            m.beam(w.pt(0, 28.47, -.1), w.pt(w.length, 28.47, -.1), .06, STEEL, 4)
    def strip(s0, s1, t0, t1, z, tint):
        u, v = (20.1 / 20.294, -2.8 / 20.294), (6.1 / 43.134, 42.7 / 43.134)
        m.prism([(-4.8 + s * u[0] + t * v[0], -42.5 + s * u[1] + t * v[1])
                 for s, t in ((s0, t0), (s1, t0), (s1, t1), (s0, t1))], 27.2, z, tint)
    strip(18.2, 19.6, 1, 32.5, 27.42, SEDUM)
    strip(14.6, 17.4, 1, 32.8, 27.32, "a58f76")
    strip(4.4, 14, 1, 7.4, 27.42, SEDUM)
    for t in (9, 17, 26):
        strip(12.4, 13.9, t, t + 4.8, 27.9, "755848")
        strip(12.55, 13.75, t + .2, t + 4.6, 28.35, turf("8c8a4c"))


def plate(m, poly, x, back, tint):
    """An east-facing metal sheet drawn in Y and Z, with real reveals."""
    for cell in convex_parts(poly):
        for i in range(1, len(cell) - 1):
            m.tri(*[(x, *cell[k]) for k in (0, i, i + 1)], tint)
    for (y, z), (v, w) in edges(poly):
        m.quad((x, y, z), (back, y, z), (back, v, w), (x, v, w), tint)


def white_volume(m):
    """Folded white metal around two tapering studio windows."""
    x0, x1, y0, y1 = 5.8, 21.8, 7.7, 37.8
    inner = x1 - 1.1
    z = 16.4
    # Dark glass core, set behind the folded sheet.
    m.prism(rect(17.6, y0 + .3, inner, y1 - .3), z, 31.9, DARK, cap=False, bottom=True)
    low = [(25.8, z), (y1, z), (y1, 34), (30.2, 34), (19.4, 37.35), (17.6, 37.7),
           (y0, 37.7), (y0, 31.4), (9.6, 31.4), (19.4, 28.7), (19.4, 27.7),
           (y0, 27.7), (y0, 22.4), (10.2, 22.4), (25.8, 17.3)]
    plate(m, low, x1, inner, WHITE)
    # Occupied studios inside the tapering openings.
    w = m.wall((inner, y0), (inner, y1))
    for i, (s, base, h) in enumerate(((1.1, 28, 3), (3.3, 28, 2.6), (7.7, 28, 1.2),
                                      (1.1, 18.4, 3.6), (5.5, 18.4, 2.4), (7.7, 18.2, 1.9), (12.1, 17.6, .9))):
        w.panel(s, base, 1.9, h, ROOMS[i % 3], .05)
    if m.detail:
        for i in range(9):
            s = .1 + i * 2.2
            top = 22.3 - max(0, s - 2.5) * .33
            w.panel(s, z + .2, .13, top - z - .2, MULLION, .1)
            if s < 11.7:
                w.panel(s, 27.75, .13, 31.35 - max(0, s - 1.9) * .275 - 27.75, MULLION, .1)
    w.panel(9, z + .1, 18, .5, STEEL, .12)
    # South return, above the atrium roof and beside the atrium glass.
    s = m.wall((18.35, y0), (x1, y0))
    s.panel(s.length / 2, 22.4, s.length, 5.3, WHITE, 0)
    glazed = inner - 18.35
    s.panel(glazed / 2, 27.7, glazed, 3.7, DARK, -.28)
    s.panel(glazed / 2, z, glazed, 6, DARK, -.28)
    s = m.wall((x0, y0), (x1, y0))
    s.panel(s.length / 2, 31.4, s.length, 6.3, WHITE, 0)
    ribs(m, (x0, y0), (x1, y0), 31.8, 37.6)
    # North return: white metal beyond a tall corner window and room ribbons.
    n = m.wall((x1, y1), (x0, y1))
    n.panel(n.length / 2, 14.3, n.length, 19.7, WHITE, 0)
    for j, (a, b) in enumerate(zip(FLOORS[3:], FLOORS[4:])):
        n.panel(9.6, a + 1.1, 11.6, b - a - 1.8, DARK, .05)
        for i in range(4):
            if occupied(i, j, 73, 36):
                n.panel(5.25 + i * 2.9, a + 1.25, 2.4, b - a - 2.1, ROOMS[(i + j) % 3], .09)
    n.panel(1, 19.5, 1.7, 10.4, FRIT, .06)
    e = m.wall((x1, y0), (x1, y1))
    e.panel(29.2, 19.5, 1.5, 10.4, FRIT, .06)
    e.panel(29.2, 23.4, 1.3, 2.4, ROOMS[0], .1)
    # Continuous folded roof and west side above the lower green roof.
    path = [(y0, 37.7), (17.6, 37.7), (19.4, 37.35), (30.2, 34), (y1, 34)]
    for (a, za), (b, zb) in zip(path, path[1:]):
        m.quad((x0, a, za), (inner, a, za), (inner, b, zb), (x0, b, zb), SEDUM)
        m.quad((x0, b, 31.6), (x0, a, 31.6), (x0, a, za), (x0, b, zb), WHITE)
        m.beam((x0, a, za - .2), (x0, b, zb - .2), .2, WHITE, 4)
    m.beam((x0, y1, 33.8), (x1, y1, 33.8), .2, WHITE, 4)
    slab(m, 16.8, 34.3, 19.8, 36.6, 34, .9, STEEL)
    if m.detail:
        roof = lambda y: 37.7 if y < 17.6 else 37.7 - (y - 17.6) * .194 if y < 19.4 else (
            37.35 - (y - 19.4) * .3102 if y < 30.2 else 34)
        for i in range(26):
            y = y0 + (i + .5) * (y1 - y0) / 26
            top = roof(y) - .1
            cuts = [(z + .1, top)]
            if y < 25.8:
                a = 22.4 if y < 10.2 else 17.3 + (25.8 - y) * 5.1 / 15.6
                cuts = [(a + .1, top)]
                if y < 19.4:
                    c = 31.4 if y < 9.6 else 28.7 + (19.4 - y) * 2.7 / 9.8
                    cuts = [(a + .1, 27.6), (c + .1, top)]
            if y > 35.8:
                cuts = [(z + .1, 19.3), (30.1, top)]
            for a, b in cuts:
                e.panel(y - y0, a, .2, b - a, RIB, .04)


def build(m):
    podium(m)
    bar(m)
    loft(m)
    library(m)
    white_volume(m)
    # The paved entrance court between the loft and the library.
    m.prism(rect(-12.2, -39.1, -5.5, -33.9), 0, .08, pavers("77797a"))
    m.light(-8, -36, 4, 7, "ffc98c")
    m.light(17.5, -36, 3.8, 7, "ffc98c")
    m.light(23, 6, 3.8, 7, "ffc98c")
