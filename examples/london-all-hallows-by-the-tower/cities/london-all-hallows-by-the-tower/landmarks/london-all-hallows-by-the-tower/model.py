"""All Hallows by the Tower, Byward Street, London.

Local +X runs east along the nave and +Y faces Byward Street. The outer walls
follow the generalized Ordnance Survey outline. Heights are estimates.
"""
from math import cos, sin, pi, tau, radians, hypot

from art import (ashlar, brass, brick, circle, edges, glass, metal, rectangle,
                 shingle, standing_seam, warm)

PLACE = dict(
    name="All Hallows by the Tower",
    at=[-0.0794, 51.5094],
    angle=-10.3,
    group="attraction",
    view=[3, -2, 15, 18.6, 64, -142],
    detail=60,
    replace=[[[-15.6, -7.0], [-14.43, -9.53], [-.12, -14.5], [23.96, -14.6], [24.2, 8.26],
              [.47, 8.26], [.47, 13.5], [-10.27, 13.99]]],
    lot=dict(ground=[[-15.9, -7.0], [-14.7, -9.9], [-.9, -15.0], [-.6, -16.0], [2.6, -16.0], [2.9, -15.2],
                     [24.9, -15.2], [24.9, 9.0], [1.1, 9.0], [1.1, 13.9], [-10.5, 14.3]], surface="plaza"),
)

BRICK = brick("856252")
OLD = brick("77584a")                 # the 1658 tower
WING = brick("7f6355")
RAG = ashlar("c2bba9")                # squared rubble aisles
STONE = ashlar("d8ccb2")
PORCH = ashlar("cfc2a5")
TRIM = "dccfb4"
SHADOW = "a4977f"
COPPER = metal("6b9c8b")
DARKCU = metal("4d7c6e")
ROOF = standing_seam("93aa8f")
LEAD = "85888a"
TILE = shingle("6a4d42")
SLATE = shingle("57504d")
IRON = metal("2b2d2f")
GOLD = brass("e0b042")
PANE = glass("2f3a42")
LAMP = warm("33393b")                 # the same leaded glass, lit after dark
LOUVRE = "35332f"

EAST, NORTH, SOUTH = 24.1, 8.25, -14.55
N0, N1 = -7.55, 1.41                  # nave outer walls
MID = (N0 + N1) / 2
PARAPET = 7.5
TC, TA = (-11.6, -2.53), radians(-14.2)      # tower centre and turn
CROWN = 22.3                          # tower cornice


def turn(x, y):
    return (TC[0] + x * cos(TA) - y * sin(TA), TC[1] + x * sin(TA) + y * cos(TA))


def head(m, w, s, z, width, h, rise, tint, out, n):
    """One flat window shape with a low arched head."""
    spring = z + h - rise
    w.panel(s, z, width, h - rise, tint, out)
    arc = [(s + width / 2 * cos(pi * i / n), spring + rise * sin(pi * i / n)) for i in range(n + 1)]
    for (a, za), (b, zb) in zip(arc, arc[1:]):
        m.tri(w.pt(s, spring, out), w.pt(a, za, out), w.pt(b, zb, out), tint)


def gothic(m, w, s, z, width, h, lights=3, lit=False, rise=.32, tint=STONE):
    """A traceried window: stone surround, dark leaded glass, stone mullions."""
    r = width * rise
    n = 8 if m.detail else 4
    if m.detail:
        head(m, w, s, z - .1, width + .62, h + .42, r + .1, SHADOW, .05, n)
    head(m, w, s, z - .1, width + .42, h + .3, r + .05, tint, .09, n)
    head(m, w, s, z, width, h, r, LAMP if lit else PANE, .13, n)
    for i in range(1, lights):
        x = s - width / 2 + width * i / lights
        top = h - r + r * (1 - ((x - s) / (width / 2)) ** 2) ** .5 - .05
        w.panel(x, z, .15, top, TRIM, .18)
    if m.detail:
        q = width / lights
        for i in range(lights):                   # cusped heads of the lights
            x, t = s - width / 2 + q * (i + .5), z + h - r - .05
            m.tri(w.pt(x - q / 2, t - .28, .16), w.pt(x, t + .12, .16), w.pt(x - q / 2, t + .12, .16), TRIM)
            m.tri(w.pt(x + q / 2, t - .28, .16), w.pt(x + q / 2, t + .12, .16), w.pt(x, t + .12, .16), TRIM)
        w.box(s, z - .28, width + .6, .3, .18, TRIM)


