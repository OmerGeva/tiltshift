"""640 Sacramento Street, also 637 Commercial Street. Metres, see source.json.

Local +Y faces Commercial Street and local -Y faces Sacramento Street.
"""
from math import cos, pi, sin
from art import brass, glass, leaf, metal, pavers, warm, window

W, E, S, N = -9.9, 9.9, -18.1, 18.1
WEST, JOG = -11.6, -1.6            # the northern half is wider than the southern
ROOF, DECK, TOP = 14.3, 15.4, 16.1
RING = [(W, S), (E, S), (E, N), (WEST, N), (WEST, JOG), (W, JOG)]

PLACE = dict(name="640 Sacramento Street", at=[-122.4036751, 37.7939371], angle=8.84,
             group="building", order=90, view=[0, 2, 9, 19.3, 47, 160], detail=60,
             replace=[[0, 0, 19.6, 36]],
             buildingCut=[[(-11.5, -1.55), (-9.7, -1.55), (-9.7, 18.6), (-11.5, 18.6)]])

CREAM, PALE, PARTY = "cbc3b0", "d8d4c8", "b3ab9b"
CHARCOAL, GRANITE = "46484c", "919291"
OCHRE = "c39a58"
PANE, FRAME = glass("34434c"), metal("aeb5b4")
FLOORS = ((6.95, 2.75), (11.0, 2.6))


def upper(m, wall, bays, stone, seed):
    """Two office floors. Piers and spandrels stand proud of the glazing."""
    for f, (z, h) in enumerate(FLOORS):
        for i, (a, b) in enumerate(bays):
            c, w = (a+b)/2, b-a
            n = 4 if w > 4.5 else 3
            wall.panel(c, z, w, h, PANE, .04)
            k = (i*5+f*7+seed) % 11
            if k in (0, 3, 7):                      # an occupied room, not a whole floor
                lite = w/n
                for j in range(1+k % 2):
                    wall.panel(a+lite*(j+(k > 3)+.5), z+.08, lite-.16, h-.16, window("827866"), .08)
            if m.detail:
                for j in range(1, n):
                    wall.panel(a+w*j/n, z, .09, h, FRAME, .13)
                wall.panel(c, z+h*.68, w, .08, FRAME, .12)
                wall.box(c, z-.16, w+.1, .42, .16, stone, .16)
    edges = [0]+[v for bay in bays for v in bay]+[wall.length]
    base, head = FLOORS[0][0], FLOORS[1][0]+FLOORS[1][1]
    if m.detail:
        for a, b in zip(edges[::2], edges[1::2]):
            wall.box((a+b)/2, base, b-a, .3, head-base, stone, .13)
        z = FLOORS[0][0]+FLOORS[0][1]
        for a, b in bays:                           # recessed spandrel panel
            wall.box((a+b)/2, z, b-a, .2, FLOORS[1][0]-z-.16, stone, .08)


def commercial(m):
    wall = m.wall((E, N), (WEST, N))
    unit = (wall.length-.7)/5.5
    lines = [.35, .35+1.5*unit]
    while len(lines) < 6:
        lines.append(lines[-1]+unit)
    bays = [(a+.55, b-.55) for a, b in zip(lines, lines[1:])]
    upper(m, wall, bays, CREAM, 1)
    for i, (a, b) in enumerate(bays):
        c, w = (a+b)/2, b-a
        wall.panel(c, .55, w, 4.2, glass("27323a"), .05)
        if i in (1, 4):
            wall.panel(c-w*.2, 1.0, w*.4, 2.3, warm("8f7050"), .09)
        if m.detail:
            wall.panel(c, 3.55, w, .1, "33393d", .1)
            wall.panel(c, .55, .1, 4.2, "33393d", .1)
            wall.box(c, 0, w, .3, .55, "8d9693", .1)
    for s in lines:                                 # ochre pilasters with leafy capitals
        s = min(max(s, .4), wall.length-.4)
        wall.box(s, -.8, .72, .55, 2.0, "8d9693", .15)
        wall.box(s, 1.2, .52, .45, 3.4, OCHRE, .13)
        if m.detail:
            wall.box(s, 4.6, .62, .56, .3, "b98e4c", .16)
            wall.box(s, 4.9, .82, .7, .32, "d0ab6c", .2)
        else:
            wall.box(s, 4.6, .76, .65, .62, OCHRE, .18)
    wall.box(wall.length/2, 5.22, wall.length, .5, .7, CREAM, .12)
    wall.box(wall.length/2, 5.92, wall.length, .8, .2, "ded6c3", .15)
    wall.box(wall.length/2, 14.75, wall.length, .55, .28, "ded6c3", .1)


def sacramento(m):
    wall = m.wall((W, S), (E, S))
    unit = (wall.length-.7)/5
    lines = [.35+i*unit for i in range(6)]
    upper(m, wall, [(a+.42, b-.42) for a, b in zip(lines, lines[1:])], PALE, 4)
    wall.panel(wall.length/2, -.8, wall.length, 6.1, CHARCOAL, .03)
    for i, (a, b) in enumerate(zip(lines, lines[1:])):
        c, w = (a+b)/2, b-a-1.2
        entry = i in (0, 2)
        wall.panel(c, 0 if entry else .45, w, 4.1 if entry else 3.75,
                   glass("1f2528" if entry else "3d4c50"), .08)
        if i in (3, 4):                             # restaurant front, warm behind the glass
            wall.panel(c-w*.25, .6, w*.42, 2.2, warm("8a6b4c"), .12)
        if m.detail:
            for d in (-1, 1):
                wall.box(c+d*(w/2+.14), 0, .28, .3, 4.3, GRANITE, .1)
            wall.panel(c, 4.2, w, .2, GRANITE, .14)
            wall.panel(c, 3.05, w, .1, "2b2d30", .15)
            if not entry:
                wall.panel(c, .45, .1, 3.75, "2b2d30", .15)
            wall.panel(c, 5.02, w*.8, .24, brass("a98a52"), .3)
    for s in lines:
        wall.box(min(max(s, .32), wall.length-.32), -.8, .6, .5, 5.5, CHARCOAL, .15)
    wall.box(wall.length/2, 4.7, wall.length, .45, .85, CHARCOAL, .05)
    wall.box(wall.length/2, 5.55, wall.length, .85, .22, "55575b", .15)
    wall.box(wall.length/2, 14.75, wall.length, .5, .26, "e3dfd4", .1)
    # Blank projecting sign beside the restaurant door.
    wall.box(lines[3]-.05, 3.35, .22, 1.35, 1.75, "303237", 1.05)


