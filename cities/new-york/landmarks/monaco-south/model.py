"""Monaco's southwest tower, with a faceted bay facing Washington Boulevard."""
from random import Random

from art import glass, metal, warm, window

PLACE = dict(name="Monaco South", at=[-74.03683065, 40.72405068], angle=-6.6,
             group="tower", view=[0, 0, 77, 17.45, 62, -48], detail=67,
             anchor=[0, 0, 155], replace=[[3, 1, 17, 6]])

STONE = "dfcdb6"
TRIM = "f1e4cb"
ROOF = "938e85"
FRAME = metal("899895")
DARK = glass("54707c")
BLUE = glass("66838b")
ROOM = warm("758987")
COOL = window("688497")
BASE = 34.5
TOP = 145.3
FLOORS = 36
STEP = (TOP - BASE - .65) / FLOORS


def elevation(m, wall, side, count, glazed):
    """Glazed bays wrap the corners, punched windows sit between stone piers."""
    width = wall.length / count
    for bay in range(count):
        s = (bay + .5) * width
        full = bay in glazed
        size = width - (.13 if full else .94)
        shade = DARK if full else BLUE
        if full or not m.detail:
            wall.panel(s, BASE, size, STEP * FLOORS, shade, .055)
        if m.detail:
            wall.panel(s, BASE, .082, STEP * FLOORS, FRAME, .15)
        rooms = Random(side * 100 + bay)
        for floor in range(FLOORS):
            z = BASE + floor * STEP
            key = rooms.randrange(100)
            if key < 16 or (m.detail and not full):
                tint = ROOM if key < 12 else COOL if key < 16 else shade
                wall.panel(s, z + .69, size - .06, 2.14, tint, .11)
            if m.detail and not full:
                wall.panel(s, z + .18, .95, .34, FRAME, .07)

    for floor in range(FLOORS):
        z = BASE + floor * STEP
        wall.panel(wall.length/2, z, wall.length, .18 if m.detail else .62,
                   FRAME if len(glazed) == count else TRIM, .19)
    if m.detail:
        wall.box(wall.length/2, TOP - .53, wall.length, .35, .48, TRIM)


def build(m):
    # West spine, stepped shoulders and the three facets of the eastern prow.
    ring = [(-11.5,-19.7), (1.6,-19.7), (1.6,-15.4), (4.3,-15.4),
            (4.3,-11.7), (10.2,-11.7), (10.2,-4.6), (12.2,-1.6),
            (12.2,1.6), (10.2,4.6), (10.2,11.7), (4.3,11.7),
            (4.3,15.4), (1.6,15.4), (1.6,19.7), (-11.5,19.7),
            (-11.5,12), (-12.4,12), (-12.4,4), (-13.3,4),
            (-13.3,-4), (-12.4,-4), (-12.4,-12), (-11.5,-12)]
    m.prism(ring, 0, TOP, STONE, ROOF)
    bays = [5,1,1,1,2,3,1,1,1,3,2,1,1,1,5,3,0,3,0,3,0,3,0,3]
    for side, wall in enumerate(m.walls(ring)):
        count = bays[side]
        if not count:
            continue
        glazed = {0: (4,), 5: (0,), 9: (2,), 14: (0,), 15: (0,),
                  17: (), 21: (), 23: (2,)}.get(side, range(count))
        elevation(m, wall, side, count, glazed)
        if side in (5, 9, 17, 21):
            pos = wall.length * (1/3 if side in (5, 17) else 2/3)
            wall.box(pos, BASE, .66, .55, TOP-BASE, TRIM)
        # The tower's own lower walls continue to grade within its footprint.
        wall.panel(wall.length/2, 0, wall.length, BASE, DARK, .06)
        for i in range(count):
            wall.box((i+.5)*wall.length/count, 0, .64, .32, BASE, STONE)
        for i in range(1, 11):
            wall.panel(wall.length/2, i*BASE/10 - .7, wall.length, .7, STONE, .12)

    crown = [(-6,-8), (10,-8), (10,-4.5), (12.1,-1.4), (12.1,1.4),
             (10,4.5), (10,8), (-6,8)]
    m.prism(crown, TOP, 149, DARK, ROOF)
    for w in m.walls(crown):
        w.box(w.length/2, 147.95, w.length, .38, 1.04, TRIM)
        if m.detail:
            w.row(max(1, round(w.length/1.5)), TOP, 2.65, .1, FRAME)
    core = [(-5.8,-7.9), (2.8,-7.9), (2.8,-5.6), (8.3,-5.6),
            (8.3,5.6), (2.8,5.6), (2.8,7.9), (-5.8,7.9)]
    m.prism(core, 149, 154.7, STONE, ROOF)
    for w in m.walls(core):
        w.box(w.length/2, 154.36, w.length, .33, .34, TRIM)
    if m.detail:
        for y in (-15,15):
            m.box(-4, y, TOP, 3.2, 3.6, 1.8, TRIM)
            for x in (-5, -4, -3):
                m.box(x, y, TOP+1.8, .6, 2.9, .14, FRAME)
        for y in (-3,0,3):
            m.box(-2, y, 154.7, 3.2, 2.1, .6, FRAME)
            m.column(-2, y, 155.3, .76, .12, "475053", 10)
        m.column(4, -3, 154.7, .105, 5, FRAME, 6)
