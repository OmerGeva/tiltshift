"""Bowery Savings Bank Building: Romanesque arches below a stepped office tower.

Local +Y faces East 42nd Street and +X runs east along the frontage.
"""
from math import cos, pi, sin
from art import (ashlar, brick, clay, earcut, edges, glass, metal, np,
                 rectangle, window)

PLACE = dict(name="Bowery Savings Bank Building", at=[-73.9771567, 40.7514485],
             angle=-29.06, group="building", replace=[[0, 0, 5, 5]],
             view=[2, 12, 34, 18.12, 43, 246], detail=52)

STONE = ashlar("d2bd9d")
TRIM = ashlar("e2d0b2")
SHADE = "a8937a"
BUFF = brick("cdb18c")
GRANITE = "c39483"
VERDE = "8f9685"
HERRING = "ad8f6d"
TILE = clay("99644f")
DECK = "ded9cd"
PAVER = "a89a87"
BRONZE = metal("6f5a41")
STEEL = metal("5e6060")
DARK = glass("4c575d")
LIT = window("71695b")

W, E, N, S = -14.4, 16.95, 29.9, -29.9   # surveyed lot faces
BAY = -7.7                               # narrow office entrance bay west of here
SPINE = -1.0                             # east face of the block-through wing
HALL = 21.5                              # banking room roof in the light court
FIRST, RISE = 24.5, 3.6                  # floor above the arcade, storey height
EAVE, ROOF = 69.3, 73.4


