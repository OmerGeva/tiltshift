"""235-243 O'Farrell Street (1910), the former Hotel Barclay. Metres, see source.json.

+X runs east along O'Farrell, +Y points across the street and -Y follows
Cyril Magnin Street. Heights are survey elevations less GROUND.
"""
from math import cos, pi, radians, sin, sqrt
from art import brick, edges, glass, lit, metal, warm, window

GROUND = 18.9
F, W, E, S = -.42, -10.4, 8.1, -36.4        # wall faces
C1, C2, CE = (-10.95, -12.8), (-23.85, -25.55), -3.1     # light courts
BASE, COURT, BELT = -2.2, 5.65, 5.95
DECK, PARAPET, LOW = 18.9, 20.6, 19.7
CORNICE = 19.42

PLACE = dict(name="235 O'Farrell Street", at=[-122.408703, 37.7862578], angle=9.2,
             group="building", order=98, anchor=[-1, -17, 23],
             view=[-1, -11, 9, 19.3, 41, 126], detail=54,
             replace=[[(-9.9, -.6), (-9.9, -10), (-2.5, -10.1), (-2.5, -13.2), (-9.9, -13.1),
                       (-9.9, -22.9), (-2.5, -22.9), (-2.5, -25.9), (-9.9, -25.9),
                       (-9.9, -35.4), (7.7, -35.4), (7.7, -29.4), (6.2, -28.4),
                       (6.2, -12), (7.8, -11.2), (7.8, -9.5), (9.8, -8.9), (9.8, -.6)]])

# Upper walls counterclockwise from the northeast corner.
PLAN = [(E, F), (W, F), (W, C1[0]), (CE, C1[0]), (CE, C1[1]), (W, C1[1]),
        (W, C2[0]), (CE, C2[0]), (CE, C2[1]), (W, C2[1]), (W, S),
        (-1.85, S), (-1.85, -35.5), (2.65, -35.5), (2.65, S), (E, S),
        (E, -29.3), (6.7, -28.2), (6.7, -12.4), (E, -12.4)]
T = .85                                     # thick coping on the street sides
HIGH = [(E, F-T), (W+T, F-T), (W+T, C1[0]+T), (CE+T, C1[0]+T), (CE+T, C1[1]-T),
        (W+T, C1[1]-T), (W+T, C2[0]+T), (CE+T, C2[0]+T), (CE+T, C2[1]-T),
        (W+T, C2[1]-T), (W+T, S)]
THIN = [(W+T, S+.35), (-2.2, S+.35), (-2.2, -35.15), (3.0, -35.15), (3.0, S+.35),
        (E-.35, S+.35), (E-.35, -29.47), (6.35, -28.37), (6.35, -12.05),
        (E-.35, -12.05), (E-.35, F-T)]

BUFF = brick("c3b7a1")
SIDE = brick("b9ae9b")
PLAIN = "aaa396"
STONE = "cbbda2"
WHITE = "eee9dd"
SHADE = "c9c3b6"
WOOD = "7d4527"
DARK = metal("302e2d")
FASCIA = "21302b"
PANE, ROOM = glass("44545d"), window("6b7471")
AMBER = warm("d9a94f")
ROOF = "c4c5c4"

# Survey sill heights. Four hotel floors.
SILLS = (6.3, 9.3, 12.65, 15.95)
NARROW = (6.8, 10.0, 13.3, 16.6)
BAYS = (-4.1, 1.5)
FRONT_LIT = {(0, "e"), (1, "c"), (2, "w"), (3, "e")}
BAY_LIT = {(0, 0, 1), (1, 2, 1), (1, 3, 0), (0, 3, 2)}      # bay, floor, sash
WEST = [(-3.0, 1.3, 0), (-6.3, 1.15, 0), (-8.45, 1.35, 0), (-15.8, 1.5, 0),
        (-18.3, .9, 1), (-21.15, 1.4, 0), (-28.7, 1.6, 0), (-31.5, .9, 1),
        (-33.9, 1.6, 0)]
WEST_LIT = {(0, 1), (0, 6), (1, 3), (2, 8), (2, 2), (3, 5), (1, 7)}


def sash(m, w, s, z, width, high, on, sill=True):
    if m.detail:
        w.panel(s, z-.05, width+.16, high+.1, WHITE, .04)
    w.panel(s, z, width, high, ROOM if on else PANE, .08)
    if m.detail:
        w.panel(s, z+high*.5, width, .09, WHITE, .11)
        if sill:
            w.box(s, z-.2, width+.4, .22, .15, STONE, .1)


