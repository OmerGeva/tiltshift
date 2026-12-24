"""685 Third Avenue. Grey brick tower with a terraced glass wing to the south.

Local -X faces Third Avenue, +Y faces East 44th Street, -Y faces East 43rd.
"""
from math import cos, sin, tau
from art import brass, brick, glass, leaf, metal, pavers, warm, window

PLACE = dict(name="685 Third Avenue", at=[-73.97335879, 40.75159039], angle=-29,
             group="tower", view=[0, -3, 56, 18, 50, 52], detail=70,
             anchor=[-3, 15, 123], replace=[[0, -1.5, 8, 8]],
             area=[(-20.2, -29.5), (26.3, -29.5), (26.3, 29.5), (-20.2, 29.5)])

STONE = brick("9a938c")
JOINT = "5f5b59"
COPING = metal("aeb2b0")
DARK = glass("425866")
PANES = [glass(c) for c in ("4a6272", "668096", "3a4d5b")]
ROOMS = [warm("7f7360"), window("7f8a88"), warm("6f6c64")]
VENT = "22272c"
SKIN = glass("7890a0")
VISION = [glass(c) for c in ("536a7a", "5f7889")]
LINE = metal("a3b2ba")
ROOF = "c6c6c0"
TERRACE = "77777a"
TAN = "b3a48e"
STEEL = metal("979d9f")

BASE, FLOOR = 6.6, 3.32          # storefront, then 30 office floors
W, E, S, N, MID = -20.2, 13.85, -29.5, 29.6, .75
SPLIT, FAR = 9.8, 18.8           # change of terrace rhythm, east wall of the wing

# West and south edge of each surveyed terrace, with its roof.
STEPS = [(W, S, 35.7), (-19.45, -28.7, 42.0), (-16.7, -26.1, 48.6),
         (-13.95, -23.1, 55.4), (-11.45, -20.35, 62.3), (-8.15, -17.75, 69.0)]
# The narrower stair of roofs at the east end of the same wing.
EAST = [(S, 22.3), (-27.9, 28.4), (-24.95, 35.0), (-22.3, 42.0),
        (-19.5, 48.8), (-16.9, 55.3)]
SLAB = [(-8.15, -13.2), (13.8, -13.2), (13.8, -11.5), (FAR, -11.5), (FAR, .8), (-8.15, .8)]


def busy(*key):
    """The same scattered occupied rooms in both levels of detail."""
    a, b, c = key
    return (a*7919 + b*104729 + c*1299709 + a*b*611 + b*c*389 + (a+3)*c*c*173) % 997


def offices(m, a, b, bays, rows, seed, low=0, vents=(), blank=()):
    """Five-light windows in brick, with a dark joint between bays."""
    wall = m.wall(a, b)
    pitch = wall.length/bays
    wide = pitch-1.02
    for row in range(rows):
        z = BASE+row*FLOOR+.72
        if z < low or row in blank:
            continue
        if not m.detail:
            wall.panel(wall.length/2, z, wall.length-1.02, 1.98, DARK, .05)
        for bay in range(bays):
            s = (bay+.5)*pitch
            if (bay, row) in vents:
                wall.panel(s, z, wide, 1.98, VENT, .1)
                if m.detail:
                    for j in range(1, 4):
                        wall.panel(s, z+j*.5, wide, .07, "4a5055", .13)
                continue
            k = busy(seed, bay, row)
            if m.detail:
                wall.panel(s, z, wide, 1.98, PANES[k % 3], .05)
            if k < 105:                       # two or three lights of one room
                n = 2+k % 2
                at = s+(k % 4-1.5)*wide/5 if n == 2 else s+(k % 3-1)*wide/5
                wall.panel(at, z+.05, n*wide/5-.08, 1.86, ROOMS[k % 3], .09)
            if m.detail:
                for j in range(1, 5):
                    wall.panel(s+(j/5-.5)*wide, z, .085, 1.98, "6d6d6d", .12)
                wall.panel(s, z-.12, wide+.1, .12, "98928b", .1)
    top = BASE+rows*FLOOR
    for j in range(bays+1):
        s = min(wall.length-.255, max(.255, j*pitch))
        if not m.detail:
            wall.panel(s, max(BASE, low), .51 if j in (0, bays) else 1.02,
                       top-max(BASE, low), STONE, .1)
        if 0 < j < bays:
            wall.panel(s, max(BASE, low), .17, top-max(BASE, low), JOINT, .15)


