"""Betsy Ross House, 239 Arch Street: the gabled front house, its low stair
hall and the shed-roofed rear rooms.

Arch Street is on the negative Y side. Extents, roof planes, dormers and
chimneys follow federal lidar. Joinery is original, judged by eye.
"""
from math import cos, pi, sin

from art import (ashlar, brick, glass, metal, shingle,
                 standing_seam, warm)

PLACE = dict(
    name="Betsy Ross House",
    at=[-75.14463201, 39.95226283],
    angle=-9,
    group="attraction",
    view=[0, -1.2, 4.4, 20.95, 62, 27],
    detail=40,
    replace=[[-2.8, -7.35, 2.7, -.55], [-2.75, -.55, 1.65, 7.75]],
    lot=dict(ground=[-3.6, -8.45, 3.5, 8.3], surface="plaza"),
)

BRICK = brick("80604f")
STUCCO = "e4dcc8"
STUCCO_SHADE = "d6cdb8"
SHAKE = shingle("a58c6b")
SHAKE_EDGE = "75634d"
TIN = standing_seam("8d8e8c")
WHITE = "f3f0e7"
PANEL = "dcd8cd"
PANE = glass("36434d")
LAMP = warm("36434d")              # the same glass by day, lit at night
HATCH = "8b99a1"
LEAD = metal("85898c")
IRON = metal("35302d")
RED, CREAM, BLUE = "b3303d", "f1ece0", "2c3a63"

W, E = -2.8, 2.7                   # party walls of the front house
S, N = -7.35, -.55                 # street and rear walls
RIDGE_Y, RIDGE = -4.1, 9.8
PITCH = 1.04
X0, X1 = -2.75, 1.65               # rear rooms
STAIR_N, BACK_N = 1.75, 7.6


def roof(y):
    return RIDGE - PITCH * abs(y - RIDGE_Y)


def strip(m, x0, x1, path, tints):
    """Sweep a (y, z) path from X0 to X1. A path that climbs faces the street."""
    for i, (a, b) in enumerate(zip(path, path[1:])):
        m.quad((x0, *a), (x1, *a), (x1, *b), (x0, *b), tints[min(i, len(tints) - 1)])


def ends(m, x0, x1, hub, path, tint):
    for a, b in zip(path, path[1:]):
        m.tri((x0, *hub), (x0, *a), (x0, *b), tint)
        m.tri((x1, *hub), (x1, *b), (x1, *a), tint)


def cove(y, z, out, rise, n):
    return [(y - out * (1 - cos(pi * i / (2 * n))), z + rise * sin(pi * i / (2 * n))) for i in range(n + 1)]


def eave(m, x0, x1, z, out, rise, fascia, back=None, top=None):
    """Plaster cove, white moulding and, for the pent eave, its shingles."""
    path = cove(S, z, out, rise, 4 if m.detail else 2)
    path += [(S - out - .08, path[-1][1]), (S - out - .08, z + rise + fascia)]
    tints = [WHITE] * (len(path) - 1)
    if top:
        path.append((S, top))
        tints.append(SHAKE)
    strip(m, x0, x1, path, tints)
    ends(m, x0, x1, (S, z + rise * .8), path, WHITE)


def sash(m, w, s, z, width, h, across=4, up=6, lit=False, sill=True):
    w.panel(s, z - .07, width + .18, h + .14, WHITE, .04)
    w.panel(s, z, width, h, LAMP if lit else PANE, .07)
    w.panel(s, z + h / 2 - .035, width, .07, WHITE, .1)
    if m.detail:
        for i in range(1, across):
            w.panel(s - width / 2 + width * i / across, z, .032, h, WHITE, .09)
        for i in range(1, up):
            if i * 2 != up:
                w.panel(s, z + h * i / up - .016, width, .032, WHITE, .094)
        if sill:
            w.box(s, z - .15, width + .28, .22, .1, WHITE)


def shutter(m, w, s, z, width, h):
    if not m.detail:
        w.panel(s, z, width, h, WHITE, .08)
        return
    w.box(s, z, width, .1, h, WHITE, .05)
    for lo, hi in ((.06, .47), (.53, .94)):
        w.panel(s, z + h * lo, width - .17, h * (hi - lo), PANEL, .115)


