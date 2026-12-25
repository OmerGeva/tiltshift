"""The London Coliseum, St Martin's Lane. Frank Matcham, 1904.

Local -Y faces St Martin's Lane (west), +X runs south to Brydges Place and +Y
runs back to Bedfordbury. The tower rises 44.2 m (145 ft) to the globe's top.
The globe carries no lettering, only the two hoops that framed it.
"""
from math import cos, pi, sin, tau

from art import (ashlar, brick, clay, circle, glass, glow, metal,
                 rectangle, shingle, standing_seam, warm, washed)

F = -22.0                              # street front
AUD = [(8.21, -8.16), (10.85, 8.4), (8.85, 15.18), (-4.29, 32.46), (-28.98, 14.71), (-12.86, -9.21)]
STAGE = [(-4.29, 32.46), (-18.82, 45.5), (-23.91, 45.77), (-38.3, 33.56), (-34.4, 6.85), (-24.61, 8.28), (-28.98, 14.71)]
SOUTH = [(15.28, -8.14), (9.14, 33.92), (-4.29, 32.46), (8.85, 15.18), (10.85, 8.4), (8.21, -8.16)]
BACK = [(-18.82, 45.5), (-20.93, 56.51), (-45.1, 51.07), (-42.46, 32.96), (-38.3, 33.56), (-23.91, 45.77)]
NORTH = [(-31.95, -9.97), (-38.3, 33.56), (-42.46, 32.96), (-36.11, -10.58)]
LINK = [(-20.33, 1.83), (-24.61, 8.28), (-34.4, 6.85), (-33.39, -0.08)]
FRONT = [(-9.3, F), (17.3, F), (15.28, -8.14), (-9.3, -8.4)]
WEST = [(-17.3, F), (-9.3, F), (-9.3, -9.5), (-17.3, -9.5)]

PLACE = dict(
    name="London Coliseum",
    at=[-0.1264859, 51.50988104],
    angle=-89.6,
    group="attraction",
    view=[-2, -12, 16, 18.55, 60, 62],
    detail=72,
    replace=[FRONT, WEST, AUD, STAGE, SOUTH, BACK, NORTH, LINK],
    lot=dict(ground=[(-17.9, F - 1.1), (17.9, F - 1.1), (15.9, -8.1), (9.7, 34.6), (-4.1, 33.1), (-18.3, 45.8),
                     (-20.4, 57.3), (-45.8, 51.6), (-43.1, 32.5), (-36.7, -11.2), (-31.3, -10.5),
                     (-32.6, -0.9), (-19.5, -0.9), (-17.9, -3)], surface="plaza"),
)

STONE = ashlar("cfae86")               # painted, channelled terracotta
PALE = "d6b88f"
FLOOD = washed("dcc09a")               # columns lit from the tower gallery
DEEP = "a98861"
JOINT = "a5845e"
TRIM = "d9bd97"
GRANITE = "4d3732"
WOOD = "8f4a25"
VOID = "2b211e"
WHITE = "efe9dc"
BRICKS = brick("9c8468")
SLATE = shingle("5b6168")
MEMBRANE = "8e9190"
ASPHALT = "74736f"
ZINC = standing_seam("9aa5aa")
LEAD = metal("66727b")
IRON = metal("33393d")
PANE = glass("46545c")
LAMP = warm("46545c")
VAULT = glass("5c7a76")
RIB = metal("8fa9a3")
TILE = clay("6d4a3b")
BULB = glow("ffe2ac")


def lit(i, floor=0):
    """The same few occupied rooms at both scales."""
    return (i * 7 + floor * 5 + i * i * 3) % 11 in (0, 4, 7)


def sector(m, w, s, z, r0, r1, a0, a1, out, tint, n=1):
    for i in range(n):
        a, b = a0 + (a1 - a0) * i / n, a0 + (a1 - a0) * (i + 1) / n
        m.quad(*[w.pt(s + r * cos(t), z + r * sin(t), out)
                 for r, t in ((r0, a), (r1, a), (r1, b), (r0, b))], tint)