def shops(m, a, b, bays, seed, entry=None):
    """Tall display windows, sea-green transom band and bronze piers."""
    wall = m.wall(a, b)
    pitch = wall.length/bays
    for bay in range(bays):
        s = (bay+.5)*pitch
        w = pitch-.8
        wall.panel(s, .25, w, 5.5, DARK, .06)
        if bay == entry:
            wall.panel(s, .25, w*.8, 3.3, warm("a98762"), .1)
            wall.box(s, 3.75, pitch-.5, 2.2, .28, metal("c2c5c0"), .9)
            if m.detail:
                for j in range(-2, 3):
                    wall.panel(s+j*w*.2, .25, .1, 3.3, "4b4a46", .15)
                m.light(*wall.xy(s, 1.6), 3.4, 6, "ffd3a0", False)
        else:
            if busy(seed, bay, 2) % 5 < 2:
                wall.panel(s, .35, w-.3, 2.35, warm("9b8a70"), .1)
            wall.panel(s, 2.95, w, 1.05, glass("5b9690"), .12)
            wall.panel(s, 4.1, w-.25, 1.5, glass("9db4ae"), .1)
            if m.detail:
                for j in (-1, 1):
                    wall.panel(s+j*w/6, .25, .08, 5.5, "50504d", .16)
                wall.panel(s, 5.72, w+.1, .12, COPING, .14)
    for j in range(1, bays):
        wall.box(j*pitch, 0, .34, .3, 5.9, brass("a9854c"), .12)


def curtain_wall(m, a, b, low, high, seed):
    """Flush reflective glazing, two panes to a floor, sparsely occupied."""
    wall = m.wall(a, b)
    wall.panel(wall.length/2, low, wall.length, high-low, SKIN, 0)
    cells = max(1, round(wall.length/1.93))
    pitch = wall.length/cells
    first = int((low-BASE)/FLOOR)
    for row in range(first, 27):
        z = BASE+row*FLOOR+.35
        if z < low+.1 or z+1.66 > min(high-.2, 86):
            continue
        wall.panel(wall.length/2, z, wall.length-.08, 1.66, VISION[row % 2], .035)
        cell = busy(seed, row, 5) % 5
        while cell < cells:
            k = busy(seed, cell, row)
            if k < 420:
                n = min(2+k % 2, cells-cell)
                wall.panel((cell+n/2)*pitch, z+.04, n*pitch-.1, 1.58, ROOMS[k % 3], .06)
            cell += 7+k % 6
        if m.detail:
            for h in (z, z+1.66):
                wall.panel(wall.length/2, h-.035, wall.length, .07, LINE, .08)
    if m.detail:
        for j in range(1, cells):
            wall.panel(j*pitch, low, .065, high-low, LINE, .09)
    return wall, pitch


def coping(m, a, b, z):
    wall = m.wall(a, b)
    wall.box(wall.length/2, z, wall.length, .26, .32, COPING, -.13)


