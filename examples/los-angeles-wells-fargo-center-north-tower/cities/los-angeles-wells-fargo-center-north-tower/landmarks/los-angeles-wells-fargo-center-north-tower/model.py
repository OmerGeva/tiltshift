"""Wells Fargo Center North Tower, 333 South Grand Avenue, Los Angeles.

Local X runs up Grand Avenue, with the street on the negative Y side.
"""
from art import circle, edges, glass, metal, rectangle, warm

# The acute south corner, the two square corners to the north, then the obtuse one.
PLAN = [(-50, -17), (31.1, -17), (31.1, 23.3), (-10.2, 23.4)]

PLACE = dict(name="Wells Fargo Center North Tower", at=[-118.251845965, 34.052932504],
             group="building", angle=52.0, view=[-4, 2, 104, 17.05, 58, 98], detail=70,
             replace=[[list(p) for p in PLAN]], anchor=[0, 0, 224],
             lot=dict(ground=[[-52.87, -18.2], [32.3, -18.2], [32.3, 24.5], [-10.7, 24.6]],
                      surface="plaza"))

GRANITE = "ad8172"
JOINT = "977061"
COPING = "c9beb1"
DECK = "b8a78c"
WELL = "77746d"
PAD = "e9e8e3"
MARK = "b8534b"
GLASS = glass("3d4147")
ROOM = warm("5b514b")
LOBBY = warm("65594c")
FRAME = metal("6b5d57")
STEEL = metal("aaaeac")
DARK = metal("44484a")
GREEN = metal("4f8573")

ROOF = 219.45
FLOOR = 212.4                      # sunken plant floor behind the blank parapet
PITCH, BAY, PANE = 3.96, 4.572, 3.3
# Sill and height of each window row. The top two office floors are taller.
ROWS = [(11.35+PITCH*i, 2.3) for i in range(48)] + [(201.45, 3.3), (206.4, 3.3)]
# Bay count and first margin on each side, in plan order.
SIDES = [(16, 4.5), (8, 1.86), (8, 2.36), (11, 1.9)]


def occupied(side, row, bay):
    h = (row*73856093 ^ bay*19349663 ^ side*83492791) & 0xffffff
    h = ((h ^ h >> 9)*2654435761 >> 7) & 0xffff
    return h % 100 < 13


def facade(m, side, wall, bays, start):
    """Glass runs behind granite piers, so each bay reads as a punched window."""
    end = start+bays*BAY
    middle, width = (start+end)/2, end-start-.6
    for z, h in ROWS:
        wall.panel(middle, z, width, h, GLASS, .08)
    wall.panel(middle, .5, width, 7.9, GLASS, .08)
    for row, (z, h) in enumerate(ROWS):
        for bay in range(bays):
            if occupied(side, row, bay):
                wall.panel(start+(bay+.5)*BAY, z, PANE+.1, h, ROOM, .14)
    for bay in range(bays):
        if (bay+side) % 3 == 1:
            wall.panel(start+(bay+.5)*BAY, .5, PANE+.1, 4.2, LOBBY, .14)
    for i in range(bays+1):
        s = start+i*BAY
        wide = BAY-PANE
        if i in (0, bays):         # the end piers finish flush with the last pane
            s += wide/4 if i == 0 else -wide/4
            wide /= 2
        wall.panel(s, 0, wide, 211.5, GRANITE, .26)
        if m.detail and 0 < i < bays:
            wall.panel(s, 0, .13, ROOF-.5, JOINT, .32)
    if not m.detail:
        return
    for z, h in ROWS:
        wall.panel(middle, z+.42, width, .1, FRAME, .2)
        for bay in range(bays):
            wall.panel(start+(bay+.5)*BAY, z+.47, .13, h-.47, FRAME, .2)
    wall.panel(middle, 4.75, width, .22, FRAME, .2)
    for z in (212.2, 215.9):
        wall.panel(wall.length/2, z, wall.length-.3, .1, JOINT, .05)


