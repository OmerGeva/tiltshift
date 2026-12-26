"""Los Angeles Union Station, 1939, with its clock tower, arcades and patio.

Local X runs south along Alameda Street and local Y runs east, so the street
front is on the negative Y side. Zero height is the paving at the entrance.
Heights and extents follow the federal lidar listed in source.json.
"""
from math import cos, pi, sin, tau

from art import (circle, clay, edges, glass, leaf, metal, pavers, rectangle,
                 warm, washed)

SLOPE = .25                       # every tile roof on the main building
HALL = (-60.7, 4.3, -6.7, 20.6)   # west, east, front and back in local metres
GATE = (-14.6, 5.1, -11.8)
AXIS = -4.75                      # entrance and waiting room share this line
TOWER = (8.75, -4.25)
ARCADE = [19.6, 26.6, 33.7]       # between the surveyed piers
HALL_ARCHES = [-49.2, -35.8, -22.4]
WAITING = [37, 43.2, 49.4, 55.6, 61.8]

PLACE = dict(
    name="Los Angeles Union Station",
    at=[-118.2366, 34.0561],
    angle=-100.1,
    group="attraction",
    view=[-4, 14, 7, 17.95, 56, 52],
    detail=70,
    replace=[
        [-60.9, -9.8, -14.7, 21], [-14.7, -11.9, 5.2, 21], [-13, -14.6, 3.5, -11.8], [4, -9.1, 13.6, 14.1], [13.5, -.7, 39, 14.1],
        [38.8, -11.2, 50, 27.4], [49.9, -9.4, 85.7, 22.4], [85.6, -9.4, 134.6, -2.5],
        [85.6, -2.6, 91.4, 10.8], [-90.3, -6.7, -60.8, 14.8], [-101.7, -7.4, -88.6, 1.8],
        [-129.6, -6.5, -101.6, 1.1], [-18.8, 20.9, 9.3, 72.4], [-20, 72.3, 12, 77],
        [41, 27.3, 53.4, 73], [15.8, 72.6, 36, 77.2],
    ],
    lot=dict(ground=[
        [-130.6, -7.6], [-103, -7.6], [-103, -8.4], [-62, -8.4], [-62, -11], [-44, -11],
        [-44, -19.2], [92, -19.2], [92, -11], [135, -11], [135, -1.4], [92.4, -1.4],
        [92.4, 11.8], [88, 11.8], [88, 23.4], [54.6, 23.4], [54.6, 78], [-21, 78],
        [-21, 21.6], [-61.8, 21.6], [-61.8, 15.9], [-91.4, 15.9], [-91.4, 2.9], [-130.6, 2.9]],
        surface="plaza"),
)

WALL = "f1ead9"
LIT = washed("f1ead9")
SHADE = "d9ceb9"
DADO = "87503a"
BROWN = "9a694a"
DEEP = "6b3a2b"
TILE = clay("a9563e")
EDGE = "8b4532"
TILEWORK = "8ba3b0"
TILEBLUE = "4f7186"
BRONZE = "574a3a"
PANE = glass("35424a")
LAMP = warm("35424a")             # the same glass by day, lit at night
DARK = "3b322c"
FLAT = "d3cfc5"
PAVING = pavers("a5664f")
STONE = "d8cdb6"
SKY = glass("77868d")
IRON = "33302c"


def rows(count, lit):
    return [i in lit for i in range(count)]


def dado(m, a, b, z=1.05, gaps=()):
    """The terracotta-coloured base that runs around the building."""
    w = m.wall(a, b)
    at = 0
    for g0, g1 in list(gaps) + [(w.length, 0)]:
        if g0 - at > .05:
            w.panel((at + g0) / 2, 0, g0 - at, z, DADO, .05)
        at = g1


def openings(m, a, b, base, top, arches, depth, tint, inner=0, reveal=None, back=False, small=False):
    """A wall pierced by arches: (distance, half width, spring height).

    `inner` narrows the far end of each opening for a splayed surround.
    """
    w = m.wall(a, b)
    n = (10 if m.detail else 4) if small else 14 if m.detail else 7
    reveal = reveal or tint

    def face(out, trim, flip):
        def q(*p):
            pts = [w.pt(s, z, out) for s, z in p]
            m.quad(*(pts[::-1] if flip else pts), tint)
        at = 0
        for c, half, spring in arches:
            r = half - trim
            q((at, base), (c - r, base), (c - r, top), (at, top))
            arc = [(c - r * cos(pi * i / n), spring + r * sin(pi * i / n)) for i in range(n + 1)]
            for (s, z), (t, y) in zip(arc, arc[1:]):
                q((s, z), (t, y), (t, top), (s, top))
            at = c + r
        q((at, base), (w.length, base), (w.length, top), (at, top))

    face(0, 0, False)
    if small and not m.detail:
        return w
    if back:
        face(-depth, inner, True)
    for c, half, spring in arches:
        def line(r, out):
            return ([w.pt(c - r, base, out)]
                    + [w.pt(c - r * cos(pi * i / n), spring + r * sin(pi * i / n), out) for i in range(n + 1)]
                    + [w.pt(c + r, base, out)])
        near, far = line(half, 0), line(half - inner, -depth)
        for p, q, r, s in zip(near, near[1:], far[1:], far):
            m.quad(q, p, s, r, reveal)
    return w