def arc(x, r, a, b, n):
    """Bay points from west to east, or reversed. Angles start at straight out."""
    y = F+.62-1.94
    return [(x+r*sin(radians(a+(b-a)*i/n)), y+r*cos(radians(a+(b-a)*i/n)))
            for i in range(n+1)]


def strip(m, x, r, z, top, a, b, n, tint):
    pts = arc(x, r, b, a, n)                # east to west faces the street
    for p, q in zip(pts, pts[1:]):
        m.quad((*p, z), (*q, z), (*q, top), (*p, top), tint)


def ledge(m, x, r, z, top, tint, half=47):
    ring = arc(x, r, half, -half, 8 if m.detail else 5)
    m.prism(ring, z, top, tint, bottom=m.detail)


def bay(m, k, x):
    n = 6 if m.detail else 3
    zones = ((5.95, 8.1), (9.35, 11.3), (12.7, 14.6), (16.0, 17.95))
    for f, (z, top) in enumerate(zones):
        # One surface alternates between cream frames and three curved sashes.
        for a, b, part in ((-47, -42, None), (-42, -26, 0), (-26, -20, None),
                           (-20, 20, 1), (20, 26, None), (26, 42, 2), (42, 47, None)):
            tint = WHITE if part is None else ROOM if (k, f, part) in BAY_LIT else PANE
            strip(m, x, 1.94, z, top, a, b, (4 if m.detail else 2) if part == 1 else 1, tint)
            if m.detail and part is not None:
                strip(m, x, 1.97, z+.98, z+1.07, a, b, 4 if part == 1 else 1, WHITE)
        end = zones[f+1][0] if f < 3 else CORNICE-.4
        strip(m, x, 1.99, top, end, -47, 47, n, WHITE)
        ledge(m, x, 2.1, top, top+.14, WHITE)
        if f < 3:
            ledge(m, x, 2.13, end-.18, end, WHITE)
            if m.detail:
                strip(m, x, 2.03, top+.32, end-.35, -40, 40, 6, SHADE)
                # Plain relief stands in for the plaster garlands.
                strip(m, x, 2.09, top+.6, end-.6, -26, 26, 4, WHITE)
                strip(m, x, 2.14, top+.42, end-.42, -7, 7, 2, SHADE)


def front(m):
    w = m.wall((E, F), (W, F))
    for f, z in enumerate(SILLS):
        for name, x, width, sill, high in (("w", -8.0, 1.5, z, 1.95),
                                            ("c", -1.3, .85, NARROW[f], 1.5),
                                            ("e", 5.3, 1.5, z, 1.95)):
            sash(m, w, E-x, sill, width, high, (f, name) in FRONT_LIT)
    for k, x in enumerate(BAYS):
        bay(m, k, x)


def west(m):
    w = m.wall((W, F), (W, S))
    for f in range(4):
        for i, (y, width, small) in enumerate(WEST):
            z = NARROW[f] if small else SILLS[f]
            on = (f, i) in WEST_LIT
            sash(m, w, F-y, z, width, 1.35 if small else 1.95, on)


def quiet_walls(m):
    """Court, east and rear openings. Their spacing is estimated."""
    if not m.detail:
        return
    for a, b, spots, floors in (
            (PLAN[2], PLAN[3], (1.7, 4.8), SILLS), (PLAN[4], PLAN[5], (2.5, 5.6), SILLS),
            (PLAN[6], PLAN[7], (1.7, 4.8), SILLS), (PLAN[8], PLAN[9], (2.5, 5.6), SILLS),
            (PLAN[17], PLAN[18], (2.2, 5.4, 8.6, 11.8, 14.4), SILLS),
            (PLAN[14], PLAN[15], (1.4, 4.0), SILLS[3:])):
        w = m.wall(a, b)
        for f, z in enumerate(floors):
            for i, s in enumerate(spots):
                w.panel(s, z, 1.0, 1.6, ROOM if (f*3+i*5) % 11 == 4 else PANE, .05)


