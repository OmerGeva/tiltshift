"""Taj Lands End, the L-shaped hotel tower at Bandstand, Bandra West, Mumbai.

Local frame: -Y faces the Bandstand entrance side (west), +X runs south.
"""
from math import cos, pi, sin

from art import ashlar, curtain, glass, metal, rectangle, warm, washed


# Squared-up outlines from the two cited Open Buildings records.
TOWER = [(-15.6, -28), (40.5, -28), (40.5, -5.3), (3.1, -5.3), (3.1, -1.6),
         (-6.6, -1.6), (-6.6, 38.8), (-30.6, 38.8), (-30.6, -12.1), (-15.6, -12.1)]
ANNEX = [40.5, -28, 63.8, -5.3]
# The podium is not in the dataset. Its reach is estimated.
PODIUM = [(-36, -38), (54, -38), (54, -27.5), (40, -27.5), (40, -8), (-36, -8)]
TERRACE = [(-7.5, -6.5), (40.2, -6.5), (40.2, 4.6), (3.4, 4.6), (3.4, 38), (-7.5, 38)]

PLACE = dict(name="Taj Lands End", at=[72.8198, 19.0437], group="attraction",
             angle=-102.75, view=[6, -10, 27, 18.2, 57, 126], detail=110,
             replace=[TOWER, PODIUM, ANNEX],
             lot=dict(ground=[(-40, -42.5), (4, -42.5), (4, -59), (30, -59), (30, -42.5),
                              (58, -42.5), (58, -29), (65, -29), (65, -4), (41.5, -4),
                              (41.5, 8.5), (7.3, 8.5), (7.3, 40.8), (-32, 40.8), (-32, -4), (-40, -4)],
                      surface="plaza"))

WHITE = ashlar("ebe8e1")
STONE = ashlar("9a8475")
TAUPE = ashlar("786c66")
RIB = ashlar("5f5550")
RED = ashlar("94695b")
RED_TOP = ashlar("a57a69")
TAN = ashlar("b3957a")
CREAM = ashlar("dccfae")
ROOF = "8c8881"
DECK = "8d7f74"
GLASS = glass("2c333b")
SMOKE = glass("3a3f45")
FRAME = metal("77706a")
YELLOW = "e0b233"
ROOMS = [warm("8a7a62"), warm("7d725f"), warm("94826a")]

BASE, STOREY, FLOORS = 12., 3.25, 11
SKY = BASE + STOREY*FLOORS      # foot of the double-height bays, 47.75
ATTIC, CORNICE, TOP = 55., 58.2, 59.8


def grow(ring, d):
    """Offset a counterclockwise ring of right angles outward by d metres."""
    out = []
    for i, (x, y) in enumerate(ring):
        (px, py), (nx, ny) = ring[i-1], ring[(i+1) % len(ring)]
        ox = oy = 0
        for ax, ay, bx, by in ((px, py, x, y), (x, y, nx, ny)):
            if abs(bx-ax) > abs(by-ay):
                oy = -d if bx > ax else d
            else:
                ox = d if by > ay else -d
        out.append((x+ox, y+oy))
    return out


def occupied(seed, bay, floor, room):
    n = (seed*7919 + bay*104729 + floor*1299709 + room*15485863) ^ (bay*floor*31337)
    return (n >> 3) % 100 < 15


def bays(m, face, start, end, n, seed, first=0):
    """White spandrels between stone piers, with a pair of rooms to each bay."""
    pitch = (end-start)/n
    z0 = BASE + first*STOREY
    face.panel((start+end)/2, z0, end-start, SKY-z0, GLASS, .05)
    for i in range(n):
        s = start + pitch*(i+.5)
        w = pitch-1.15
        for f in range(first, FLOORS):
            z = BASE + f*STOREY
            if m.detail:
                face.box(s, z, w, .42, 1.62, WHITE, .1)
            else:
                face.panel(s, z, w, 1.62, WHITE, .3)
            for r in (0, 1):
                if occupied(seed, i, f, r):
                    face.panel(s+(r-.5)*w/2, z+1.66, w/2-.35, 1.5,
                               ROOMS[(i+f+r) % 3], .1)
        if m.detail:
            face.box(s, z0, .16, .1, SKY-z0, FRAME, .1)
    for i in range(n+1):
        s = start + pitch*i
        if m.detail:
            face.box(s, z0, 1.15, .7, SKY-z0, STONE, .1)
        else:
            face.panel(s, z0, 1.15, SKY-z0, STONE, .4)