def voussoirs(m, w, s, z, r, thick, tint, out=.16, n=9):
    if not m.detail:
        sector(m, w, s, z, r, r + thick, 0, pi, out, tint, 5)
        return
    for i in range(n):
        g = .035
        sector(m, w, s, z, r, r + thick * (1.3 if i == n // 2 else 1.12 if i % 2 else .9),
               pi * i / n + g, pi * (i + 1) / n - g, out + .02 * (i % 2), tint)


def window(m, w, s, z, wide, h, on=False, out=.06, bars=2, frame=WHITE):
    w.panel(s, z - .12, wide + .28, h + .24, frame, out)
    w.panel(s, z, wide, h, LAMP if on else PANE, out + .04)
    if m.detail:
        for i in range(1, bars):
            w.panel(s - wide / 2 + wide * i / bars, z, .07, h, frame, out + .07)
        w.panel(s, z + h * .55, wide, .08, frame, out + .075)


def round_window(m, w, s, z, wide, h, on=False, out=.06):
    n = 8 if m.detail else 4
    w.arch(s, z - .1, wide + .34, h + .28, TRIM, out, n)
    w.arch(s, z, wide, h, LAMP if on else PANE, out + .04, n)
    if m.detail:
        w.panel(s, z, .09, h, WHITE, out + .08)
        w.panel(s, z + h - wide / 2, wide, .1, WHITE, out + .085)


def shaft(m, x, y, z, r, h, tint=PALE, n=8):
    m.column(x, y, z, r, h, tint, n if m.detail else 4, upper=r * .87, cap=False)
    if m.detail:
        m.box(x, y, z, r * 2.5, r * 2.5, .22, TRIM, bottom=False)
        m.box(x, y, z + h - .3, r * 2.6, r * 2.6, .3, TRIM)


def balustrade(m, a, b, z, h=1.05):
    w = m.wall(a, b)
    d = w.length
    w.box(d / 2, z, d, .3, .2, TRIM)
    w.box(d / 2, z + h - .18, d, .36, .18, TRIM)
    if m.detail:
        w.panel(d / 2, z + .2, d, h - .38, DEEP, -.08)
        k = max(2, round(d / .42))
        for i in range(k):
            w.panel(d * (i + .5) / k, z + .2, .17, h - .38, PALE, .06)
    else:
        w.panel(d / 2, z + .2, d, h - .38, DEEP, 0)


def lantern(m, x, y, z, h=1.9, light=True):
    m.beam((x, y, z), (x, y, z + h), .06, IRON, 4)
    m.column(x, y, z + h, .24, .5, BULB, 6 if m.detail else 4, upper=.1)
    if light:
        m.light(x, y, z + h, 4.5, "ffc987")


def joints(m, w, z0, z1, gaps=(), step=.62):
    if not m.detail:
        return
    k = int((z1 - z0) / step)
    for i in range(1, k + 1):
        z = z0 + i * step
        at = 0
        for a, b in [g[:2] for g in gaps if g[2] < z < g[3]] + [(w.length, w.length)]:
            if a - at > .1:
                w.panel((a + at) / 2, z, a - at, .055, JOINT, .02)
            at = b


def aedicule(m, x, on):
    """A pedimented loggia bay on heavy brackets, in front of the wall."""
    y = F - .55
    m.box(x, y, 9.35, 3.0, 1.1, .4, TRIM)
    for d in (-.95, .95):
        m.box(x + d, F - .36, 8.25, .6, .72, 1.1, DEEP)
    balustrade(m, (x - 1.45, F - 1.0), (x + 1.45, F - 1.0), 9.75, .95)
    for d in (-1.12, 1.12):
        shaft(m, x + d, F - .72, 9.75, .27, 4.75)
    m.box(x, y, 14.5, 3.1, 1.15, .75, TRIM)
    for a, b in (((x - 1.75, 15.25), (x, 16.35)), ((x, 16.35), (x + 1.75, 15.25))):
        m.quad((a[0], F - 1.3, a[1]), (b[0], F - 1.3, b[1]), (b[0], F + .1, b[1]), (a[0], F + .1, a[1]), TRIM)
    m.tri((x - 1.75, F - 1.3, 15.25), (x + 1.75, F - 1.3, 15.25), (x, F - 1.3, 16.35), PALE)


def middle(m, w):
    """Three entrance arches, a plain storey, the loggia and its glass vault."""
    def s(x): return x + 17.3
    for i, x in enumerate((-6.95, -2.5, 1.95)):
        n = 10 if m.detail else 5
        w.arch(s(x), .25, 3.7, 5.05, VOID, .05, n)
        w.panel(s(x), .3, 3.3, 2.75, WOOD, .08)
        w.panel(s(x), 3.15, 2.5, .8, LAMP, .08)
        if m.detail:
            for d in (-1.1, 0, 1.1):
                w.panel(s(x) + d, 1.45, .7, 1.3, LAMP if d else PANE, .11)
            for d in (-.55, .55):
                w.panel(s(x) + d, .3, .09, 2.75, "5c2d17", .11)
        voussoirs(m, w, s(x), 3.45, 1.85, .75, GRANITE)
        m.light(x, F - .6, 3.4, 5, "ffbf7c")
    for x in (-9.0, -4.72, -.28, 4.0):
        m.column(x, F - .22, 0, .36, 3.35, GRANITE, 8 if m.detail else 4, cap=False)
        m.box(x, F - .22, 3.3, .95, .9, .32, TRIM)
    bays = [-8.1, -5.88, -3.66, -1.44, .78, 3.0]
    for i, x in enumerate(bays):
        window(m, w, s(x), 6.75, 1.1, 1.85, lit(i, 1), bars=3)
        if m.detail:
            w.box(s(x), 6.42, 1.7, .4, .18, TRIM)
            w.box(s(x), 8.8, .5, .3, .7, TRIM)
        round_window(m, w, s(x), 10.3, 1.35, 3.7, lit(i, 2) or i == 3)
    w.box(s(-2.5), 9.3, 13.6, .5, .4, TRIM, .15)
    for i in (1, 4):
        aedicule(m, bays[i], True)
    for x in (-9.0, -6.99, -2.72, -2.38, 1.89, 4.02):
        shaft(m, x, F - .28, 9.75, .22, 4.75)
    if m.detail:
        for a, b in ((-9.2, -7.4), (-4.35, -.75), (2.3, 4.2)):
            balustrade(m, (a, F - .32), (b, F - .32), 9.7, .85)


def crown(m, a, b, lamps):
    """Entablature and balustrade of the loggia storey."""
    w = m.wall((a, F), (b, F))
    d = b - a
    w.box(d / 2, 14.5, d, .55, .65, PALE, .1)
    w.box(d / 2, 15.15, d, 1.1, .32, TRIM, .3)
    balustrade(m, (a, F - .12), (b, F - .12), 15.5, 1.15)
    for x in lamps:
        m.box(x, F - .12, 15.5, .7, .55, 1.3, TRIM)
        if m.detail:
            m.column(x, F - .12, 16.8, .33, .4, TRIM, 6, upper=.12, cap=False)
            m.column(x, F - .12, 17.2, .12, .55, TRIM, 4, upper=0)


def vault(m):
    """The curved glass roof between the pavilion and the tower."""
    x0, x1, y0, y1, z0, rise = -9.3, 4.5, F + 1.0, F + 8.4, 16.0, 3.9
    n = 8 if m.detail else 5
    mid, half = (y0 + y1) / 2, (y1 - y0) / 2
    arc = [(mid - half * cos(pi * i / n), z0 + rise * sin(pi * i / n)) for i in range(n + 1)]
    for (a, za), (b, zb) in zip(arc, arc[1:]):
        m.quad((x0, a, za), (x1, a, za), (x1, b, zb), (x0, b, zb), VAULT)
    for x, side in ((x0, 0), (x1, 1)):
        for (a, za), (b, zb) in zip(arc, arc[1:]):
            p = [(x, a, z0), (x, b, z0), (x, b, zb), (x, a, za)]
            m.quad(*(p if side else p[::-1]), VAULT)
    k = 14 if m.detail else 5
    for i in range(k + 1):
        x = x0 + (x1 - x0) * i / k
        for (a, za), (b, zb) in zip(arc, arc[1:]):
            m.quad((x - .07, a, za + .07), (x + .07, a, za + .07), (x + .07, b, zb + .07),
                   (x - .07, b, zb + .07), RIB)


def southwing(m, w):
    x = 15.0
    s = x + 17.3
    window(m, w, s, .7, 2.5, 2.6, True, bars=3, frame=WOOD)
    window(m, w, s, 6.75, 1.2, 1.85, False, bars=3)
    round_window(m, w, s, 10.3, 1.35, 3.7, True)
    aedicule(m, x, True)
    crown(m, 12.6, 17.3, (13.1, 16.9))


def pavilion(m):
    """North wing: shopfront, tall arch, two-storey bow and tiled dome."""
    x = -13.3
    m.prism(WEST, 0, 19.2, STONE, ASPHALT)
    w = m.wall((-17.3, F), (-9.3, F))
    w.panel(4, .4, 6.6, 3.0, PANE, .06)
    w.panel(2.2, .5, 2.1, 2.6, LAMP, .09)
    w.box(4, 3.55, 7.6, .5, .75, WHITE, .1)          # blank fascia
    w.arch(4, 4.6, 4.7, 5.1, WHITE, .06, 10 if m.detail else 6)
    for i, d in enumerate((-1.45, 0, 1.45)):
        w.panel(4 + d, 4.8, 1.12, 2.5 if d else 3.4, LAMP if i == 2 else PANE, .1)
    voussoirs(m, w, 4, 7.35, 2.4, .95, STONE if m.detail else PALE, .2, 11)
    joints(m, w, 4.4, 10, [(.9, 7.1, 4.4, 10.7)])
    w.box(4, 10.35, 8, .7, .35, TRIM, .2)
    # The bow stands between two channelled piers.
    n = 12 if m.detail else 6
    bow = [(x + 3.0 * cos(pi + pi * i / n), F - 1.35 * sin(pi * i / n)) for i in range(n + 1)]
    m.prism(bow, 10.7, 18.9, PALE, TRIM, bottom=True)
    lip = [(x + 3.2 * cos(pi + pi * i / n), F - 1.62 * sin(pi * i / n)) for i in range(n + 1)]
    for z in (14.5, 18.6):
        m.prism(lip, z, z + .4, TRIM, bottom=True)
    faces = [m.wall(a, b) for a, b in zip(bow, bow[1:])]
    pick = (2, 4, 5, 6, 7, 9) if m.detail else (1, 2, 3, 4)
    for f, z in enumerate((11.4, 15.5)):
        for j, i in enumerate(pick):
            q = faces[i]
            q.panel(q.length / 2, z, q.length * .78, 2.6, LAMP if j == f + 1 else PANE, .05)
    if m.detail:
        for i in (3, 9):
            shaft(m, bow[i][0], bow[i][1] - .15, 11.0, .2, 3.5)
    for d in (-3.35, 3.35):
        m.box(x + d, F + .55, 10.7, 1.3, 1.6, 10.2, STONE, bottom=False)
        m.box(x + d, F + .55, 20.9, 1.65, 1.95, .3, TRIM)
        m.column(x + d, F + .55, 21.2, .75, 1.5, PALE, 6 if m.detail else 4, upper=.2)
        joints(m, m.wall((x + d - .65, F - .25), (x + d + .65, F - .25)), 10.7, 20.8)
    # Dome, open lantern and flagpole.
    y = F + 3.4
    k = 20 if m.detail else 10
    m.column(x, y, 19.2, 3.55, .9, PALE, k)
    m.dome(x, y, 20.1, 3.35, 3.5, TILE, k, 5 if m.detail else 3)
    m.column(x, y, 23.4, .95, .35, TRIM, 8)
    for i in range(4):
        a = tau * (i + .5) / 4
        m.beam((x + .6 * cos(a), y + .6 * sin(a), 23.7), (x + .6 * cos(a), y + .6 * sin(a), 25.2), .14, WHITE, 4)
    m.column(x, y, 25.2, .9, .3, TRIM, 8)
    m.column(x, y, 25.5, .7, .8, WHITE, 8, upper=.12)
    m.beam((x, y, 26.2), (x, y, 31.2), .09, WHITE, 5)


def globe(m, x, y, z, r):
    """Open iron globe. No letters: two bulb hoops keep the lit band."""
    k, n = (12, 12) if m.detail else (6, 8)
    t = .1 if m.detail else .15
    for i in range(k):
        a = tau * i / k
        path = [(x + r * sin(pi * j / n) * cos(a), y + r * sin(pi * j / n) * sin(a), z - r * cos(pi * j / n))
                for j in range(n + 1)]
        m.rail(path, t, LEAD, 3)
    for b in ((-55, -28, 0, 55) if m.detail else (-35, 0)):
        b *= pi / 180
        m.edge(circle(x, y, r * cos(b), 2 * n), z + r * sin(b), t, LEAD, 3)
    for b in (8, 40):
        b *= pi / 180
        m.edge(circle(x, y, (r + .08) * cos(b), 2 * n), z + r * sin(b), t, BULB, 3)
    m.column(x, y, z - r, .22, 2 * r, IRON, 5)


def figure(m, x, y, z, h, tint=PALE):
    """A plain standing or seated mass, no likeness of the carvings."""
    if m.detail:
        m.column(x, y, z, h * .24, h * .72, tint, 5, upper=h * .13)
        m.ellipsoid(x, y, z + h * .86, h * .12, h * .12, h * .14, tint, 5, 3)
    else:
        m.column(x, y, z, h * .22, h, tint, 4, upper=h * .08)


def tower(m):
    x, half = 8.45, 4.15
    front, back = F - .45, F - .45 + 2 * half
    y = (front + back) / 2
    m.box(x, y, 0, 2 * half, 2 * half, 23.4, STONE, bottom=False)
    walls = [m.wall((x - half, front), (x + half, front)), m.wall((x + half, front), (x + half, back)),
             m.wall((x + half, back), (x - half, back)), m.wall((x - half, back), (x - half, front))]
    w = walls[0]
    joints(m, w, 0, 23.2, [(1.4, 6.9, 0, 8.6), (1.7, 6.6, 8.6, 15.7)])
    for q in walls[1:]:
        joints(m, q, 17, 23.2)
    # Two-storey entrance arch, blank canopy fascia, Venetian window.
    n = 12 if m.detail else 6
    w.arch(half, .2, 4.4, 8.0, VOID, .05, n)
    w.panel(half, .3, 3.9, 3.0, LAMP, .09)
    w.arch(half, 4.7, 3.7, 3.2, WHITE, .09, n)
    for d in (-1.1, 0, 1.1):
        w.panel(half + d, 4.9, .85, 1.5 if d else 2.6, LAMP if d <= 0 else PANE, .13)
    if m.detail:
        for d in (-1.95, -.65, .65, 1.95):
            w.panel(half + d, .3, .13, 3.0, WOOD, .13)
    voussoirs(m, w, half, 6.0, 2.2, .8, PALE, .16, 11)
    m.box(x, front - 1.25, 3.55, 5.6, 2.5, .16, glass("7f9490"))
    for a, b in (((x - 2.8, front - 2.5), (x + 2.8, front - 2.5)), ((x + 2.8, front - 2.5), (x + 2.8, front)),
                 ((x - 2.8, front), (x - 2.8, front - 2.5))):
        q = m.wall(a, b)
        q.box(q.length / 2, 3.35, q.length, .1, .6, IRON)
    m.light(x, front - 1.2, 3.2, 6, "ffc98a")
    w.box(half, 9.35, 5.2, 1.1, .4, TRIM, .5)
    for d in (-1.9, 1.9):
        w.box(half + d, 8.35, .6, .7, 1.0, DEEP, .35)
    balustrade(m, (x - 2.5, front - .95), (x + 2.5, front - .95), 9.75, .95)
    round_window(m, w, half, 10.1, 1.5, 4.0, True)
    for d in (-1.65, 1.65):
        window(m, w, half + d, 10.1, .8, 2.6, False)
    for d in (-2.35, -.98, .98, 2.35):
        shaft(m, x + d, front - .35, 10.0, .2, 3.1)
    for d in (-1.66, 1.66):
        m.box(x + d, front - .25, 13.1, 1.9, .6, .4, TRIM)
    sector(m, w, half, 13.4, .95, 1.4, 0, pi, .3, TRIM, 6 if m.detail else 3)
    for q in walls:                                   # cartouches under the cornice
        q.box(half, 20.6, 1.5, .5, 3.1, PALE, .15)
        if m.detail:
            q.box(half, 18.3, .5, .3, 2.3, PALE, .1)
            q.panel(half, 21.4, .9, 1.5, DEEP, .42)
    m.box(x, y, 23.4, 9.0, 9.0, .45, DEEP)
    m.box(x, y, 23.85, 10.0, 10.0, .6, TRIM)
    if m.detail:
        for q in walls:
            for i in range(11):
                q.box(half + (i - 5) * .84, 23.42, .32, .3, .43, TRIM, .62)
    # Peristyle: a round core, four niches, four diagonal pairs of columns.
    c = 24 if m.detail else 12
    m.column(x, y, 24.45, 4.0, 1.9, STONE, c, phase=pi / c)
    m.column(x, y, 26.35, 2.75, 5.75, STONE, c, cap=False, phase=pi / c)
    for i in range(4):
        a = -pi / 2 + i * pi / 2
        ux, uy = cos(a), sin(a)
        q = m.wall((x + 2.85 * ux + 1.0 * uy, y + 2.85 * uy - 1.0 * ux),
                   (x + 2.85 * ux - 1.0 * uy, y + 2.85 * uy + 1.0 * ux))
        q.arch(q.length / 2, 26.6, 1.55, 4.3, DEEP, .03, 8 if m.detail else 4)
        if m.detail:
            m.lathe(x + 3.05 * ux, y + 3.05 * uy, [(.36, 26.4), (.2, 27.4), (.45, 28.4), (.12, 29.3)], TRIM, 6)
        for d in (-1.35, 1.35):
            shaft(m, x + 3.15 * ux - d * uy, y + 3.15 * uy + d * ux, 26.35, .28, 5.75, FLOOD)
        d = a + pi / 4                                 # diagonal pier and open pair
        vx, vy = cos(d), sin(d)
        m.box(x + 4.35 * vx, y + 4.35 * vy, 24.45, 2.2, 1.8, 1.9, STONE, d)
        for e in (-.5, .5):
            shaft(m, x + 4.85 * vx - e * vy, y + 4.85 * vy + e * vx, 26.35, .29, 5.75, FLOOD)
        m.box(x + 4.15 * vx, y + 4.15 * vy, 32.1, 2.5, 1.85, .75, PALE, d)
        m.box(x + 4.2 * vx, y + 4.2 * vy, 32.85, 2.9, 2.2, .4, TRIM, d)
        m.box(x + 4.15 * vx, y + 4.15 * vy, 33.25, 2.1, 1.6, 1.15, STONE, d)
        m.ellipsoid(x + 4.2 * vx, y + 4.2 * vy, 34.85, .95, .38, .5, PALE, 6 if m.detail else 4,
                    4 if m.detail else 2, d)
        if m.detail:
            m.ellipsoid(x + 4.95 * vx, y + 4.95 * vy, 35.2, .38, .36, .42, PALE, 6, 3, d)
        figure(m, x + 5.75 * vx, y + 5.75 * vy, 24.45, 2.1)
        # Scrolled buttress of the upper drum.
        m.beam((x + 3.3 * vx, y + 3.3 * vy, 34.4), (x + 2.45 * vx, y + 2.45 * vy, 36.7), .42, PALE, 5, .26)
        if m.detail:
            lantern(m, x + 3.7 * cos(d + .42), y + 3.7 * sin(d + .42), 26.35, 1.7, False)
        m.light(x + 3.6 * vx, y + 3.6 * vy, 27.2, 4.2, "ffb866")
    m.column(x, y, 32.1, 3.55, .75, PALE, c, phase=pi / c)
    m.column(x, y, 32.85, 3.95, .4, TRIM, c, phase=pi / c)
    ring = circle(x, y, 3.6, 16 if m.detail else 8, pi / 16)
    if m.detail:
        for a, b in zip(ring, ring[1:] + ring[:1]):
            balustrade(m, a, b, 33.25, .95)
    else:
        m.prism(ring, 33.25, 34.2, DEEP, TRIM)
    # Drum with round openings, stepped lead cap, bearers and globe.
    m.column(x, y, 33.25, 2.35, 4.0, STONE, c, cap=False, phase=pi / c)
    for i in range(8):
        a = tau * (i + .5) / 8 - pi / 8
        px, py = x + 2.35 * cos(a), y + 2.35 * sin(a)
        q = m.wall((px + sin(a), py - cos(a)), (px - sin(a), py + cos(a)))
        if m.detail:
            sector(m, q, 1, 36.1, .36, .58, 0, tau, .07, TRIM, 8)
            sector(m, q, 1, 36.1, 0, .36, 0, tau, .05, VOID, 8)
        elif i % 2 == 0:
            q.panel(1, 35.75, .7, .7, VOID, .05)
    m.column(x, y, 37.25, 2.75, .4, TRIM, c, phase=pi / c)
    for z, r in ((37.65, 2.35), (38.1, 2.0), (38.55, 1.65)):
        m.column(x, y, z, r, .45, LEAD, c // 2, upper=r - .12)
    m.column(x, y, 39.0, 1.3, .35, LEAD, c // 2)
    for i in range(8 if m.detail else 4):
        a = tau * i / (8 if m.detail else 4)
        figure(m, x + 1.08 * cos(a), y + 1.08 * sin(a), 39.3, 1.5)
    globe(m, x, y, 42.17, 1.93)


def gabled(m, a, b, width, z, ridge, tint, wall):
    """A pitched roof along a line, with closed gable ends."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    k = (dx * dx + dy * dy) ** .5
    nx, ny = dy / k * width / 2, -dx / k * width / 2
    p = [(a[0] + nx, a[1] + ny), (b[0] + nx, b[1] + ny), (b[0] - nx, b[1] - ny), (a[0] - nx, a[1] - ny)]
    m.quad((*p[0], z), (*p[1], z), (*b, ridge), (*a, ridge), tint)
    m.quad((*p[2], z), (*p[3], z), (*a, ridge), (*b, ridge), tint)
    m.tri((*p[1], z), (*p[2], z), (*b, ridge), wall)
    m.tri((*p[3], z), (*p[0], z), (*a, ridge), wall)


def parapet(m, ring, z, h=.7):
    for a, b in zip(ring, ring[1:] + ring[:1]):
        w = m.wall(a, b)
        w.box(w.length / 2, z, w.length, .3, h, DEEP, -.17)


def rear(m):
    m.prism(SOUTH, 0, 14.5, BRICKS, ASPHALT)
    m.prism(AUD, 0, 20.2, BRICKS, MEMBRANE)
    m.prism(STAGE, 0, 23.6, BRICKS, ASPHALT)
    m.prism(NORTH, 0, 11.5, BRICKS, ASPHALT)
    m.prism(BACK, 0, 15.0, BRICKS, ASPHALT)
    m.prism(LINK, 0, 13.0, BRICKS, ASPHALT)
    parapet(m, STAGE, 23.6, .78)                       # 24.4 m, the reported 80 ft
    parapet(m, AUD, 20.2, .6)
    if m.detail:
        for r, z in ((SOUTH, 14.5), (NORTH, 11.5), (BACK, 15)):
            parapet(m, r, z, .6)
    # Zinc ventilating dome with a glazed crown, over the auditorium.
    k = 20 if m.detail else 10
    x, y = -10.0, 10.5
    m.column(x, y, 20.2, 5.4, .9, MEMBRANE, k)
    m.lathe(x, y, [(5.0, 21.1), (4.4, 22.3), (3.2, 23.2)], ZINC, k)
    m.lathe(x, y, [(3.2, 23.2), (1.7, 23.9)], glass("7f979b"), k)
    m.column(x, y, 23.9, 1.7, .25, ZINC, k)
    if m.detail:
        for i in range(10):
            a = tau * i / 10
            m.beam((x + 5 * cos(a), y + 5 * sin(a), 21.15), (x + 4.4 * cos(a), y + 4.4 * sin(a), 22.35), .07, LEAD, 3)
            m.beam((x + 3.2 * cos(a), y + 3.2 * sin(a), 23.25), (x + 1.7 * cos(a), y + 1.7 * sin(a), 23.95), .07, LEAD, 3)
    # Slate roofs: along the south-east side, and over the stage door range.
    gabled(m, (6.4, 14.4), (-6.2, 30.8), 5.0, 20.8, 23.3, SLATE, BRICKS)
    gabled(m, (-20.4, 52.2), (-43.9, 46.9), 7.8, 15.6, 19.2, SLATE, BRICKS)
    for a, b, c, d in ((-20, 34, 3.4, 2.4), (-29, 27, 2.6, 2.0), (-26, 37, 2.2, 3.0)):
        m.box(a, b, 23.6, c, d, 1.0, metal("8d9599"), .2)
    if m.detail:
        for a, b, z in ((-36.1, 8, 11.5), (-38.6, 24, 11.5), (8.6, 24, 14.5), (5.2, 29.5, 14.5)):
            m.box(a, b, z, 1.7, 1.3, 1.0, metal("969da0"), .15)
    # Bedfordbury front and the Brydges Place flank.
    w = m.wall(BACK[0 + 1], BACK[2])
    n = 9
    for f, z in enumerate((4.6, 8.0, 11.4)):
        for i in range(n):
            window(m, w, w.length * (i + .5) / n, z, 1.15, 1.9, lit(i, f + 3))
    w.panel(w.length * .3, .2, 2.4, 2.8, "49555a", .06)
    w.panel(w.length * .62, .2, 4.4, 3.6, "49555a", .06)
    w.panel(w.length * .3, 3.15, 1.6, .35, LAMP, .08)
    w.box(w.length / 2, 3.95, w.length, .25, .25, PALE, .06)
    w = m.wall(SOUTH[0], SOUTH[1])
    for f, z in enumerate((3.6, 7.2, 10.8)):
        for i in range(7):
            window(m, w, w.length * (i + .5) / 7, z, 1.0, 1.7, lit(i, f + 6))
    w = m.wall(FRONT[1], FRONT[2])
    joints(m, w, 0, 14.4)
    for f, z in enumerate((6.75, 10.6)):
        for i in range(3):
            window(m, w, w.length * (i + .7) / 3.4, z, 1.0, 1.9, lit(i, f + 9))


def build(m):
    rear(m)
    m.prism(FRONT, 0, 15.5, STONE, ASPHALT)
    w = m.wall((-17.3, F), (17.3, F))
    # Channelled stone, broken for the openings of the middle bays.
    if m.detail:
        q = m.wall((-9.3, F), (4.3, F))
        joints(m, q, 0, 9.2, [(0, 13.6, 0, 6.3)])
        joints(m, m.wall((12.6, F), (17.3, F)), 0, 9.2, [(.9, 3.9, 0, 3.6)])
    middle(m, w)
    southwing(m, w)
    crown(m, -9.3, 4.3, (-7.0, -4.75, -.3, 1.9))
    vault(m)
    for x in (-5.88, .78):
        lantern(m, x, F - .1, 16.7, 1.6)
    lantern(m, 15.0, F - .1, 16.7, 1.6)
    pavilion(m)
    tower(m)
