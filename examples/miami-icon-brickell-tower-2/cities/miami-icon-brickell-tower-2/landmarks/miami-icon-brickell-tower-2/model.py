"""Icon Brickell Tower 2, the south tower at 495 Brickell Avenue, 2008.

Three stacked white frames hold a dark glass slab with open balconies along
both long sides. +X runs down the slab toward Biscayne Bay, -Y faces the park.
Levels, fins and the staggered frame beams follow the 2024 federal lidar.
"""
from art import glass, metal, warm

SKEW = .1885                       # both short ends lean by this much per metre
WEST, EAST, FACE = -35.78, 35.23, 13.13


def end(x, y):
    return x + SKEW * y


def outline(y, inset=0):
    a, b = WEST + inset, EAST - inset
    return [(end(a, -y), -y), (end(b, -y), -y), (end(b, y), y), (end(a, y), y)]


PLACE = dict(
    name="Icon Brickell Tower 2",
    at=[-80.1885973, 25.76827422],
    angle=-13.48,
    group="attraction",
    view=[0, 0, 90, 17.3, 60, -38],
    detail=55,
    replace=[outline(FACE)],
    # A service drive passes within half a metre of the west end.
    lot=dict(ground=[(end(x, y), y) for x, y in ((WEST - .15, -FACE - 1), (EAST + 1, -FACE - 1),
                                                 (EAST + 1, FACE + 1), (WEST - .15, FACE + 1))],
             surface="plaza"),
)

FRAME = "e3e4e0"
SLAB = "a9afb1"
SOFFIT = "8d9497"
RAIL = glass("83979f")
PANE = "38454f"
GLASS = glass(PANE)
ROOM = warm(PANE)                  # the same pane by day, lamplit at night
MULLION = "6d787e"
PANEL = "959b9d"
LOUVER = metal("6f7a80")
DECK = "b3b4b0"
PLANT = "c9cac5"
STEEL = metal("9aa2a4")

WALL = 11.2                        # glass behind the balconies
EDGE = 12.6                        # balcony slab and rail
PANE_IN = .45                      # glass behind the frame on the short ends
ROOF, TOP = 176.65, 184.1
PODIUM = 42.85                     # the shared pool deck meets the north side

LEVELS = [11.15, 13.95, 16.95, 19.85, 22.85, 25.85, 28.85, 31.75, 34.75, 37.75, 42.85,
          47.65, 50.65, 53.6, 56.6, 59.55, 62.55, 65.65, 70.55, 73.35, 76.3, 79.25, 82.25,
          85.2, 88.2, 91.15, 94.15, 97.1, 100.05, 103, 106, 108.95, 111.95, 114.9, 117.85,
          120.85, 124.05, 128.85, 131.65, 134.65, 137.65, 140.55, 143.55, 146.55, 149.5,
          152.45, 155.45, 158.4, 161.35, 164.35, 167.3, 170.25, 173.35, 176.65]
STACKS = [(11.15, 65.65), (70.55, 124.05), (128.85, TOP)]
RINGS = {z for s in STACKS for z in s}

# White beams at each level, one string per bay from west to east.
SOUTH_FINS = [-24.1, -15, -6.8, 6.3, 19.7]
NORTH_FINS = [-24.2, -15.4, -6.8, 1.8, 19.8]
SOUTH = ["100010001000100011100010001000100010111000100010001000",
         "100101010001010001110100010100010100110100010100010100",
         "101000100010001001101000100010001000110010001000100010",
         "110000010100010101110001000101000101110101010001010001",
         "101000100010001001101000100010001000110010001000100010",
         "110101000101000101100101010001010001110001000101000101"]
NORTH = ["000000000000010001110100010100010100110100010100010100",
         "000000000000000011100010001000100010111000100010001000",
         "000000000000000101100001010001010000110000000101000101",
         "000000000010001001101000100010000000110000001000100011",
         "000000000010010101110001000101000101110101010001010001",
         "000000000010001001101000100010001000110010001000100010"]
# Short ends: south bay, then north bay.
WEST_BEAMS = ["000000010100010101110001000001000101110101010001010001",
              "000000000010001001101000100010001000110010001000100010"]
EAST_BEAMS = ["100010001000100011100010001000100010111000100010001000",
              "100101010001010001110100010100010100110100010100010100"]
WEST_POST, EAST_POST = -2.0, 2.8


def occupied(floor, room, side):
    n = (floor * 7349 + room * 9151 + side * 3571 + floor * room * 613) & 0xffff
    n = (n ^ n >> 7) * 40503 & 0xffff
    return (n ^ n >> 9) % 100 < 15