def gable(m, x0, x1, y0, y1, ridge, zr, along="x", over=.45, ends=(True, True),
          sides=(True, True), tint=WALL, base=0, slope=SLOPE):
    """Walls and a tile roof, with the ridge running along local x or y."""
    def P(u, v, z):
        return (u, v, z) if along == "x" else (v, u, z)
    if along == "x":
        u0, u1, v0, v1 = x0, x1, y0, y1
    else:
        u0, u1, v0, v1 = y0, y1, x0, x1
    flip = along != "x"

    def q(pts, paint):
        m.quad(*(pts[::-1] if flip else pts), paint)

    def drop(v):
        return zr - slope * abs(v - ridge)
    under = .24
    if sides[0]:
        q([P(u0, v0, base), P(u1, v0, base), P(u1, v0, drop(v0) - under), P(u0, v0, drop(v0) - under)], tint)
    if sides[1]:
        q([P(u1, v1, base), P(u0, v1, base), P(u0, v1, drop(v1) - under), P(u1, v1, drop(v1) - under)], tint)
    for u, on, turn in ((u0, ends[0], True), (u1, ends[1], False)):
        if on:
            low = [P(u, v0, base), P(u, v1, base), P(u, v1, drop(v1) - under), P(u, v0, drop(v0) - under)]
            tip = [P(u, v0, drop(v0) - under), P(u, v1, drop(v1) - under), P(u, ridge, zr - under)]
            if turn != flip:
                low, tip = low[::-1], tip[::-1]
            m.quad(*low, tint)
            m.tri(*tip, tint)
    a, b = u0 - (.25 if ends[0] else 0), u1 + (.25 if ends[1] else 0)
    lo, hi = v0 - over, v1 + over
    q([P(a, lo, drop(lo)), P(b, lo, drop(lo)), P(b, ridge, zr), P(a, ridge, zr)], TILE)
    q([P(a, ridge, zr), P(b, ridge, zr), P(b, hi, drop(hi)), P(a, hi, drop(hi))], TILE)
    # Tile edge, and a plain soffit under each eave.
    for v, wall, sign in ((lo, v0, 1), (hi, v1, -1)):
        z = drop(v)
        e = [P(a, v, z - under), P(b, v, z - under), P(b, v, z), P(a, v, z)]
        s = [P(a, wall, z - under), P(b, wall, z - under), P(b, v, z - under), P(a, v, z - under)]
        q(e if sign > 0 else e[::-1], EDGE)
        q(s if sign > 0 else s[::-1], SHADE)
    for u, on, sign in ((a, ends[0], -1), (b, ends[1], 1)):
        if on:
            for v, t in ((lo, ridge), (ridge, hi)):
                e = [P(u, v, drop(v) - under), P(u, t, drop(t) - under), P(u, t, drop(t)), P(u, v, drop(v))]
                q(e if sign > 0 else e[::-1], EDGE)
    if m.detail:
        m.beam(P(a, ridge, zr + .02), P(b, ridge, zr + .02), .13, EDGE, 4)


def pent(m, low, high, tint=TILE, under=.2):
    """A single-slope roof from its low edge a, b to its high edge."""
    a, b = low
    c, d = high
    m.quad(a, b, c, d, tint)
    down = [(x, y, z - under) for x, y, z in (a, b, c, d)]
    m.quad(*down[::-1], SHADE)
    for (p, q), (r, s) in zip(edges([a, b, c, d]), edges(down)):
        m.quad(r, s, q, p, EDGE)


def skylight(m, x, y, z, w, d):
    m.box(x, y, z - .7, w, d, .7, metal("8d8f8c"), top=SKY, bottom=False)


def bars(m, w, s, z, width, h, across, up, out, t=.09):
    if not m.detail:
        return
    for i in range(1, across):
        w.panel(s - width / 2 + width * i / across, z, t, h, BRONZE, out)
    for i in range(1, up):
        w.panel(s, z + h * i / up - t / 2, width, t, BRONZE, out + .01)


def tall_window(m, w, s, z, half, spring, out, lit=()):
    """An arched bronze window. `lit` lists occupied panes as (column, row)."""
    n = 14 if m.detail else 7
    w.arch(s, z, 2 * half, spring - z + half, PANE, out, n)
    cols, up = 5, 5
    cw, ch = 2 * half / cols, (spring - z) / up
    for i, j in lit:
        w.panel(s - half + (i + .5) * cw, z + j * ch + .06, cw - .12, ch - .12, LAMP, out + .02)
    if m.detail:
        bars(m, w, s, z, 2 * half, spring - z, cols, up, out + .04)
        w.panel(s, spring - .1, 2 * half, .2, BRONZE, out + .06)
        for i in range(1, cols):
            x = -half + i * cw
            w.panel(s + x, spring, .09, (half * half - x * x) ** .5, BRONZE, out + .04)
        for j in (1, 2):
            x = (half * half - (j * ch) ** 2) ** .5 if j * ch < half else 0
            if x:
                w.panel(s, spring + j * ch, 2 * x, .09, BRONZE, out + .05)


