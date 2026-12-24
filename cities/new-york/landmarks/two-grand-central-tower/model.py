"""Two Grand Central Tower. Local north faces 45th Street."""
from math import cos, sin, radians
from art import glass, metal, window, warm

PLACE = dict(name="Two Grand Central Tower", at=[-73.9740996, 40.7527476],
             angle=-29.15, group="building", view=[0, 0, 87, 17.68, 49, 93],
             detail=95, replace=[[1, -2, 20, 42]])

STONE = "c5a796"
FRAME = metal("524747")
PANE = glass("527589")
ROOF = "807877"


def arc(x, y, r, start, steps):
    angles = [radians(start + 90*i/steps) for i in range(steps+1)]
    return [(x+r*cos(a), y+r*sin(a)) for a in angles]


def build(m):
    n = 6 if m.detail else 3
    sw = arc(-2.8, -19.4, 6, 180, n)
    nw = arc(-2.8, 14.1, 6.5, 90, n)
    ne = arc(9.6, 17.1, 3.5, 0, n)
    foot = [(-9.2,-25.4), (13.1,-25.4), (13.1,20.6),
            (-16.6,20.6), (-16.6,-1.3), (-9.2,-1.3)]
    m.prism(foot, 11.6, 12, STONE, ROOF, bottom=True)
    m.box(2, -2.4, 0, 21, 36, 11.6, PANE, top=False)
    m.box(-12.55, 10, 0, 8, 15, 11.6, STONE, top=False)
    for side in (-1, 1):
        y = -2.4 + side*18
        for x in (-7.4, -.9, 5.6, 12.1):
            m.column(x, y+side*3.7, 0, .69, 11.6, metal("d6cebd"), 12, cap=False)
        m.box(2.3, y+side*3, 4.2, 11.6, 6.2, .28, glass("88adae"))
        if m.detail:
            for i in range(8):
                x = -2.95 + i*1.5
                m.box(x, y+side*3, 4.47, .1, 6.3, .12, FRAME)
                m.box(x, y+side*.1, 0, 1.32, .16, 3.6,
                      warm("94816a") if i in (1, 5) else PANE)
            for i in range(14):
                m.box(-8+i*1.55, y, 0, .12, .25, 11.6, FRAME)
            for z in (3.7, 7.5, 10.8):
                m.box(2, y, z, 21, .32, .2, FRAME)

    # Two western shoulders end at different levels.
    square = [(-8.8,-25.4), (13.1,-25.4)]
    wing = [(-16.6,20.6), (-16.6,4.2), (-8.8,4.2)]
    rounded = sw + [(13.1,-25.4)]
    tiers = [(0, 5, square + [(13.1,20.6)] + wing),
             (5, 31, square + ne + wing),
             (31, 38, rounded + ne + wing),
             (38, 40, rounded + ne + nw + [(-9.3,4.2), (-8.8,4.2)])]
    heights = [12 + i*107.3/31 for i in range(32)]
    heights += [119.3 + i*3.3 for i in range(1,8)] + [146, 149.6]
    for first, end, ring in tiers:
        walls = m.walls(ring)
        for floor in range(first, end):
            z, top = heights[floor:floor+2]
            sill = z + 1.43
            m.sides(ring, z, ring, sill, STONE)
            m.sides(ring, sill, ring, top, PANE)
            for j, wall in enumerate(walls):
                if wall.length < 3:
                    continue
                bays = round(wall.length/1.56)
                pitch = wall.length/bays
                for i in range(bays):
                    seed = (floor*71 + i*31 + j*137 + floor*i*7 + i*i*17) % 109
                    if seed < 15:
                        paint = warm("867c72") if seed < 6 else window("648295")
                        wall.panel((i+.5)*pitch, sill+.08, pitch-.16, top-sill-.16, paint, .08)
                if m.detail:
                    wall.panel(wall.length/2, sill-.11, wall.length, .11, FRAME, .055)
                    for i in range(1, bays):
                        wall.panel(i*pitch, sill, .075, top-sill, FRAME, .1)
        m.cap(ring, heights[end], ROOF)

    # Curving mechanical enclosures with a high rim and recessed decks.
    east = [(13,-17)] + arc(6, 13, 7, 0, n)
    east += [(3,20.2), (.4,19.5), (-1.8,18.2), (-3.4,16.6), (-4.6,15),
             (-2,14), (.6,11.7), (2.2,8), (2.2,-5)]
    east += arc(14,-5,11.8,180,n)[1:-1]
    west = [(-7.8,-3.4), (-6.6,-4.8), (0,-4.8), (0,5.5),
            (-6.6,5.5), (-7.8,4)]
    for ring, top in ((east,158.6), (west,159.1)):
        m.prism(ring, 149.6, top-2.3, glass("405668"), cap=False)
        m.prism(ring, top-2.3, top, metal("c8b5a5"), ROOF)
        if m.detail:
            for z in (150, 151, 152, 153, 154, 155):
                for wall in m.walls(ring):
                    wall.panel(wall.length/2, z, wall.length, .14, FRAME, .06)
            for wall in m.walls(ring):
                wall.box(wall.length/2, top, wall.length, .32, .32, STONE)
    m.box(7, 0, 158.6, 7, 9, .45, FRAME)
