"""One Financial Square. Four granite fronts step back along the glass corners."""
from random import Random

from art import glass, silvered, window, metal

PLACE = dict(name="One Financial Square", at=[-74.00772437, 40.70379665],
             angle=41.88, group="building", view=[0, 0, 88, 17.65, 60, -19],
             detail=95, replace=[[0, 0, 12, 12]])

STONE = "d1c5ba"
EDGE = "aa9d93"
BLUE = glass("46617a")
BLACK = silvered("203c52")
FRAME = metal("243746")


def turn(x, y, side):
    for _ in range(side):
        x, y = -y, x
    return x - .6, y - .85


def outline(width):
    ring = []
    for side in range(4):
        depth = 28.05 if side % 2 == 0 else 27.55
        ring.extend(turn(x, -d, side) for x, d in
                    [(-width, 24.4), (-width, depth), (width, depth), (width, 24.4)])
    return ring


def offices(m, z, top, width, floors, tier):
    ring = outline(width)
    pitch = (top-z)/floors
    for i, wall in enumerate(m.walls(ring)):
        front = i % 4 == 1
        diagonal = i % 4 == 3
        length = wall.length
        wall.panel(length/2, z, length, top-z, BLACK if diagonal else STONE, 0)
        bays = max(1, round(length/4.45))
        step = length/bays
        rooms = Random(100*tier + i)
        for row in range(floors):
            sill = z + pitch*(row+.21)
            if not diagonal:
                wall.panel(length/2, sill, length, pitch*.48, BLUE, .07)
            elif m.detail:
                wall.panel(length/2, z+pitch*row, length, .12, FRAME, .06)
            for bay in range(bays):
                seed = rooms.randrange(100)
                if seed < 18:
                    wall.panel((bay+.5)*step, sill, step-.52, pitch*.48,
                               window("526d84" if seed < 12 else "415a6a"), .15)
        if front:
            # Half bays at the ends of the broad lower elevations.
            for j in range(1, bays):
                if (j+bays//2) % 2 == 1:
                    wall.panel(step*j, z, .73, top-z, STONE, .19)
        if m.detail:
            for j in range(1, bays*2):
                wall.panel(step*j/2, z, .085, top-z, FRAME if diagonal else EDGE, .22)
    m.cap(ring, top, EDGE)


def build(m):
    base = [turn(-27.55, -28.05, 0), turn(27.55, -28.05, 0),
            turn(27.55, 28.05, 0), turn(-27.55, 28.05, 0)]
    m.box(-.6, -.85, 0, 46, 47, 9, BLACK, top=False)
    for i, wall in enumerate(m.walls(base)):
        mid = wall.length/2
        for j in range(-3, 4):
            s = mid + j*8.55
            wall.box(s, 0, 1.65, 1.65, 9, STONE, -1.1)
            if m.detail:
                wall.box(s, 0, 1.94, 1.94, .85, EDGE, -1.1)
                wall.box(s, 8.2, 2.1, 2.1, .8, EDGE, -1.1)
        if m.detail:
            for j in range(-9, 10):
                wall.box(mid+j*2.45, 0, .15, .25, 9, FRAME, -4.5)
            wall.box(mid, 4.8, 14, 5, .45, metal("758998"), -2.15)
        for j in (-1, 1):
            wall.panel(mid+2*j, .2, 3.7, 4.4, window("607881"), -4.41)
    m.prism(base, 9, 14.6, STONE, bottom=True)
    for wall in m.walls(base):
        wall.panel(wall.length/2, 10.25, wall.length, 2.55, BLUE, .08)
    m.prism(outline(22.8), 14.6, 19.2, BLUE, cap=EDGE)
    for wall in m.walls(outline(22.8)):
        wall.panel(wall.length/2, 17.4, wall.length, 1.78, STONE, .08)

    for tier, levels in enumerate([(19.2, 112, 18, 21), (112, 129.4, 13.6, 4),
                                   (129.4, 146.4, 9.3, 4), (146.4, 163.5, 4.9, 4)]):
        offices(m, *levels, tier)

    # Hollow parapet around the lower service deck.
    outer = [turn(x, -24.4, i) for i in range(4) for x in (-4.9, 4.9)]
    inner = [turn(x, -21.6, i) for i in range(4) for x in (-3.8, 3.8)]
    m.prism(outer, 163.5, 174.4, BLACK, cap=False)
    m.cap(outer, 174.4, metal("667886"), [inner])
    m.sides(inner[::-1], 168.1, inner[::-1], 174.4, FRAME)
    m.cap(inner, 168.1, "83878a")
    m.box(3, -1, 168.1, 12, 8, 6.4, EDGE)
    m.box(4, 7.5, 168.1, 10, 9, 4.1, "929597")
    m.box(-10, -12, 168.1, 23, 5, 4.1, "9da1a1", angle=-.7854)
    if m.detail:
        for wall in m.walls(outer):
            n = round(wall.length/2.25)
            for j in range(1, n):
                wall.panel(j*wall.length/n, 163.5, .11, 10.9, FRAME, .07)
            for z in (167.5, 171.5):
                wall.panel(wall.length/2, z, wall.length, .12, FRAME, .08)
        for x in (-11, -5):
            for y in (5, 11):
                m.column(x, y, 168.1, 2.35, 1.7, metal("677683"), 12)
                m.column(x, y, 169.8, 1.9, .25, FRAME, 12)
