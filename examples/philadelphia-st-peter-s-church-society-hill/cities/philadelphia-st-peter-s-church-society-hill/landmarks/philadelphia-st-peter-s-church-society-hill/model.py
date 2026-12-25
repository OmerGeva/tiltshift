"""St. Peter's Church, 1761, with William Strickland's tower and spire of 1842.

The origin is under the spire. +X runs along the nave to the Palladian window
on Third Street, +Y to Pine Street. Heights and extents follow the 2024 lidar.
"""
from math import cos, pi, sin, tau

from art import (brass, brick, circle, glass, metal, rectangle,
                 standing_seam, warm)

PLACE = dict(
    name="St. Peter's Church",
    at=[-75.14782315, 39.94315505],
    angle=-9.91,
    group="attraction",
    view=[11, 0, 25, 18.55, 62, -36],
    detail=60,
    replace=[[[-3.95, -3.9], [2.85, -3.9], [2.85, -9.07], [30.4, -9.07], [30.4, 9.4],
              [2.85, 9.4], [2.85, 3.95], [-3.95, 3.95]]],
    lot=dict(ground=[-5.2, -10.6, 31.8, 10.9], surface="plaza"),
)

BRICK = brick("bd7a64")
QUOIN = brick("c98a73")
BASE = brick("a96a57")
ARCH = "a3604e"
STONE = "cfc8b6"
TRIM = "efe8d3"
SPIRE = "f3f3ee"
BOARD = "e9ebe7"
ROOF = standing_seam("a4aaa8")
LEAD = metal("7f888a")
PANE = glass("46535b")
LAMP = warm("46535b")                # the same glass by day, lit at night
LOUVER = "6f6a52"
SLAT = "9c9678"
GOLD = brass("e6b43c")
IRON = metal("25282a")

W, E, S, N = 2.85, 30.4, -9.07, 9.4   # outer wall faces
MID = (S + N) / 2
RIDGE, EAVE = 16.5, 11.1
SOUTH, NORTH = -9.99, 10.32           # edges of the roof
WEST, EAST = 2.1, 31.0
PITCH = (RIDGE - EAVE) / (NORTH - MID)
BAYS = [3.55 + 5.11 * i for i in range(5)]     # from either end of a long wall
TX, TY = -.06, .04                    # middle of the tower shaft
FACE = 3.41                           # recessed wall of the tower
STAGES = [(0, 10.9, 3.87), (10.9, 16.9, 3.76), (16.9, 32.85, 3.58)]


def bars(w, s, z, width, h, across, up, out):
    """White glazing bars."""
    for i in range(1, across):
        w.panel(s - width / 2 + width * i / across, z, .05, h, TRIM, out)
    for i in range(1, up):
        w.panel(s, z + h * i / up - .025, width, .05, TRIM, out + .004)


def arched(m, w, s, z, width, h, lit=False, louver=False, up=6):
    """Round-headed sash with a limestone keystone, imposts and sill."""
    n = 10 if m.detail else 6
    r, spring = width / 2, z + h - width / 2
    if m.detail:
        w.arch(s, z, width + .62, h + .31, ARCH, .03, n)
    w.arch(s, z - .05, width + .24, h + .17, TRIM, .055, n)
    w.arch(s, z + .05, width, h - .05, LAMP if lit else LOUVER if louver else PANE, .085, n)
    dressing(m, w, s, z, width, z + h, spring)
    if not m.detail:
        w.panel(s, z + (spring - z) * .45, width, .09, TRIM, .11)
        return
    if louver:
        for i in range(11):
            w.panel(s, z + .15 + i * (spring - z) / 11, width, .1, SLAT, .11)
        w.panel(s, z, .09, spring - z, TRIM, .125)
    else:
        bars(w, s, z, width, spring - z, 4, up, .11)
        w.panel(s, z + (spring - z) * .45, width, .1, TRIM, .12)
    w.panel(s, spring - .04, width, .08, TRIM, .12)
    for i in range(1, 6):
        a = pi * i / 6
        ray(m, w, s, spring, a, r * .3, r, .022, .115)


def ray(m, w, s, z, a, r0, r1, t, out):
    c, d = cos(a), sin(a)
    m.quad(*[w.pt(s + r * c + k * d, z + r * d - k * c, out)
             for r, k in ((r0, t), (r1, t), (r1, -t), (r0, -t))], TRIM)


