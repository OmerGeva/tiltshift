"""11 North Moore, Varick Street from North Moore to Ericsson Place.

Local +Y runs up Varick Street. The outline is the city footprint turned 8.37
degrees. Every street wall is divided into bays, and setbacks follow the bays.
"""
from art import (circle, clear_glass, glass, metal, pavers, rectangle, warm,
                 water, window)

PLACE = dict(name="11 North Moore", at=[-74.0064554, 40.7200834], angle=-8.37,
             group="building", view=[0, -3, 17, 18.75, 58, 38],
             anchor=[-2, 0, 41], detail=62,
             # One survey building, kept well inside the party walls.
             replace=[[0, 0, 15, 42]])

LIGHT = "d5cec1"
GREY = "8d9194"
PARTY = "c9c2b5"
STEEL = metal("25282b")
FRAME = metal("2b3035")
PANES = [glass(c) for c in ("40525d", "4a5e69", "384953")]
ROOF = pavers("cabfac")
DECK = pavers("a08c78")
RAIL = clear_glass("b9d5db")
PLANT = "5f7a48"

W, E, S, N = -9.69, 9.946, -26.17, 26.71
BAY = (N - S) / 24
BEAM = 8.2                       # top of the steel base
RISE = (36.27 - BEAM) / 8        # 119 ft roof, eight floors above the base
T6, T8, TOP = BEAM + 4*RISE, BEAM + 6*RISE, BEAM + 8*RISE
UW, US, UN = W + 2.8, S + 2*BAY, N - 2*BAY    # upper walls
GS, GN = S + 4*BAY, S + 12*BAY                # grey volume
CW, CS, CN = .13, S + 8*BAY, S + 18*BAY       # courtyard
CURVE = [(E, 22.33), (5.07, 25.43), (.3, 27.1), (W, N)]
UPPER_NORTH = [(E, 17.5), (.6, UN), (UW, UN)]


def room(face, bay, floor, share=23):
    """The same occupied rooms at both detail levels."""
    n = (face*193 + bay*71 + floor*137 + bay*floor*29) % 997
    n = (n*n + 41*n + 17) % 101
    if n < share - 6:
        return warm("867a66")
    return window("7e7d74") if n < share else PANES[n % 3]


def bar(m, wall, s, z, w, h, out):
    wall.panel(s, z, w, h, FRAME, out)


def opening(m, wall, s0, s1, z0, z1, paint, stone, deep=.46, bars=2):
    """A recessed pane with stone reveals and a dark grid."""
    def q(*points):
        m.quad(*(wall.pt(s, z, o) for s, z, o in points), stone)
    q((s0, z0, -deep), (s0, z1, -deep), (s0, z1, 0), (s0, z0, 0))
    q((s1, z0, 0), (s1, z1, 0), (s1, z1, -deep), (s1, z0, -deep))
    q((s0, z1, -deep), (s1, z1, -deep), (s1, z1, 0), (s0, z1, 0))
    q((s0, z0, 0), (s1, z0, 0), (s1, z0, -deep), (s0, z0, -deep))
    mid, w, h = (s0+s1)/2, s1-s0, z1-z0
    wall.panel(mid, z0, w, h, paint, -deep)
    if bars:
        bar(m, wall, mid, z0, .13, h, -deep+.05)
        for i in range(bars):
            bar(m, wall, mid, z0 + h*(i+1)/(bars+1) - .04, w, .08, -deep+.05)