def hall(m):
    x0, x1, y0, y1 = HALL
    front = 17.35
    gable(m, x0, x1, y0, y1, 6.5, 20.9, sides=(False, True), tint=LIT)
    arches = [(x - x0, 4.1, 10.6) for x in HALL_ARCHES]
    w = openings(m, (x0, y0), (GATE[0], y0), 0, front, arches, .9, LIT, inner=1.0, reveal=BROWN)
    lit = (((1, 1), (3, 2)), ((0, 2), (2, 0), (4, 3)), ((1, 3), (3, 0)))
    for x, panes in zip(HALL_ARCHES, lit):
        tall_window(m, w, x - x0, 3.3, 3.15, 10.6, -.86, panes)
    if m.detail:
        w.box(w.length / 2, 16.75, w.length, .3, .22, WALL, .1)
        w.box(w.length / 2, 16.3, w.length, .16, .12, WALL, .06)
    # Low street range under a thin continuous canopy.
    a, b, y = -57.3, GATE[0], -9.5
    m.box((a + b) / 2, (y + y0) / 2, 0, b - a, y0 - y, 3.1, WALL, top=False, bottom=False)
    m.box((a + b) / 2, (y + y0) / 2 - .2, 3.1, b - a + .3, y0 - y + .5, .25, DEEP, top=FLAT)
    v = m.wall((a, y), (b, y))
    gaps = [(x - a - 3.6, x - a + 3.6) for x in HALL_ARCHES]
    dado(m, (a, y), (b, y), gaps=gaps)
    dado(m, (x0, y0), (a, y0))
    dado(m, (a, y0), (a, y))
    for k, x in enumerate(HALL_ARCHES):
        v.panel(x - a, 0, 7.2, 2.75, DEEP, .05)
        for i in range(5):
            on = (i + 2 * k) % 5 in (1, 3)
            v.panel(x - a - 2.4 + 1.2 * i, .05, 1.0, 2.35, LAMP if on else PANE, .08)
    for x in (-49, -36.8, -24.2):
        skylight(m, x, 13.4, 19.95, 4.0, 3.4)
    # Back of the ticket hall above the north patio.
    back = m.wall((x1, y1), (x0, y1))
    for x, panes in ((-35.8, ((1, 2),)), (-49.2, ((3, 1), (2, 3)))):
        s = x1 - x
        back.arch(s, 5.0, 7.6, 9.6, BROWN, .04, 12 if m.detail else 8)
        tall_window(m, back, s, 5.2, 3.0, 10.6, .08, panes)
    dado(m, (x0, y1 + .01), (x0, y0))


def entrance(m):
    x0, x1, y = GATE
    eave = 17.4
    gable(m, x0, x1, y, 2.6, AXIS, 19.9, along="y", over=.35, ends=(False, False), tint=LIT)
    c, spring = AXIS - x0, 10.75
    w = openings(m, (x0, y), (x1, y), 0, eave - .2, [(c, 4.45, spring)], 1.2, LIT, inner=1.1, reveal=BROWN)
    n = 18 if m.detail else 7
    zr = 19.9 - .24
    m.tri((x0, y, eave - .2), (x1, y, eave - .2), (AXIS, y, zr), LIT)
    # Tile-edged barrel, then the dark red wall with its oculus and lunette.
    def ring(r, out):
        return ([w.pt(c - r, 0, out)]
                + [w.pt(c - r * cos(pi * i / n), spring + r * sin(pi * i / n), out) for i in range(n + 1)]
                + [w.pt(c + r, 0, out)])
    outer, lip, deep = ring(3.35, -1.2), ring(2.72, -1.2), ring(2.72, -4.2)
    for i in range(len(outer) - 1):
        m.quad(outer[i + 1], outer[i], lip[i], lip[i + 1], TILEWORK)
        m.quad(lip[i + 1], lip[i], deep[i], deep[i + 1], DEEP)
    if m.detail:
        # Alternate blue lozenges, an original pattern in place of the tile design.
        for side in (-1, 1):
            for i in range(9):
                z = 4.0 + .75 * i
                s = c + side * 3.03
                p = [w.pt(s, z - .24, -1.17), w.pt(s + .2, z, -1.17), w.pt(s, z + .24, -1.17), w.pt(s - .2, z, -1.17)]
                m.quad(*p, TILEBLUE)
        for i in range(13):
            a = pi * (i + .5) / 13
            def at(r, t):
                return w.pt(c + r * cos(t), spring + r * sin(t), -1.17)
            m.quad(at(2.83, a), at(3.03, a - .07), at(3.23, a), at(3.03, a + .07), TILEBLUE)
    w.arch(c, 0, 5.44, spring + 2.72, "7b4231", -4.18, n)
    w.arch(c, 3.4, 4.5, 3.35, SHADE, -4.1, n)
    w.arch(c, 3.4, 3.9, 3.05, LAMP, -4.06, n)
    for r, tint, out in ((.85, SHADE, -4.1), (.55, PANE, -4.06)):
        k = 14 if m.detail else 6
        for i in range(k):
            a, b = tau * i / k, tau * (i + 1) / k
            m.tri(w.pt(c, 9.2, out), w.pt(c + r * cos(a), 9.2 + r * sin(a), out),
                  w.pt(c + r * cos(b), 9.2 + r * sin(b), out), tint)
    if m.detail:
        for i in range(-3, 4):
            x = .5 * i
            w.panel(c + x, 3.4, .07, 1.1 + (max(0, 1.9 ** 2 - x * x)) ** .5, DEEP, -4.02)
        for i in range(5):
            w.panel(c, 3.8 + .5 * i, 2 * (max(.1, 1.95 ** 2 - max(0, .5 * i - .7) ** 2)) ** .5, .07, DEEP, -4.0)
    m.cap([(AXIS - 4.4, y - .1), (AXIS + 4.4, y - .1), (AXIS + 2.7, y + 4.2), (AXIS - 2.7, y + 4.2)], .1, PAVING)
    # Doors, striped piers and the thin canopy. The letters on it are omitted.
    for i in range(4):
        w.panel(c - 1.95 + 1.3 * i, .05, 1.12, 2.5, LAMP if i in (1, 2) else PANE, -4.02)
    for side in (-1, 1):
        w.box(c + side * 3.7, 0, 1.9, .5, 3.1, "a4694c", .1)
        for j in range(4 if m.detail else 0):
            w.panel(c + side * 3.7, .5 + .7 * j, 1.92, .28, DEEP, .37)
    m.box(AXIS, -13.1, 3.1, 16.1, 2.7, .24, DEEP, top=FLAT)
    m.box(AXIS, -13.1, 3.34, 16.4, 2.9, .13, BROWN)
    dado(m, (x0, y), (x1, y), gaps=[(c - 4.7, c + 4.7)])
    dado(m, (x0, HALL[2]), (x0, y))
    dado(m, (x1, y), (x1, -9))
    for x in (-9.8, .3):
        m.light(x, -12.9, 2.8, 5, "ffc987")
    m.light(AXIS, -9.6, 5.5, 6, "ffb870")