def terraces(m):
    # Brick base along Third Avenue and 43rd Street.
    m.wall((W, MID), (W, S)).panel((MID-S)/2, 0, MID-S, 35.7, STONE, 0)
    m.wall((W, S), (SPLIT, S)).panel((SPLIT-W)/2, 0, SPLIT-W, 35.7, STONE, 0)
    m.wall((SPLIT, S), (FAR, S)).panel((FAR-SPLIT)/2, 0, FAR-SPLIT, 22.3, STONE, 0)
    offices(m, (W, MID), (W, S), 5, 8, 11)
    offices(m, (W, S), (SPLIT, S), 5, 8, 12)
    offices(m, (SPLIT, S), (FAR, S), 1, 4, 13)
    shops(m, (W, MID), (W, S), 5, 11)
    shops(m, (W, S), (SPLIT, S), 5, 12)
    shops(m, (SPLIT, S), (FAR, S), 1, 13)

    for i, (x, y, z) in enumerate(STEPS):
        x1, y1 = STEPS[i+1][:2] if i+1 < len(STEPS) else (x, -13.2)
        ring = [(x, MID), (x, y), (SPLIT, y), (SPLIT, y1), (x1, y1), (x1, MID)]
        if i == 5:
            ring = [(x, y), (SPLIT, y), (SPLIT, y1), (x, y1)]
        m.cap(ring, z, TAN if i == 1 else TERRACE)
        if i:
            under = STEPS[i-1][2]
            curtain_wall(m, (x, MID if i < 5 else y1), (x, y), under, z, 20+i)
            curtain_wall(m, (x, y), (SPLIT, y), under, z, 30+i)
        if i < 5:
            coping(m, (x, MID), (x, y), z)
        coping(m, (x, y), (SPLIT, y), z)
        if m.detail and 0 < i < 5:            # pale roof hatches on the ledges
            for t in (.3, .72):
                m.box(x+(SPLIT-x)*t, (y+y1)/2, z, .75, .75, .3, "deded8", bottom=False)

    for i, (y, z) in enumerate(EAST):
        y1 = EAST[i+1][0] if i < 5 else -11.5
        ring = [(SPLIT, y), (FAR, y), (FAR, y1), (SPLIT, y1)]
        if i == 5:
            ring = [(SPLIT, y), (FAR, y), (FAR, y1), (13.8, y1), (13.8, -13.2), (SPLIT, -13.2)]
        m.cap(ring, z, TERRACE)
        if i:
            curtain_wall(m, (SPLIT, y), (FAR, y), EAST[i-1][1], z, 40+i)
        coping(m, (SPLIT, y), (FAR, y), z)
        # Brick lower side, facing the raised service court.
        m.wall((FAR, y), (FAR, y1)).panel((y1-y)/2, 0, y1-y, min(z, 22.3), STONE, 0)
        if z > 22.3:
            m.wall((FAR, y), (FAR, y1)).panel((y1-y)/2, 22.3, y1-y, z-22.3, SKIN, 0)
        if m.detail:
            m.box(14.3, (y+min(y1, -14))/2, z, .75, .75, .3, "deded8", bottom=False)

    # Where the two stairs of terraces meet, the west one stands higher.
    cuts = sorted({y for _, y, _ in STEPS} | {y for y, _ in EAST} | {-13.2})
    for y, y1 in zip(cuts, cuts[1:]):
        west = max(z for _, q, z in STEPS if q <= y+.01)
        east = max(z for q, z in EAST if q <= y+.01)
        if west > east:
            m.wall((SPLIT, y), (SPLIT, y1)).panel((y1-y)/2, east, y1-y, west-east, SKIN, 0)