def grid(m, a, b, z, floors, bays, stone, face, first=0, floor=3, loggia=()):
    """Stone frame: full piers with short spandrels between the openings."""
    wall = m.wall(a, b)
    pitch = wall.length / bays
    pier = pitch * .34
    height = floors * RISE
    if not m.detail:
        wall.panel(wall.length/2, z, wall.length, height, stone, 0)
    else:
        for i in range(bays+1):
            s0 = max(0, i*pitch - pier/2)
            s1 = min(wall.length, i*pitch + pier/2)
            wall.panel((s0+s1)/2, z, s1-s0, height, stone, 0)
    for i in range(bays):
        s0, s1 = i*pitch + pier/2, (i+1)*pitch - pier/2
        mid, w = (s0+s1)/2, s1-s0
        for j in range(floors):
            base = z + j*RISE
            z0, z1 = base+.32, base+RISE-.42
            level = floor+j
            paint = room(face, first+i, level)
            if not m.detail:
                wall.panel(mid, z0, w, z1-z0, paint, .05)
                continue
            low = base if j == 0 else base-.42
            wall.panel(mid, low, w, z0-low, stone, 0)
            if j == floors-1:
                wall.panel(mid, z1, w, .42, stone, 0)
            deep = 1.7 if (i, level) in loggia else .46
            opening(m, wall, s0, s1, z0, z1, paint, stone, deep, 0 if deep > 1 else 2)
            if deep > 1:
                wall.panel(mid, z0, w, 1.02, RAIL, -.12)


def base(m, a, b, pairs, face, street=False):
    """Two floors of glass and stone behind a blackened steel frame."""
    wall = m.wall(a, b)
    pitch = wall.length / pairs
    if not m.detail:
        wall.panel(wall.length/2, -.8, wall.length, 5, PANES[2], 0)
        wall.panel(wall.length/2, 4.2, wall.length, 3.4, LIGHT, 0)
    for i in range(pairs):
        s = (i+.5)*pitch
        if m.detail:
            half, edge = pitch*.16, .25
            wall.panel(s, 4.2, pitch, .72, LIGHT, 0)
            wall.panel(s, 7.38, pitch, .22, LIGHT, 0)
            wall.panel(s, 4.92, half, 2.46, LIGHT, 0)
        else:
            half, edge = pitch*.16, .25
        for k in (0, 1):
            s0 = i*pitch+edge if k == 0 else s+half/2
            s1 = s-half/2 if k == 0 else (i+1)*pitch-edge
            paint = room(face, i*2+k, 2)
            if m.detail:
                opening(m, wall, s0, s1, 4.92, 7.38, paint, LIGHT)
            else:
                wall.panel((s0+s1)/2, 4.92, s1-s0, 2.46, paint, .05)
        garage = street and i == 3
        lobby = street and i in (0, 2)
        if m.detail:
            wall.panel(s, -.8, pitch, 5, metal("34383b") if garage else PANES[i % 3], -.46)
            m.quad(wall.pt(s-pitch/2, 4.2, -.46), wall.pt(s+pitch/2, 4.2, -.46),
                   wall.pt(s+pitch/2, 4.2, 0), wall.pt(s-pitch/2, 4.2, 0), LIGHT)
            wall.panel(s, -.8, pitch, 1.05, STEEL, -.4)
            if garage:
                for z in (1.1, 1.95, 2.8):
                    wall.panel(s, z, pitch-.7, .06, "191b1d", -.4)
                bar(m, wall, s, .25, .3, 3.95, -.39)
            else:
                for t in (-.25, 0, .25):
                    bar(m, wall, s+t*pitch, .25, .08, 3.95, -.4)
                bar(m, wall, s, 3.1, pitch, .08, -.39)
        if lobby:
            for t in (-.125, .125) if i else (-.375, -.125, .125, .375):
                wall.panel(s+t*pitch, .3, pitch*.21, 2.72, warm("d2b483"), -.41 if m.detail else .06)
    for i in range(pairs+1):
        s = min(max(i*pitch, .24), wall.length-.24)
        wall.box(s, -.8, .48, .56, 8.35, STEEL, -.12, False)
    wall.box(wall.length/2, 7.56, wall.length+.3, .58, BEAM-7.56, STEEL, -.12)
    if street:
        # Entrance marquee, left unlettered.
        wall.box(2.5*pitch, 3.55, pitch+.5, 2.1, .36, STEEL, 1.1)