def tower(m):
    x, y = TOWER
    h, top = 4.65, 29.75
    body = rectangle(x, y, 2 * h, 2 * h)
    m.prism(body, 0, top, LIT, cap=FLAT)
    m.box(x, y, top - .1, 2 * h + .36, 2 * h + .36, .26, LIT)
    for k, w in enumerate(m.walls(body)):
        clock(m, w, h, 24.7)
        if m.detail:
            for i in range(5):
                for j in range(2):
                    w.panel(h - 1.1 + .55 * i, 28.15 + .5 * j, .34, .24, "a99d88", .04)
    dado(m, (x - h, y - h), (x + h, y - h))
    dado(m, (x + h, y - h), (x + h, -.6))
    # Belfry with canted corners and tile-framed openings.
    r, c, z = 3.75, .7, 35.75
    crown = [(x - r + c, y - r), (x + r - c, y - r), (x + r, y - r + c), (x + r, y + r - c),
             (x + r - c, y + r), (x - r + c, y + r), (x - r, y + r - c), (x - r, y - r + c)]
    m.prism(crown, top, z, LIT, cap=False)
    for w in m.walls(crown)[::2]:
        s = w.length / 2
        w.panel(s, top + .2, 3.3, 4.0, TILEWORK, .05)
        w.panel(s, top + .2, 1.95, 3.2, DARK, .09)
        if m.detail:
            for i in range(7):
                for e in (-1.3, 1.3):
                    w.panel(s + e, top + .5 + .52 * i, .3, .22, TILEBLUE, .08)
            for i in range(5):
                w.panel(s - 1.0 + .5 * i, top + 3.68, .24, .24, TILEBLUE, .08)
            w.panel(s, top + 1.7, 1.95, .1, "8b8069", .12)
            w.panel(s, top + .2, .1, 3.2, "8b8069", .12)
    for sx in (-1, 1):
        for sy in (-1, 1):
            m.box(x + sx * 3.75, y + sy * 3.75, top, 1.15, 1.15, 1.75, LIT)
    m.box(x, y, z - .35, 2 * r + .3, 2 * r + .3, .35, LIT)
    e = 4.15
    low = rectangle(x, y, 2 * e, 2 * e)
    m.prism(low, z, z + .22, EDGE, cap=False, bottom=True)
    for a, b in edges(low):
        m.tri((*a, z + .22), (*b, z + .22), (x, y, 38.0), TILE)
        if m.detail:
            m.beam((*a, z + .24), (x, y, 38.02), .12, EDGE, 4)
    green = metal("4d6158")
    m.column(x, y, 37.7, .42, 1.1, green, 8 if m.detail else 5, .2)
    m.beam((x, y, 38.6), (x, y, 41.75), .07, green, 5, .025)
    for k, zz in enumerate((39.1, 39.6, 40.05, 40.45)):
        m.column(x, y, zz, .34 - .06 * k, .14, green, 8 if m.detail else 5, .1)
    # Small projecting room beside the entrance gable.
    m.box(7.65, -10.2, 0, 5.1, 2.6, 2.85, WALL, bottom=False)
    m.box(7.65, -10.25, 2.85, 5.3, 2.8, .2, DEEP, top=FLAT)
    dado(m, (5.1, -11.5), (10.2, -11.5))
    dado(m, (10.2, -11.5), (10.2, -8.9))
    m.wall((4.1, -8.9), (13.4, -8.9)).panel(3.6, 3.5, 1.6, 1.7, PANE, .06)