def big_bays(m, face, start, end, n, seed):
    """The projecting double-height bays under the attic."""
    pitch = (end-start)/n
    face.panel((start+end)/2, SKY, end-start, ATTIC-SKY, SMOKE, .05)
    face.panel((start+end)/2, SKY, end-start, 1.35, WHITE, .16)
    face.panel((start+end)/2, ATTIC-.5, end-start, .5, WHITE, .16)
    for i in range(n+1):
        s = start+pitch*i
        if m.detail:
            face.box(s, SKY-.35, 1.2, .9, ATTIC-SKY+.35, STONE, .1)
        else:
            face.panel(s, SKY-.35, 1.2, ATTIC-SKY+.35, STONE, .5)
    for i in range(n):
        s = start+pitch*(i+.5)
        w = pitch-1.2
        if (i*5+seed*3) % 7 == 1:
            face.panel(s+w/4, SKY+1.45, w/2-.3, 2.5, ROOMS[i % 3], .1)
        if m.detail:
            for k in (-1, 0, 1):
                face.panel(s+k*w/4, SKY+1.35, .13, ATTIC-SKY-1.85, FRAME, .13)
            for z in (SKY+2.9, SKY+4.6):
                face.panel(s, z, w, .13, FRAME, .14)


def tower(m):
    body = grow(TOWER, -.8)
    m.prism(body, 0, SKY, TAUPE, cap=False)
    m.prism(TOWER, SKY, ATTIC, STONE, cap=ROOF, bottom=True)
    # The south-east corner stops one storey lower.
    upper = TOWER[:2] + [(40.5, -13.2), (31.6, -13.2), (31.6, -5.3)] + TOWER[3:]
    m.prism(grow(upper, -.25), ATTIC, CORNICE, SMOKE, cap=False)
    rim, inner = grow(upper, .55), grow(upper, -.35)
    m.prism(rim, CORNICE, TOP, WHITE, cap=False, bottom=True)
    m.cap(rim, TOP, WHITE, [inner])
    m.sides(inner[::-1], TOP-1, inner[::-1], TOP, WHITE)
    m.cap(inner, TOP-1, ROOF)
    if m.detail:
        for face in m.walls(grow(upper, -.25)):
            if face.length > 20:
                n = round(face.length/2)
                face.row(n-1, ATTIC, CORNICE-ATTIC, .14, FRAME, face.length/n/2, .05)

    low, high = m.walls(body), m.walls(TOWER)
    # Seven bays to the sea, six to the north, then the two garden faces.
    bays(m, low[0], 2.2, low[0].length-.6, 7, 1)
    big_bays(m, high[0], 3., high[0].length-.6, 7, 1)
    bays(m, low[7], 1.6, low[7].length-2.2, 6, 2, first=-2)
    big_bays(m, high[7], 2.4, high[7].length-3., 6, 2)
    garden = low[2]
    bays(m, garden, .6, 7.4, 1, 3)
    garden.panel(9, BASE, 2.3, SKY-BASE, SMOKE, .05)
    bays(m, garden, 10.6, 34.4, 3, 4)
    big_bays(m, high[2], .6, 34.8, 4, 4)
    bays(m, low[5], 3, low[5].length-2.4, 5, 5)
    big_bays(m, high[5], 3, high[5].length-3.2, 5, 5)
    for face in (low[2], low[5]):
        face.panel(face.length/2, 7, face.length-1, BASE-7, WHITE, .16)
    for j in (3, 4):
        low[j].panel(low[j].length/2, 7, low[j].length-.1, SKY-7, GLASS, .05)
        high[j].panel(high[j].length/2, SKY+1.3, high[j].length-.1, ATTIC-SKY-1.8, SMOKE, .05)
    # Smoked recess each side of the corner stair.
    for j in (8, 9):
        low[j].panel(low[j].length/2, BASE-1, low[j].length-.2, SKY-BASE+1, GLASS, .05)
        high[j].panel(high[j].length/2, SKY, high[j].length-.2, ATTIC-SKY, GLASS, .05)

    # South end: ribbed stone and a twin white mullion, glazed at the top.
    end, cap = low[1], high[1]
    cap.panel(cap.length/2, SKY+1.35, cap.length-.3, ATTIC-SKY-1.85, SMOKE, .05)
    cap.panel(cap.length/2, SKY, cap.length, 1.35, WHITE, .12)
    for s in (2.6, 5, 7.4, 15.2, 17.4, 19.4):
        end.panel(s, BASE, .55, SKY-BASE, RIB, .08)
    for s in (10.4, 12.5):
        cap.box(s, 11, 1.1, 1.5, TOP+.6-11, WHITE, .2)
    cap.panel(11.45, 11, 1., TOP-11, GLASS, .3)

    # East end: two blank slabs, the southern one taller.
    m.box(-12.6, 38.1, 0, 12.6, 3, 63, TAUPE, top=ROOF)
    m.box(-13, 32.2, TOP-1, 10, 9, 3.4, TAN, top=ROOF)
    m.box(-24.9, 38.2, 0, 12.4, 2, 60.9, TAUPE, top=ROOF)