def garden(m):
    """Raised terrace with a semicircular alcove, hedge and planters."""
    cx, cy, r = 3.5, 4.4, 6.3
    n = 12 if m.detail else 8
    arc = [(cx-r*sin(pi*i/n), cy+r*cos(pi*i/n)) for i in range(n+1)]
    ring = [(9.65, S+.4), (9.65, N-.4), (cx, N-.4)]+arc+[(cx, S+.4)]
    m.prism(ring, ROOF, DECK, "8c8176", cap=pavers("b29f92"))
    # Heights vary with the foliage recorded by the laser survey.
    crown = (17.6, 18.8, 18.3, 18.1, 18.8, 18.7, 17.7)
    for i, top in enumerate(crown):
        t = pi*(i+.5)/len(crown)
        x, y = cx-(r+.75)*sin(t), cy+(r+.75)*cos(t)
        m.ellipsoid(x, y, ROOF+.35, 1.35, 1.55, (top-ROOF-.35)/2, leaf("5f7d42" if i % 2 else "6d8a49"),
                    8 if m.detail else 6, 5 if m.detail else 4)
    for y0, y1, top in ((-9.2, -3.2, 17.4), (-15.6, -9.2, 16.4), (11.6, 17.5, 15.95)):
        m.box(cx-.35, (y0+y1)/2, ROOF, .95, y1-y0, top-ROOF, leaf("66824a"))
    for y in (10.45, -1.55, -7.55):                 # planted dividers
        m.box(7.35, y, DECK, 4.3, .75, .5, "7a6f64")
        m.box(7.35, y, DECK+.5, 4.1, .6, .4, leaf("76944f"))
    if m.detail:
        for x, y in ((0, 6.4), (.2, 2.6), (2.6, 7.4), (2.9, 4.4), (2.7, 1.4),
                     (6.6, 14), (6.6, 7), (6.6, 1.6), (6.6, -4.6), (6.6, -11)):
            m.column(x, y, DECK, .09, .7, "55585a", 5, cap=False)
            m.column(x, y, DECK+.7, .55, .06, "d9d5ca", 8)


def plant(m):
    """Rooftop machines, placed from the laser survey."""
    casing, grey = metal("959b9a"), metal("737b7c")
    for x, y, w, d, top in ((-7.5, 5.3, 2.9, 9.0, 17.0), (-9.0, -5.8, 1.5, 6.4, 17.2),
                            (-3.0, 16.0, 3.8, 2.2, 17.7)):
        m.box(x, y, ROOF, w, d, top-ROOF, casing, bottom=False)
        if m.detail:
            for i in range(round(d/1.5)):
                m.box(x, y-d/2+(i+.5)*d/round(d/1.5), top-.02, w*.72, .62, .1, grey, bottom=False)
    for x, y, w, d, top in ((-7.1, -6.8, 1.0, 1.6, 15.9), (-3.5, -10.1, 1.1, 1.8, 16.0),
                            (-6.7, -14.4, 1.2, 2.2, 15.7), (-3.5, -14.1, 1.1, 1.9, 16.0)):
        m.box(x, y, ROOF, w, d, top-ROOF, grey, bottom=False)
        if m.detail:
            m.column(x, y, top, .36, .16, "5d6566", 8)
    # Yellow bands around the equipment, prominent from overhead.
    for x0, y0, x1, y1 in ((-9.6, .2, -5.4, 10.5), (-7.9, -16.1, -2.1, -8.4)):
        z, t, tint = ROOF+.06, .3, "d9b65c"
        for a, b, c, d in ((x0, y0, x1, y0+t), (x0, y1-t, x1, y1),
                           (x0, y0+t, x0+t, y1-t), (x1-t, y0+t, x1, y1-t)):
            m.quad((a, b, z), (c, b, z), (c, d, z), (a, d, z), tint)


def build(m):
    m.prism(RING, -1.2, ROOF, CREAM, cap="b4b2ab")
    # Party walls are plain. Only their tops clear the neighbours.
    for a, b in ((RING[3], RING[4]), (RING[5], RING[0])):
        w = m.wall(a, b)
        w.panel(w.length/2, 0, w.length, ROOF, PARTY, .02)
        w.box(w.length/2, ROOF, w.length, .25, .65, PARTY, -.125)
    m.box(-10.75, JOG+.125, ROOF, 1.45, .25, .65, PARTY)
    m.box(E-.125, 0, ROOF, .25, N-S-.8, 1.1, PARTY)
    m.box((WEST+E)/2, N-.2, ROOF, E-WEST, .4, TOP-ROOF, CREAM)
    m.box(0, S+.2, ROOF, E-W, .4, TOP-ROOF, PALE)
    south = m.wall((W, S), (E, S))                  # pale front over the cream shell
    south.panel(south.length/2, 5.3, south.length, ROOF-5.3, PALE, .02)
    commercial(m)
    sacramento(m)
    garden(m)
    plant(m)