def clock(m, w, s, z):
    """Bare bronze hour marks and hands set straight on the plaster."""
    k = 12
    for i in range(k):
        a = tau * i / k
        c, d = sin(a), cos(a)
        r0, r1, t = 1.42, 1.92, .13 if i % 3 else .19
        p = [(r0 * c - t * d, r0 * d + t * c), (r0 * c + t * d, r0 * d - t * c),
             (r1 * c + t * d, r1 * d - t * c), (r1 * c - t * d, r1 * d + t * c)]
        m.quad(*[w.pt(s + u, z + v, .07) for u, v in p], IRON)
    for a, r, t in ((tau * 10.15 / 12, 1.0, .1), (tau * 9 / 60, 1.5, .07)):
        c, d = sin(a), cos(a)
        p = [(-.3 * c - t * d, -.3 * d + t * c), (-.3 * c + t * d, -.3 * d - t * c),
             (r * c + t * d, r * d - t * c), (r * c - t * d, r * d + t * c)]
        m.quad(*[w.pt(s + u, z + v, .12) for u, v in p], IRON)


def south_arcade(m):
    """The open passage between the entrance hall and the restaurant."""
    x0, x1, y0, y1, zr = 4.3, 49.8, -.4, 13.8, 11.65
    gable(m, x0, x1, y0, y1, 6.5, zr, ends=(False, True), sides=(False, False))
    eaves = zr - SLOPE * 6.9 - .24, zr - SLOPE * 7.3 - .24
    arches = [(x, 2.4, 4.75) for x in ARCADE]
    openings(m, (13.4, y0), (39, y0), 0, eaves[0], [(x - 13.4, h, z) for x, h, z in arches], .9, WALL, back=True)
    openings(m, (39, y1), (x0, y1), 0, eaves[1], [(39 - x, h, z) for x, h, z in arches[::-1]], .9, WALL, back=True)
    for a, b, top in (((39, y0), (x1, y0), eaves[0]), ((x1, y1), (39, y1), eaves[1])):
        w = m.wall(a, b)
        w.panel(w.length / 2, 0, w.length, top, WALL, 0)
    # Floor, beamed ceiling and the two end walls of the passage.
    m.quad((13.4, y0, .12), (39, y0, .12), (39, y1, .12), (13.4, y1, .12), PAVING)
    m.quad((13.4, y1 - .9, 8.6), (39, y1 - .9, 8.6), (39, y0 + .9, 8.6), (13.4, y0 + .9, 8.6), "6d5a45")
    m.quad((14, y0 + .9, 0), (14, y1 - .9, 0), (14, y1 - .9, 8.6), (14, y0 + .9, 8.6), SHADE)
    end = m.wall((38.6, y1 - .9), (38.6, y0 + .9))
    end.panel(end.length / 2, 0, end.length, 8.6, SHADE, 0)
    end.arch(end.length / 2, 0, 6.4, 7.2, BROWN, .04, 12 if m.detail else 6)
    end.arch(end.length / 2, .1, 5.6, 6.7, PANE, .08, 12 if m.detail else 6)
    for i in (0, 2):
        end.panel(end.length / 2 - 1.4 + 1.4 * i, .2, 1.2, 2.6, LAMP, .1)
    cuts = [(x - 13.4 - 2.4, x - 13.4 + 2.4) for x in ARCADE]
    dado(m, (13.4, y0), (39, y0), gaps=cuts)
    dado(m, (39, y1), (13.9, y1), gaps=[(39 - x - 2.4, 39 - x + 2.4) for x in ARCADE[::-1]])
    for x in ARCADE:
        m.light(x, 6.6, 5.4, 5.5, "ffc987")
        if m.detail:
            m.beam((x, 6.6, 6.0), (x, 6.6, 8.6), .03, IRON, 4)
            m.column(x, 6.6, 5.0, .28, 1.0, LAMP, 6)
    w = m.wall((39, y1), (x0, y1))
    for x in (23.1, 30.1) if m.detail else ():
        for i in range(4):
            w.panel(39 - x, 8.0 + .26 * i, 1.3, .13, "b5a994", .04)


def pavilion(m):
    """Cross gable where the passage meets the restaurant."""
    x0, x1, y0 = 38.9, 49.8, -11.0
    gable(m, x0, x1, y0, 0, 44.3, 9.35, along="y", ends=(True, False), over=.35)
    w = m.wall((x0, y0), (x1, y0))
    w.panel(4.3, 0, 3.3, 4.7, STONE, .05)
    w.panel(4.3, .05, 2.3, 4.0, DARK, .09)
    w.panel(4.3, .05, 1.9, 2.3, LAMP, .11)
    dado(m, (x0, y0), (x1, y0), gaps=[(2.6, 6.0)])
    dado(m, (x0, -.4), (x0, y0))
    # The red-tiled link that turns toward the south side of the patio.
    a, b, c, d, r, e, t = 38.9, 53.2, 13.8, 27.3, 45.2, 5.2, 6.8
    m.prism([(a, c), (b, c), (b, d), (a, d)], 0, 4.95, WALL, cap=False)
    m.quad((a, d, e), (a, c, e), (r, c, t), (r, 21.2, t), TILE)
    m.quad((b, c, e - .3), (b, d, e - .3), (r, 21.2, t), (r, c, t), TILE)
    m.tri((b, d, e - .3), (a, d, e), (r, 21.2, t), TILE)
    m.prism([(a - .25, c), (b + .25, c), (b + .25, d + .25), (a - .25, d + .25)], 4.7, 4.96, EDGE, bottom=True)
    v = m.wall((a, d), (a, c))
    for s, on in ((3.3, False), (7.0, True), (10.7, False)):
        v.panel(s, 1.2, 1.7, 2.1, LAMP if on else PANE, .06)
    dado(m, (a, d), (a, c))