def square(m, w, s, z, width, h, lit=False):
    w.panel(s, z - .16, width + .36, h + .32, TRIM, .06)
    w.panel(s, z, width, h, LAMP if lit else PANE, .1)
    if m.detail:
        w.panel(s, z, .07, h, TRIM, .14)
        w.panel(s, z + h * .6, width, .07, TRIM, .145)


def battlement(m, w, start, stop, z=PARAPET, tint=STONE):
    """Wide low merlons, stepping along an aisle parapet."""
    n = max(1, round((stop - start) / 2.05))
    step = (stop - start) / n
    for i in range(n):
        w.box(start + step * (i + .5), z, step * .55, .42, .55, tint, out=-.21)


def buttress(m, w, s, h=5.6):
    w.box(s, 0, .75, 1.1, h * .55, RAG, out=.45)
    w.box(s, h * .55, .7, .7, h * .45, RAG, out=.25)


def plinth(m, w, z=1.15):
    w.box(w.length / 2, 0, w.length, .24, z, RAG)


def aisles(m):
    # Two long flat-roofed aisles lean against the taller nave.
    m.box((.45 + EAST) / 2, (N1 + NORTH) / 2, 0, EAST - .45, NORTH - N1, 7.0, RAG, top=LEAD, bottom=False)
    m.box((.45 + EAST) / 2, (N0 + SOUTH) / 2, 0, EAST - .45, N0 - SOUTH, 7.0, RAG, top=LEAD, bottom=False)
    north = m.wall((EAST, NORTH), (.45, NORTH))
    south = m.wall((.45, SOUTH), (EAST, SOUTH))
    ne = m.wall((EAST, N1), (EAST, NORTH))
    se = m.wall((EAST, SOUTH), (EAST, N0))
    for w in (north, south, ne, se):
        w.box(w.length / 2, 6.72, w.length, .5, PARAPET - 6.72, STONE, out=-.13)
        battlement(m, w, .1, w.length - .1)
        if m.detail:
            w.box(w.length / 2, 6.62, w.length, .3, .12, SHADOW, out=.06)
            plinth(m, w)
    # Survey-era plan and photographs give five southern windows here.
    for i, x in enumerate((3.9, 7.7, 12.5, 16.9, 21.4)):
        gothic(m, south, x - .45, 2.2, 2.65, 4.0, 3, lit=i in (1, 3))
    buttress(m, south, 9.65)
    buttress(m, south, 23.2)
    for i, x in enumerate((21.5, 16.1, 10.3, 4.1)):
        gothic(m, north, EAST - x, 2.2, 2.7, 4.0, 3, lit=i in (2,))
    for x in (18.8, 13.2, 7.2):
        buttress(m, north, EAST - x)
    buttress(m, north, .45)
    gothic(m, ne, ne.length / 2 + .3, 1.9, 3.6, 4.3, 4, lit=True)
    gothic(m, se, se.length / 2 - .3, 1.9, 3.6, 4.3, 4)
    if m.detail:
        for w, spots in ((south, (5.45, 14.2, 18.75)), (north, (9.0, 15.0))):
            for s in spots:
                w.box(s, .2, .14, .14, 6.2, IRON, out=.12)
                w.box(s, 6.3, .42, .3, .34, IRON, out=.16)