def dressing(m, w, s, z, width, top, impost):
    if m.detail:
        w.box(s, top + .04, .36, .3, .52, STONE)
        w.box(s, z - .24, width + 1.0, .5, .17, STONE)
        for d in (-1, 1):
            w.box(s + d * (width / 2 + .33), impost - .12, .4, .24, .26, STONE)
            w.box(s + d * (width / 2 + .22), z - .56, .24, .36, .32, STONE)
    else:
        w.panel(s, top + .04, .4, .5, STONE, .12)
        w.panel(s, z - .28, width + 1.0, .24, STONE, .12)


def segmental(m, w, s, z, width, h, lit=False):
    """Ground-floor sash under a low arch."""
    rise, n = .24, 6 if m.detail else 3

    def shape(grow, tint, out):
        a, b = z - grow, z + h - rise + grow
        half = width / 2 + grow
        pts = [(s - half, a), (s + half, a)]
        pts += [(s + half * (1 - 2 * i / n), b + rise * (1 - (1 - 2 * i / n) ** 2)) for i in range(n + 1)]
        for p, q in zip(pts[1:], pts[2:]):
            m.tri(w.pt(*pts[0], out), w.pt(*p, out), w.pt(*q, out), tint)

    if m.detail:
        shape(.3, ARCH, .03)
    shape(.12, TRIM, .055)
    shape(0, LAMP if lit else PANE, .085)
    dressing(m, w, s, z, width, z + h, z + h - rise)
    w.panel(s, z + h * .47, width, .1, TRIM, .12)
    if m.detail:
        bars(w, s, z, width, h - .06, 4, 5, .11)


def extrude(m, pts, a, b, tint):
    """Counterclockwise (y, z) profile seen from +X, drawn from x=a to x=b."""
    for (y, z), (v, t) in zip(pts, pts[1:] + pts[:1]):
        m.quad((a, y, z), (b, y, z), (b, v, t), (a, v, t), tint)
    for i in range(1, len(pts) - 1):
        m.tri(*[(b, *pts[k]) for k in (0, i, i + 1)], tint)
        m.tri(*[(a, *pts[k]) for k in (0, i + 1, i)], tint)


def door(m, w, s, curved):
    """Tall paneled double door with a pediment on consoles."""
    w.panel(s, 0, 2.5, 3.95, TRIM, .1)
    w.panel(s, .12, 1.75, 3.3, "ded5bb", .13)
    w.panel(s, .12, .05, 3.3, "9b927b", .16)
    if m.detail:
        for d in (-.44, .44):
            for z, h in ((.35, .8), (1.35, .9), (2.45, .75)):
                w.panel(s + d, z, .6, h, "cfc5a9", .15)
        w.box(s, 0, 2.7, .9, .12, STONE, .3)
        for d in (-1.13, 1.13):
            w.box(s + d, 3.35, .26, .5, .6, TRIM, .2)
    w.box(s, 3.95, 3.0, 1.1, .2, TRIM, .25)
    n = (8 if m.detail else 4) if curved else 2
    arc = [(1.5 * cos(pi * i / n), .62 * sin(pi * i / n) if curved else .85 * (i == 1)) for i in range(n + 1)]
    for (a, z), (b, t) in zip(arc, arc[1:]):
        m.quad(w.pt(s + a, 4.15 + z, .8), w.pt(s + b, 4.15 + t, .8), w.pt(s + b, 4.15 + t, 0),
               w.pt(s + a, 4.15 + z, 0), LEAD)
        m.tri(w.pt(s, 4.15, .6), w.pt(s + a, 4.15 + z, .8), w.pt(s + b, 4.15 + t, .8), TRIM)


def quoins(m, x, y, half=None):
    """Rusticated brick blocks that turn one corner. x and y point outward."""
    (cx, sx), (cy, sy) = x, y
    if not m.detail:
        m.box(cx - sx * .55, cy - sy * .55, 1.3, 1.22, 1.22, 8.75, QUOIN, top=False, bottom=False)
        return
    for i in range(14):
        z, a = 1.33 + i * .628, 1.32 if i % 2 else .92
        m.box(cx - sx * (a / 2 - .07), cy - sy * (a / 2 - .07), z, a, a, .54, QUOIN)