def restaurant(m):
    x0, x1, y0, y1 = 49.8, 76.4, -4.0, 17.4
    gable(m, x0, x1, y0, y1, 6.7, 10.75, ends=(False, True))
    w = m.wall((x0, y0), (x1, y0))
    for i, on in enumerate(rows(5, (1, 4))):
        s = 3.2 + 4.9 * i
        w.panel(s, 5.75, 2.1, 1.75, BROWN, .04)
        w.panel(s, 5.85, 1.8, 1.55, LAMP if on else PANE, .07)
        bars(m, w, s, 5.85, 1.8, 1.55, 4, 2, .1, .06)
    # Street arcade: a pent roof on square piers, then the freestanding walk.
    pent(m, ((x0, -9.4, 3.65), (85.6, -9.4, 3.65)), ((85.6, y0, 5.0), (x0, y0, 5.0)))
    for x in [49.9 + 5.5 * i for i in range(7)]:
        m.box(x, -8.9, 0, .8, .7, 3.4, WALL, top=False, bottom=False)
        if m.detail:
            m.box(x, -8.9, 0, .9, .8, 1.05, DADO, bottom=False)
    m.box((x0 + 85.6) / 2, -8.9, 2.85, 85.6 - x0, .7, .6, WALL)
    for i in range(7):
        w.panel(2.6 + 4.95 * i if i < 5 else 24.6, .1, 1.9, 2.3, LAMP if i in (1, 3) else PANE, .06)
    dado(m, (x0, y0), (85.6, y0))
    # Patio side.
    pent(m, ((85.6, 22.4, 3.75), (53.2, 22.4, 3.75)), ((53.2, y1, 5.05), (85.6, y1, 5.05)))
    for x in [54 + 5.2 * i for i in range(7)]:
        m.box(x, 21.9, 0, .6, .6, 3.6, WALL, top=False, bottom=False)
    back = m.wall((85.6, y1), (x0, y1))
    for i, on in enumerate(rows(6, (2,))):
        back.panel(3.4 + 5.2 * i, .6, 2.6, 2.5, LAMP if on else PANE, .06)
    # Flat-roofed service end.
    for a, b, c, d, z in ((x1, 91.2, -4.0, 10.7, 6.9), (x1, 87, 10.7, 17.4, 7.05)):
        ring = [(a, c), (b, c), (b, d), (a, d)]
        m.prism(ring, 0, z, WALL, cap=FLAT)
    m.box(81, 13.6, 7.05, 5.4, 2.6, 1.4, metal("b2b1aa"))
    m.box(79.2, 6, 6.9, 2.2, 1.8, 1.0, metal("b2b1aa"))
    v = m.wall((91.2, -4), (91.2, 10.7))
    v.panel(4.5, .05, 2.2, 2.5, PANE, .06)
    dado(m, (91.2, -4), (91.2, 10.7))


def walk(m, x0, x1, y0, y1, zr, count, half, closed=()):
    """A freestanding tile-roofed walk with arches along both sides."""
    mid = (y0 + y1) / 2
    gable(m, x0, x1, y0, y1, mid, zr, sides=(False, False), ends=(False, False), over=.3)
    top = zr - SLOPE * (y1 - y0) / 2 - .24
    pitch = (x1 - x0) / count
    row = [(pitch * (i + .5), half, 1.55) for i in range(count)]
    for a, b in (((x0, y0), (x1, y0)), ((x1, y1), (x0, y1))):
        openings(m, a, b, 0, top, row, .5, WALL, back=True, small=True)
        if m.detail:
            dado(m, a, b, .9, [(s - half, s + half) for s, _, _ in row])
    for x, s in ((x0, -1), (x1, 1)):
        a, b = ((x, y1), (x, y0)) if s < 0 else ((x, y0), (x, y1))
        w = openings(m, a, b, 0, top, [((y1 - y0) / 2, 1.5, 1.55)], .5, WALL, back=True, small=True)
        m.tri(w.pt(0, top), w.pt(w.length, top), (x, mid, zr - .2), WALL)
    m.quad((x0, y0, .12), (x1, y0, .12), (x1, y1, .12), (x0, y1, .12), PAVING)


def walks(m):
    walk(m, 85.6, 109, -9.0, -2.8, 5.25, 4, 2.0)
    walk(m, 109, 126.4, -9.0, -2.8, 4.2, 3, 1.5)
    walk(m, 126.4, 134.2, -10.3, -1.9, 4.6, 2, 1.3)
    walk(m, -129.3, -101.6, -6.1, .8, 4.3, 7, 1.35)


