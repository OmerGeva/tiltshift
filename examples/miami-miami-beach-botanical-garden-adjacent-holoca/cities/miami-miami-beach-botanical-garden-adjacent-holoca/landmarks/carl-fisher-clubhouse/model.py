"""Carl Fisher Clubhouse, 1916, the oldest public building in Miami Beach.

The origin is under the ridge of the central hall. The enclosed porch faces the
lawn on the negative Y side and the arcade faces Collins Canal. Extents and
heights follow the 2024 federal lidar.
"""
from math import cos, pi, sin, tau

from art import clay, glass, leaf, metal, warm

PLACE = dict(
    name="Carl Fisher Clubhouse",
    at=[-80.13289318, 25.79742007],
    angle=31.0,
    group="attraction",
    view=[0, -.5, 3.2, 20.35, 58, 0],
    detail=60,
    replace=[[[-7.3, -7.1], [7.3, -7.1], [7.3, -5.7], [10.1, -5.7], [10.1, -2.2], [11.6, -2.2],
              [11.6, 4.9], [10.3, 4.9], [10.3, 9.15], [-10.3, 9.15], [-10.3, 4.9], [-11.7, 4.9],
              [-11.7, -2.2], [-10.2, -2.2], [-10.2, -5.7], [-7.3, -5.7]]],
    lot=dict(ground=[[-9.6, -13.6], [9.6, -13.6], [9.6, -9.4], [12.7, -9.4], [12.7, 10.3],
                     [-12.8, 10.3], [-12.8, -9.4], [-9.6, -9.4]], surface="lawn"),
)

WALL = "ecc9b8"
BASE = "d9ab98"
TRIM = "f6f0e6"
TILE = clay("a8513b")
RIDGE = "8c4030"
DECK = "dcdad3"
IRON = metal("3a3d42")
BOWL = "6d625a"
PANE = glass("3f5f66")
LAMP = warm("56767a")            # the same glass by day, lit at night
SLOT = "6c5a52"
LAWN = leaf("7ba353")
HEDGE = leaf("456f35")
WALK = "d9d0c4"

ROOF = 3.47                      # flat roof of the single-storey ring
RAIL = 3.95                      # its parapet
RISE, CREST = .1, 7.47           # ridge line of the hall
EAVE = 4.86
RING = [(-10.2, -5.7), (10.1, -5.7), (10.1, -2.2), (11.6, -2.2), (11.6, 4.9), (10.3, 4.9),
        (10.3, 9.15), (5.8, 9.15), (5.8, 8.0), (-5.95, 8.0), (-5.95, 9.15), (-10.3, 9.15),
        (-10.3, 4.9), (-11.7, 4.9), (-11.7, -2.2), (-10.2, -2.2)]


def fin(m, w, line, z, thick, tint, cope=.1):
    """A thin upright wall whose top follows (s, height) points."""
    for (s, a), (t, b) in zip(line, line[1:]):
        if t > s:
            m.quad(w.pt(s, z), w.pt(t, z), w.pt(t, b), w.pt(s, a), tint)
            m.quad(w.pt(t, z, -thick), w.pt(s, z, -thick), w.pt(s, a, -thick), w.pt(t, b, -thick), tint)
        elif a != b:             # the riser of a step
            lo, hi = min(a, b), max(a, b)
            p = [w.pt(s, lo, -thick), w.pt(s, lo), w.pt(s, hi), w.pt(s, hi, -thick)]
            m.quad(*(p if b > a else p[::-1]), tint)
        if t > s:                # pale coping, a little proud of the wall
            o, i = .06, -thick - .06
            m.quad(w.pt(s, a + cope, o), w.pt(t, b + cope, o), w.pt(t, b + cope, i), w.pt(s, a + cope, i), TRIM)
            m.quad(w.pt(s, a - .06, o), w.pt(t, b - .06, o), w.pt(t, b + cope, o), w.pt(s, a + cope, o), TRIM)
            m.quad(w.pt(t, b - .06, i), w.pt(s, a - .06, i), w.pt(s, a + cope, i), w.pt(t, b + cope, i), TRIM)
    for s, h, flip in ((line[0][0], line[0][1], 1), (line[-1][0], line[-1][1], 0)):
        p = [w.pt(s, z), w.pt(s, z, -thick), w.pt(s, h, -thick), w.pt(s, h)]
        m.quad(*(p[::-1] if flip else p), tint)