def front(m):
    w = m.wall((W, S), (E, S))
    base = roof(S) - .05
    m.quad((W, S, 0), (E, S, 0), (E, S, base), (W, S, base), BRICK)
    # Upper floor: two windows, the shutters meeting between them.
    for x, lit in ((-1.49, False), (.55, True)):
        sash(m, w, x - W, 3.98, .95, 1.44, lit=lit)
        for side in (-1, 1):
            shutter(m, w, x - W + side * .79, 3.95, .49, 1.5)
    sash(m, w, -.79 - W, 1.02, .95, 1.5)
    for side in (-1, 1):
        shutter(m, w, -.79 - W + side * .82, .99, .54, 1.56)
    # Front door at the east corner, with a row of small lights above.
    s = 1.81 - W
    w.panel(s, .03, 1.14, 2.63, WHITE, .05)
    w.panel(s, 2.22, .8, .24, PANE, .08)
    if m.detail:
        w.box(s - .5, .03, .14, .14, 2.6, WHITE, .06)
        w.box(s + .5, .03, .14, .14, 2.6, WHITE, .06)
        w.box(s, 2.52, 1.2, .2, .13, WHITE, .06)
        w.box(s, 2.1, .86, .12, .08, WHITE, .06)
        w.box(s, 0, 1.1, .36, .09, ashlar("b9b3a6"), .08)
        for i in range(1, 5):
            w.panel(s - .4 + .16 * i, 2.22, .03, .24, WHITE, .1)
        for side in (-1, 1):
            for z, h in ((.2, .62), (.94, .62), (1.68, .3)):
                w.panel(s + side * .2, z, .28, h, PANEL, .075)
        m.box(1.55, S - .1, 1.02, .05, .05, .05, IRON)
    # Sloping cellar hatch.
    x0, x1, y = -.58, .74, S - .98
    m.quad((x0, y, .08), (x1, y, .08), (x1, S, .66), (x0, S, .66), HATCH)
    m.quad((x0, y, 0), (x1, y, 0), (x1, y, .08), (x0, y, .08), HATCH)
    for x, flip in ((x0, False), (x1, True)):
        p = [(x, S, 0), (x, y, 0), (x, y, .08), (x, S, .66)]
        m.quad(*(p[::-1] if flip else p), WHITE)
    if m.detail:
        m.quad((.06, y, .095), (.1, y, .095), (.1, S, .675), (.06, S, .675), IRON)
        for t in (.22, .78):
            a, b = y + .98 * t, .58 * t + .1
            m.quad((x0 + .06, a, b), (x1 - .06, a, b), (x1 - .06, a + .05, b + .03), (x0 + .06, a + .05, b + .03), IRON)
    # Pent eave between the floors, and the main cornice.
    eave(m, W + .02, E - .02, 2.72, .48, .52, .13, top=3.8)
    eave(m, W, E, 5.52, .3, .27, .17)
    # Plain oval where the cast fire mark hangs.
    if m.detail:
        ring = [(4.88 + .11 * cos(i * pi / 5), 5.12 + .16 * sin(i * pi / 5)) for i in range(10)]
        for a, b in zip(ring, ring[1:] + ring[:1]):
            m.tri(w.pt(4.88, 5.12, .07), w.pt(*a, .04), w.pt(*b, .04), IRON)
        m.column(E - .1, S - .1, .55, .045, 5.0, LEAD, 6)
        m.box(E - .1, S - .1, 5.45, .2, .18, .22, LEAD)
        m.box(E - .1, S - .1, 0, .22, .2, .6, WHITE)
        for z in (1.7, 3.95):
            m.box(E - .1, S - .06, z, .15, .13, .05, LEAD)


def gables(m):
    """Blank rendered party walls. The brick front returns a little way."""
    for x, side in ((W, -1), (E, 1)):
        p = [(x, S, 0), (x, N, 0), (x, N, roof(N) - .05), (x, RIDGE_Y, RIDGE - .05), (x, S, roof(S) - .05)]
        for i in (1, 2, 3):
            t = (p[0], p[i], p[i + 1])
            m.tri(*(t if side > 0 else t[::-1]), STUCCO)
        r = [(x + side * .015, S, 0), (x + side * .015, S + .13, 0),
             (x + side * .015, S + .13, 6.3), (x + side * .015, S, 6.2)]
        m.quad(*(r if side > 0 else r[::-1]), BRICK)
    m.quad((E, N, 0), (W, N, 0), (W, N, roof(N) - .05), (E, N, roof(N) - .05), BRICK)