def bar(m, x0, x1, y0, y1, z0, z1, tint):
    """A box between two sheared cross sections, so it can meet a leaning end."""
    ring = [(x0(y0), y0), (x1(y0), y0), (x1(y1), y1), (x0(y1), y1)]
    m.prism(ring, z0, z1, tint, bottom=m.detail)


def at(x):
    return lambda y: x


def beam(m, side, a, b, z):
    """One white frame member along a long side."""
    y0, y1 = sorted((side * (EDGE + .03), side * FACE))
    if m.detail:
        bar(m, a, b, y0, y1, z - .55, z + .07, FRAME)
        return
    y, back = side * FACE, side * EDGE
    p, q = ((a(y), y), (b(y), y)) if side < 0 else ((b(y), y), (a(y), y))
    m.quad((*p, z - .55), (*q, z - .55), (*q, z + .07), (*p, z + .07), FRAME)
    r, s = ((b(back), back), (a(back), back)) if side < 0 else ((a(back), back), (b(back), back))
    m.quad((*p, z + .07), (*q, z + .07), (*r, z + .07), (*s, z + .07), FRAME)


def core(m):
    m.prism(outline(WALL, 1.2), 0, 11.15, GLASS, cap=False)
    for i, (lo, hi) in enumerate(STACKS):
        m.prism(outline(WALL, PANE_IN), lo, min(hi, ROOF), GLASS, cap=DECK, bottom=m.detail)
        if i < 2:
            waist = outline(WALL, 1.1)
            m.prism(waist, hi, STACKS[i + 1][0], GLASS, cap=False)
            if m.detail:
                for w in m.walls(waist):
                    count = round(w.length / 2.2)
                    for k in range(1, count):
                        w.panel(w.length * k / count, hi, .5 if k % 4 == 0 else .12,
                                STACKS[i + 1][0] - hi, PANEL if k % 4 == 0 else MULLION, .03)


def long_side(m, side, fins, beams):
    left = lambda y: end(WEST, y)
    right = lambda y: end(EAST, y)
    bounds = [left] + [at(x) for x in fins] + [right]
    # The podium closes the lower north side except for the last bay.
    low = bounds if side < 0 else bounds[5:]
    for i, z in enumerate(LEVELS):
        closed = side > 0 and z < PODIUM - 1
        a, b = (low[0], low[-1]) if closed else (left, right)
        y0, y1 = side * WALL, side * EDGE
        ring = [(a(y0), y0), (b(y0), y0), (b(y1), y1), (a(y1), y1)]
        if side > 0:
            p, q = ring[2], ring[3]
        else:
            p, q = ring[3], ring[2]
            ring = ring[::-1]
        m.quad(*[(*v, z) for v in ring], SLAB)
        m.quad((*p, z - .26), (*q, z - .26), (*q, z), (*p, z), SLAB)
        if z < ROOF:
            m.quad((*p, z), (*q, z), (*q, z + 1.08), (*p, z + 1.08), RAIL)
        if m.detail:
            m.quad(*[(*v, z - .26) for v in ring[::-1]], SOFFIT)
            if z < ROOF:                      # rail seen from the balcony
                m.quad((*q, z), (*p, z), (*p, z + 1.08), (*q, z + 1.08), RAIL)
        run = None                            # join neighboring beams
        for j in range(7):
            ring_beam = z in RINGS and (side < 0 or z > PODIUM or j == 5)
            on = j < 6 and (beams[j][i] == "1" or ring_beam)
            if on and run is None:
                run = j
            elif not on and run is not None:
                beam(m, side, bounds[run], bounds[j], z)
                run = None

    y0, y1 = sorted((side * WALL, side * FACE))
    for lo, hi in STACKS:
        for j, x in enumerate(fins):
            z = PODIUM if side > 0 and lo < 20 and j < 4 else lo - .55
            bar(m, at(x - .26), at(x + .26), y0, y1, z, hi - .5 if hi == TOP else hi, FRAME)
    for x in fins if side < 0 else fins[4:]:
        bar(m, at(x - .4), at(x + .4), *sorted((side * WALL, side * 12.5)), 0, 10.9, PANEL)
    if m.detail and side < 0:                 # glazing grid of the recessed base
        base = m.wall(*outline(WALL, 1.2)[:2])
        for r in range(1, 24):
            base.panel(base.length * r / 24, 0, .16, 10.8, PANEL, .05)
        for z in (3.9, 7.4):
            base.panel(base.length / 2, z, base.length, .3, FRAME, .06)
    if side > 0:
        bar(m, left, at(fins[4]), WALL, FACE - .1, 0, PODIUM - .3, PANEL)

    # Walls behind the balconies.
    a, b = (end(WEST, side * WALL) + .5, end(EAST, side * WALL) - .5)
    w = m.wall((a, -WALL), (b, -WALL)) if side < 0 else m.wall((b, WALL), (a, WALL))
    edges = [a] + fins + [b]
    room = 0
    for j, (u, v) in enumerate(zip(edges, edges[1:])):
        n = max(2, round((v - u) / 4.4))
        for k in range(n):
            c = u + (v - u) * (k + .5) / n
            s = c - a if side < 0 else b - c
            room += 1
            for f, (z, up) in enumerate(zip(LEVELS, LEVELS[1:])):
                if side > 0 and z < PODIUM and j < 5:
                    continue
                if occupied(f, room, side + 2):
                    w.panel(s, z + .1, (v - u) / n - .7, min(up - z, 3) - .5, ROOM, .04)
            if m.detail:
                for lo, hi in STACKS:
                    if side > 0 and lo < 20 and j < 5:
                        lo = PODIUM
                    hi = min(hi, ROOF)
                    for e in (0, .5):
                        w.panel(s + ((v - u) / n) * (e - .5), lo, .3 if e == 0 else .1, hi - lo,
                                PANEL if e == 0 else MULLION, .07)