def side(m, w, north):
    """One of the matching long walls: a door at each end, three bays between."""
    lit_high = (0, 2, 3) if north else (1, 2, 4)
    lit_low = (2,) if north else (1, 3)
    for i, s in enumerate(BAYS):
        arched(m, w, s, 5.75, 1.7, 3.75, i in lit_high)
        if i in (0, 4):
            door(m, w, s, not north)
        else:
            segmental(m, w, s, 1.6, 1.5, 2.6, i in lit_low)
    for s in ((BAYS[1] + BAYS[2]) / 2, (BAYS[2] + BAYS[3]) / 2):
        w.box(s, 1.3, 1.0, .22, 8.75, BRICK)
        if m.detail:
            m.beam(w.pt(s - .62, .2, .1), w.pt(s - .62, 10.1, .1), .06, IRON, 5)
            m.beam(w.pt(s - .62, 10.1, .1), w.pt(s - .62, 10.95, .8), .06, IRON, 5)


def palladian(m, w, s):
    z, top, spring = 2.95, 9.2, 7.75
    w.panel(s, .7, 4.6, 1.75, STONE, .06)
    w.box(s, z - .32, 7.4, .5, .3, TRIM)
    for d in (-1, 1):
        w.panel(s + d * 2.55, z, 2.0, 4.0, TRIM, .08)
        w.panel(s + d * 2.5, z + .1, 1.35, 3.75, PANE, .12)
        w.box(s + d * 2.55, 6.92, 2.15, .4, .5, TRIM)
        w.box(s + d * 2.55, 7.42, 2.4, .7, .26, TRIM)
        for e in (1.55, 3.42):
            w.box(s + d * e, z, .32, .34, 3.97, TRIM)
        if m.detail:
            bars(w, s + d * 2.5, z + .1, 1.35, 3.75, 4, 8, .15)
    n = 16 if m.detail else 8
    w.arch(s, z, 3.5, spring - z + 1.75, TRIM, .1, n)
    w.arch(s, z + .1, 2.65, spring - z + 1.225, PANE, .14, n)
    w.box(s, top + .02, .55, .5, .75, TRIM)
    if m.detail:
        bars(w, s, z + .1, 2.65, spring - z - .1, 7, 10, .17)
        for i in range(1, 9):
            ray(m, w, s, spring, pi * i / 9, .35, 1.32, .025, .18)
        for r in (.35, .85):
            for i in range(10):
                p, q = pi * i / 10, pi * (i + 1) / 10
                m.quad(*[w.pt(s + k * cos(a), spring + k * sin(a), .18) for k, a in
                         ((r - .025, p), (r + .025, p), (r + .025, q), (r - .025, q))], TRIM)


def oculus(m, w, s, z, r, trim=.26, spokes=12):
    n = 20 if m.detail else 10
    for k, tint, out in ((r + trim, TRIM, .07), (r, PANE, .11)):
        for i in range(n):
            a, b = tau * i / n, tau * (i + 1) / n
            m.tri(w.pt(s, z, out), w.pt(s + k * cos(a), z + k * sin(a), out),
                  w.pt(s + k * cos(b), z + k * sin(b), out), tint)
    if m.detail:
        for i in range(spokes):
            ray(m, w, s, z, tau * i / spokes, r * .28, r, .022, .14)
        for i in range(4):
            a = pi * i / 2
            w.box(s + (r + trim) * cos(a), z + (r + trim) * sin(a) - .17, .32, .3, .34, STONE)


def cornice(m, a, b, blocks=True):
    """Modillion cornice under the eaves, along the wall from a to b."""
    w = m.wall(a, b)
    s, k = w.length / 2, w.length
    w.panel(s, 10.08, k, .4, TRIM, .1)
    w.box(s, 10.48, k, .5, .16, TRIM)
    w.box(s, 10.76, k, 1.66, .28, TRIM)
    if m.detail and blocks:
        n = round(k / .62)
        for i in range(n):
            w.box(k * (i + .5) / n, 10.6, .24, 1.3, .18, TRIM, top=False)


