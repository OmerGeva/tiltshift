"""Macy's Union Square, the Geary Street building. Metres. See source.json.

Local +X runs along Geary toward Stockton, +Y faces Union Square.
"""
from math import cos, pi, sin
from art import (ashlar, clear_glass, glass, lit, metal, pavers, warm, window)

W, E, S, N = -31.3, 29.5, -21.3, 20.4      # party walls and granite front
BASE, FLOOR, LEVELS = 6.9, 4.6, 5           # stone base, then five glass floors
DECK, COPING = BASE + FLOOR*LEVELS, 30.95
SKIN = N + .5                               # curtain wall stands off the stone
WINGS = ((28.3, 11.2, 3), (-4.9, -30.1, 5))  # east to west, bay count

# The middle of the front curves inward between two short returns.
ARC = [(3.2 + 6.8*cos(pi*i/6), 19.0 - 2.1*sin(pi*i/6)) for i in range(7)]
CANOPY = [(11.4, 20.75), (9.0, 21.7), (6.2, 22.4), (3.2, 22.75),
          (.2, 22.5), (-2.4, 21.9), (-4.9, 20.9)]
PLAN = [(W, S), (E, S), (E, N), (10.0, N), *ARC, (-3.6, N), (W, N)]

PLACE = dict(name="Macy's Union Square", at=[-122.4074542, 37.7871827], angle=9,
             group="building", view=[0, 4, 17, 18.35, 56, 160], detail=44,
             replace=[[[W+1.2, S+.3], [E-.2, S+.3], [E-.2, N+.2], [10, N+.6],
                       [3, 23.1], [-4, N+.8], [W+1.2, N+.5]]])

STONE = ashlar("a9a5a0")
FRAME = metal("a4a9b1")
DARK = metal("454d59")
SPANDREL = metal("71829a")
PANE = glass("40566f")
ROOF = "cfc8ba"
DUCT = metal("c4c5c0")

# Occupied rooms, by floor from the bottom, bays counted from Stockton Street.
LIT_WINGS = ({1, 6}, {4}, {0, 3, 7}, {2, 5}, {6})
LIT_ARC = ({1, 4}, {2, 3}, {0}, {3, 4}, {1})


def front(m):
    for w, (a, b, n) in enumerate(WINGS):
        wall = m.wall((a, SKIN), (b, SKIN))
        bay = wall.length/n
        # One box owns the glass, coping and the projecting side cheeks.
        m.box((a+b)/2, (N+SKIN)/2, BASE-.25, a-b, SKIN-N, COPING-BASE+.25, PANE, top=FRAME)
        for f in range(LEVELS):
            z = BASE + f*FLOOR
            wall.panel(wall.length/2, z-.2, wall.length, .95, SPANDREL, .07)
            for k in range(n):
                s = bay*(k+.5)
                if k + 3*w in LIT_WINGS[f]:
                    tint = warm("8b9298") if (k+f) % 2 else window("7c8d9b")
                    wall.panel(s, z+1.3, bay*.56, 2.55, tint, .07)
        wall.panel(wall.length/2, DECK-.2, wall.length, COPING-DECK+.2, FRAME, .07)
        for k in range(n+1):
            s = min(max(bay*k, .17), wall.length-.17)
            wall.box(s, BASE-.25, .34, .34, COPING-BASE+.3, FRAME if k in (0, n) else DARK, .12)
        if m.detail:
            for k in range(n):
                for t in (.2, .8):          # narrow side lights frame a wide pane
                    wall.box(bay*(k+t), BASE+.75, .1, .12, DECK-BASE-.95, DARK, .1)
            for f in range(LEVELS):
                z = BASE + f*FLOOR
                for h in (.75, 1.25, 3.9):
                    wall.box(wall.length/2, z+h, wall.length, .1, .09, DARK, .1)

    # Concave glass, six tall sheets to a floor.
    for i, (a, b) in enumerate(zip(ARC, ARC[1:])):
        wall = m.wall(a, b)
        mid, width = wall.length/2, wall.length
        wall.panel(mid, BASE, width, DECK-BASE, PANE, .06)
        for f in range(LEVELS):
            z = BASE + f*FLOOR
            wall.panel(mid, z-.2, width, .95, SPANDREL, .14)
            if i in LIT_ARC[f]:
                wall.panel(mid, z+.85, width-.3, 3.45, warm("8b949b"), .14)
        wall.panel(mid, DECK-.2, width, .5, SPANDREL, .14)
        # Tall entrance glass below the canopy.
        wall.panel(mid, .3, width-.16, 5.4, warm("a39f96") if i in (2, 3) else glass("33424f"), .08)
        if m.detail:
            wall.box(.06, .2, .12, .16, DECK, DARK, .16)
            wall.box(mid, 2.75, width, .14, .16, DARK, .16)