def nave(m):
    west = -9.0
    z = 13.05
    for y, a, b in ((N0, west, EAST), (N1, EAST, west)):
        m.quad((a, y, 6.9), (b, y, 6.9), (b, y, z), (a, y, z), BRICK)
        w = m.wall((a, y), (b, y))
        # Grouped clerestory lights below a plain brick band.
        start = 1.7 if a < b else .5
        run = w.length - 2.2
        for i in range(6):
            s = start + run * (i + .5) / 6
            w.panel(s, 8.55, 4.0, 1.95, TRIM, .06)
            for j in (-1, 0, 1):
                w.panel(s + j * 1.22, 8.8, .86, 1.42, LAMP if (i, j) in ((1, 0), (4, -1)) else PANE, .11)
                if m.detail:
                    x = s + j * 1.22
                    for d in (-1, 1):
                        p = [w.pt(x + d * .43, 9.75, .14), w.pt(x + d * .43, 10.22, .14), w.pt(x, 10.22, .14)]
                        m.tri(*(p if d > 0 else p[::-1]), TRIM)
        w.box(w.length / 2, 10.62, w.length, .34, .22, SHADOW)
        w.box(w.length / 2, z - .16, w.length, .3, .2, TRIM)
        if m.detail:
            for i in range(7):
                s = start + run * i / 6
                w.box(s, 7.2, .42, .34, 3.4, BRICK)
                w.box(s, 10.32, .5, .5, .3, TRIM)
    # Copper roof with a broad shallow crown.
    prof = [(N0 - .12, z), (MID - 2.15, 14.45), (MID, 14.95), (MID + 2.15, 14.45), (N1 + .12, z)]
    e = EAST - .35
    for (a, za), (b, zb) in zip(prof, prof[1:]):
        m.quad((west, a, za), (e, a, za), (e, b, zb), (west, b, zb), ROOF)
    m.quad((west, N1, 6), (west, N0, 6), (west, N0, z), (west, N1, z), BRICK)
    for (a, za), (b, zb) in zip(prof, prof[1:]):
        m.quad((west, b, z), (west, a, z), (west, a, za), (west, b, zb), BRICK)
    m.beam((west, MID, 14.98), (e, MID, 14.98), .1, metal("7f9880"), 4)


def gable(m):
    """The post-war brick east front and its five-light window."""
    x, back = EAST + .25, EAST - .4
    prof = [(N0, 13.3), (N0 + .55, 13.3), (MID - 2.1, 14.95), (MID, 15.4), (MID + 2.1, 14.95), (N1 - .55, 13.3), (N1, 13.3)]
    for (a, za), (b, zb) in zip(prof, prof[1:]):
        m.quad((x, a, 0), (x, b, 0), (x, b, zb), (x, a, za), BRICK)
        m.quad((back, b, 12.6), (back, a, 12.6), (back, a, za), (back, b, zb), BRICK)
        m.quad((x + .1, a, za + .02), (x + .1, b, zb + .02), (back - .05, b, zb + .02), (back - .05, a, za + .02), TRIM)
        m.quad((x + .1, a, za - .16), (x + .1, b, zb - .16), (x + .1, b, zb + .02), (x + .1, a, za + .02), TRIM)
    for y, s in ((N0, -1), (N1, 1)):
        p = [(x, y, 0), (back, y, 0), (back, y, 13.3), (x, y, 13.3)]
        m.quad(*(p[::-1] if s < 0 else p), BRICK)
    w = m.wall((x, N0), (x, N1))
    c = w.length / 2
    w.box(c, 11.95, w.length + .2, .4, .26, TRIM)
    w.box(c, 12.15, 5.0, .5, .24, TRIM)
    # Five tall lights with two transoms.
    w.panel(c, 1.7, 4.75, 10.3, TRIM, .06)
    for i in range(5):
        s = c + (i - 2) * .88
        for j, (z, h) in enumerate(((1.95, 2.85), (5.0, 3.1), (8.3, 3.35))):
            w.panel(s, z, .7, h, LAMP if (i, j) in ((1, 0), (2, 0), (3, 0), (1, 1), (2, 1), (3, 1)) else PANE, .11)
        if m.detail:
            for d in (-1, 1):
                p = [w.pt(s + d * .35, 11.2, .14), w.pt(s + d * .35, 11.65, .14), w.pt(s, 11.65, .14)]
                m.tri(*(p if d > 0 else p[::-1]), TRIM)
    # The carved relief is left as a blank stone panel.
    w.panel(c, 12.6, 2.05, 1.75, TRIM, .07)
    # Pierced parapet over the crown, with corner piers and a cross.
    mid = x - .2
    for side in (-1, 1):
        y = MID + side * 2.1
        m.box(mid, y, 14.9, .4, .3, 1.0, TRIM, bottom=False)
        a, b = (y, MID) if side < 0 else (MID, y)
        za, zb = (14.95, 15.4) if side < 0 else (15.4, 14.95)
        for d, h, t in ((.62, .22, TRIM),) + (() if m.detail else ((.02, .6, SHADOW),)):
            for q, flip in ((mid + .14, 0), (mid - .14, 1)):
                p = [(q, a, za + d), (q, b, zb + d), (q, b, zb + d + h), (q, a, za + d + h)]
                m.quad(*(p[::-1] if flip else p), t)
        m.quad((mid + .14, a, za + .84), (mid + .14, b, zb + .84), (mid - .14, b, zb + .84), (mid - .14, a, za + .84), TRIM)
        if m.detail:
            for i in range(1, 6):
                t = i / 6
                m.box(mid, a + (b - a) * t, za + (zb - za) * t, .18, .1, .66, TRIM, top=False, bottom=False)
            for i in range(4):                     # crockets on the raking coping
                t = (i + .4) / 4
                m.box(x - .1, MID + side * (3.93 - 1.8 * t), 13.35 + 1.6 * t, .4, .36, .3, TRIM, bottom=False)
    m.box(mid, MID, 15.35, .44, .42, 1.15, TRIM, bottom=False)
    m.box(mid, MID, 16.5, .2, .2, 1.55, TRIM)
    m.box(mid, MID, 17.3, .2, 1.05, .22, TRIM)


