"""Miami Beach City Hall, 1977, at Convention Center Drive and 17th Street.

The local frame follows the walls. 17th Street lies on the negative Y side and
Convention Center Drive on the positive X side. Roof, ledges, curved corner,
rooftop structures and banks follow the 2024 federal lidar.
"""
from math import cos, hypot, pi, sin

from art import glass, metal, warm, washed

PLAZA = "c9c2b4"

PLACE = dict(
    name="Miami Beach City Hall",
    at=[-80.1353, 25.7928],
    angle=1.6,
    group="attraction",
    view=[-6, 0, 7, 19.0, 62, -42],
    detail=75,
    replace=[[[-35.8, -29.2], [19.4, -29.2], [19.4, 16.8], [18.3, 22.6], [15.0, 27.4],
              [10.2, 30.6], [4.5, 31.7], [2.0, 31.8], [2.0, 35.2], [-35.8, 35.2]]],
    lot=dict(ground=[-37, -45, 26, 43], surface="lawn",
             driveway=dict(path=[[-6, -30], [-6, -45]], width=12, color="c9c2b4")),
)

WHITE = washed("f1eee6")
FACE = "f1eee6"
SHADE = "d8d2c6"
SOFFIT = "c4b09a"
ROOF = "dcdbd5"
GRAVEL = "c6c5bf"
PANE = glass("2c3640")
ROOM = warm("35404a")
FRAME = metal("4c5257")
STEEL = metal("9aa1a3")
RED = "b8402f"
GRASS = "86ad5e"
WALLING = "cfc8ba"

W, S, E, N = -35.8, -29.25, 19.45, 35.3      # outer face of the top floor
CX, CY, R = 4.5, 16.83, 14.95                # curved corner
LW, LS, LE, LN = -34.2, -26.3, 17.7, 33.7    # walls below the overhang
PASS0, PASS1 = -8.6, 12.0                    # open passage on the east side
COURT0, COURT1 = -14.0, 4.6                  # entrance court on the south side
LEDGE, SILL, HEAD, BROW, TOP, DECK = 12.0, 12.5, 14.35, 15.2, 16.45, 16.22


def bow(r, n, a=0., b=90.):
    return [(CX + r * cos(pi / 180 * (a + (b - a) * i / n)), CY + r * sin(pi / 180 * (a + (b - a) * i / n)))
            for i in range(n + 1)]


def inset(ring, d):
    """Move every edge of a counterclockwise outline inward by d."""
    out = []
    for p, q, r in zip(ring[-1:] + ring[:-1], ring, ring[1:] + ring[:1]):
        a, b = (q[0] - p[0], q[1] - p[1]), (r[0] - q[0], r[1] - q[1])
        la, lb = hypot(*a), hypot(*b)
        n1, n2 = (-a[1] / la, a[0] / la), (-b[1] / lb, b[0] / lb)
        k = d / (1 + n1[0] * n2[0] + n1[1] * n2[1])
        out.append((q[0] + (n1[0] + n2[0]) * k, q[1] + (n1[1] + n2[1]) * k))
    return out


def outline(m):
    """Roof edge, with the small set-backs over the court and the passage."""
    return ([(W, S), (-7, S), (-7, S + .85), (5, S + .85), (5, S), (E, S), (E, 4.9), (18.35, 4.9),
             (18.35, PASS1), (E, PASS1)] + bow(R, 18 if m.detail else 9) + [(2, CY + R), (2, N), (W, N)])


def occupied(key, i):
    """A fixed, sparse choice of rooms in use after dark."""
    return (key * 37 + i * 23 + (i * i * 7) % 11) % 17 in (0, 5, 11)