def sash(m, w, s, z, width, h, lit=False, across=3, up=4):
    w.panel(s, z - .08, width + .18, h + .16, TRIM, .04)
    w.panel(s, z, width, h, LAMP if lit else PANE, .07)
    if m.detail:
        for i in range(1, across):
            w.panel(s + width * (i / across - .5), z, .04, h, TRIM, .09)
        for i in range(1, up):
            w.panel(s, z + h * i / up - .02, width, .04, TRIM, .094)
        w.box(s, z - .16, width + .3, .16, .09, TRIM, .07)


def arched(m, w, s, z, width, h, lit=False, door=True):
    n = 10 if m.detail else 5
    r = width / 2
    w.arch(s, z, width + .2, h + .1, TRIM, .04, n)
    w.arch(s, z + (.5 if door else .08), width, h - (.5 if door else .08), LAMP if lit else PANE, .07, n)
    w.panel(s, z, .12, h, TRIM, .10)
    if m.detail:
        for d in (-.5, .5):
            w.panel(s + d * r, z + .4, .035, h - .4 - r * .14, TRIM, .09)
        for i in range(1, 6):
            y = z + .5 + (h - r - .5) * i / 5
            w.panel(s, y, width, .035, TRIM, .094)


def bowl(m, x, y, z):
    """A dark planter on a pier."""
    m.lathe(x, y, [(.14, z), (.42, z + .24), (.40, z + .3), (0, z + .3)], BOWL, 10 if m.detail else 6)


def urn(m, x, y, z):
    n = 8 if m.detail else 4
    if m.detail:
        m.box(x, y, z, .3, .3, .1, TRIM, bottom=False)
        m.lathe(x, y, [(.07, z + .1), (.2, z + .36), (.17, z + .46), (.2, z + .48), (.05, z + .56), (0, z + .66)], TRIM, n)
    else:
        m.lathe(x, y, [(.09, z), (.2, z + .42), (0, z + .66)], TRIM, n)


def pier(m, x, y, top=4.25, size=.62):
    m.box(x, y, ROOF, size, size, top - ROOF, WALL, bottom=False)
    m.box(x, y, top, size + .14, size + .14, .1, TRIM)
    bowl(m, x, y, top + .1)