def aisle_west(m):
    """The west end of the north aisle, under a tiled roof with one dormer."""
    a, b = (-13.0, 1.5), (-11.4, NORTH)
    z = 7.0
    m.prism([a, (.45, N1), (.45, NORTH), b], 0, z, RAG, cap=LEAD)
    w = m.wall(b, a)
    w.box(w.length / 2, 6.72, w.length, .4, PARAPET - 6.72, STONE, out=-.13)
    battlement(m, w, .1, w.length - .1)
    gothic(m, w, 3.8, 2.0, 3.1, 4.4, 4, lit=True)
    r0, r1, ry, top = -8.6, .3, 4.9, 10.1
    p, q = (-12.2, 2.0), (-10.9, 7.95)
    m.quad((p[0], p[1], z), (r1, 1.5, z), (r1, ry, top), (r0, ry, top), TILE)
    m.quad((r1, 8.2, z), (q[0], q[1], z), (r0, ry, top), (r1, ry, top), TILE)
    m.tri((q[0], q[1], z), (p[0], p[1], z), (r0, ry, top), TILE)
    m.tri((r1, 1.5, z), (r1, 8.2, z), (r1, ry, top), PORCH)
    m.box(-10.55, 4.7, 7.9, 1.5, 1.9, 1.15, metal("6d7475"), TA)
    d = m.wall((-11.12, 5.7), (-11.55, 4.0))
    d.panel(d.length / 2, 8.1, 1.4, .8, PANE, .1)
    m.box(-7.6, 6.5, 8.2, .95, 1.25, 3.9, OLD, bottom=False)
    m.box(-7.6, 6.5, 12.1, 1.1, 1.4, .22, SHADOW)