def bay(m, w, s0, s1, z0, z1, key, out=.05):
    """One dark ribbon with separate panes. The same rooms light at any distance."""
    w.panel((s0 + s1) / 2, z0, s1 - s0, z1 - z0, PANE, out)
    n = max(1, round((s1 - s0) / 1.55))
    step = (s1 - s0) / n
    for i in range(n):
        if occupied(key, i):
            w.panel(s0 + (i + .5) * step, z0 + .12, step - .16, z1 - z0 - .24, ROOM, out + .03)
    if m.detail:
        for i in range(1, n):
            w.panel(s0 + i * step, z0, .07, z1 - z0, FRAME, out + .06)


def split(length, n, pier, lead=0., tail=0.):
    """Openings between piers. Lead and tail are glazed corner bays."""
    a = lead + pier if lead else pier
    b = length - (tail + pier if tail else pier)
    step = (b - a + pier) / n
    bays = [(a + i * step, a + (i + 1) * step - pier) for i in range(n)]
    return ([(0, lead)] if lead else []) + bays + ([(length - tail, length)] if tail else [])


def brow(m, a, b, bays, key, low, corner=(0, 0)):
    """Overhanging top floor. Low holds the wall line under its sloped soffit."""
    back = .62
    w = m.wall(a, b)
    length = w.length
    at = w.pt
    m.quad(at(0, 11), at(length, 11), at(length, LEDGE), at(0, LEDGE), WHITE)
    # Sloped sill in front of the recessed glass.
    m.quad(at(0, LEDGE), at(length, LEDGE), at(length - corner[1] * back, SILL, -back),
           at(corner[0] * back, SILL, -back), FACE)
    m.quad(at(0, HEAD), at(length, HEAD), at(length, BROW), at(0, BROW), WHITE)
    m.quad(at(0, HEAD), at(corner[0] * back, HEAD, -back), at(length - corner[1] * back, HEAD, -back),
           at(length, HEAD), SHADE)
    m.quad((*a, 11), (*low[0], 10.35), (*low[1], 10.35), (*b, 11), SOFFIT)
    edges = [0] + [e for pair in bays for e in pair] + [length]
    for s0, s1 in zip(edges[::2], edges[1::2]):
        if s1 - s0 > .05:
            w.box((s0 + s1) / 2, LEDGE, s1 - s0, back + .06, HEAD - LEDGE, WHITE, -(back + .06) / 2, top=False)
    for i, (s0, s1) in enumerate(bays):
        s0, s1 = max(s0, corner[0] * back), min(s1, length - corner[1] * back)
        bay(m, w, s0, s1, SILL, HEAD, key + i, -back)


def lower(m, a, b, bays, key, rows=((4.5, 6.5), (8.2, 10.2)), base=0.):
    """Two floors of ribbons between projecting white bands and piers."""
    w = m.wall(a, b)
    m.quad(w.pt(0, base), w.pt(w.length, base), w.pt(w.length, 11), w.pt(0, 11), WHITE)
    for j, (z0, z1) in enumerate(rows):
        for i, (s0, s1) in enumerate(bays):
            bay(m, w, s0, s1, z0, z1, key + 5 * j + i)
    if len(rows) > 1:
        (z0, z1), (z2, z3) = rows
        w.box(w.length / 2, z1, w.length + .3, .36, z2 - z1, WHITE, top="aaa69d")
        w.box(w.length / 2, z0 - .5, w.length + .3, .36, .5, WHITE, top="aaa69d")
        edges = [0] + [e for pair in bays for e in pair] + [w.length]
        for s0, s1 in zip(edges[::2], edges[1::2]):
            if s1 - s0 > .05:
                for z, top in rows:
                    w.box((s0 + s1) / 2, z, s1 - s0, .36, top - z, WHITE, top=False)
    return w