def roof(m):
    well = rectangle(16.45, 3.25, 24.3, 34.1)
    # Pale coping follows the wall. The tan deck sits level inside it.
    inner = [(-42.6, -14.2), (28.85, -14.2), (28.85, 20.8), (-8.75, 20.8)]
    m.cap(PLAN, ROOF, COPING, holes=[inner[::-1]])
    m.cap(inner, ROOF, DECK, holes=[well[::-1]])
    m.cap(well, FLOOR, WELL)
    m.sides(well[::-1], FLOOR, well[::-1], ROOF, GRANITE)

    # Helipad, raised 1.2 m on the deck.
    m.box(-7.5, 3.15, ROOF, 15.4, 15.9, 1.2, PAD, bottom=False)
    n = 28 if m.detail else 12
    ring = [circle(-7.5, 3.15, r, n) for r in (3.6, 3.05)]
    for (a, b), (c, d) in zip(edges(ring[0]), edges(ring[1])):
        m.quad((*a, ROOF+1.3), (*b, ROOF+1.3), (*d, ROOF+1.3), (*c, ROOF+1.3), MARK)

    # Window washing rig parked by the west side of the well.
    m.box(-.8, 16.1, ROOF, 2.6, 11, 2.2, STEEL, bottom=False)
    m.box(-.8, 12.9, ROOF+2.2, 1.6, 2, 1.0, DARK, bottom=False)
    m.box(-.8, 19.4, ROOF+2.2, 1.6, 2, 1.0, DARK, bottom=False)
    m.column(-30, -7.2, ROOF, .8, 3.3, STEEL, 8)

    # Four cooling cells, their side ducts and the open lifting frame above.
    m.box(16.75, 3.4, FLOOR, 7.3, 24.9, 7.2, STEEL, top=DARK, bottom=False)
    m.box(11.8, 3.0, FLOOR, 2.4, 26, 4.2, STEEL, bottom=False)
    m.box(22.1, 4.4, FLOOR, 3.2, 26, 1.1, STEEL, bottom=False)
    m.box(20.75, 3.4, FLOOR, .3, 25.6, 8.1, GREEN, bottom=False)
    for i in range(4):
        y = 3.4+(i-1.5)*6.1
        m.column(16.75, y, FLOOR+7.2, 2.65, 1.2, PAD, 18 if m.detail else 8, cap=DARK)
        if m.detail:
            for a in (0, 1.047, 2.094):
                m.box(16.75, y, FLOOR+8.42, 4.5, .42, .08, STEEL, a, bottom=False)
            m.column(16.75, y, FLOOR+8.4, .55, .3, STEEL, 8)
    r = .16 if m.detail else .2
    sides = 5 if m.detail else 3
    top = 223.25
    m.beam((14.6, -13.4, top), (18.9, 19.9, top), r, STEEL, sides)
    for y in (-6, -2, 8, 20):
        m.beam((13.4, y, top), (20.4, y, top), r, STEEL, sides)
        for x in (13.4, 20.4):
            m.beam((x, y, FLOOR), (x, y, top), r, STEEL, sides)
    if m.detail:
        # Ducts and small plant observed on the open deck and west well floor.
        m.box(7.2, -4, FLOOR, 3.2, 9, 2.7, STEEL, bottom=False)
        m.box(6.6, 9.5, FLOOR, 2.2, 6, 3.4, PAD, bottom=False)
        for x, y, w, d, h in ((-14, -10.2, 5.6, 1.3, .9), (-22.5, -10.4, 3.2, 2.4, 1.1),
                              (1.9, -11.2, 1.0, 5.8, .9)):
            m.box(x, y, ROOF, w, d, h, STEEL, bottom=False)


def build(m):
    m.prism(PLAN, 0, ROOF, GRANITE, cap=False)
    for side, (wall, (bays, start)) in enumerate(zip(m.walls(PLAN), SIDES)):
        facade(m, side, wall, bays, start)
    roof(m)