def porch(m):
    """Two-storey Gothic porch and vestry block on Byward Street."""
    # Sides follow the skewed street line on the west.
    sw, se, ne, nw = (-11.55, 8.2), (.47, 8.2), (.47, 13.5), (-10.27, 13.95)
    eave, top, ry = 8.1, 10.9, 10.95
    ring = [sw, se, ne, nw]
    m.prism(ring, 0, eave, PORCH, cap=False)
    wr, er = (-10.95, ry), (.47, ry)
    m.quad((*sw, eave), (*se, eave), (*er, top), (*wr, top), SLATE)
    m.quad((*ne, eave), (*nw, eave), (*wr, top), (*er, top), SLATE)
    m.tri((*se, eave), (*ne, eave), (*er, top), PORCH)
    m.tri((*nw, eave), (*sw, eave), (*wr, top), PORCH)
    coping = [((*se, eave), (*er, top)), ((*er, top), (*ne, eave)), ((*nw, eave), (*wr, top)), ((*wr, top), (*sw, eave))]
    # The cross gable over the street front.
    gx, half, gt = -4.4, 2.7, 11.3
    f = [(gx + half, 13.62), (gx - half, 13.84)]
    m.quad((*f[0], 0), (*f[1], 0), (*f[1], 8.4), (*f[0], 8.4), PORCH)
    m.tri((*f[0], 8.4), (*f[1], 8.4), (gx, 13.73, gt), PORCH)
    m.quad((f[0][0], 13.62, 8.4), (gx, 13.73, gt), (gx, ry - .3, gt), (f[0][0], ry - .3, 8.4), SLATE)
    m.quad((gx, 13.73, gt), (f[1][0], 13.84, 8.4), (f[1][0], ry - .3, 8.4), (gx, ry - .3, gt), SLATE)
    coping += [((*f[0], 8.4), (gx, 13.73, gt)), ((gx, 13.73, gt), (*f[1], 8.4))]
    for a, b in coping:
        m.beam(a, b, .17, TRIM, 5 if m.detail else 3)
    m.box(gx, 13.73, gt, .3, .3, 1.0, TRIM)
    if m.detail:
        m.dome(gx, 13.73, gt + 1.0, .2, .3, TRIM, 6, 2)
    walls = [m.wall(se, ne), m.wall(ne, nw), m.wall(nw, sw)]
    for i, w in enumerate(walls):
        w.box(w.length / 2, 4.55, w.length + .1, .34, .2, TRIM)
        if m.detail:
            w.box(w.length / 2, 0, w.length + .06, .24, .75, PORCH)
    e, n, w = walls
    gothic(m, e, e.length / 2, 4.95, 2.35, 3.3, 4, lit=True, tint=PORCH)
    gothic(m, e, 1.5, 1.6, 1.4, 1.9, 2, tint=PORCH)
    gothic(m, e, 3.9, 1.6, 1.4, 1.9, 2, tint=PORCH)
    gothic(m, w, w.length / 2, 4.95, 2.45, 3.4, 4, tint=PORCH)
    gothic(m, w, w.length / 2 + .5, 1.5, 2.6, 2.4, 4, lit=True, tint=PORCH)
    street = m.wall(f[0], f[1])
    gothic(m, street, half, 5.0, 3.0, 3.9, 5, lit=True, tint=PORCH)
    head(m, street, half, 0, 2.6, 3.9, 1.1, TRIM, .08, 8 if m.detail else 4)
    head(m, street, half, 0, 2.0, 3.5, .9, "3a3029", .13, 8 if m.detail else 4)
    for s, lit in ((1.45, False), (9.3, True)):
        gothic(m, n, s, 5.1, 1.6, 2.5, 2, lit=lit, tint=PORCH)
        gothic(m, n, s, 1.5, 1.6, 2.3, 2, tint=PORCH)
    for s in (.12, half * 2 - .12):
        street.box(s, 0, .5, .6, 8.7, PORCH)
        x, y = street.xy(s)
        m.prism(rectangle(x, y, .5, .6), 8.7, 9.7, TRIM, cap=False, roof=rectangle(x, y, .06, .06))