def cornice(m):
    x, y = W-1.3, .75
    end = -11.75
    # Crown wraps the corner and stops at the first light court.
    crown = [(8.2, F), (8.2, y), (x, y), (x, end), (W, end), (W, F)]
    m.prism(crown, CORNICE, 19.72, WHITE, cap="aaa89f", bottom=True)
    bed = [(E, F), (E, F+.42), (W-.42, F+.42), (W-.42, C1[0]), (W, C1[0]), (W, F)]
    m.prism(bed, 18.72, CORNICE, WHITE, cap=False, bottom=True)
    # A small plain crown continues over the two southern wings.
    for a, b in ((C1[1], C2[0]), (C2[1], S)):
        m.box(W-.28, (a+b)/2, 19.4, .56, a-b, .3, SHADE, top="aaa89f")
    if m.detail:
        w = m.wall((E, F), (W, F))
        v = m.wall((W, F), (W, C1[0]))
        for wall in (w, v):
            n = round(wall.length/.31)
            for i in range(n):
                wall.box((i+.5)*wall.length/n, 18.78, .16, .12, .2, SHADE, .47)
            n = round(wall.length/.93)
            for i in range(n):
                wall.box((i+.5)*wall.length/n, 19.16, .3, .58, .26, WHITE, .72)
    # Oversized scroll brackets, paired beside the outer windows.
    north = [7.75, 7.15, 3.75, 3.2, -.3, -2.3, -5.8, -6.4, -9.65, -10.2]
    for p in north:
        bracket(m, m.wall((E, F), (W, F)), E-p)
    for y in (-.75, -1.3, -4.6, -7.4, -9.9, -10.5):
        bracket(m, m.wall((W, F), (W, C1[0])), F-y)


def bracket(m, w, s):
    h = .15
    line = [(0, 17.3), (.3, 17.4), (.42, 18.2), (.95, 18.95), (.95, CORNICE), (0, CORNICE)]
    if not m.detail:
        line = [(0, 17.35), (.35, 17.6), (.95, 19.0), (.95, CORNICE), (0, CORNICE)]
    for (o, z), (q, t) in zip(line[:-2], line[1:-1]):
        m.quad(w.pt(s-h, z, o), w.pt(s+h, z, o), w.pt(s+h, t, q), w.pt(s-h, t, q), WHITE)
    for i in range(1, len(line)-1):
        a, b, c = line[0], line[i], line[i+1]
        for side in (-1, 1):
            tri = [w.pt(s+side*h, z, o) for o, z in (a, b, c)]
            m.tri(*(tri if side > 0 else tri[::-1]), WHITE)
    if m.detail:
        for z, o in ((17.42, .36), (18.75, .98)):
            w.box(s, z, .36, .2, .2, WHITE, o)


def belt(m):
    """Deep shelf above the street floor. It swells around both bays."""
    def path(out):
        line = [(E, F+out)]
        for x in reversed(BAYS):
            line += arc(x, 1.94+out, 47, -47, 8 if m.detail else 5)
        return line+[(W-out, F+out), (W-out, S)]
    outer = path(.42)
    m.prism(outer+[(W, S), (W, F), (E, F)], 5.72, BELT, STONE, cap="aaa38f", bottom=True)
    if m.detail:
        lower = path(.24)
        m.prism(lower+[(W, S), (W, F), (E, F)], 5.3, 5.72, "9c8d72", cap=False, bottom=True)