def stair(m):
    """Faceted white stair standing in the notch at the outer corner."""
    d = -.7071
    cx, cy = -23.1, -20.1
    m.box(cx+d*-1.2, cy+d*-1.2, 0, 9.6, 9, 64.4, STONE, angle=-pi/4, top=ROOF)
    x, y = cx+d*4.2, cy+d*4.2
    phase = pi/8
    m.column(x, y, 9, 2.75, CORNICE-9, GLASS, 8, cap=False, phase=phase)
    m.column(x, y, 11, 4., 1.8, WHITE, 8, phase=phase)
    m.column(x, y, 12.8, 3.6, 1.6, WHITE, 8, upper=3, phase=phase)
    for i in range(14):
        z = 14.2 + i*3.18
        m.column(x, y, z, 3., 1.45, WHITE, 8, cap=WHITE if m.detail else False, phase=phase)
        if i % 3 != 1:
            # One lamp on the landing, seen through the outer facet.
            u, v = x+d*2.62, y+d*2.62
            m.quad((u-.42, v+.42, z+1.75), (u+.42, v-.42, z+1.75),
                   (u+.42, v-.42, z+2.75), (u-.42, v+.42, z+2.75), warm("8f7d5c"))
    m.column(x, y, 58.7, 3., 8.3, WHITE, 8, phase=phase)


def roofscape(m):
    m.box(-5.5, -11.5, TOP-1, 11, 9, 5.2, TAUPE)
    m.box(-5, -11, 63.6, 17, 11.5, 4, STONE, top=ROOF)
    m.box(13, -17, TOP-1, 21, 9, 4.4, TAN, top=ROOF)
    m.box(29, -8.6, TOP-1, 5, 6, 3.7, STONE, top=ROOF)
    m.box(-18, 18, TOP-1, 9, 12, 2.6, "a09a92", top=ROOF)
    m.box(36, -9.2, ATTIC, 6.5, 5.5, 1.7, "8b9184", top=ROOF)
    # Open steel sign frame with no lettering.
    a, b = (-9.5, -7.2), (0, -7.2)
    for t in (0, 1/3, 2/3, 1):
        x = a[0]+(b[0]-a[0])*t
        m.beam((x, a[1], 67.5), (x, a[1], 72.2), .13, FRAME, 4)
        if m.detail:
            m.beam((x, a[1]-3, 67.5), (x, a[1], 71), .1, FRAME, 4)
    for z in (69, 72.2):
        m.beam((*a, z), (*b, z), .13, FRAME, 4)
    m.beam((-4.75, -7.2, 67.5), (-4.75, -7.2, 75), .17, FRAME, 4)
    if m.detail:
        for x, y in ((20, -24), (34, -20), (-22, 6), (-14, 28), (-24, 28)):
            m.box(x, y, TOP-1, 2.6, 2, 1.5, "aaa69e")
        for x in (6, 11, 16, 21):
            m.box(x, -17, TOP+3.4, 2.4, 2.4, .8, FRAME)