def court(m, a, b, bays, face):
    """Plain rear walls. The bay size is estimated from the street fronts."""
    wall = m.wall(a, b)
    wall.panel(wall.length/2, -.8, wall.length, TOP+.8, PARTY, 0)
    pitch = wall.length/bays
    for i in range(bays):
        for j in range(-1, 8):
            z = BEAM+j*RISE+.45
            wall.panel((i+.5)*pitch, z, pitch*.6, 2.45, room(face, i, j+3, 17), .05)
            if m.detail:
                bar(m, wall, (i+.5)*pitch, z, .1, 2.45, .09)


def fence(m, path, z):
    if m.detail:
        for a, b in zip(path, path[1:]):
            wall = m.wall(a, b)
            wall.panel(wall.length/2, z, wall.length, 1.05, RAIL, -.18)
            m.beam(wall.pt(0, z+1.07, -.18), wall.pt(wall.length, z+1.07, -.18),
                   .025, metal("aab1b3"), 3)


def unit(m, x, y, z, w=.85, d=.85, h=1.05):
    m.box(x, y, z, w, d, h, "a3a6a4", bottom=False)
    if m.detail:
        m.cap(circle(x, y, min(w, d)*.34, 8), z+h+.03, "41474a")


def pool(m, x, y, w, d, z):
    m.box(x, y, z, w+.5, d+.5, .28, "d8d0c0", bottom=False)
    m.cap(rectangle(x, y, w, d), z+.32, water("56b5b1"))


def roof(m):
    z = TOP
    # Glass stair bulkhead at the Varick edge, reaching the 132 ft survey height.
    m.box(-5.35, -5.6, z, 2.7, 3.7, 3.55, glass("7f98a2"), top=False, bottom=False)
    m.box(-5.35, -5.6, z+3.55, 3.05, 4.05, .4, LIGHT, top="737876")
    m.box(-2.2, -2.4, z, 2.4, 3.8, 2.75, glass("667d87"), top=False, bottom=False)
    m.box(-2.2, -2.4, z+2.75, 2.7, 4.1, .25, LIGHT, top="737876")
    m.box(-5, -10.9, z, 2.9, 4.6, 1.9, LIGHT, top="cfc3af", bottom=False)
    m.box(1.7, -16, z, 3.5, 1.9, 3.1, LIGHT, top="c7bcaa", bottom=False)
    # Cooling tower at the surveyed position.
    m.box(5.9, -18.85, z, 2.7, 4.1, 2.5, "b2b4b1", bottom=False)
    m.box(1.7, -19.4, z, 3.5, 2.7, .55, STEEL, top=glass("36444c"), bottom=False)
    pool(m, -3.3, 16.4, 4.6, 2.2, z)
    pool(m, 1.5, -11.8, 1.1, 2.7, z)
    if m.detail:
        m.box(1.7, -19.4, z+.56, .12, 2.7, .08, LIGHT, bottom=False)
        m.box(-3.3, 16.4, z+.3, .14, 2.3, .1, LIGHT, bottom=False)
        for x in (5.25, 6.55):
            for y in (-20.1, -18.85, -17.6):
                m.cap(circle(x, y, .45, 9), z+2.54, "3d4447")
        for a, b in (((-6.7, -7.45), (-6.7, -3.75)),):
            wall = m.wall(b, a)
            for i in range(5):
                bar(m, wall, wall.length*i/4, z, .09, 3.55, .04)
        # Loungers and planters are simple stand-ins for the terraces.
        for x, y in ((-4, 19.6), (-2.6, 19.6), (-4.2, 9.5), (-2.4, 9.5), (-3.4, 5.6)):
            m.box(x, y, z, .75, 1.8, .4, "5b5b57", bottom=False)
    # Condensers along the party wall, beside the court and on the north wing.
    units = ([(9, -20.4+i*1.35) for i in range(9)] +
             [(x, y) for x in (3.6, 5, 6.7) for y in (-13.8, -11.8, -9.8)] +
             [(x, y) for x in (1.7, 3.1) for y in (14.6, 16.1, 17.6)] +
             [(x, y) for x in (5.1, 6.8, 8.5) for y in (14.6, 16.2)])
    if m.detail:
        for x, y in units:
            unit(m, x, y, z)
    else:
        m.box(9, -15, z, .85, 11.6, 1, "a3a6a4", bottom=False)
        m.box(5.1, -11.8, z, 3.5, 4.2, 1, "a3a6a4", bottom=False)
        m.box(5, 15.8, z, 7.5, 2.6, 1, "a3a6a4", bottom=False)