def gable(m, x, out, edge):
    """Brick gable, raking cornice and soffit. The wall face is at x."""
    p = [(x, S, 10.0), (x, N, 10.0), (x, N, RIDGE - (N - MID) * PITCH - .1),
         (x, MID, RIDGE - .1), (x, S, RIDGE - (MID - S) * PITCH - .1)]
    p = p if out > 0 else p[::-1]
    for i in range(1, 4):
        m.tri(p[0], p[i], p[i + 1], BRICK)
    a, b = sorted((x - out * .1, edge))
    for lo, sign in ((SOUTH, 1), (NORTH, -1)):
        for h, t, c, d in ((.04, .36, a, b), (.4, .5, *sorted((x - out * .1, x + out * .16)))):
            prof = [(lo, EAVE - h - t), (MID, RIDGE - h - t), (MID, RIDGE - h), (lo, EAVE - h)]
            extrude(m, prof if sign > 0 else prof[::-1], c, d, TRIM)
        if m.detail:
            for i in range(17):
                y = lo + sign * (.9 + i * .56)
                z = EAVE + abs(y - lo) * PITCH - .4
                m.box(x + out * .28, y, z - .24, .46, .24, .26, TRIM, top=False)


def nave(m):
    ring = [(W, S), (E, S), (E, N), (W, N)]
    m.prism(ring, 0, 10.2, BRICK, cap=False)
    m.box((W + E) / 2, MID, 0, E - W + .2, N - S + .2, 1.2, BASE)
    south, east, north, west = m.walls(ring)
    side(m, south, False)
    side(m, north, True)
    palladian(m, east, east.length / 2)
    oculus(m, east, east.length / 2, 13.35, .82)
    for i, s in enumerate((3.0, east.length - 3.0)):
        arched(m, east, s, 5.75, 1.6, 3.6, i == 1)
        segmental(m, east, s, 1.6, 1.5, 2.6, i == 0)
        arched(m, west, s, 5.75, 1.6, 3.6)
        segmental(m, west, s, 1.6, 1.5, 2.6, i == 0)
    for x in ((W, -1), (E, 1)):
        for y in ((S, -1), (N, 1)):
            quoins(m, x, y)
    m.quad((WEST, SOUTH, EAVE), (EAST, SOUTH, EAVE), (EAST, MID, RIDGE), (WEST, MID, RIDGE), ROOF)
    m.quad((WEST, MID, RIDGE), (EAST, MID, RIDGE), (EAST, NORTH, EAVE), (WEST, NORTH, EAVE), ROOF)
    m.beam((3.4, MID, RIDGE), (EAST, MID, RIDGE), .08, LEAD, 4)
    cornice(m, (WEST, S), (EAST, S))
    cornice(m, (EAST, N), (WEST, N))
    for a, b in (((E, S), (E, N)), ((W, N), (W, 3.4)), ((W, -3.4), (W, S))):
        w = m.wall(a, b)
        w.panel(w.length / 2, 10.08, w.length, .4, TRIM, .1)
        w.box(w.length / 2, 10.48, w.length, .8, .28, TRIM)
        if m.detail:
            n = round(w.length / .56)
            for i in range(n):
                w.box(w.length * (i + .5) / n, 10.28, .22, .6, .2, TRIM, top=False)
    gable(m, E, 1, EAST)
    gable(m, W, -1, WEST)
    for y in (SOUTH, NORTH):
        m.quad(*[(x, y + (.02 if y > 0 else -.02), z) for x, z in
                 ((((WEST, 10.95), (EAST, 10.95), (EAST, EAVE + .02), (WEST, EAVE + .02))) if y < 0 else
                  ((EAST, 10.95), (WEST, 10.95), (WEST, EAVE + .02), (EAST, EAVE + .02)))], LEAD)