def north_wing(m):
    x0, x1, y0, y1 = -90.2, -60.7, -1.0, 14.5
    gable(m, x0, x1, y0, y1, 6.5, 9.95, ends=(True, False))
    w = m.wall((x0, y0), (x1, y0))
    for i, on in enumerate(rows(6, (1, 4))):
        w.panel(2.6 + 4.9 * i, 5.4, 1.9, 1.5, BROWN, .04)
        w.panel(2.6 + 4.9 * i, 5.5, 1.6, 1.3, LAMP if on else PANE, .07)
    pent(m, ((-88.6, -6.9, 3.4), (x1, -6.9, 3.4)), ((x1, y0, 4.75), (-88.6, y0, 4.75)))
    m.box((-88.6 + x1) / 2, -6.4, 2.6, x1 + 88.6, .6, .6, WALL)
    for i in range(5):
        x = -87.8 + 6.55 * i
        m.box(x, -6.4, 0, .75, .6, 3.2, WALL, top=False, bottom=False)
        if m.detail:
            m.box(x, -6.4, 0, .85, .7, .95, DADO, bottom=False)
    for i in range(6):
        w.panel(3.8 + 4.5 * i, .1, 2.0, 2.4, LAMP if i in (0, 3) else PANE, .06)
    back = m.wall((x1, y1), (x0, y1))
    for i, on in enumerate(rows(6, (0, 3))):
        back.panel(2.6 + 4.9 * i, 1.2, 2.9, 2.5, BROWN, .04)
        back.panel(2.6 + 4.9 * i, 1.3, 2.6, 2.3, LAMP if on else PANE, .07)
        bars(m, back, 2.6 + 4.9 * i, 1.3, 2.6, 2.3, 4, 3, .1, .07)
    dado(m, (x1, y1), (x0, y1))
    dado(m, (x0, y1), (x0, 1.7))
    # Small cross-gabled block at the end of the wing.
    a, b, c, d = -101.6, -88.6, -7.1, 1.7
    gable(m, a, b, c, d, -94.9, 7.1, along="y", over=.25, slope=.23)
    v = m.wall((a, c), (b, c))
    v.arch(6.5, 0, 3.4, 4.2, BROWN, .04, 10 if m.detail else 6)
    v.arch(6.5, 0, 2.7, 3.8, DARK, .08, 10 if m.detail else 6)
    v.panel(6.5, .1, 1.7, 2.2, LAMP, .1)
    dado(m, (a, c), (b, c), gaps=[(4.7, 8.3)])
    dado(m, (b, d), (a, d))


def waiting_room(m):
    x0, x1, y0, y1 = -18.5, 9.0, 25.8, 72.3
    gable(m, x0, x1, y0, y1, AXIS, 15.5, along="y")
    gable(m, -17.2, 8.0, 20.6, y0, AXIS, 14.2, along="y", ends=(False, False), over=.3)
    # Tall bronze windows toward each patio.
    for a, b, spots, lit in (((x1, y0), (x1, y1), [y - y0 for y in WAITING], (1, 3)),
                             ((x0, y1), (x0, y0), [y1 - y for y in WAITING], (0, 3))):
        w = m.wall(a, b)
        for i, s in enumerate(spots):
            w.panel(s, 3.0, 3.6, 7.6, BROWN, .04)
            w.panel(s, 3.2, 2.7, 7.0, PANE, .08)
            for j in range(5):
                if i in lit and (j + i) % 3 == 0:
                    w.panel(s - .9 + .9 * (j % 3), 3.3 + 1.4 * j, .78, 1.2, LAMP, .1)
            bars(m, w, s, 3.2, 2.7, 7.0, 3, 5, .13, .1)
            w.panel(s, .1, 2.4, 2.3, PANE, .06)
        dado(m, a, b, gaps=[(s - 1.2, s + 1.2) for s in spots])
        if m.detail:
            w.box(w.length / 2, 11.3, w.length, .24, .18, WALL, .08)
    for y in (37.2, 48.6, 60.4):
        skylight(m, -11.2, y, 14.65, 3.4, 4.2)
    side = m.wall((8.0, 20.6), (8.0, y0))
    side.panel(2.6, 7.2, 1.3, 2.3, "8c8577", .05)
    # Lean-to along the patio end, and low service rooms on the north side.
    pent(m, ((13.9, 13.8, 3.35), (13.9, 30.6, 3.35)), ((8.9, 30.6, 4.6), (8.9, 13.8, 4.6)))
    m.prism([(8.9, 13.8), (13.4, 13.8), (13.4, 30.3), (8.9, 30.3)], 0, 3.25, WALL, cap=False)
    pent(m, ((9, 13.8, 4.58), (9, 20.6, 4.58)), ((4.3, 20.6, 5.7), (4.3, 13.8, 5.7)))
    m.quad((8.9, 13.8, 3.2), (4.3, 13.8, 3.2), (4.3, 13.8, 5.5), (8.9, 13.8, 4.4), WALL)
    v = m.wall((13.4, 13.8), (13.4, 30.3))
    for i, on in enumerate((False, True, False)):
        v.panel(3 + 5.2 * i, .05, 1.8, 2.3, LAMP if on else PANE, .06)
    dado(m, (13.4, 13.8), (13.4, 30.3), .9)
    m.box(-19.2, 24.5, 0, 2, 7.8, 7.4, WALL, top=FLAT, bottom=False)
    m.box(-24.1, 25.8, 0, 7.8, 10.2, 3.1, WALL, top=FLAT, bottom=False)
    # Low concourse against the retaining wall, below the upper deck.
    m.prism([(-19.8, 72.3), (11.8, 72.3), (11.8, 76.8), (-19.8, 76.8)], 0, 5.8, WALL, cap=FLAT)
    if m.detail:
        for i in range(13):
            m.box(-18.4 + 2.4 * i, 74.55, 5.8, .3, 4.3, .22, "e5dfd1", bottom=False)