def wing(m):
    """The post-war south-west wing, with a canted end beside the tower."""
    f, g, h = (-15.5, -7.0), (-14.43, -9.53), (-.12, -14.45)
    t = 4.6 / hypot(h[0] - g[0], h[1] - g[1])
    p = (g[0] + (h[0] - g[0]) * t, g[1] + (h[1] - g[1]) * t)
    q, start, inner = (-8.95, -7.4), (-14.9, -5.1), (-8.9, -5.3)
    # Canted three-storey end under a hipped roof.
    ring = [start, f, g, p, q, inner]
    m.prism(ring, 0, 11.7, WING, cap=False)
    apex = (-11.2, -7.0, 13.7)
    lip = [(-15.1, -5.0), (-15.8, -7.05), (-14.6, -9.85), (p[0] + .05, p[1] - .3), (q[0] + .3, q[1]), (inner[0] + .2, inner[1])]
    m.prism(lip, 11.6, 11.85, TRIM, cap=False, bottom=True)
    for a, b in edges(lip):
        m.tri((*a, 11.85), (*b, 11.85), apex, SLATE)
    # Longer range with dormers in a tiled mansard.
    c, d = (.7, -14.45), (.7, -7.5)
    m.prism([p, h, c, d, q], 0, 8.7, WING, cap=False)
    k = (.31, .95)
    a2, b2 = (p[0] + k[0] * 1.5, p[1] + k[1] * 1.5), (.7, h[1] + 1.4)
    m.quad((*p, 8.7), (*h, 8.7), (*b2, 11.1), (*a2, 11.1), TILE)
    m.cap([a2, b2, d, q], 11.1, LEAD)
    m.quad((*c, 7), (*d, 7), (*d, 11.1), (*b2, 11.1), WING)
    w = m.wall(p, h)
    w.box(w.length / 2, 8.55, w.length, .4, .2, TRIM)
    for i in range(6):
        s = .95 + (w.length - 2.6) * i / 5
        w.box(s, 9.0, 1.15, 1.3, 1.45, DARKCU, out=-.75)
        w.panel(s, 9.2, .85, 1.05, LAMP if i in (1, 4) else PANE, -.05)
    for i, s in enumerate((1.4, 3.9, 6.4, 8.5)):
        square(m, w, s, 5.3, 1.35, 1.55, lit=i == 2)
    square(m, w, 5.4, 1.5, 1.3, 2.2)
    square(m, w, 8.2, 1.2, 1.7, 2.7, lit=True)
    w.panel(1.9, 0, 1.7, 3.1, TRIM, .06)
    w.panel(1.9, 0, 1.2, 2.75, "34302c", .1)
    w.arch(3.6, 1.9, .9, 1.5, PANE, .06, 6)
    faces = [m.wall(start, f), m.wall(f, g), m.wall(g, p)]
    for i, w in enumerate(faces):
        spots = (w.length / 2,) if i < 2 else (1.2, 3.4)
        for s in spots:
            for j, z in enumerate((1.6, 5.5, 9.2)):
                if i == 0 and j == 0:
                    continue
                square(m, w, s, z, .9, 2.1 if j == 0 else 1.55, lit=(i, j) in ((1, 1), (2, 2)))
        w.box(w.length / 2, 0, w.length, .24, .8, STONE)
    # The pale stair turret where the wing meets the south aisle.
    x, y, r = 1.0, -14.15, 1.5
    n, turnup = 8, pi / 8
    m.column(x, y, 0, r, 9.6, STONE, n, cap=LEAD, phase=turnup)
    m.column(x, y, 6.6, r + .1, .2, TRIM, n, phase=turnup)
    m.column(x, y, 9.4, r + .14, .3, TRIM, n, phase=turnup)
    for i in range(n):
        a = tau * (i + .5) / n + turnup
        m.box(x + 1.32 * cos(a), y + 1.32 * sin(a), 9.7, .24, .72, .75, STONE, a, bottom=False)
    if m.detail:
        w = m.wall(*[(x + r * cos(t), y + r * sin(t)) for t in (-5 * pi / 8, -3 * pi / 8)])
        for z in (3.6, 7.4):
            w.panel(w.length / 2, z, .2, .9, PANE, .05)


def tower(m):
    dx, dy = 6.2, 6.6
    ring = rectangle(*TC, dx, dy, TA)
    m.prism(ring, 0, CROWN - .5, OLD, cap=False)
    def band(z, grow, h, tint=TRIM):
        m.box(*TC, z, dx + grow, dy + grow, h, tint, TA)
    for z in (4.9, 11.7, 16.4):
        band(z, .22, .2)
    band(CROWN - .75, .3, .3, SHADOW)
    band(CROWN - .3, 1.15, .32)
    if m.detail:
        band(0, .3, 1.0, RAG)
        for w in m.walls(ring):
            for i in range(12):
                w.box(w.length * (i + .5) / 12, CROWN - .5, .24, .42, .22, TRIM, out=.25)
            for s in (.75, w.length - .75):
                w.box(s, 19.9, .36, .1, .36, IRON)
    south, east, north, west = m.walls(ring)
    n = 8 if m.detail else 5
    for w in (south, east, north, west):
        s = w.length / 2
        w.arch(s, 17.3, 1.7, 3.1, brick("a26a50"), .05, n)
        w.arch(s, 17.45, 1.25, 2.7, LOUVRE, .1, n)
        w.box(s, 17.2, 1.8, .3, .16, TRIM)
        if m.detail:
            for i in range(7):
                w.panel(s, 17.6 + i * .3, 1.15, .09, "8b8375", .14)
    for w in (north, west):
        s = w.length / 2
        for z, lit in ((12.7, False), (6.6, True)):
            if w is north and z < 10:
                continue
            w.arch(s, z, 1.65, 2.7, brick("a26a50"), .05, n)
            w.arch(s, z + .1, 1.3, 2.4, LAMP if lit else PANE, .1, n)
            w.box(s, z - .1, 1.9, .3, .16, TRIM)
            if m.detail:
                for d in (-.22, .22):
                    w.panel(s + d, z + .1, .05, 2.1, TRIM, .14)
                for i in range(1, 4):
                    w.panel(s, z + .1 + i * .5, 1.3, .05, TRIM, .145)
    s = west.length / 2
    west.arch(s, 0, 2.0, 3.2, brick("a26a50"), .1, n)
    west.arch(s, 0, 1.3, 2.75, "2f2722", .2, n)
    if m.detail:
        ow, oh, z = .75, .36, 3.95
        west.panel(s, z - .6, 2.0, 1.2, brick("a26a50"), .08)
        for i in range(12):
            a, b = tau * i / 12, tau * (i + 1) / 12
            m.tri(west.pt(s, z, .13), west.pt(s + ow * cos(a), z + oh * sin(a), .13),
                  west.pt(s + ow * cos(b), z + oh * sin(b), .13), PANE)
    clock(m, west)
    steeple(m)