def street(m):
    w = m.wall((E, F), (W, F))
    dark = glass("333b3e")
    # Openings run west to east: pub window, two pub doors, hotel door, side window.
    for a, b, kind in ((-9.75, -5.55, "shop"), (-4.65, -2.75, "door"), (-1.85, -.3, "door"),
                       (.55, 4.4, "hotel"), (5.15, 7.45, "side")):
        s, width = E-(a+b)/2, b-a
        w.panel(s, .0, width, 3.42, WOOD, .04)
        n = 4 if kind == "shop" else 2
        for i in range(n):
            t = s-width/2+width*(i+.5)/n
            wide = width/n-.16
            if kind in ("shop", "side", "door"):
                w.panel(t, 2.58, wide, .72, AMBER, .08)
                if m.detail:
                    w.panel(t, 2.58, .05, .72, FASCIA, .11)
                    w.panel(t, 2.9, wide, .04, FASCIA, .11)
            if kind in ("shop", "side"):
                w.panel(t, 1.2, wide, .95, ROOM if i in (1, 2) else dark, .08)
            else:
                w.panel(t, .12, wide, 2.0 if kind == "door" else 2.4, dark, .08)
            if m.detail:
                if kind in ("shop", "side"):
                    w.panel(t, .45, wide-.15, .5, "643620", .07)
                w.panel(t, 2.28, wide-.12, .2, "935635", .08)
    w.box(9.25, BASE, 18.5, .3, .3-BASE, STONE, .13)
    for x in (7.8, 4.77, .12, -2.3, -5.1, -10.1):
        w.box(E-x, .3, .58, .22, 3.12, STONE, .1)
        if m.detail:
            w.box(E-x, 3.2, .7, .32, .22, STONE, .12)
    # Blank dark fascia over the pub.
    w.box(9.25, 3.42, 18.5, .3, .16, STONE, .13)
    w.panel(E+5.25, 3.68, 9.7, .82, FASCIA, .07)
    w.box(9.25, 4.6, 18.5, .22, .14, WHITE, .1)
    if m.detail:
        w.panel(E+5.25, 3.68, 9.7, .05, "b98c42", .1)
        w.panel(E+5.25, 4.45, 9.7, .05, "b98c42", .1)
        for x in (-2.3, -5.1):
            w.box(E-x, 1.85, .2, .2, .42, lit("ffd092"), .3)
            w.box(E-x, 2.27, .28, .28, .1, DARK, .3)
            w.panel(E-x, .85, .42, .65, SHADE, .24)
    for x in (-7.6, -3.7, -1.1):
        m.light(x, F+1.0, 2.3, 3.0, "ffb867")

    # Hotel canopy with blank edges.
    m.box(2.45, F+1.57, 3.0, 4.3, 3.14, .35, DARK)
    if m.detail:
        for x in (.6, 4.3):
            m.beam((x, 2.2, 3.35), (x, F, 4.9), .035, DARK, 4)
        for x in (1.3, 2.45, 3.6):
            m.box(x, 1.2, 2.96, .22, .22, .05, lit("ffe2b2"))
    m.light(2.45, 1.2, 2.7, 3.4, "ffd6a0")

    # Cyril Magnin side, stucco with regular piers. Openings are estimated.
    v = m.wall((W, F), (W, S))
    v.box(v.length/2, 2.55, v.length, .16, .18, STONE, .07)
    piers = (-.75, -3.5, -5.9, -13.5, -18.5, -23.4, -26.3, -31.2, -36.0)
    for y in piers:
        v.box(F-y, BASE, .55, .2, 3.45-BASE, STONE, .09)
    v.panel(1.72, .1, 2.0, 2.4, WOOD, .04)
    for t in (1.22, 2.22):
        v.panel(t, 1.2, .82, .95, ROOM if t < 2 else dark, .08)
        v.panel(t, 2.75, .82, .6, AMBER, .08)
    for y, width, z, high, tint in ((-9.8, 1.2, -.7, 2.4, "5b5853"), (-16, 2.6, .4, 1.6, dark),
                                    (-21, 2.6, .4, 1.6, dark), (-28.7, 1.3, -1.1, 2.5, "5b5853"),
                                    (-33.6, 2.4, .2, 1.7, dark)):
        v.panel(F-y, z, width, high, tint, .06)
    if m.detail:
        for y in piers[1::2]:
            v.box(F-y, 1.75, .18, .2, .38, lit("ffd092"), .28)


def signs(m):
    """Blank double-sided panels. Lettering and artwork are left out."""
    m.box(-9.54, F+1.0, 7.75, .42, 1.55, 6.3, FASCIA)
    m.box(-9.54, F+1.3, 13.75, .5, 2.2, .3, DARK)
    for z in (8.3, 12.6):
        m.beam((-9.54, F, z), (-9.54, F+.3, z), .06, DARK, 4)
    # Pub sign and small clock hang diagonally from the corner.
    a, k = 3*pi/4, sqrt(.5)
    def at(d, z):
        return (W-d*k, F+d*k, z)
    m.box(*at(1.05, 4.25), 1.65, .13, .68, "d9bd85", a)
    if m.detail:
        m.beam(at(0, 5.05), at(1.9, 5.05), .035, DARK, 4)
        for d in (.5, 1.05, 1.6):
            m.beam(at(d, 4.9), at(d, 5.05), .025, DARK, 4)
    # The dial faces up and down O'Farrell. Hour marks are omitted.
    c = at(1.05, 3.83)
    n = 16 if m.detail else 10
    for side in (-1, 1):
        def rim(i, r=.36):
            t = 2*pi*i/n
            return (c[0]-side*r*cos(t)*k+side*.11*k, c[1]+side*r*cos(t)*k+side*.11*k, c[2]+r*sin(t))
        mid = (c[0]+side*.11*k, c[1]+side*.11*k, c[2])
        for i in range(n):
            m.tri(mid, rim(i+1), rim(i), warm("f4e6bd"))
            m.beam(rim(i), rim(i+1), .05, DARK, 4)
            m.quad(rim(i), rim(i+1), *[(p[0]-side*.11*k, p[1]-side*.11*k, p[2])
                                       for p in (rim(i+1), rim(i))], DARK)