def slab(m):
    for i, (a, b) in enumerate(zip(SLAB, SLAB[1:]+SLAB[:1])):
        if i == 4:        # the short return beyond the tower's east wall
            wall = m.wall((FAR, .8), (E, .8))
            wall.panel(wall.length/2, 0, wall.length, 22.3, STONE, 0)
            wall.panel(wall.length/2, 22.3, wall.length, 71.4, SKIN, 0)
        else:
            low = (69, 55.3, 55.3, 22.3, 0, 55.4)[i]
            wall, pitch = curtain_wall(m, a, b, low, 93.7, 50+i)
            if i == 3:
                wall.panel(wall.length/2, 0, wall.length, 22.3, STONE, 0)
            if i == 0:
                # Blank pale screen and paired louvres high on the 43rd St face.
                wall.panel(4.5*pitch, 87.1, 7*pitch, 5.4, metal("d3dad9"), .13)
                for s in (2.5, 6.5):
                    wall.panel(s*pitch, 81.4, 3*pitch, 1.66, VENT, .13)
        if i != 4:
            coping(m, a, b, 93.7)
    m.cap(SLAB, 93.4, "aaa69a")
    # Pale plant room, ducts and the round tank within a braced frame.
    m.box(-2.2, -5.2, 93.4, 8.6, 6, 2.7, metal("cfd4d0"), top="dfe2dc", bottom=False)
    m.box(7, -4, 93.4, 9, 2.5, 1.7, metal("a28c70"), top="b39d80", bottom=False)
    m.box(4.6, -8.2, 93.4, 6, 2.6, 1.5, STEEL, top="b9bbb4", bottom=False)
    m.column(15.2, -7.9, 93.4, 2.1, 1.9, metal("b8bab4"), 14, cap="d5d5cd")
    if m.detail:
        m.box(-4.6, -9.6, 93.4, 1.8, 1.6, 1.2, "d9dcd8", bottom=False)
        for x in (3, 5, 7):
            m.box(x, -8.2, 94.9, 1.3, 1.6, .25, "596064", bottom=False)
        for p, q in [((13.2, -10.9), (18.3, -5.2)), ((18.3, -5.2), (12.4, -1.5))]:
            m.beam((*p, 96.2), (*q, 96.2), .15, "d2d4cd", 4)
            for r in (p, q):
                m.beam((*r, 93.4), (*r, 96.2), .1, "d2d4cd", 4)