def ring(m):
    m.prism(RING, 0, ROOF, WALL, cap=DECK)
    walls = m.walls(RING)
    for i, w in enumerate(walls):
        if m.detail:
            w.panel(w.length / 2, 0, w.length, .5, BASE, .02)
        if i in (3, 13):         # low gables over the side bays, crown 1.4 m north of centre
            c = 3.6 if i == 3 else w.length - 3.6
            fin(m, w, [(0, RAIL), (c - 1.75, RAIL), (c - 1.6, 4.15), (c, 4.92), (c + 1.6, 4.15),
                       (c + 1.75, RAIL), (w.length, RAIL)], ROOF, .28, WALL)
            for j in range(3):
                sash(m, w, c + (j - 1) * 1.2, .85, .74, 2.05, lit=(i == 13 and j == 1), across=2, up=5)
            n = 14 if m.detail else 8
            for r, o, tint in ((.3, .04, TRIM), (.2, .07, PANE)):
                mid = w.pt(c, 4.12, o)
                for k in range(n):
                    a, b = tau * k / n, tau * (k + 1) / n
                    m.tri(mid, w.pt(c + .8 * r * cos(a), 4.12 + 1.15 * r * sin(a), o),
                          w.pt(c + .8 * r * cos(b), 4.12 + 1.15 * r * sin(b), o), tint)
        else:
            fin(m, w, [(0, RAIL), (w.length, RAIL)], ROOF, .25, WALL)
    # Corner rooms: a short tiled pent between two piers with planters.
    for x, y, out, half in [(-8.7, -5.7, -1, 1.1), (8.65, -5.7, -1, 1.05), (-8.12, 9.15, 1, 1.75), (8.05, 9.15, 1, 1.8)]:
        a, b = (x - half, x + half) if out < 0 else (x + half, x - half)
        o = y + out * .42
        m.quad((a, o, 3.42), (b, o, 3.42), (b, y + out * .07, 3.98), (a, y + out * .07, 3.98), TILE)
        m.quad((b, o, 3.42), (a, o, 3.42), (a, y, 3.36), (b, y, 3.36), TRIM)
    for x, y in [(-9.95, -5.45), (9.85, -5.45), (-7.2, -5.4), (7.2, -5.4),
                 (-10.02, 8.87), (-6.22, 8.87), (6.08, 8.87), (10.02, 8.87)]:
        pier(m, x, y)
    # South rooms
    s = walls[0]
    sash(m, s, 1.5, 1.05, 1.15, 1.7)
    sash(m, s, 18.85, 1.05, 1.15, 1.7, lit=True)
    w = walls[15]                # west side, walking south
    sash(m, w, .95, 1.35, .95, 1.35, up=3)
    arched(m, w, 2.45, .35, 1.15, 2.45, lit=True, door=False)
    w = walls[1]
    arched(m, w, 1.05, .35, 1.15, 2.45, door=False)
    sash(m, w, 2.55, 1.35, .95, 1.35, up=3)
    # North pavilions
    for i, on in ((6, 1), (10, 0)):
        w = walls[i]
        for j in range(3):
            sash(m, w, w.length / 2 + (j - 1) * .95, 1.0, .78, 1.75, lit=(on and j == 0), across=2)
    sash(m, walls[5], 2.5, 1.0, 1.0, 1.75)
    sash(m, walls[11], 1.75, 1.0, 1.0, 1.75, lit=True)


def arcade(m):
    """Five glazed arches below an ornamented frieze, facing the canal."""
    w = m.wall((5.8, 8.0), (-5.95, 8.0))
    pitch = w.length / 5
    for i in range(5):
        arched(m, w, pitch * (i + .5), .08, 1.5, 2.6, lit=i in (1, 2, 4))
    w.box(w.length / 2, 2.98, w.length, .1, .62, TRIM, .03)
    if m.detail:
        for z in (2.98, 3.52):
            w.box(w.length / 2, z, w.length, .2, .08, TRIM, .06)
        for i in range(9):       # plain lozenges and discs in relief
            s, z, r = w.length * (i + .5) / 9, 3.29, .17
            k = 4 if i % 2 else 10
            for j in range(k):
                a, b = tau * j / k, tau * (j + 1) / k
                m.tri(w.pt(s, z, .11), w.pt(s + r * cos(a), z + r * sin(a), .11),
                      w.pt(s + r * cos(b), z + r * sin(b), .11), "dfcfc0")
        for s in (pitch, pitch * 4):
            w.box(s, .3, .12, .12, 2.5, TRIM, .08)
            w.box(s, 2.76, .4, .24, .2, TRIM, .1)
    for i in range(6):
        urn(m, 5.8 - pitch * i + (-.1 if i == 0 else .1 if i == 5 else 0), 7.87, 4.03)