def podium(m):
    m.prism(PODIUM, 0, 6.6, RED, cap=False)
    m.prism(grow(PODIUM, .8), 5.9, 6.9, RED, cap=False, roof=grow(PODIUM, 3), bottom=True)
    m.prism(grow(PODIUM, 3), 6.9, 8.3, RED_TOP, cap=DECK)
    m.prism(grow(PODIUM, -.6), 8.3, 10.3, GLASS, cap=False)
    m.prism(grow(PODIUM, 1.4), 10.2, 11.8, RED_TOP, cap=DECK, bottom=True)
    front = m.walls(PODIUM)[0]
    side = m.walls(PODIUM)[5]
    # Five pale screens over the windows at the north corner.
    for i in range(5):
        s = 3.6+i*3.4
        front.panel(s, 3.5, 2.7, 2.2, CREAM, .1)
        front.panel(s, .7, 2.3, 2.3, GLASS, .1)
        if m.detail:
            for k in range(1, 4):
                front.panel(s-1.35+k*.675, 3.6, .09, 2, STONE, .14)
                front.panel(s, 3.5+k*.55, 2.6, .09, STONE, .15)
    for s, w in ((29, 13), (72, 26)):
        front.panel(s, .8, w, 4.6, GLASS, .1)
        if m.detail:
            for k in range(1, int(w//2.6)):
                front.panel(s-w/2+k*2.6, .8, .16, 4.6, FRAME, .14)
    for s in (36, 37.6, 58.4, 21.4, 85.6):
        front.box(s, 0, 1.3, 1, 5.9, RED_TOP, .4)
    side.panel(14, 1, 20, 4, GLASS, .1)
    upper = m.walls(grow(PODIUM, -.6))[0]
    for i in range(22):
        s = 2+i*4.
        if m.detail:
            upper.box(s, 8.3, .7, .5, 2, RED_TOP, .1)
        if i in (2, 3, 5, 9, 14, 15, 19):
            upper.panel(s+2, 8.5, 2.8, 1.5, ROOMS[i % 3], .06)

    if m.detail:
        # Raised kerb and planters along the open deck.
        lip = m.walls(grow(PODIUM, 1.4))[0]
        lip.box(lip.length/2, 11.8, lip.length, .5, .5, RED_TOP, -.3)
        for i in range(9):
            lip.box(8+i*9.4, 11.8, 5.2, 1.1, .75, "6f8458", -1.4)

    # Entrance: recessed doors under a deep porte-cochere.
    front.panel(47.6+6.2-1, .3, 8, 4.4, curtain("8a7050"), .12)
    m.box(17, -49.4, 6.1, 23, 17, 2.4, RED_TOP, top=DECK)
    m.box(17, -49.4, 6.02, 9, 7, .06, warm("a98a55"))
    for x in (8, 26):
        for y in (-55.6, -47):
            m.column(x, y, 0, .75, 6.1, RED, 8, cap=False)
            if m.detail:
                m.box(x, y, 5.3, 2, 2, .8, RED_TOP)
                m.box(x, y, 0, 2, 2, .9, RED)
    for x in (11, 17, 23):
        m.light(x, -50, .6, 5.2, "ffc880")


def annex(m):
    w, s, e, n = ANNEX
    cx, cy = (w+e)/2, (s+n)/2
    m.box(cx, cy, 0, e-w, n-s, 16, TAN, top=ROOF)
    m.box(e-3.2, cy+4, 16, 6, 9, 1.5, TAN, top=ROOF)
    ring = rectangle(cx, cy, e-w, n-s)
    walls = m.walls(ring)
    walls[0].panel(10.5, 12.4, 18, 1.7, GLASS, .08)
    walls[0].panel(11.6, 14.5, 23.2, .7, RED_TOP, .08)
    for z in (4, 8, 12):
        for k in range(3):
            walls[1].panel(8+k*2, z, 1.1, 1.2, ROOMS[k] if (z+k) % 7 == 0 else GLASS, .08)
    if m.detail:
        for face in walls:
            face.box(face.length/2, 16, face.length, .4, .7, "72877a", -.25)


def garden(m):
    """Low restaurant terrace inside the L, with its yellow awnings."""
    m.prism(TERRACE, 0, 7.1, RED, cap=DECK)
    for j, face in enumerate(m.walls(TERRACE)):
        if j not in (1, 2, 3, 4):
            continue
        face.box(face.length/2, 7.1, face.length, .25, 1, WHITE, -.2)
        if j in (2, 3):
            s0, s1 = 2, face.length-(3.6 if j == 2 else 2)
            if j == 3:
                s0 = 4
            face.panel((s0+s1)/2, .6, s1-s0, 3.7, GLASS, .08)
            m.quad(face.pt(s0, 4.6, 3), face.pt(s1, 4.6, 3), face.pt(s1, 6.3, .1), face.pt(s0, 6.3, .1), YELLOW)
            m.quad(face.pt(s0, 6.25, .1), face.pt(s1, 6.25, .1), face.pt(s1, 4.55, 3), face.pt(s0, 4.55, 3), YELLOW)
            m.light(*face.xy((s0+s1)/2, 3), 3, 9, "ffc880")
            for k in range(4):
                if k % 3 != 1:
                    face.panel(s0+(s1-s0)*(k+.5)/4, .8, 2.6, 2.6, ROOMS[k % 3], .12)


def build(m):
    tower(m)
    stair(m)
    roofscape(m)
    podium(m)
    annex(m)
    garden(m)