def street(m):
    """Granite base with one deep shop window under every pair of glass bays."""
    for w, (a, b, n) in enumerate(WINGS):
        wall = m.wall((a, N), (b, N))
        bay = wall.length/n
        for k in range(n):
            s = bay*(k+.5)
            shown = k + 3*w in (0, 2, 4, 7)
            wall.panel(s, .1, bay*.62, 5.3, DARK, .06)
            for z, h in ((.75, 2.25), (3.35, 1.75)):
                tint = warm("9c9a94") if shown and z < 1 else glass("3a4b5a")
                wall.panel(s, z, bay*.62-.45, h, tint, .14)
            if m.detail:
                wall.box(s, 3.0, bay*.62+.2, .5, .28, DARK, .2)
                wall.box(s, .75, .1, .12, 4.35, DARK, .16)
        if m.detail:
            for k in range(1, n):
                wall.box(bay*k, 2.7, .16, .2, 1.1, lit("ffd9a0"), .13)
            wall.box(wall.length/2, -.8, wall.length, .16, .95, ashlar("77757a"), .05)


def canopy(m):
    ring = CANOPY[::-1] + [(-3.5, N-.2), *ARC[::-1], (9.9, N-.2)]
    ring = ring[::-1]
    m.prism(ring, 5.85, 6.1, metal("59696c"), cap=metal("7e918f"), bottom=True)
    if m.detail:
        for i in range(1, 6):
            x, y = CANOPY[i]
            bx, by = ARC[i]
            m.beam((bx, by+.2, 6.22), (x, y, 6.22), .09, DARK, 4)
        for x in (-.8, 3.2, 7.2):
            m.light(x, 20.6, 5.3, 5, "ffd6a0")


def terrace(m):
    # Glass-fronted restaurant floor set back behind the dining terrace.
    y0, y1, top = 1.2, 13.2, 35.0
    m.box((W+E)/2, (y0+y1)/2, DECK, E-W, y1-y0, top-DECK, STONE, top=ROOF, bottom=False)
    m.box((W+E)/2, 14.2, 33.55, E-W-.4, 2.1, .35, FRAME)
    m.box((W+E)/2, y1-.15, top, E-W, .3, .5, FRAME, bottom=False)
    wall = m.wall((E-2.5, y1), (W+2.5, y1))
    n = 12
    bay = wall.length/n
    wall.panel(wall.length/2, DECK+.15, wall.length, 3.3, PANE, .07)
    for k in range(n):
        if k in (1, 4, 5, 8, 10):
            wall.panel(bay*(k+.5), DECK+.4, bay-.35, 2.8, warm("8f959a"), .14)
        if m.detail:
            wall.box(bay*k, DECK, .2, .24, 3.6, DARK, .1)
    # End walls of the terrace rise with the building on each side.
    m.box(W+.35, 16.85, DECK, .7, 7.0, 1.3, STONE, bottom=False)
    m.box(E-.35, 16.85, DECK, .7, 7.0, 1.3, STONE, bottom=False)
    # Low curb and a blank curved sign frame over the center bay.
    for a, b in zip(ARC, ARC[1:]):
        m.wall(a, b).box(m.wall(a, b).length/2, DECK, m.wall(a, b).length+.1, .3, .65, FRAME, -.2)
        p, q = ((x, y-.75) for x, y in (a, b))
        for z in (31.0, 32.9):
            m.beam((*p, z), (*q, z), .1, DARK, 4)
        if m.detail:
            m.beam((*p, DECK), (*p, 32.9), .07, DARK, 4)
    for x in (-1, 3, 7):
        m.column(x, 13.6, 33.9, .13, 9.2, metal("d5d7d5"), 6, upper=.06)
    if m.detail:
        for a, b, _ in WINGS:
            m.quad((a, SKIN-.15, COPING), (b, SKIN-.15, COPING),
                   (b, SKIN-.15, COPING+.7), (a, SKIN-.15, COPING+.7), clear_glass("a9c5cf"))
        for i, x in enumerate((-27, -23.4, -19.8, -16.2, -12.6, -9, 13.5, 17.1, 20.7, 24.3)):
            m.column(x, 18.3, DECK, .5, .75, metal("5d6266"), 8)
            m.box(x, 16.2, DECK, 1.8, .6, .8, metal("70665a"), bottom=False)
            if i % 3 == 0:
                m.column(x+1.6, 17.6, DECK, .06, 2.2, DARK, 5)
                m.column(x+1.6, 17.6, DECK+2.2, .5, .16, DARK, 8, upper=.1)
        for x, y, w, d, h in ((-19, 11.2, 1.3, 1.1, .5), (4.6, 9.4, .9, .9, .7),
                              (19.2, 11.6, 2, 1.4, .45), (24.8, 10.7, 2.4, 2.8, .4)):
            m.box(x, y, 35, w, d, h, DUCT, bottom=False)