def porch(m):
    x0, x1, y0, y1 = -7.3, 7.3, -7.1, -5.7
    m.box(0, (y0 + y1) / 2, 0, x1 - x0, y1 - y0, 3.2, WALL, top=False, bottom=False)
    e0, z0, e1, z1 = -7.72, 2.95, -5.76, 3.98
    a, b = -7.5, 7.5
    m.quad((a, e0, z0), (b, e0, z0), (b, e1, z1), (a, e1, z1), TILE)
    m.quad((a, e0, z0 - .12), (b, e0, z0 - .12), (b, e0, z0), (a, e0, z0), RIDGE)
    m.quad((b, e0, z0 - .12), (a, e0, z0 - .12), (a, y0, z0 - .06), (b, y0, z0 - .06), TRIM)
    for x, s in ((a, -1), (b, 1)):
        p = [(x, e0, z0 - .12), (x, e1, z0 - .12), (x, e1, z1), (x, e0, z0)]
        m.quad(*(p if s > 0 else p[::-1]), WALL)
    w = m.wall((x0, y0), (x1, y0))
    c = w.length / 2
    if m.detail:
        w.panel(c, 0, w.length, .5, BASE, .02)
        for i in range(24):      # rafter tails
            m.box(-7.1 + 14.2 * i / 23, -7.4, 2.72, .1, .56, .13, TRIM)
    for i, x in enumerate((-5.6, -2.95, 2.95, 5.6)):
        sash(m, w, c + x, .75, 1.85, 1.8, lit=i in (1, 3), across=2, up=2)
    w.panel(c, .05, 2.0, 2.6, TRIM, .04)
    for d in (-1, 1):
        w.panel(c + d * .46, .2, .76, 2.25, LAMP, .07)
        # Two bare staffs lean out from the wall beside the door.
        m.beam((d * 1.4, y0 - .05, 2.0), (d * 1.4, y0 - 1.75, 4.55), .05, IRON, 4)
        w.box(c + d * 1.4, 1.85, .16, .16, .32, IRON, .08)
        m.light(d * 1.4, y0 - .4, 2.0, 3.2, "ffc98c", True)
    for w in (m.wall((x0, y1), (x0, y0)), m.wall((x1, y0), (x1, y1))):
        w.panel(w.length / 2, .75, .5, 1.8, TRIM, .04)
        w.panel(w.length / 2, .82, .36, 1.66, PANE, .07)


def slope(y):
    """Height of the hall roof at a distance north of the origin."""
    side = 4.8 if y > RISE else -4.6
    return CREST + (EAVE - CREST) * (y - RISE) / (side - RISE)


def dormer(m, x, side):
    """A stucco front with a low shaped pediment and a half-round louvre."""
    y = RISE + side * 4.02
    w = m.wall((x - .78, y), (x + .78, y)) if side < 0 else m.wall((x + .78, y), (x - .78, y))
    base = slope(y) - .1
    c, half = .78, .78
    fin(m, w, [(0, 6.0), (.26, 6.05), (c, 6.45), (1.3, 6.05), (2 * half, 6.0)], base, .22, WALL, .09)
    n = 8 if m.detail else 4
    for r, o, tint in ((.46, .05, TRIM), (.38, .08, SLOT)):
        mid = w.pt(c, 5.38, o)
        for k in range(n):
            a, b = pi * k / n, pi * (k + 1) / n
            m.tri(mid, w.pt(c + r * cos(a), 5.38 + r * 1.05 * sin(a), o),
                  w.pt(c + r * cos(b), 5.38 + r * 1.05 * sin(b), o), tint)
    if m.detail:
        for k, l in ((.06, .72), (.17, .64), (.28, .46)):
            w.panel(c, 5.38 + k, l, .045, TRIM, .10)
    # Little tiled roof running back into the main slope.
    front = y - side * .2
    ridge, foot = 6.42, 5.93
    back = lambda z: RISE + side * (CREST - z) / (CREST - EAVE) * (4.7 if side > 0 else 4.7)
    for d in (-1, 1):
        p = [(x, front, ridge), (x + d * .82, front, foot), (x + d * .82, back(foot), foot), (x, back(ridge), ridge)]
        m.quad(*(p if d * side < 0 else p[::-1])[::-1], TILE)
        e = x + d * .7
        q = [(e, front, base), (e, back(foot), foot), (e, front, foot)]
        m.tri(*(q if d * side < 0 else q[::-1]), WALL)