def tower(m):
    top = 106.9
    ring = [(W, MID), (E, MID), (E, N), (W, N)]
    m.prism(ring, 0, top, STONE, cap=False)
    offices(m, (E, N), (W, N), 6, 30, 1,
            vents={(b, r) for b in (2, 3) for r in (14, 15)})
    offices(m, (W, N), (W, MID), 5, 30, 2,
            vents={(1, 15), (2, 15), (2, 14), (3, 14)})
    offices(m, (E, MID), (E, N), 5, 30, 3)
    offices(m, (W, MID), (-8.4, MID), 2, 30, 4, low=42, blank=(14, 15, 16))
    # Only the top floors of the other four bays clear the glass slab.
    offices(m, (-8.4, MID), (E, MID), 4, 30, 5, low=94)
    shops(m, (E, N), (W, N), 6, 1)
    shops(m, (W, N), (W, MID), 5, 2, entry=4)
    shops(m, (E, MID), (E, N), 5, 3)

    # Flat pale rim around a tan, cut-corner inner deck.
    deck = [(-14.4, 3.1), (9.2, 3.1), (11.7, 5.6), (11.7, 24.7), (9.2, 27.2),
            (-14.4, 27.2), (-17.2, 24.4), (-17.2, 5.9)]
    m.cap(ring, top, ROOF, holes=[deck[::-1]])
    m.prism(deck, top, top+.32, COPING, cap=TAN)
    for a, b in zip(ring, ring[1:]+ring[:1]):
        wall = m.wall(a, b)
        wall.panel(wall.length/2, top-.3, wall.length, .3, metal("8d8c89"), .06)

    # Open steel plant screen, stair and lift room, conical-topped tank.
    z = top+.32
    for x, y, w, d in [(-.75, 5.95, 21.1, .5), (-.75, 23.95, 21.1, .5),
                       (-11.05, 14.95, .5, 17.5), (9.55, 14.95, .5, 17.5)]:
        m.box(x, y, z, w, d, 113.4-z, STEEL, top="c9ccc9", bottom=False)
        if m.detail:
            for h in (108.6, 110.1, 111.6):
                m.box(x, y, h, w+.12, d+.12, .4, "5e6568")
    m.box(-6.25, 15.8, z, 8.9, 8.8, 113.3-z, metal("7f8688"), top="8f918d", bottom=False)
    m.box(-6.25, 10.3, z, 8.9, 2.2, 110.4-z, metal("7f8688"), top="8f918d", bottom=False)
    m.column(-6.55, 15.65, 113.3, 2.72, 7.6, metal("b9bcb8"), 16, cap=False)
    m.column(-6.55, 15.65, 120.9, 2.86, 1.4, metal("dadcd8"), 16, upper=0, cap=False)
    if m.detail:
        for h in (114.6, 116.7, 118.8):
            m.lathe(-6.55, 15.65, [(2.78, h), (2.78, h+.14)], "7b807f", 16)
        for x in (-10.4, -2.1):
            for y in (11.7, 19.9):
                m.beam((x, y, 113.3), (x, y, 116.4), .12, "c4c7c3", 4)
        for y in (11.7, 19.9):
            m.beam((-10.4, y, 116.4), (-2.1, y, 116.4), .12, "c4c7c3", 4)

    # Three-cell cooling tower from the city's planimetric outline.
    m.box(3.8, 13.13, z, 6.95, 12.75, 4.5, metal("a7a99f"), top="d1cbb7", bottom=False)
    for y in (8.95, 13.13, 17.3):
        m.column(3.8, y, z+4.5, 1.78, .75, metal("aeb8b6"), 14, cap="343b3e")
        if m.detail:
            for k in range(6):
                a = tau*k/6
                u, v = cos(a), sin(a)
                m.tri((3.8, y, z+5.3), (3.8+1.6*u+.3*v, y+1.6*v-.3*u, z+5.3),
                      (3.8+1.6*u-.3*v, y+1.6*v+.3*u, z+5.3), "c9cfcc")
    if m.detail:
        # Small antenna frame on the avenue side of the roof.
        for x in (-16, -13.4):
            m.beam((x, 19.8, z), (x, 19.8, z+2.4), .08, "4e5457", 4)
        m.beam((-16, 19.8, z+2.4), (-13.4, 19.8, z+2.4), .08, "4e5457", 4)


def park(m):
    """The deep pocket garden behind the tower, reached from 44th Street."""
    m.box(20.1, 15.4, 0, 12.2, 28.2, .14, pavers("aaa79f"), bottom=False)
    m.box(22.55, -14.3, 0, 7.4, 30.2, 1.8, "8e8982", top="a3a099", bottom=False)
    m.box(25.8, 13.5, .14, .6, 9.2, 4.6, leaf("55794c"), bottom=False)
    m.box(16.2, 28.2, .14, 3.6, .5, 2.7, glass("6b8d93"), bottom=False)
    for x, y, d in [(24.2, 23.6, 6), (15, 21, 6)]:
        m.box(x, y, .14, 1.5, d, .5, "8f7355", top=leaf("66804f"), bottom=False)
    for x, y, h in [(24.2, 25.4, 7.5), (24.2, 21.6, 7), (15, 22.8, 6.5), (18.6, 4.2, 7)]:
        m.tree(x, y, .4, h, "Gleditsia triacanthos")
    if m.detail:
        m.box(20.6, 14.5, .14, 7.4, 17, .06, "a67d57", bottom=False)
        for x, y in [(18.6, 8.5), (21.6, 10.4), (18.8, 13), (21.8, 15.6), (18.9, 18.2)]:
            m.column(x, y, .2, .4, .74, "d9dad5", 8)
            for dx in (-.85, .85):
                m.box(x+dx, y, .2, .42, .42, .46, "c8cbc6", bottom=False)
        m.light(20, 9, 3.2, 6, "ffd3a0", False)
        m.light(20, 19, 3.2, 6, "ffd3a0", False)


def build(m):
    tower(m)
    terraces(m)
    slab(m)
    park(m)