def clock(m, w):
    """A bracket clock with plain ticks, square to the west wall."""
    s, z, o = w.length / 2 - .2, 10.4, 1.75
    w.box(s, z + .35, .22, 1.7, .28, IRON, out=.8)
    w.box(s, z - .75, .62, 1.45, 1.5, "4b4037", out=o)
    w.box(s, z + .75, .8, 1.65, .2, "3a322c", out=o)
    if m.detail:
        m.beam(w.pt(s, z - 1.0, .1), w.pt(s, z + .3, 1.0), .11, IRON, 4)
    cx, cy = w.xy(s, o)
    for side in (-1, 1):
        # Each dial faces along the wall.
        ax, ay = w.cs * side, w.sn * side
        a = (cx + ax * .31 - ay * 1.0, cy + ay * .31 + ax * 1.0)
        b = (cx + ax * .31 + ay * 1.0, cy + ay * .31 - ax * 1.0)
        dial = m.wall(b, a)
        n = 16 if m.detail else 8
        for i in range(n):
            t, u = tau * i / n, tau * (i + 1) / n
            m.tri(dial.pt(1, z, .04), dial.pt(1 + .6 * cos(t), z + .6 * sin(t), .04),
                  dial.pt(1 + .6 * cos(u), z + .6 * sin(u), .04), warm("e9dfc4"))
        if m.detail:
            for i in range(12):
                t = tau * i / 12
                m.beam(dial.pt(1 + .43 * cos(t), z + .43 * sin(t), .08), dial.pt(1 + .54 * cos(t), z + .54 * sin(t), .08), .025, GOLD, 3)
            for t, r in ((.6, .3), (1.9, .45)):
                m.beam(dial.pt(1, z, .1), dial.pt(1 + r * cos(t), z + r * sin(t), .1), .03, IRON, 3)


def cham(half, cut):
    pts = [(-half + cut, -half), (half - cut, -half), (half, -half + cut), (half, half - cut),
           (half - cut, half), (-half + cut, half), (-half, half - cut), (-half, -half + cut)]
    return [turn(*p) for p in pts]