def short_end(m, east):
    x, post, beams = (EAST, EAST_POST, EAST_BEAMS) if east else (WEST, WEST_POST, WEST_BEAMS)
    sign = 1 if east else -1
    def wall(inset):
        p, q = [(end(x - sign * inset, y), y) for y in (-WALL, WALL)]
        return m.wall(p, q) if east else m.wall(q, p)
    w, k = wall(PANE_IN), (1 + SKEW * SKEW) ** .5
    def s(y):
        return ((y if east else -y) + WALL) * k
    bays = [(-FACE, post), (post, FACE)]

    def member(y0, y1, z0, z1, inset=0, back=.5):
        a, b = sorted((x - sign * inset, x - sign * back))
        bar(m, lambda y: end(a, y), lambda y: end(b, y), y0, y1, z0, z1, FRAME)

    for i, z in enumerate(LEVELS):
        for (a, b), row in zip(bays, beams):
            if row[i] == "1" and z not in RINGS:
                member(a, b, z - .5, z + .07, .02)
        if z in RINGS:
            member(-FACE, FACE, z - .55, z + .07, 0, 1.2)
    for lo, hi in STACKS:
        top = hi - .5 if hi == TOP else hi
        for y in (-FACE + .3, FACE - .3):
            member(y - .3, y + .3, lo - .55, top, 0, .6)
        member(post - .22, post + .22, lo, top, .01)

    n = 14
    for f, (z, up) in enumerate(zip(LEVELS, LEVELS[1:])):
        gap = z in (65.65, 124.05)
        face = wall(1.1) if gap else w
        blank = not east and z < PODIUM - 1   # solid where the podium joins
        for r in range(5):
            y = -WALL + 2 * WALL * (r + .5) / 5
            if abs(y - post) > .3 and not (blank and y > post) and occupied(f, r, 7 + east):
                face.panel(s(y), z + .3, 2 * WALL / 7 - .3, min(up - z, 3) - .55, ROOM, .04)
        if m.detail and not gap:
            w.panel(s(0), z - .14, w.length, .28, MULLION, .06)
    if not east:
        w.panel(s((post + WALL) / 2), 0, (WALL - post) * k, PODIUM - .3, PANEL, .1)
    if m.detail:
        for lo, hi in STACKS:
            for r in range(n + 1):
                w.panel(w.length * r / n, lo, .1, min(hi, ROOF) - lo, MULLION, .08)
        base = wall(1.2)
        for r in range(8):
            base.panel(base.length * r / 7, 0, .22, 10.6, FRAME, .05)
        for z in (3.9, 7.4):
            base.panel(base.length / 2, z, base.length, .3, FRAME, .06)