def top_floor(m):
    ring = outline(m)
    # Rounded parapet: a sloped shoulder, a crest and a shallow drop to the deck.
    m.sides(ring, BROW, inset(ring, 1.05), TOP, WHITE)
    m.sides(inset(ring, 1.05), TOP, inset(ring, 1.3), TOP, FACE)
    m.sides(inset(ring, 1.3), TOP, inset(ring, 1.45), DECK, SHADE)
    m.cap(inset(ring, 1.45), DECK, ROOF)

    n = -7 - W
    brow(m, (W, S), (-7, S), split(n, 4, .9, tail=0), 3, [(LW, LS), (-7, LS)], (1, 0))
    n = E - 5
    brow(m, (5, S), (E, S), split(n, 2, 1.0, tail=3.2), 9, [(5, LS), (LE, LS)], (0, 1))
    n = 4.9 - S
    brow(m, (E, S), (E, 4.9), split(n, 5, .9, lead=3.0), 14, [(LE, LS), (LE, 4.9)], (1, 0))
    brow(m, (2, N), (W, N), split(2 - W, 6, .9), 24, [(2, LN), (LW, LN)], (0, 1))
    brow(m, (W, N), (W, S), split(N - S, 10, .9), 33, [(LW, LN), (LW, LS)], (1, 1))

    # Plain panel over the entrance court.
    y = S + .85
    m.quad((-7, y, 11), (5, y, 11), (5, y, BROW), (-7, y, BROW), WHITE)
    for x, side in ((-7, 1), (5, -1)):
        p = [(x, S, 11), (x, y, 11), (x, y, BROW), (x, S, BROW)]
        m.quad(*(p if side > 0 else p[::-1]), SHADE)
    m.quad((COURT0, LS, 10.98), (COURT0, -20.5, 10.98), (COURT1, -20.5, 10.98), (COURT1, LS, 10.98), SOFFIT)
    m.quad((-7, y, 10.99), (-7, LS, 10.99), (5, LS, 10.99), (5, y, 10.99), SOFFIT)

    # Upper balcony between the ribbon and the curved corner.
    x = 18.35
    m.box(x - .15, (4.9 + PASS1) / 2, 11, .3, PASS1 - 4.9, 1.9, WHITE)
    m.quad((x, 4.9, HEAD), (x, PASS1, HEAD), (x, PASS1, BROW), (x, 4.9, BROW), WHITE)
    w = m.wall((15, 4.9), (15, PASS1))
    bay(m, w, 0, w.length, 11.6, HEAD, 41, 0)
    m.quad((15, 4.9, HEAD), (15, PASS1, HEAD), (x, PASS1, HEAD), (x, 4.9, HEAD), SHADE)
    m.quad((x, 4.9, 11), (E, 4.9, 11), (E, 4.9, BROW), (x, 4.9, BROW), SHADE)
    m.quad((x, 4.9, 11), (15, 4.9, 11), (15, 4.9, HEAD), (x, 4.9, HEAD), WHITE)
    m.quad((10, PASS0, 10.98), (10, PASS1, 10.98), (LE + .7, PASS1, 10.98), (LE + .7, PASS0, 10.98), SOFFIT)