def roofs(m):
    a, b = W - .1, E + .1
    lo, hi, t = S - .42, N + .3, .13
    top = [(lo, roof(lo)), (RIDGE_Y, RIDGE), (hi, roof(hi))]
    strip(m, a, b, top, [SHAKE])
    strip(m, a, b, [(lo, top[0][1] - t), top[0]], [SHAKE_EDGE])
    strip(m, a, b, [top[2], (hi, top[2][1] - t)], [SHAKE_EDGE])
    strip(m, a, b, [(S, roof(S) - t), (lo, top[0][1] - t)], [WHITE])
    strip(m, a, b, [(hi, top[2][1] - t), (N, roof(N) - t)], [WHITE])
    for (y0, z0), (y1, z1) in zip(top, top[1:]):
        for x, side in ((a, -1), (b, 1)):       # white rake boards
            p = [(x, y0, z0 - .24), (x, y1, z1 - .24), (x, y1, z1), (x, y0, z0)]
            m.quad(*(p if side > 0 else p[::-1]), WHITE)
            q = [(x, y0, z0 - .24), (x, y1, z1 - .24), (x - side * .1, y1, z1 - .24), (x - side * .1, y0, z0 - .24)]
            m.quad(*(q[::-1] if side > 0 else q), WHITE)
    if m.detail:                                # shingle butts
        for i in range(1, 13):
            y = lo + (RIDGE_Y - lo) * i / 13
            strip(m, a, b, [(y - .025, roof(y) - .026 + .035), (y, roof(y) + .035)], [SHAKE_EDGE])
            y = hi + (RIDGE_Y - hi) * i / 13
            strip(m, a, b, [(y, roof(y) + .035), (y + .025, roof(y) - .026 + .035)], [SHAKE_EDGE])
        m.box((a + b) / 2, RIDGE_Y, RIDGE - .04, b - a, .24, .07, SHAKE_EDGE)


def dormer(m, x, face, side, width, height, lit=False):
    """A shed dormer. `side` is -1 toward the street and 1 toward the court."""
    half = width / 2
    # The roof climbs gently until it meets the main slope.
    fz = height
    k = .3
    meet = (RIDGE - PITCH * abs(face - RIDGE_Y) - fz) / (k - PITCH)
    back, bz = face - side * meet, fz + k * meet
    a, b = (x - half, x + half) if side < 0 else (x + half, x - half)
    foot = roof(face) - .03
    m.quad((a, face, foot), (b, face, foot), (b, face, fz), (a, face, fz), WHITE)
    m.tri((a, face, foot), (a, face, fz), (a, back, bz), WHITE)
    m.tri((b, face, fz), (b, face, foot), (b, back, bz), WHITE)
    over = .16
    lip, lz = face + side * over, fz - k * over + .1
    a2, b2 = (a - over * .6, b + over * .6) if side < 0 else (a + over * .6, b - over * .6)
    m.quad((a2, lip, lz), (b2, lip, lz), (b2, back, bz + .1), (a2, back, bz + .1), SHAKE)
    m.quad((a2, lip, lz - .15), (b2, lip, lz - .15), (b2, lip, lz), (a2, lip, lz), WHITE)
    m.quad((a2, lip, lz - .15), (a2, lip, lz), (a2, back, bz + .1), (a2, back, bz - .05), WHITE)
    m.quad((b2, lip, lz), (b2, lip, lz - .15), (b2, back, bz - .05), (b2, back, bz + .1), WHITE)
    m.quad((b2, lip, lz - .15), (a2, lip, lz - .15), (a2, face, fz - .05), (b2, face, fz - .05), WHITE)
    w = m.wall((a, face), (b, face))
    sash(m, w, half, foot + .22, width - .42, fz - foot - .4, 4, 4, lit, sill=False)


def flag(m):
    """The pole braced off the front dormer, and a plain-cantoned flag."""
    x, y0, y1 = .33, S - .1, -10.55
    z0, z1 = 6.66, 7.5
    m.beam((x, y0, z0), (x, y1, z1), .04, WHITE, 6 if m.detail else 4)
    for s in (-.72, .72):
        m.beam((x + s, S + .05, 7.02), (x + s, S - .82, 6.98), .035, WHITE, 4)
    m.beam((x - .72, S - .82, 6.98), (x + .72, S - .82, 6.98), .035, WHITE, 4)
    if m.detail:
        m.ellipsoid(x, y1, z1, .07, .07, .07, metal("c9a24c"), 6, 4)
    # Hoist along the outer pole. The fly hangs and drifts a little east.
    stripes = 13 if m.detail else 5
    steps = 6 if m.detail else 2
    length, fly = 1.15, 1.9

    def at(u, v):
        t = 1 - (.06 + u * length) / 3.05
        fold = .09 * sin(5 * v + 2.5 * u) * v
        return (x + .5 * v + fold, y0 + (y1 - y0) * t + .28 * v + .12 * u * v,
                z0 + (z1 - z0) * t - .05 - fly * v * (1 - .08 * v))

    for i in range(stripes):
        for j in range(steps):
            canton = i < stripes * 7 / 13 - .01 and j < steps * .4 - .01
            tint = BLUE if canton else (RED, CREAM)[i % 2]
            p = [at(i / stripes, j / steps), at((i + 1) / stripes, j / steps),
                 at((i + 1) / stripes, (j + 1) / steps), at(i / stripes, (j + 1) / steps)]
            m.quad(*p, tint)
            m.quad(*p[::-1], tint)