def plant(m):
    """Open mechanical deck behind a three metre screen."""
    roof, rim = 35.0, 38.0
    m.box((W+E)/2, (S+1.2)/2, DECK, E-W, 1.2-S, roof-DECK, STONE, top=pavers("bbb6aa"), bottom=False)
    m.box((W+E)/2, .95, roof, E-W, .5, rim-roof, "cbc5b8", bottom=False)
    m.box(W+.4, (S+.7)/2, roof, .8, .7-S, rim-roof, "c6b9a7", bottom=False)
    m.box((W+E)/2, S+.2, roof, E-W, .4, 2.4, "beb8ac", bottom=False)
    # Two broad supply trunks dominate the overhead view.
    m.box(3.6, -9.4, 36.6, 3.9, 18.6, 1.6, metal("9b8b7d"))
    m.box(15.6, -9.4, 36.6, 4.1, 18.6, 1.6, metal("9b8b7d"))
    m.box(-27.4, -17.6, roof, 4.6, 6.0, 2.4, metal("a59082"), bottom=False)
    m.box(-15.6, -11.0, roof, 3.0, 6.2, 3.0, DUCT, bottom=False)
    m.box(12.6, -15.9, roof, 17.0, 3.1, 3.6, metal("a9aaa6"), bottom=False)
    m.box(24.3, -16.0, roof, 5.4, 3.0, 3.6, DUCT, bottom=False)
    if not m.detail:
        return
    bend = [(-4.0, -19.5), (-4.0, -5.2), (-3.2, -2.7), (-1.2, -1.6), (1.6, -1.5)]
    slope = [(17.6, -1.7), (20.6, -2.3), (22.6, -4.5), (27.0, -12.4)]
    loop = [(17.6, -7.9), (20.0, -7.9), (21.3, -9.2), (21.3, -14.4)]
    for path, r in ((bend, .85), (slope, .8), (loop, .65)):
        m.rail([(x, y, 37.1) for x, y in path], r, DUCT, 8)
    for x, y, w, d, h in ((-25, -4.4, 5, 3.2, .8), (-20.4, -9.0, 3.2, 4.4, .8),
                          (-20.2, -16.2, 4.0, 2.4, 1.1), (-11, -8.4, 5.6, 1.6, 1.7),
                          (-10, -4.8, 4, 1.4, 1.4), (-8, -16.5, 2.6, 6, 2.7),
                          (9.4, -3.6, 3, 2, 1.5), (9.4, -8.6, 3.2, 1.8, 1.8),
                          (25.2, -8.4, 2, 2, 1.7)):
        m.box(x, y, roof, w, d, h, metal("aeb0ab"), bottom=False)
    for x, y, z, r in ((-21.4, -9.9, 35.8, .8), (-21.4, -7.9, 35.8, .8), (-12.4, -8.4, 36.7, .6),
                       (-9.8, -8.4, 36.7, .6), (-15.6, -12.4, 38, 1.0), (-15.6, -9.6, 38, 1.0)):
        m.column(x, y, z, r, .3, DARK, 10)


def build(m):
    m.prism(PLAN, -2.5, DECK, STONE, cap=pavers("8f8b86"))
    front(m)
    street(m)
    canopy(m)
    terrace(m)
    plant(m)