def build(m):
    # Lower street walls. West runs north to south in three parts.
    base(m, (W, N), (W, S), 12, 1)
    base(m, (W, S), (E, S), 4, 2, True)
    base(m, CURVE[0], CURVE[1], 1, 3)
    base(m, CURVE[1], CURVE[2], 1, 4)
    base(m, CURVE[2], CURVE[3], 2, 5)
    grid(m, (W, N), (W, GN), BEAM, 4, 12, LIGHT, 1)
    grid(m, (W, GN), (W, GS), BEAM, 6, 8, GREY, 1, 12)
    grid(m, (W, GS), (W, S), BEAM, 4, 4, LIGHT, 1, 20)
    grid(m, (W, S), (E, S), BEAM, 4, 8, LIGHT, 2)
    for i, bays in enumerate((2, 2, 4)):
        grid(m, CURVE[i], CURVE[i+1], BEAM, 4, bays, LIGHT, 3+i)
    # Exposed ends of the grey volume.
    grid(m, (W, GS), (UW, GS), T6, 2, 2, GREY, 6, 0, 7)
    grid(m, (UW, GN), (W, GN), T6, 2, 2, GREY, 7, 0, 7)
    # Upper walls.
    grid(m, (UW, UN), (UW, GN), T6, 2, 10, LIGHT, 8, 0, 7)
    grid(m, (UW, GS), (UW, US), T6, 2, 2, LIGHT, 8, 18, 7)
    grid(m, (UW, UN), (UW, US), T8, 2, 20, LIGHT, 8, 0, 9)
    grid(m, (UW, US), (E, US), T6, 4, 7, LIGHT, 9, 0, 7,
         {(i, j) for i in (2, 3) for j in (9, 10)})
    grid(m, UPPER_NORTH[0], UPPER_NORTH[1], T6, 4, 4, LIGHT, 10, 0, 7)
    grid(m, UPPER_NORTH[1], UPPER_NORTH[2], T6, 4, 3, LIGHT, 11, 0, 7)
    # Party walls and courtyard.
    for y0, y1, z0, z1 in ((S, CS, -.8, T6), (US, CS, T6, TOP),
                           (CN, CURVE[0][1], -.8, T6), (CN, UPPER_NORTH[0][1], T6, TOP)):
        wall = m.wall((E, y0), (E, y1))
        wall.panel(wall.length/2, z0, wall.length, z1-z0, PARTY, 0)
    court(m, (CW, CS), (CW, CN), 10, 12)
    court(m, (E, CS), (CW, CS), 4, 13)
    court(m, (CW, CN), (E, CN), 4, 14)
    m.cap(rectangle((CW+E)/2, (CS+CN)/2, E-CW, CN-CS), .2, pavers("8f8b80"))
    for y in (-2.5, 7.5):
        m.box(5, y, .2, 5.4, 5.2, .5, PLANT, bottom=False)
        if m.detail:
            m.tree(5, y, .7, 6.5)

    # Terraces and roofs share the U around the court.
    inner = [(E, CS), (CW, CS), (CW, CN), (E, CN)]
    m.cap([(W, S), (E, S)] + inner + CURVE, T6, DECK)
    m.cap([(W, GS), (UW, GS), (UW, GN), (W, GN)], T8, DECK)
    m.cap([(UW, US), (E, US)] + inner + UPPER_NORTH, TOP, ROOF)
    fence(m, [(W, GS), (W, S), (E, S)], T6)
    fence(m, CURVE + [(W, GN)], T6)
    fence(m, [(UW, GN), (W, GN), (W, GS), (UW, GS)], T8)
    fence(m, UPPER_NORTH + [(UW, US), (E, US)], TOP)
    # Clipped planting on the grey terrace.
    m.box(W+.85, (GS+GN)/2, T8, .7, GN-GS-1.6, .75, PLANT, bottom=False)
    roof(m)