def hall(m):
    X, S, N = 6.3, -4.05, 4.2
    m.box(0, (S + N) / 2, ROOF, 2 * X, N - S, 1.7, WALL, top=False, bottom=False)
    for side, y in ((-1, -4.6), (1, 4.8)):
        p = [(-6.12, y, EAVE), (6.12, y, EAVE), (6.12, RISE, CREST), (-6.12, RISE, CREST)]
        q = [(-6.12, y, EAVE - .14), (6.12, y, EAVE - .14), (6.12, y, EAVE), (-6.12, y, EAVE)]
        wall = S if side < 0 else N
        u = [(6.12, y, EAVE - .14), (-6.12, y, EAVE - .14), (-6.12, wall, EAVE - .02), (6.12, wall, EAVE - .02)]
        for ring_, tint in ((p, TILE), (q, RIDGE), (u, TRIM)):
            m.quad(*(ring_ if side < 0 else ring_[::-1]), tint)
        w = m.wall((-X, S), (X, S)) if side < 0 else m.wall((X, N), (-X, N))
        for i, x in enumerate((-4.6, -1.55, 1.55, 4.6)):
            # Three-part clerestory with clipped upper corners.
            c = X + x
            for grow, o, tint in ((.08, .04, TRIM), (0, .07, LAMP if i in (1, 3) else PANE)):
                g, h = .95 + grow, .42 + grow
                a, b = 3.95 - grow, 3.95 + h
                pts = [(c - g, a), (c + g, a), (c + g, b - .02), (c + .45, b + .2), (c - .45, b + .2), (c - g, b - .02)]
                for j in range(1, 5):
                    m.tri(*[w.pt(s, z, o) for s, z in (pts[0], pts[j], pts[j + 1])], tint)
            if m.detail:
                for d in (-.42, .42):
                    w.panel(c + d, 3.95, .08, .6, TRIM, .09)
        if m.detail:
            for i in range(22):  # exposed rafter tails under the eaves
                m.box(-5.85 + 11.7 * i / 21, y + (-side) * .26, 4.6, .11, .5, .13, TRIM)
        for x in (-2.45, .05, 2.5):
            dormer(m, x, side)
    m.beam((-6.1, RISE, CREST), (6.1, RISE, CREST), .1, RIDGE, 5)
    # End walls: square shoulders, a raked parapet and a chimney astride the ridge.
    for d in (-1, 1):
        w = m.wall((6.6, -4.2), (6.6, 4.3)) if d > 0 else m.wall((-6.65, 4.3), (-6.65, -4.2))
        l = w.length
        fin(m, w, [(0, 6.68), (1.15, 6.68), (1.15, 6.55), (l / 2 - .75, 7.62), (l / 2 + .75, 7.62),
                   (l - 1.15, 6.55), (l - 1.15, 6.68), (l, 6.68)], ROOF, .5, WALL)
        cx, cy = d * 5.88, .15
        m.box(cx, cy, 6.6, 1.36, 1.45, 1.92, WALL, bottom=False)
        m.box(cx, cy, 8.3, 1.5, 1.59, .1, TRIM)
        m.box(cx, cy, 8.52, 1.62, 1.71, .2, TRIM)
        m.box(cx, cy, 8.72, 1.3, 1.4, .14, WALL, bottom=False)
        for t in (-.32, .32):
            m.column(cx, cy + t, 8.86, .17, .42, TRIM, 8 if m.detail else 5)
        # Blank niche high in the outer face
        w.arch(l / 2, 5.0, .75, 1.6, TRIM, .03, 8 if m.detail else 4)
        w.arch(l / 2, 5.08, .55, 1.42, BASE, .06, 8 if m.detail else 4)
        if m.detail:
            for s in (.5, l - .5):
                w.box(s, 6.28, .8, .2, .1, TRIM, .05)


def rooftop(m):
    for x, y, a, h in [(8.35, -.75, .75, .85), (-8.2, .7, .45, .32), (-8.3, -1.0, .4, .3)]:
        m.box(x, y, ROOF, a, a, h, metal("b9bcbb"), bottom=False)
        if m.detail:
            m.box(x, y, ROOF + h, a + .12, a + .12, .06, "d8d9d6")


def grounds(m):
    for s in (-1, 1):
        m.box(s * 5.25, -10.75, 0, 8.3, 5.3, .11, LAWN, bottom=False)
        m.box(s * 4.75, -8.0, .11, 6.6, .8, .67, HEDGE, bottom=False)
    m.box(0, -10.35, 0, 2.1, 6.4, .12, WALK, bottom=False)
    for x, y, h in [(-10.9, -8.0, 6.7), (10.6, -7.9, 6.3), (-12.3, 7.0, 5.9)]:
        m.tree(x, y, 0, h, "palm")


def build(m):
    ring(m)
    arcade(m)
    porch(m)
    hall(m)
    rooftop(m)
    grounds(m)