def rooftop(m):
    gray, steel = "b7b4ac", metal("a3a9ab")
    m.box(-2.5, -32.85, DECK, 6.0, 3.2, 22.1-DECK, gray, top="cfcfca")
    m.box(3.85, -10.1, DECK, 3.1, 3.7, 20.2-DECK, gray, top="d2d2cd")
    m.box(2.0, -34.9, DECK, 7.8, .55, 20.7-DECK, gray)
    # Four air handlers share one raised platform.
    m.box(1.75, -24.8, 19.45, 6.6, 3.8, .16, "8c8f8e")
    for x in (-.4, 3.0):
        for y in (-23.6, -25.95):
            m.box(x, y, 19.61, 2.05, 1.15, 1.6, steel, top="8f9698")
            if m.detail:
                for dx in (-.5, .5):
                    m.column(x+dx, y, 21.2, .36, .05, "565d60", 10)
    m.column(3.0, -21.9, DECK, .3, 2.1, steel, 8)
    small = ((-2.7, -5.2, .7, .9), (-3.0, -17.5, .8, .85), (-1.8, -19.1, .7, 1.0),
             (-4.4, -29.8, .8, .8), (-5.5, -18.3, 1.3, .5))
    for x, y, d, h in small:
        m.box(x, y, DECK, d, d, h, steel)
    if m.detail:
        for x in (-1.3, 1.2, 4.8):
            for y in (-23.2, -26.4):
                m.box(x, y, DECK, .14, .14, .55, DARK)
        w = m.wall((.5, -31.25), (-5.5, -31.25))
        w.panel(1.4, DECK+.05, .95, 2.05, "6d6e6b", .03)
        m.rail([(.9, -21.9, DECK+.25), (.9, -15.0, DECK+.25), (3.85, -15.0, DECK+.25),
                (3.85, -12.0, DECK+.25)], .11, steel, 5)


def shell(m):
    # The street storey fills both western courts.
    low = PLAN[:2]+PLAN[10:]
    m.sides(low, BASE, low, COURT, PLAIN)
    for a, b in (C1, C2):
        m.quad((W, b, COURT), (CE, b, COURT), (CE, a, COURT), (W, a, COURT), "9d9f9e")
    m.quad((-1.85, S, COURT), (2.65, S, COURT), (2.65, -35.5, COURT), (-1.85, -35.5, COURT),
           "9d9f9e")
    for i, (a, b) in enumerate(edges(PLAN)):
        tint = BUFF if i in (0, 1) else SIDE if i in (5, 9) else PLAIN
        top = PARAPET if i < 10 else LOW
        m.quad((*a, COURT), (*b, COURT), (*b, top), (*a, top), tint)
    path = PLAN[:11]
    coping = path+HIGH[::-1]
    m.cap(coping, PARAPET, "d5d0c4")
    for a, b in zip(HIGH, HIGH[1:]):
        m.quad((*b, DECK), (*a, DECK), (*a, PARAPET), (*b, PARAPET), "bcb8ae")
    m.quad((W, S, LOW), (W+T, S, LOW), (W+T, S, PARAPET), (W, S, PARAPET), PLAIN)
    m.quad((E, F-T, LOW), (E, F, LOW), (E, F, PARAPET), (E, F-T, PARAPET), PLAIN)
    rest = [(W+T, S)]+PLAN[11:]+[(E, F-T)]
    m.cap(rest+THIN[::-1], LOW, "d5d0c4")
    for a, b in zip(THIN, THIN[1:]):
        m.quad((*b, DECK), (*a, DECK), (*a, LOW), (*b, LOW), "bcb8ae")
    m.cap(HIGH[:]+THIN, DECK, ROOF)
    # Low roof along the east lot line, and the surveyed side strip by the street.
    m.box(7.4, -20.3, BASE, 1.4, 15.8, 3.8-BASE, PLAIN, top="8f918f")
    m.box(9.15, -8.45, BASE, 2.1, 1.5, 3.8-BASE, PLAIN, top="8f918f")
    m.box(9.15, -4.25, BASE, 2.1, 6.9, 10.9-BASE, "bab7af", top=ROOF)
    m.box(9.15, -1.05, 10.9, 2.1, .5, 1.0, "bab7af")
    w = m.wall((10.2, -.8), (E, -.8))
    w.panel(1.05, .05, 1.5, 2.8, glass("353c40"), .06)
    w.box(1.05, 3.4, 2.1, .2, .25, STONE, .08)


def build(m):
    shell(m)
    belt(m)
    street(m)
    front(m)
    west(m)
    quiet_walls(m)
    cornice(m)
    signs(m)
    rooftop(m)