def drum(m):
    """The blank curved volume, raised clear of a set-back base."""
    n = 18 if m.detail else 9
    low = 7.6
    edge = [(E, PASS1)] + bow(R, n) + [(2, CY + R)]
    for (a, b), (c, d) in zip(edge, edge[1:]):
        m.quad((a, b, low), (c, d, low), (c, d, BROW), (a, b, BROW), WHITE)
        m.tri((a, b, low), (2, PASS1, low), (c, d, low), SOFFIT)
    m.quad((10, PASS1, low), (E, PASS1, low), (E, PASS1, BROW), (10, PASS1, BROW), WHITE)
    m.quad((2, CY + R, low), (2, N, low), (2, N, BROW), (2, CY + R, BROW), WHITE)
    # Base wall, with a few tall dark openings.
    base = bow(11.9, n, -16.2, 90)
    for i, ((a, b), (c, d)) in enumerate(zip(base, base[1:])):
        w = m.wall((a, b), (c, d))
        m.quad((a, b, 0), (c, d, 0), (c, d, low), (a, b, low), WHITE)
        if (i * 9 // n) % 3 == 1:
            w.panel(w.length / 2, 2.4, w.length, 4, PANE)
    x, y = base[0]
    m.quad((10, y, 0), (x, y, 0), (x, y, low), (10, y, low), SHADE)
    m.quad((CX, CY + 11.9, 0), (1, CY + 11.9, 0), (1, CY + 11.9, 11), (CX, CY + 11.9, 11), WHITE)
    m.quad((1, CY + 11.9, 0), (1, LN, 0), (1, LN, 11), (1, CY + 11.9, 11), WHITE)


def lower_floors(m):
    lower(m, (LW, LS), (COURT0, LS), split(COURT0 - LW, 3, .9), 50)
    lower(m, (COURT1, LS), (LE, LS), split(LE - COURT1, 2, .9, tail=2.4), 61)
    w = lower(m, (LE, LS), (LE, PASS0), split(PASS0 - LS, 3, .8, lead=2.0, tail=0), 70)
    lower(m, (1, LN), (LW, LN), split(1 - LW, 6, .9), 84, base=.9)
    w = lower(m, (LW, LN), (LW, LS), split(LN - LS, 10, .9), 97)
    for s in (12, 31, 48):
        w.panel(s, .1, 3.2, 2.7, "7d8283")
    # Entrance court: glazed doors under two plain floors with dark windows.
    y = -20.5
    w = m.wall((COURT0, y), (COURT1, y))
    m.quad((COURT0, y, 0), (COURT1, y, 0), (COURT1, y, 11), (COURT0, y, 11), WHITE)
    s = w.length
    w.panel(s / 2, .15, s - 2.4, 3.6, PANE)
    for k in (-3.1, 0, 3.1):
        w.panel(s / 2 + k, .15, 2.1, 2.6, ROOM, .08)
        if m.detail:
            w.panel(s / 2 + k, .15, .08, 2.6, FRAME, .12)
    w.box(s / 2, 3.75, s, 2.2, .4, FACE, .9)
    for j, (z0, z1) in enumerate(((4.9, 6.7), (8.2, 10.2))):
        for i, (a, b) in enumerate(split(s, 3, 1.1)):
            bay(m, w, a, b, z0, z1, 120 + 4 * j + i)
    m.quad((COURT0, LS, 0), (COURT0, y, 0), (COURT0, y, 11), (COURT0, LS, 11), SHADE)
    m.quad((COURT1, y, 0), (COURT1, LS, 0), (COURT1, LS, 11), (COURT1, y, 11), SHADE)
    for x in (COURT0 - .3, COURT1 + .3):
        m.box(x, LS - .5, 0, .9, 1.9, 11, WHITE)
    m.light(-4.7, -23, 3.4, 9, "ffd9a0")
    # Passage from Convention Center Drive.
    m.quad((LE, PASS0, 0), (10, PASS0, 0), (10, PASS0, 11), (LE, PASS0, 11), SHADE)
    m.box(LE, PASS0 - .1, 0, 1.3, .9, 11, WHITE)
    m.quad((10, PASS0, 0), (10, 13.6, 0), (10, 13.6, 11), (10, PASS0, 11), WHITE)
    w = m.wall((10, PASS0), (10, PASS1))
    w.panel(w.length / 2, .15, w.length - 3, 3.5, PANE)
    for k in (-1.3, 1.3):
        w.panel(w.length / 2 + k, .15, 2.1, 2.6, ROOM, .08)
    for i, (a, b) in enumerate(split(w.length, 3, 1.0)):
        bay(m, w, a, b, 8.2, 10.2, 140 + i)
    m.box(14.2, 8, 6.9, 8.4, 8, .35, WHITE)
    m.box(18.25, 8, 7.25, .3, 8, .75, WHITE)
    for z in (8.35, 8.75):
        m.beam((18.25, 4, z), (18.25, 12, z), .05, RED, 4)
    if m.detail:
        for i in range(5):
            m.beam((18.25, 4 + 2 * i, 8), (18.25, 4 + 2 * i, 8.75), .045, RED, 4)
    m.column(17.2, 4.6, 0, .45, 6.9, WHITE, 10, cap=False)
    m.light(14, 2, 3.4, 9, "ffd9a0")


def roof(m):
    # Round lattice roof over the central atrium, with its solid hub.
    x, y, r = -.37, 12.2, 10.35
    n = 36 if m.detail else 20
    m.column(x, y, DECK, r, 1.2, FACE, n, cap=glass("4a545b"))
    ring = [(x + r * cos(2 * pi * i / n), y + r * sin(2 * pi * i / n)) for i in range(n)]
    m.edge(ring, 17.48, .16, FACE, 4 if m.detail else 3)
    count = 7 if m.detail else 3
    for i in range(-count, count + 1):
        d = i * r / (count + 1)
        h = (r * r - d * d) ** .5
        k = .09 if m.detail else .14
        m.box(x, y + d, 17.42, 2 * h, k * 2, .14, FACE, bottom=False)
        m.box(x + d, y, 17.42, k * 2, 2 * h, .15, FACE, bottom=False)
    m.column(x, y, 17.42, 2.45, 1.58, GRAVEL, 16 if m.detail else 10, cap=ROOF)
    # Penthouse, stair head and round plant enclosure.
    m.box(-6.4, -8, DECK, 7.8, 11.4, 20.07 - DECK, FACE, top=ROOF, bottom=False)
    m.box(-13.45, 1.1, DECK, 3.4, 8.8, 19.62 - DECK, FACE, top=ROOF, bottom=False)
    m.column(.25, -21.4, DECK, 3.25, 19.58 - DECK, SHADE, 20 if m.detail else 12, cap=GRAVEL)
    m.box(-1.7, -20.1, 19.5, 1.2, 1.6, 2.65, STEEL, bottom=False)
    m.box(2.6, -24, 19.5, .8, .8, .85, STEEL, bottom=False)
    if m.detail:
        m.box(-6.4, -8, 20.05, 7.0, 10.6, .06, GRAVEL, bottom=False)
        w = m.wall((-2.5, -13.7), (-2.5, -2.3))
        for s in (2.6, 8.2):
            w.panel(s, DECK + .5, 2.4, 2, "8f9697")
        for px, py in ((-28, -18), (-24, 9), (-29, 24), (-18, -21), (12, -14), (12, -2), (-18, 29)):
            m.box(px, py, DECK, 1.1, 1.1, .5, STEEL, bottom=False)


def slope(m, rows, tint=GRASS):
    """Grass between matching rows of points."""
    for a, b in zip(rows, rows[1:]):
        for p, q, r, s in zip(a, a[1:], b[1:], b):
            m.quad(p, s, r, q, tint)


def grounds(m):
    k = 5 if m.detail else 3
    # South-east bank, around the glazed corner.
    rows = []
    for ds, de, z in ((0, 0, 3.2), (1.3, 1.1, 2.9), (2.8, 2.6, 1.8), (4.8, 4.6, .85), (7.4, 6.4, .35), (9.8, 7.8, .05)):
        corner = [(LE + de * sin(pi / 2 * i / k), LS - ds * cos(pi / 2 * i / k), z) for i in range(k + 1)]
        rows.append([(COURT1, LS - ds, z)] + corner + [(LE + de, PASS0, z)])
    slope(m, rows)
    for a, b in zip(rows, rows[1:]):
        p, q = a[0], b[0]
        m.quad((*q[:2], 0), (*p[:2], 0), p, q, WALLING)
        p, q = a[-1], b[-1]
        m.quad((*p[:2], 0), (*q[:2], 0), q, p, WALLING)
    # South-west bank. Its inner edge opens diagonally toward 17th Street.
    prev = None
    for y, x, z in ((LS, COURT0 - .8, 3.5), (-28, -14.9, 3.0), (-30, -16.0, 2.6), (-33, -17.7, 1.85),
                    (-36, -19.4, 1.0), (-39, -21.1, .35), (-42, -22.6, .05)):
        if prev:
            py, px, pz = prev
            m.quad((-34.6, py, pz), (-34.6, y, z), (x, y, z), (px, py, pz), GRASS)
            m.quad((x, y, 0), (px, py, 0), (px, py, pz), (x, y, z), WALLING)
            m.quad((-34.6, py, 0), (-34.6, y, 0), (-34.6, y, z), (-34.6, py, pz), WALLING)
        prev = y, x, z
    # Planted bank below the curved corner.
    n = 12 if m.detail else 8
    rows = [[(px, py, z) for px, py in bow(r, n, a, 90)]
            for r, a, z in ((11.9, -13, 1.65), (16.5, -9, 1.65), (18.5, -8, 1.25), (20.6, -7, .4), (21.4, -7, .05))]
    slope(m, rows)
    for a, b in zip(rows, rows[1:]):
        p, q = a[0], b[0]
        m.quad((*p[:2], 0), (*q[:2], 0), q, p, WALLING)
        p, q = a[-1], b[-1]
        m.quad((*q[:2], 0), (*p[:2], 0), p, q, WALLING)
    # North terrace and its round service pad.
    rows = [[(-35.6, y, z), (CX, y, z)] for y, z in ((28.7, 1), (36.5, .95), (39.6, .5), (42.4, .05))]
    slope(m, [r[::-1] for r in rows][::-1])
    for a, b in zip(rows, rows[1:]):
        m.quad((*b[0][:2], 0), (*a[0][:2], 0), a[0], b[0], WALLING)
    m.column(-29.6, 39.2, 0, 3.7, 2.2, WALLING, 24 if m.detail else 14, cap=GRAVEL)
    m.box(-29.0, 39.5, 2.2, 5.3, 2.8, 4.0, SHADE, top=GRAVEL, bottom=False)
    # Paving, all but flush.
    m.cap([(-15.2, -28.6), (COURT0, LS), (COURT0, -20.5), (COURT1, -20.5), (COURT1, -36), (0, -45),
           (-12, -45), (-20.5, -38)], .1, PLAZA)
    m.cap([(10, PASS0), (25.5, PASS0), (25.5, 13.6), (10, 13.6)], .1, PLAZA)
    for x, y, h, kind in ((21.3, -36.5, 15.5, "palm"), (8.6, -37.2, 15.5, "palm"), (19.2, -42.8, 16.5, "palm"),
                          (14.2, -42.2, 13, "palm"), (-18.8, -41.4, 10.5, "oak"), (-14.8, -38.6, 8.5, "oak"),
                          (12.5, 38.2, 15.5, "palm"), (22, 31.4, 16.5, "palm"), (17.1, 37.4, 13, "palm"),
                          (-16.5, 38.6, 10.5, "oak"), (4.2, 40.1, 9.5, "oak"), (-7.5, 40.6, 11, "oak")):
        m.tree(x, y, 0, h, kind)


def bridge(m):
    """Covered footbridge to the city garage across the service lane."""
    x0, x1, y0, y1 = -48.6, W + 1.6, 31.6, 35.6
    x, y, w, d = (x0 + x1) / 2, (y0 + y1) / 2, x1 - x0, y1 - y0
    m.box(x, y, 6.4, w, d, .5, FACE)
    m.box(x, y, 10.9, w, d, .35, FACE)
    for side in (y0 + .12, y1 - .12):
        m.box(x, side, 6.9, w, .16, 1.1, FACE, bottom=False)
        if m.detail:
            for i in range(5):
                m.box(x0 + .3 + i * 3, side, 8, .22, .22, 2.9, FACE, top=False, bottom=False)
    m.box((W - 15.6) / 2, 35, 10.95, -15.6 - W, 2.6, .28, FACE)


def build(m):
    top_floor(m)
    drum(m)
    lower_floors(m)
    roof(m)
    grounds(m)
    bridge(m)