def patio(m):
    """Planted court with the arcades that close its south and east sides."""
    m.quad((13.95, 13.9, .12), (41.2, 13.9, .12), (41.2, 72.7, .12), (13.95, 72.7, .12), PAVING)
    x0, x1, r = 41.2, 53.2, 47.2
    gable(m, x0, x1, 27.3, 68, r, 4.75, along="y", over=.35, ends=(False, False), sides=(False, True), slope=.21)
    top = 4.75 - .21 * 6 - .24
    for i in range(10):
        y = 28 + 4.35 * i
        m.box(x0 + .35, y, 0, .7, .7, top, WALL, top=False, bottom=False)
        if m.detail:
            m.box(x0 + .35, y, 0, .8, .8, .9, DADO, bottom=False)
    m.quad((46.5, 68, 0), (46.5, 27.3, 0), (46.5, 27.3, 3.9), (46.5, 68, 3.9), SHADE)
    m.quad((x0, 27.3, .12), (46.5, 27.3, .12), (46.5, 68, .12), (x0, 68, .12), PAVING)
    gable(m, 40.4, 53.2, 68, 72.8, 70.4, 5.55, over=.3)
    # East pavilion.
    gable(m, 16, 35.8, 72.8, 77, 75.2, 6.95, over=.3)
    w = m.wall((16, 72.8), (35.8, 72.8))
    for i, on in enumerate((False, True, False, False)):
        w.arch(3 + 4.6 * i, .1, 2.6, 3.8, BROWN, .04, 10 if m.detail else 6)
        w.arch(3 + 4.6 * i, .1, 2.0, 3.4, LAMP if on else PANE, .08, 10 if m.detail else 6)
    hedge, bed = leaf("4f6b3a"), leaf("6b7c45")
    for x, w0 in ((17, 3.6), (22.4, 3.6), (29.8, 3.6), (35.2, 3.6)):
        for y in (24, 38.5, 58.5):
            d = 11 if y < 30 else 9.5
            m.box(x, y, .05, w0, d, .55, hedge, top=bed, bottom=False)
    m.box(15.3, 43, .05, 1.4, 26, .5, hedge, top=bed, bottom=False)
    m.column(26.1, 49.8, .05, 2.2, .5, STONE, 16 if m.detail else 8)
    # Planting positions and heights are from the survey, species from photos.
    for x, y, h in ((32, 40.6, 9.2), (20.3, 40.4, 8.2), (30.4, 59.4, 10.0), (20.2, 59.2, 7.9),
                    (22.9, 29.1, 7.4), (30.3, 24.4, 6.3), (35, 56.4, 9.6)):
        m.tree(x, y, .1, h, "pepper willow")
    for x, y, h in ((40.6, 46.0, 25.6), (14.5, 59.9, 24.9), (14.2, 46.2, 23.9), (14.2, 40.4, 23.3),
                    (38.2, 17.9, 23.3), (14.2, 64.7, 22.5), (18.8, 21.1, 22.1), (14.2, 51.4, 22.1),
                    (14.4, 34.6, 21.9), (40.6, 58.2, 24.5), (40.6, 52.7, 24.2), (40.6, 39.9, 24.4)):
        palm(m, x, y, h)
    for x, y, h in ((17.2, -7.4, 7.8), (22.6, -7.6, 7.0), (30.4, -7.6, 6.2), (36.2, -8.2, 7.6),
                    (16.9, -3.4, 8.0), (36.6, -3.6, 7.6)):
        m.tree(x, y, 0, h, "citrus")


def palm(m, x, y, h):
    """A tall, slim fan palm. Its small crown keeps the surveyed spread."""
    n, r = (8, 2.4) if m.detail else (5, 2.5)
    m.beam((x, y, 0), (x, y, h - 1.2), .24, "8a7258", 5 if m.detail else 3, .15)
    rim = []
    for i in range(2 * n):
        a, reach = pi * i / n + x, r if i % 2 == 0 else .42 * r
        rim.append((x + reach * cos(a), y + reach * sin(a), h - (1.9 if i % 2 == 0 else .7)))
    green, under = leaf("5f7f45"), leaf("7b7148")
    for p, q in edges(rim):
        m.tri(p, q, (x, y, h), green)
        m.tri(q, p, (x, y, h - 2.1), under)


def forecourt(m):
    """Brick walk along the front, with its paired palms at surveyed spots."""
    for ring in ([(-43.6, -18.6), (91.6, -18.6), (91.6, -10.4), (-43.6, -10.4)],
                 [(13.5, -10.4), (38.8, -10.4), (38.8, -.4), (13.5, -.4)]):
        m.cap(ring, .1, PAVING)
    for x, y, h in ((-41.2, -15.1, 26.9), (-37, -17.4, 25.6), (-30.8, -16.4, 26.2), (-28.6, -16.1, 27.1),
                    (-17.1, -16.1, 28.8), (-14.6, -15.8, 27.8), (7.4, -17.8, 28.3), (12.1, -17.8, 25.1),
                    (19, -16.3, 23.6), (22.2, -17.3, 22.7), (33, -17, 23.5), (36.2, -16.4, 22.2),
                    (46.3, -16.1, 24.7), (50.1, -16.4, 22.7), (59.7, -16.7, 25), (64.2, -16.3, 23),
                    (72.3, -16.3, 23.9), (75.5, -15.8, 21.9), (85.9, -16.5, 23.6), (89.4, -15.4, 22.5)):
        palm(m, x, y, h)


def build(m):
    forecourt(m)
    hall(m)
    entrance(m)
    tower(m)
    south_arcade(m)
    pavilion(m)
    restaurant(m)
    walks(m)
    north_wing(m)
    waiting_room(m)
    patio(m)