def chimney(m, x, y, w, d, z, top):
    m.box(x, y, z, w, d, top - z - .22, BRICK, bottom=False)
    m.box(x, y, top - .22, w + .1, d + .1, .22, BRICK, top="4a3d36")


def shed(m, x0, x1, y0, y1, west, east, wall_w, wall_n, over=0):
    """A room block under one slope falling east."""
    def h(x):
        return west + (east - west) * (x - x0) / (x1 - x0)
    m.quad((x0, y1, 0), (x0, y0, 0), (x0, y0, west), (x0, y1, west), wall_w)
    m.quad((x1, y0, 0), (x1, y1, 0), (x1, y1, east), (x1, y0, east), wall_n)
    m.quad((x1, y1, 0), (x0, y1, 0), (x0, y1, west), (x1, y1, east), wall_n)
    m.quad((x0, y0, 0), (x1, y0, 0), (x1, y0, east), (x0, y0, west), wall_w)
    a, b, c, d = x0 - .08, x1 + over, y0, y1 + .1
    za, zb = h(a) + .02, h(b) + .02
    m.quad((a, c, za), (b, c, zb), (b, d, zb), (a, d, za), TIN)
    for p in ([(a, d), (a, c)], [(b, c), (b, d)], [(b, d), (a, d)], [(a, c), (b, c)]):
        (px, py), (qx, qy) = p
        m.quad((px, py, h(px) - .14), (qx, qy, h(qx) - .14), (qx, qy, h(qx) + .02), (px, py, h(px) + .02), WHITE)
    if over:
        m.quad((x1, c, h(x1) - .14), (x1, d, h(x1) - .14), (b, d, zb - .16), (b, c, zb - .16), WHITE)


def rear(m):
    shed(m, X0, .8, N, STAIR_N, 5.8, 5.12, STUCCO, BRICK)
    # Low link beside the stair.
    m.box(1.22, (N + STAIR_N) / 2, 0, .84, STAIR_N - N, 2.86, BRICK, top=TIN, bottom=False)
    shed(m, X0, X1, STAIR_N, BACK_N, 7.0, 6.02, STUCCO, BRICK, over=.42)
    # Shingled lean-to along the east side of the rear rooms.
    x, y0, y1 = 2.6, STAIR_N + .05, BACK_N
    m.quad((X1, y0, 3.62), (x, y0, 3.25), (x, y1, 3.25), (X1, y1, 3.62), SHAKE)
    m.quad((x, y0, 3.1), (x, y1, 3.1), (x, y1, 3.25), (x, y0, 3.25), WHITE)
    m.quad((x, y0, 3.1), (X1, y0, 3.1), (X1, y1, 3.1), (x, y1, 3.1), STUCCO_SHADE)
    for y, s in ((y0, -1), (y1, 1)):
        p = [(X1, y, 3.1), (x, y, 3.1), (x, y, 3.25), (X1, y, 3.62)]
        m.quad(*(p if s < 0 else p[::-1]), WHITE)
    posts = [y0 + .12 + (y1 - y0 - .24) * i / 3 for i in range(4)]
    for y in posts:
        m.box(x - .1, y, 0, .13, .13, 3.1, WHITE, top=False, bottom=False)
    east = m.wall((X1, STAIR_N), (X1, BACK_N))
    for i, s in enumerate((1.3, 4.5)):
        sash(m, east, s, 4.15, .8, 1.25, 3, 4, lit=i == 1)
        sash(m, east, s, 1.0, .85, 1.45, 3, 4)
    east.panel(2.9, .03, 1.0, 2.25, WHITE, .05)
    north = m.wall((X1, BACK_N), (X0, BACK_N))
    sash(m, north, 1.1, 4.0, .8, 1.25, 3, 4)
    # Pilaster strip where the front house meets the lower rear wall.
    m.box(W - .02, N - .08, 0, .1, .18, 5.9, WHITE, bottom=False)


def build(m):
    front(m)
    gables(m)
    roofs(m)
    dormer(m, .33, S - .02, -1, 1.45, 8.0)
    dormer(m, .55, -.75, 1, 1.6, 8.0)
    chimney(m, -2.2, RIDGE_Y, .9, 1.3, 8.6, 11.05)
    rear(m)
    chimney(m, -1.45, 7.12, 1.7, 1.05, 5.8, 8.85)
    flag(m)