def tower(m):
    body = rectangle(TX, TY, 2 * FACE, 2 * FACE)
    m.prism(body, 0, 32.85, BRICK, cap=LEAD)
    m.box(TX, TY, 0, 7.92, 7.92, 1.2, BASE)
    for z0, z1, half in STAGES:
        inner = 2.12                          # start of each corner buttress
        for sx in (-1, 1):
            for sy in (-1, 1):
                w = half - inner
                x, y = TX + sx * (inner + w / 2), TY + sy * (inner + w / 2)
                if z1 < 30:
                    m.box(x, y, z0, w, w, z1 - z0 - .3, BRICK, top=False, bottom=False)
                    m.box(x, y, z1 - .3, w + .14, w + .14, .3, BASE)
                else:
                    m.box(x, y, z0, w, w, z1 - z0, BRICK, top=False, bottom=False)
                    m.box(x, y, 31.35, w + .08, w + .08, .28, STONE)
                    m.box(x, y, z1, w + .06, w + .06, .25, BRICK, top=False)
                    m.box(x, y, z1 + .25, w + .16, w + .16, .12, STONE)
    for z in (10.62, 16.62):
        m.box(TX, TY, z, 2 * FACE + .16, 2 * FACE + .16, .28, BASE)
    for sx in (-1,):
        for sy in (-1, 1):
            if m.detail:
                for i in range(14):
                    a = 1.3 if i % 2 else .9
                    m.box(TX + sx * (3.94 - a / 2), TY + sy * (3.94 - a / 2), 1.33 + i * .652, a, a, .56, QUOIN)
    for k, w in enumerate(m.walls(body)):     # south, east, north, west
        s = w.length / 2
        for d in (-1, 1):
            w.panel(s + d * 1.65, 31.35, 1.0, .28, STONE, .05)
        oculus(m, w, s, 31.35, .74, .2, 8)
        w.box(s, 32.85, 2.4, .5, .24, BRICK, -.2)
        w.box(s, 33.09, 2.5, .6, .1, STONE, -.2)
        arched(m, w, s, 25.35, 1.75, 3.75, louver=True)
        arched(m, w, s, 18.15, 1.75, 3.95, k == 3)
        if k == 1:
            continue
        arched(m, w, s, 11.95, 1.75, 3.7)
        arched(m, w, s, 5.45, 1.75, 3.7, k == 0)
        if k == 3:
            segmental(m, w, s, 1.6, 1.5, 2.6)
        else:
            vestibule(m, 1 if k == 2 else -1)


def vestibule(m, side):
    y = TY + side * 4.6
    m.box(-.22, y, 0, 3.3, 2.5, 3.3, BRICK, top=False, bottom=False)
    m.box(-.22, y, 0, 3.4, 2.6, .5, BASE, bottom=False)
    m.box(-.22, y, 3.3, 3.55, 2.75, .32, TRIM, top=LEAD)
    a = [(-1.87, y + side * 1.25), (1.43, y + side * 1.25)]
    w = m.wall(*(a if side < 0 else a[::-1]))
    w.panel(1.65, 0, 1.95, 2.95, TRIM, .07)
    w.panel(1.65, .1, 1.5, 2.6, "ded5bb", .1)
    w.panel(1.65, .1, .05, 2.6, "9b927b", .13)


def spire(m):
    """Octagonal wood spire with a flat side toward each face of the tower."""
    def eight(r):
        return circle(0, 0, r, 8, pi / 8)

    def ring(r0, z0, r1, z1, tint, cap=False):
        m.prism(eight(r0), z0, z1, tint, cap=cap, roof=eight(r1))

    ring(2.95, 32.8, 2.95, 34.1, SPIRE)
    ring(2.95, 34.1, 2.35, 34.35, SPIRE)
    ring(2.35, 34.3, 2.35, 36.2, BOARD)
    m.prism(eight(2.62), 36.15, 36.45, SPIRE, bottom=True)
    m.prism(eight(2.86), 36.45, 36.75, SPIRE, bottom=True)
    ring(2.86, 36.75, 2.03, 36.95, SPIRE)
    ring(2.03, 36.95, .42, 53.2, BOARD)
    ring(.42, 53.2, .22, 57.6, SPIRE)
    for w in m.walls(eight(2.35))[::1] if m.detail else ():
        s = w.length / 2
        w.arch(s, 34.8, .95, 1.0, TRIM, .03, 6)
        w.arch(s, 34.85, .75, .85, "565b5c", .06, 6)
        for i in range(4):
            w.panel(s, 34.95 + i * .17, .7, .05, "a7aaa6", .08)
    if m.detail:                              # molded planks along the hips
        for (a, b), (c, d) in zip(eight(2.03), eight(.42)):
            m.beam((a, b, 36.95), (c, d, 53.2), .07, SPIRE, 4, .035)
    n = 12 if m.detail else 8
    m.lathe(0, 0, [(.24, 57.5), (.6, 57.8), (.62, 58.0), (.3, 58.3), (.12, 58.8)], SPIRE, n)
    m.ellipsoid(0, 0, 59.35, .52, .52, .52, GOLD, n, 6 if m.detail else 4)
    m.box(0, 0, 59.8, .2, .2, 1.7, GOLD)
    m.box(0, 0, 60.86, .2, 1.64, .22, GOLD)


def build(m):
    nave(m)
    tower(m)
    spire(m)