def steeple(m):
    """Green copper lantern, scrolls and needle of the 1950s steeple."""
    x, y = TC
    d = m.detail
    levels = [(3.72, .1, CROWN + .02), (2.95, .3, CROWN + .55), (2.6, .55, CROWN + 1.15), (2.45, .7, 24.1)]
    for (a, c, z), (b, e, t) in zip(levels, levels[1:]):
        m.prism(cham(a, c), z, t, COPPER, cap=False, roof=cham(b, e))
    m.cap(cham(2.45, .7), 24.1, DARKCU)
    # Open lantern: dark core, four corner piers and bowed balconies.
    ph = TA + pi / 8
    m.column(x, y, 24.1, 1.55, 2.9, COPPER, 8, cap=False, phase=ph)
    core = [m.wall(a, b) for a, b in edges(circle(x, y, 1.55, 8, ph))]
    for i, w in enumerate(core):
        if i % 2:
            w.arch(w.length / 2, 24.5, .86, 2.2, "26302d", .06, 6 if d else 3)
    rn = 24 if d else 12
    m.column(x, y, 24.1, 2.28, .42, COPPER, rn, cap=DARKCU)
    m.lathe(x, y, [(2.2, 25.3), (2.32, 25.3), (2.32, 25.5), (2.12, 25.5)], COPPER, rn)
    if d:
        for i in range(32):
            a = TA + tau * (i + .5) / 32
            if abs((i % 8) - 3.5) > 1.6:
                m.column(x + 2.2 * cos(a), y + 2.2 * sin(a), 24.52, .085, .8, "9dc4b2", 5, cap=False)
    else:
        m.column(x, y, 24.52, 2.15, .8, metal("7fae9d"), 12, cap=False)
    diag = [TA + pi / 4 + i * pi / 2 for i in range(4)]
    for a in diag:
        cx, cy = x + 2.38 * cos(a), y + 2.38 * sin(a)
        m.box(cx, cy, 24.0, .85, 1.0, 3.1, COPPER, a, top=False)
        if d:
            m.box(cx, cy, 24.0, 1.0, 1.15, .5, COPPER, a)
            m.box(cx, cy, 26.7, 1.0, 1.15, .3, DARKCU, a)
    m.prism(cham(2.2, .75), 27.0, 27.35, COPPER, cap=False, bottom=True)
    m.prism(cham(2.5, .85), 27.35, 27.7, COPPER, cap=DARKCU, bottom=True)
    # Swept upper stage between four scrolls carrying gilded urns.
    m.lathe(x, y, [(1.95, 27.7), (1.55, 28.3), (1.25, 29.3), (1.05, 30.9), (1.4, 31.05), (1.4, 31.3)], COPPER, 8)
    m.column(x, y, 31.3, .95, 1.7, COPPER, 8, phase=ph, cap=False)
    m.cap(circle(x, y, 1.4, 8), 31.3, DARKCU)
    for a in diag:
        ca, sa = cos(a), sin(a)
        bow = [(2.55, 27.7), (2.65, 28.35), (2.3, 28.95), (1.75, 29.15), (1.3, 30.3), (1.0, 30.7)]
        for (r, z), (q, t) in zip(bow, bow[1:]):
            m.beam((x + r * ca, y + r * sa, z), (x + q * ca, y + q * sa, t), .3, COPPER, 6 if d else 4)
        ux, uy = x + 2.15 * ca, y + 2.15 * sa
        k = 8 if d else 5
        m.column(ux, uy, 28.9, .16, .45, DARKCU, k, cap=False)
        m.ellipsoid(ux, uy, 29.65, .38, .38, .4, metal("3a4441"), k, 5 if d else 3)
        m.column(ux, uy, 29.95, .2, .85, GOLD, k, upper=.04)
    m.column(x, y, 33.0, 1.2, .3, COPPER, 8, cap=False, phase=ph)
    m.cap(circle(x, y, 1.2, 8, ph)[::-1], 33.0, DARKCU)
    m.lathe(x, y, [(1.2, 33.3), (.92, 33.75), (.78, 34.6), (.1, 41.5)], COPPER, 8)
    # Weathervane, without compass letters.
    m.beam((x, y, 41.3), (x, y, 43.1), .06, GOLD, 5)
    if d:
        m.ellipsoid(x, y, 41.75, .2, .2, .2, GOLD, 8, 4)
    for a in (0, pi / 2):
        ex, ey = .6 * cos(a), .6 * sin(a)
        m.beam((x - ex, y - ey, 42.2), (x + ex, y + ey, 42.2), .035, GOLD, 4)
    bird = [(-.5, 43.45), (-.32, 43.0), (.1, 42.95), (.42, 43.3), (.36, 43.6), (.12, 43.25), (-.2, 43.3), (-.42, 43.7)]
    for i in (1, 2, 3, 4, 5, 6):
        j = bird[i + 1]
        p, q, r = [(x + u, y, z) for u, z in (bird[0], bird[i], j)]
        m.tri(p, q, r, GOLD)
        m.tri(r, q, p, GOLD)


def build(m):
    aisles(m)
    nave(m)
    gable(m)
    aisle_west(m)
    porch(m)
    wing(m)
    tower(m)