def occupied(side, bay, floor):
    v = side*197 + bay*137 + floor*311
    return (v*v//37 + v*13) % 19 < 3


def shape(w, points, out, tint):
    """Fill an upright polygon given in wall distance and height."""
    cells = earcut.triangulate_float64(np.array(points, dtype=np.float64),
                                       np.array([len(points)], dtype=np.uint32))
    for a, b, c in cells.reshape(-1, 3):
        w.model.tri(*[w.pt(*points[i], out) for i in (a, b, c)], tint)


def arch_line(c, r, low, spring, n):
    return [(c+r, low)] + [(c+r*cos(pi*i/n), spring+r*sin(pi*i/n))
                           for i in range(n+1)] + [(c-r, low)]


def portal(w, c, low, top, wall, seed, vestibule=False):
    """The splayed entrance, cut through the wall instead of painted on it."""
    m, spring, radius = w.model, 11.1, 5.05
    n = 16 if m.detail else 8
    line = arch_line(c, radius, low, spring, n)
    shape(w, [(0, low)] + line[::-1] + [(w.length, low), (w.length, top), (0, top)],
          0, wall)
    r, depth = radius, 0.
    for tint in (TRIM, SHADE, TRIM):
        outer, inner = arch_line(c, r, low, spring, n), arch_line(c, r-.48, low, spring, n)
        for (a, b), (p, q) in zip(zip(outer, outer[1:]), zip(inner, inner[1:])):
            m.quad(w.pt(*a, -depth), w.pt(*b, -depth), w.pt(*b, -depth-.62),
                   w.pt(*a, -depth-.62), STONE)
            m.quad(w.pt(*a, -depth-.62), w.pt(*b, -depth-.62),
                   w.pt(*q, -depth-.62), w.pt(*p, -depth-.62), tint)
        r, depth = r-.48, depth+.62
    # Bronze screen with separate panes. A few glow with the room behind.
    shape(w, arch_line(c, r, low, spring, n), -depth-.01, BRONZE)
    for i in range(5):
        x = (i-2)*1.38
        head = spring + (r*r-(abs(x)+.58)**2)**.5 - .2
        z = 5.3
        for j in range(4):
            high = min(head, z+2.15)
            if high-z > .35:
                w.panel(c+x, z, 1.16, high-z, LIT if occupied(seed, i, j) else DARK,
                        .1-depth)
            z += 2.35
    front = .1
    if vestibule:                                 # only the 41st Street side
        w.box(c, low, 3.5, 1.5, 4.7-low, TRIM, .55-depth)
        front = 1.35
    w.panel(c, .15, 2.1, 3.3, LIT, front-depth)
    if m.detail:
        w.panel(c, .15, .12, 3.3, BRONZE, front+.05-depth)
        for x in (-2.62, 2.62):
            w.panel(c+x, .5, 1.1, 2.9, DARK, .1-depth)
        for i in range(1, 14, 2):                 # alternating voussoirs
            a = pi*(i+.5)/15
            q = [(c+k*cos(a+d), spring+k*sin(a+d))
                 for k, d in ((5.2, -.075), (6.05, -.075), (6.05, .075), (5.2, .075))]
            shape(w, q, .07, SHADE)


def rose(w, s, z, r):
    n = 12 if w.model.detail else 8
    disc = [(cos(2*pi*i/n), sin(2*pi*i/n)) for i in range(n)]
    shape(w, [(s+x*r*1.3, z+y*r*1.3) for x, y in disc], .06, TRIM)
    shape(w, [(s+x*r, z+y*r) for x, y in disc], .12, DARK)
    if w.model.detail:
        for x, y in disc[:6]:
            w.model.beam(w.pt(s-x*r, z-y*r, .15), w.pt(s+x*r, z+y*r, .15),
                         .06, SHADE, 3)


def cornice(w, z, depth=.55, high=.7, corbels=True, tint=TRIM):
    w.box(w.length/2, z, w.length, depth, high, tint, depth/2)
    if w.model.detail and corbels:
        n = round(w.length/1.05)
        for i in range(n):
            s = (i+.5)*w.length/n
            w.panel(s, z-.52, .5, .52, tint, depth*.55)


def windows(w, side, columns, z, floors, width, spandrel, arched=False, first=0):
    """Vertical window strips. Lit rooms stay in the same places far away."""
    m = w.model
    top = z+floors*RISE
    for i, s in enumerate(columns):
        w.panel(s, z+.2, width, top-z-.75, spandrel if m.detail else "5b5a55", .05)
        for j in range(floors):
            on = occupied(side, i, j+first)
            if not (m.detail or on):
                continue
            low, tint = z+j*RISE+.75, LIT if on else DARK
            if arched and j == floors-1:           # keep heads below the cornice
                low -= 1
            if arched and j == floors-1 and m.detail:
                w.arch(s, low, width, 2.2, tint, .11, 6)
            else:
                w.panel(s, low, width, 2.1, tint, .11)
                if m.detail:
                    w.panel(s, low+.98, width, .09, SHADE, .15)


def pairs(centres, gap):
    return [c+d for c in centres for d in (-gap, gap)]


def arcade(w, s0, s1, n, z, high, width, side, blind=(), shaft=GRANITE, rail=None):
    m, pitch = w.model, (s1-s0)/n
    for i in range(n):
        s = s0+(i+.5)*pitch
        tint = SHADE if i in blind else LIT if occupied(side, i, 0) else DARK
        if m.detail:
            w.arch(s, z, width, high, tint, .08, 6)
            if rail and i not in blind:
                w.panel(s, z+high*.42, width, .75, rail, .13)
        else:
            w.panel(s, z, width, high-width*.18, tint, .08)
    if m.detail:
        for i in range(n+1):
            w.box(s0+i*pitch, z-.05, min(.26, (pitch-width)*.8), .2,
                  high-width*.5, shaft, .12)


def base(m):
    ring = [(W, S), (E, S), (E, N), (BAY, N), (BAY, N-.5), (W, N-.5)]
    south, east, main, step, bay, west = m.walls(ring)
    low = -1.5
    for w in (east, step, bay, west):
        w.panel(w.length/2, low, w.length, FIRST-low, STONE, 0)
    m.cap([(W, -8.6), (E, -8.6), (E, 8), (W, 8)], HALL, PAVER)

    c = main.length/2
    portal(main, c, low, FIRST, STONE, 1)
    for s in (c-8.4, c+8.4):
        rose(main, s, 17.1, 1.05)
    cornice(main, 20.1, .42, .5)
    arcade(main, .8, main.length-.8, 17, 20.95, 2.75, .92, 2, blind=(0, 4, 8, 12, 16))
    cornice(main, 23.95, .34, .5, False)

    c = bay.length/2
    bay.arch(c, .1, 2.7, 5.5, TRIM, .06, 8)
    bay.panel(c, .15, 1.9, 3.1, LIT, .14)
    for i, s in enumerate((c-1.05, c+1.05)):
        bay.panel(s, 9.4, 1.45, 3.9, DARK, .08)
        bay.panel(s, 13.3, 1.45, 1.1, VERDE, .08)
        bay.arch(s, 14.4, 1.45, 4.3, DARK, .08, 8 if m.detail else 4)
    cornice(bay, 20.1, .3, .5, False)
    arcade(bay, 1.2, bay.length-1.2, 3, 20.95, 2.75, 1.0, 3, shaft=TRIM)
    cornice(bay, 23.95, .28, .5, False)

    c = BAY+E
    c = c/2-W
    portal(south, c, low, FIRST, BUFF, 4, True)
    for s in (c-8.3, c+8.3):
        rose(south, s, 16.8, .9)
    south.panel((c-6.3)/2, low, c-6.3, 6.4, STONE, .05)
    south.panel((south.length+c+6.3)/2, low, south.length-c-6.3, 6.4, STONE, .05)
    for s in (2.2, 5.1, 8.6, 28.4):
        south.panel(s, 1.2, 1.5, 2.5, DARK, .1)
    for z in (7.2, 12.2):
        for s in (2.2, 5.1):
            south.panel(s, z, 1.35, 2.7, DARK, .07)
    cornice(south, 20.2, .35, .5)
    for s in pairs([1.96+3.92*i for i in range(8)], .82):
        south.panel(s, 21.1, 1.25, 2.7, DARK, .08)
    if m.detail:
        for w, a, b in ((main, 0, 7.2), (main, main.length-7.2, main.length),
                        (bay, 0, bay.length)):
            w.box((a+b)/2, 7.9, b-a, .2, .34, TRIM, .1)
            w.box((a+b)/2, low, b-a, .24, 1.0-low, SHADE, .12)
        x, y = main.xy(main.length/2, .4)
        m.beam((x, y, 20.8), (x, y+4.6, 28.8), .09, BRONZE, 5, .05)


def tower(m):
    lower = [(W, S+6.7), (SPINE, S+6.7), (SPINE, 8), (E, 8), (E, N),
             (BAY, N), (BAY, N-.5), (W, N-.5)]
    upper = lower[:5] + [(BAY, N), (BAY, N-2.3), (W, N-2.3)]
    split = 56.8
    for ring, a, b in ((lower, HALL, split), (upper, split, EAVE)):
        for i, (p, q) in enumerate(edges(ring)):
            z = FIRST if a == HALL and i in (3, 4, 5, 6, 7) else a
            m.quad((*p, z), (*q, z), (*q, b), (*p, b), STONE if i in (4, 5, 6) else BUFF)
    m.cap([(W, N-2.3), (BAY, N-2.3), (BAY, N-.5), (W, N-.5)], split, TILE)

    # East 42nd Street: four double bays between broad corner piers.
    w = m.wall((E, N), (BAY, N))
    pitch = (w.length-5.4)/4
    windows(w, 5, pairs([2.7+pitch*(i+.5) for i in range(4)], 1.06),
            FIRST, 9, 1.52, VERDE, True)
    for i in range(5):
        w.box(2.7+pitch*i, FIRST, .85, .34, 30.6, TRIM, .17)
        if m.detail and i < 4:
            w.box(2.7+pitch*(i+.5), FIRST, .34, .2, 30.6, TRIM, .1)
    cornice(w, split-.6, .5)
    arcade(w, 2.4, w.length-2.4, 8, split+.6, 7.1, 1.82, 6, shaft=TRIM, rail=VERDE)
    cornice(w, 64.55, .25, .3, False)
    arcade(w, 2.4, w.length-2.4, 16, 65.2, 2.4, .78, 7, shaft=TRIM)
    cornice(w, EAVE-.75, .75, .75)

    w = m.wall((BAY, N-.5), (W, N-.5))
    c = w.length/2
    windows(w, 8, [c-1.05, c+1.05], FIRST, 9, 1.45, SHADE, True)
    if m.detail:
        for s in (c-2.1, c, c+2.1):
            w.box(s, FIRST, .36, .24, 30.6, TRIM, .12)
    cornice(w, split-.6, .4)
    w = m.wall((BAY, N-2.3), (W, N-2.3))
    arcade(w, 1.2, w.length-1.2, 2, split+.8, 6.7, 1.5, 9, shaft=TRIM, rail=SHADE)
    arcade(w, 1.2, w.length-1.2, 4, 65.2, 2.4, .72, 10, shaft=TRIM)
    cornice(w, EAVE-.75, .5)

    # Brick elevations over the annex, light court and 41st Street terrace.
    w = m.wall((E, 8), (E, N))
    windows(w, 11, pairs([w.length*(i+.5)/5 for i in range(5)], .84),
            FIRST+RISE, 11, 1.25, HERRING)
    cornice(w, EAVE-.75, .5)
    w = m.wall((SPINE, 8), (E, 8))
    windows(w, 12, pairs([w.length*(i+.5)/4 for i in range(4)], .84),
            FIRST, 12, 1.25, HERRING)
    cornice(w, EAVE-.75, .3, .75, False)
    w = m.wall((SPINE, -8.6), (SPINE, 8))
    windows(w, 13, pairs([w.length*(i+.5)/4 for i in range(4)], .84),
            FIRST, 12, 1.25, HERRING)
    w = m.wall((SPINE, S+6.7), (SPINE, -8.6))
    windows(w, 14, pairs([w.length*(i+.5)/3 for i in range(3)], .84),
            FIRST+5*RISE, 7, 1.25, HERRING, first=5)
    w = m.wall((SPINE, S+6.7), (SPINE, 8))
    cornice(w, EAVE-.75, .3, .75, False)
    w = m.wall((W, S+6.7), (SPINE, S+6.7))
    windows(w, 15, pairs([1.96+3.92*i for i in range(3)], .82),
            FIRST+4*RISE, 8, 1.25, HERRING, True, 4)
    cornice(w, EAVE-.75, .6)


def south_wing(m):
    low = rectangle((W+E)/2, S+3.35, E-W, 6.7)
    m.prism(low, FIRST, 38.4, BUFF, cap=PAVER)
    w = m.wall(low[0], low[1])
    windows(w, 16, pairs([1.96+3.92*i for i in range(8)], .82),
            FIRST, 4, 1.25, HERRING, True)
    if m.detail:
        for i in range(9):
            w.box(min(max(3.92*i, .4), w.length-.4), FIRST, .7, .24, 12.8, BUFF, .12)
    cornice(w, 37.7, .55)
    # A pitched tile coping behind the 41st Street cornice.
    for a, b, za, zb in ((S-.5, S+.55, 38.42, 39.1),):
        m.quad((W, a, za), (E, a, za), (E, b, zb), (W, b, zb), TILE)
        m.quad((E, b, 38.4), (W, b, 38.4), (W, b, zb), (E, b, zb), BUFF)

    back = [(SPINE, S+6.7), (E, S+6.7), (E, -8.6), (SPINE, -8.6)]
    m.prism(back, HALL, 42.1, BUFF, cap=PAVER)
    w = m.wall(back[0], back[1])
    n = 4
    for i in range(n):
        s = (i+.5)*w.length/n
        w.panel(s, 38.75, 2.4, 2.3, LIT if occupied(17, i, 0) else DARK, .07)
    w = m.wall(back[2], back[3])
    windows(w, 18, pairs([w.length*(i+.5)/4 for i in range(4)], .84),
            FIRST, 4, 1.25, HERRING)
    # Rooftop enclosure visible beside the wing in both city orthophotos.
    m.box(6.6, -16.2, 42.1, 7.4, 7.2, 2.6, "77756f", top="5a5f61", bottom=False)
    if m.detail:
        m.box(6.6, -16.2, 44.7, .25, 6.6, .18, DECK, bottom=False)
        m.box(6.6, -16.2, 44.72, 6.6, .25, .18, DECK, bottom=False)
        for x, y in ((-10.5, -26.4), (-5.5, -25.6), (0, -26.6), (5.5, -25.8)):
            m.box(x, y, 38.4, 2.3, .8, .55, "6f7c55", bottom=False)
        m.box(12.8, -12.4, 42.1, 2.4, 1.8, 1.2, STEEL, bottom=False)


def roof(m):
    eave = [(W, S+6.4), (SPINE+.3, S+6.4), (SPINE+.3, 7.7), (E+.3, 7.7),
            (E+.3, N+.6), (BAY, N+.6), (BAY, N-1.9), (W, N-1.9)]
    top = [(W, S+8.7), (SPINE-1.1, S+8.7), (SPINE-1.1, 9.1), (E-2, 9.1),
           (E-2, N-1.7), (BAY-.6, N-1.7), (BAY-.6, N-3.6), (W, N-3.6)]
    m.sides(eave, EAVE+.02, top, EAVE+1.05, TILE)
    m.prism(top, EAVE+1.05, ROOF, BUFF, cap=DECK)
    w = m.wall(top[4], top[5])
    for i in range(4):
        for k in (-1, 0, 1):
            s = (i+.5)*w.length/4+k*1.15
            on = occupied(19, i, k+1)
            if m.detail or on:
                w.panel(s, 71, .92, 1.65, LIT if on else DARK, .06)
    if m.detail:
        for w in m.walls(top)[:5]:
            w.box(w.length/2, ROOF, w.length, .3, .35, TRIM, -.15)

    # Elevator and equipment spine against the Pershing Square Building.
    m.prism([(W, -17.9), (-8.5, -17.9), (-8.5, -10.6), (-6.7, -10.6),
             (-6.7, -4.3), (-8.5, -4.3), (-8.5, 16.1), (W, 16.1)],
            ROOF, 79.7, BUFF, cap=DECK)
    m.box(-4.5, -11.8, ROOF, 2.6, 3.4, 1.7, STEEL, top="b9bab4", bottom=False)
    if m.detail:
        m.box(-11.4, -7.2, 79.7, 2.4, 3.2, .7, "80715f", bottom=False)
        m.box(-4.6, -18.5, ROOF, 1.5, 1.7, 1.5, "b9b2a4", bottom=False)
        m.box(-7.75, 1.5, ROOF+1, 1.4, .1, 2.1, SHADE, bottom=False)
        for x, y in ((1, 19), (6, 18), (10.5, 15), (-4, 7)):
            m.column(x, y, ROOF, .28, .9, STEEL, 6)

    # Open steel sign frame, without a sign, behind the 42nd Street parapet.
    y, back, high = N-2.5, N-5.3, ROOF+4.2
    x = [-7+3.35*i for i in range(7)]
    r = .09
    for z in (ROOF+.5, high):
        m.beam((x[0], y, z), (x[-1], y, z), r, STEEL, 3)
    for i, a in enumerate(x):
        if m.detail or i % 2 == 0:
            m.beam((a, y, ROOF), (a, y, high), r, STEEL, 3)
            m.beam((a, back, ROOF), (a, y, high), r, STEEL, 3)
        if m.detail and i < len(x)-1:
            p, q = (ROOF+.5, high) if i % 2 else (high, ROOF+.5)
            m.beam((a, y, p), (x[i+1], y, q), .06, STEEL, 3)
            m.beam((a, y, ROOF+2.3), (x[i+1], y, ROOF+2.3), .06, STEEL, 3)


def build(m):
    base(m)
    tower(m)
    south_wing(m)
    roof(m)