def crown(m):
    """The upper frame stays open above glazed and louvered screens."""
    outer, inner = outline(FACE), [(end(a, y), y) for a, y in
                                   ((WEST + 1.9, -10.35), (EAST - 1.9, -10.35),
                                    (EAST - 1.9, 10.35), (WEST + 1.9, 10.35))]
    m.sides(outer, TOP - .62, outer, TOP, FRAME)
    m.sides(inner[::-1], TOP - .62, inner[::-1], TOP, FRAME)
    m.cap(outer, TOP, FRAME, [inner])
    if m.detail:
        for i in range(4):
            j = (i + 1) % 4
            m.quad(*[(*p, TOP - .62) for p in (outer[j], outer[i], inner[i], inner[j])], FRAME)
    for side, fins in ((-1, SOUTH_FINS), (1, NORTH_FINS)):
        y = side * 11.5
        xs = [end(WEST, y) + .6] + fins + [end(EAST, y) - .6]
        for a, b in zip(xs, xs[1:]):
            m.box((a + b) / 2, y, ROOF, b - a - .5, .16, 5.8, LOUVER, bottom=False)
            if m.detail:
                w = m.wall((a, y - .08), (b, y - .08)) if side < 0 else m.wall((b, y + .08), (a, y + .08))
                count = round((b - a) / 1.1)
                for i in range(1, count):
                    w.panel(w.length * i / count, ROOF + .1, .14, 5.6, PANEL, .05)
    for x, sign in ((WEST + .5, 1), (EAST - .66, 1)):
        a, b = lambda y: end(x, y), lambda y: end(x + .16, y)
        bar(m, a, b, -WALL, WALL, ROOF, 182.4, LOUVER)
        if m.detail:
            for i in range(1, 14):
                y = -WALL + 2 * WALL * i / 14
                bar(m, lambda v: end(x - .05, v), lambda v: end(x + .21, v), y - .06, y + .06, ROOF, 182.4, PANEL)


def rooftop(m):
    def block(x0, y0, x1, y1, z, tint=PLANT, base=ROOF, cap=None):
        m.box((x0 + x1) / 2, (y0 + y1) / 2, base, x1 - x0, y1 - y0, z - base, tint, bottom=False, top=cap)
    block(-7, 1.6, 19.7, 11.4, 184.0, cap="d2d2cc")
    block(-7, -5.5, 19.7, 1.6, 180.62, cap="bfc0bb")
    ring = [(19.7, -4.1), (end(EAST - .75, -4.1), -4.1), (end(EAST - .75, 7.2), 7.2), (19.7, 7.2)]
    m.prism(ring, ROOF, 180.62, PLANT, cap="c4c5bf")
    for x in (-6.8, 6.3, 19.5):                       # fire walls across the south well
        block(x - .15, -10.3, x + .15, -5.5, 180.6)
    # Cooling tower with two fans inside a screen.
    block(-17.5, -8.4, -10, -2.7, 183.1, STEEL)
    for x in (-15.6, -11.9):
        m.column(x, -5.5, 183.1, 1.55, .55, STEEL, 16 if m.detail else 10, cap="3f474b")
        if m.detail:
            for a, b in (((x - 1.3, -5.5), (x + 1.3, -5.5)), ((x, -6.8), (x, -4.2))):
                m.beam((*a, 183.72), (*b, 183.72), .09, PLANT, 4)
    block(-18.6, -1.5, -8.6, -1.1, 182.0)
    block(-18.8, -5.8, -18.4, -1.1, 182.0)
    # Square duct loop, stair and plant along the west deck.
    for r in ((-18, 6.2, -10, 7.8), (-18, -.3, -10, 1.3), (-18, 1.3, -16.4, 6.2), (-11.2, 1.3, -10, 6.2)):
        block(*r, 180.1)
    block(-24.3, 6.9, -11, 9.4, 180.62)
    block(-10, .2, -7, 7, 180.62)
    block(-30.5, -9.7, -27.9, -1.4, 180.62)
    if m.detail:
        block(-27.9, -6.4, -24.6, -5, 179)
        block(-25.8, -5, -24.6, -.5, 179.4)
        block(-24.2, 2.4, -21.8, 4.8, 178.4, STEEL)
        for x, y in ((8, 8.7), (10.5, 8.6), (16.5, 6.2)):
            m.box(x, y, 184, 1.1, 1.1, 1.35, STEEL, bottom=False)
        for x, y in ((2, -2), (12, -1.5), (25, 2), (29, 4)):
            m.box(x, y, 180.62, 1.1, 1.1, .8, STEEL, bottom=False)
    else:
        for x, y in ((8, 8.7), (10.5, 8.6), (16.5, 6.2)):
            m.box(x, y, 184, 1.1, 1.1, 1.35, STEEL, bottom=False)


def build(m):
    core(m)
    long_side(m, -1, SOUTH_FINS, SOUTH)
    long_side(m, 1, NORTH_FINS, NORTH)
    short_end(m, False)
    short_end(m, True)
    crown(m)
    rooftop(m)
