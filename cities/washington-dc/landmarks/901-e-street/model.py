"""Stepped stone and brick office block with a glass stair front on 9th Street."""
from art import (ashlar, brick, clear_glass, curtain, edges, glass, metal, warm,
                 window)
from details import cafe, flag, shrub

PLACE = dict(
    name='901 E Street',
    at=[-77.0243191, 38.8965685],
    angle=0,
    group='civic',
    order=101,
    detail=58,
    replace=[[0, 0, 4, 4]],
    view=[2, -4, 20, 18.75, 55, -46],
)

stone = ashlar("dbcab5")
trim = "ebdfcd"
masonry = brick("9c8a7a")
white = "f2efe7"
dark = glass("43505a")
panes = glass("5d7079")
showcase = curtain("8b9998")
lights = [warm("656c6b"), window("6f7572"), warm("5d6668")]
louvre = metal("41474a")
steel = metal("c3c8c7")
gravel = "bfa888"
paving = "d2c7b4"
membrane = "85888a"

# Floor n starts at level(n). The survey median sets the roof of floor ten.
SOUTH, NORTH = -34.44, 36.77
BAY = (NORTH-SOUTH)/11
HALF = BAY/2
# Each terrace is taken as half a bay deep, stepping in from the survey outline.
FRONT = 17.58
MIDDLE, BACK, HOUSE = FRONT-HALF, FRONT-2*HALF, FRONT-3*HALF
S1, S2, S3 = SOUTH+HALF, SOUTH+2*HALF, SOUTH+3*HALF
W1 = -19.9+HALF
COURT, RECESS, GLASS = MIDDLE+.3, MIDDLE-1.5, MIDDLE-.35


def level(n): return 0 if n == 1 else 4.9+3.4*(n-2)
def bay(i): return SOUTH+BAY*i


ROOF = level(11)
WEST = [(-14.82, 33.81), (-14.94, 7.43), (-19.79, 7.45), (-19.9, -17.29)]
CORNER = [(-19.86, -33.26), (-7.38, -33.26), (-7.38, -33.88), (3.86, -33.88),
          (3.86, -34.43), (FRONT, SOUTH)]
NOTCH = [(FRONT, NORTH), (-8.53, 36.83), (-8.55, 33.78)]


def occupied(floor, i, face):
    return (floor*7+i*11+face*5+floor*i*3) % 13 in (0, 4, 9)


def dress(m, a, b, low, high, n, face, pier, first=0):
    """Tripartite windows between full height piers on one straight wall."""
    w = m.wall(a, b)
    step = w.length/n
    size = min(5.1, step-1.12)
    for f in range(low, high):
        z = level(f)+.82
        w.panel(w.length/2, z, w.length-.5, 2.06, dark if f % 2 else panes, .045)
        for i in range(n):
            s = step*(i+.5)
            if occupied(f, i+first, face):
                k = (f+i+face) % 3
                w.panel(s+(k-1)*size*.17, z, size*(.62 if k != 1 else .5), 2.06,
                        lights[k], .07)
            if m.detail:
                for k in (-1, 1):
                    w.panel(s+k*size*.27, z, .17, 2.06, white, .12)
                w.panel(s, z, .07, 2.06, white, .12)
                w.box(s, z-.17, size+.24, .24, .17, trim, .1)
    depth = .3 if m.detail else 0
    for i in range(n+1):
        wide = step-size if 0 < i < n else (step-size)/2+.02
        s = min(max(step*i, wide/2), w.length-wide/2)
        if depth:
            w.box(s, level(low), wide, depth, level(high)-level(low)-.02, pier, depth/2-.05)
        else:
            w.panel(s, level(low), wide, level(high)-level(low), pier, .15)


def storefront(m, a, b, n):
    w = m.wall(a, b)
    step = w.length/n
    for i in range(n):
        s = step*(i+.5)
        w.panel(s, .35, step-1.3, 3.35, lights[0] if i % 3 == 1 else dark, .06)
        if m.detail:
            w.panel(s, 2.85, step-1.3, .13, trim, .11)
            for k in (-1, 0, 1):
                w.panel(s+k*step*.2, .35, .1, 3.35, trim, .11)
    w.box(w.length/2, 4.12, w.length, .42, .46, trim, .1)


def terrace(m, path, z, rail=True):
    """A projecting cornice under a panelled balustrade."""
    for a, b in zip(path, path[1:]):
        w = m.wall(a, b)
        c = w.length/2
        w.box(c, z-.62, w.length+.5, .72, .58, trim, .12)
        if not rail:
            continue
        w.box(c, z-.04, w.length, .3, .98, stone, -.12)
        w.box(c, z+.94, w.length+.16, .46, .15, trim, -.12)
        if m.detail and w.length > 3:
            n = max(1, round(w.length/3.24))
            for i in range(n):
                s = w.length*(i+.5)/n
                w.panel(s, z+.17, 1.72, .62, "8f8578", .06)
                for k in range(6):
                    w.panel(s+(k-2.5)*.29, z+.17, .13, .62, trim, .1)


def pedestal(m, x, y, z):
    m.box(x, y, z, .92, 1.25, 1.18, stone)
    m.box(x, y, z+1.18, 1.12, 1.45, .17, trim)
    if m.detail:
        m.ellipsoid(x, y, z+1.62, .29, .29, .29, trim, 8, 5)


def body(m):
    south, north = bay(4), bay(7)
    # Floors one to five fill the lot except the court behind the entrance arches.
    low = CORNER+[(FRONT, south), (COURT, south), (COURT, north), (FRONT, north)]+NOTCH+WEST
    m.prism(low, -3, level(6), stone, paving)
    # The brick front stands behind terraces on floors six and seven.
    a, b = bay(2), bay(9)
    mid = CORNER+[(FRONT, a), (MIDDLE, a), (MIDDLE, b), (FRONT, b)]+NOTCH+WEST
    for i, (p, q) in enumerate(edges(mid)):
        paint = masonry if p == (MIDDLE, a) else stone
        m.quad((*p, level(6)), (*q, level(6)), (*q, level(8)), (*p, level(8)), paint)
    m.cap(mid, level(8), paving)
    # Floors eight and nine hold the recessed glass stair.
    g, h = bay(3), bay(8)
    high = [(-19.9, S1), (MIDDLE, S1), (MIDDLE, g), (RECESS, g), (RECESS, h),
            (MIDDLE, h), (MIDDLE, NORTH)]+NOTCH[1:]+WEST
    for p, q in edges(high):
        paint = showcase if p == (RECESS, g) else masonry
        m.quad((*p, level(8)), (*q, level(8)), (*q, level(10)), (*p, level(10)), paint)
    m.cap(high, level(10), paving)
    # Floor ten steps back, with its glass room pushed forward over the stair.
    top = [(W1, S2), (BACK, S2), (BACK, g), (GLASS, g), (GLASS, h),
           (BACK, h), (BACK, 33.7), (-14.81, 33.7)]+WEST[1:]+[(W1, -17.29)]
    for i, (p, q) in enumerate(edges(top)):
        glazed = i in (2, 3, 4)
        m.quad((*p, level(10)), (*q, level(10)), (*q, ROOF), (*p, ROOF),
               showcase if glazed else masonry)
        w = m.wall(p, q)
        w.box(w.length/2, ROOF-.78, w.length+.2, .34, .98,
              metal("aebbbb") if glazed else trim, .06)
    m.cap(top, ROOF, gravel)

    # 9th Street. The solid stone rises in steps toward the two ends.
    dress(m, (FRONT, bay(0)), (FRONT, a), 2, 8, 2, 0, stone)
    dress(m, (FRONT, a), (FRONT, south), 2, 6, 2, 0, stone, 2)
    dress(m, (COURT, south), (COURT, north), 4, 6, 3, 0, stone, 4)
    dress(m, (FRONT, north), (FRONT, b), 2, 6, 2, 0, stone, 7)
    dress(m, (FRONT, b), (FRONT, NORTH), 2, 8, 2, 0, stone, 9)
    dress(m, (MIDDLE, a), (MIDDLE, b), 6, 8, 7, 0, masonry, 2)
    dress(m, (MIDDLE, S1), (MIDDLE, bay(2)), 8, 10, 1, 0, masonry, 1)
    dress(m, (MIDDLE, bay(2)), (MIDDLE, g), 8, 10, 1, 0, masonry, 2)
    dress(m, (MIDDLE, h), (MIDDLE, NORTH), 8, 10, 3, 0, masonry, 8)
    dress(m, (BACK, S2), (BACK, g), 10, 11, 2, 0, masonry, 1)
    dress(m, (BACK, h), (BACK, 33.7), 10, 11, 3, 0, masonry, 8)
    storefront(m, (FRONT, SOUTH), (FRONT, south), 4)
    storefront(m, (FRONT, north), (FRONT, NORTH), 4)
    # E Street has six bays, following the three shallow steps of the survey line.
    for i, k in ((0, 0), (2, 2), (4, 4)):
        dress(m, CORNER[i], CORNER[i+1], 2, 8, 2, 1, stone, k)
        storefront(m, CORNER[i], CORNER[i+1], 2)
    dress(m, (-19.9, S1), (MIDDLE, S1), 8, 10, 6, 1, masonry)
    dress(m, (W1, S2), (BACK, S2), 10, 11, 5, 1, masonry)
    # Alley walls. The neighbour hides the lower south part and the north party wall.
    dress(m, WEST[0], WEST[1], 2, 8, 4, 2, stone)
    dress(m, WEST[0], WEST[1], 8, 11, 4, 2, masonry)
    dress(m, WEST[2], WEST[3], 2, 8, 4, 2, stone, 4)
    dress(m, WEST[2], WEST[3], 8, 11, 4, 2, masonry, 4)
    dress(m, WEST[3], (-19.9, S1), 9, 10, 2, 2, masonry, 8)

    terrace(m, [(FRONT, a), (FRONT, south), (COURT, south)], level(6))
    terrace(m, [(COURT, north), (FRONT, north), (FRONT, b)], level(6))
    terrace(m, [(COURT, south), (COURT, north)], level(6), False)
    terrace(m, CORNER+[(FRONT, a), (MIDDLE, a)], level(8))
    terrace(m, [(MIDDLE, b), (FRONT, b), (FRONT, NORTH)], level(8))
    terrace(m, [(MIDDLE, g), (MIDDLE, h)], level(8), False)
    terrace(m, [(-19.9, S1), (MIDDLE, S1), (MIDDLE, g)], level(10))
    terrace(m, [(MIDDLE, h), (MIDDLE, NORTH)], level(10))


def entrance(m):
    """Three arches stand free of the recessed centre and carry a balcony."""
    south, north = bay(4), bay(7)
    c, width, top = (south+north)/2, north-south, level(4)
    m.box(16.98, c, -3, 1.2, width, top+3, stone)
    m.box((COURT+16.38)/2, c, -3, 16.38-COURT, width, 7.9, "9d988e", top=glass("667f86"))
    w = m.wall((FRONT, south), (FRONT, north))
    for i in range(3):
        s = BAY*(i+.5)
        w.arch(s, .12, 4.9, 9.7, trim, .045, 12 if m.detail else 6)
        w.arch(s, .12, 4.25, 9.35, lights[0] if i == 1 else dark, .08,
               12 if m.detail else 6)
        if m.detail:
            for k in (-1, 0, 1):
                w.panel(s+k*1.06, .12, .12, 7.2, trim, .13)
            for z in (3.3, 6.1):
                w.panel(s, z, 4.25, .22, trim, .15)
    terrace(m, [(FRONT, south), (FRONT, north)], top)
    for i in range(4):
        pedestal(m, FRONT-.1, bay(4+i)+(.62 if i == 0 else -.62 if i == 3 else 0), top)
        if m.detail and 0 < i < 3:
            m.box((COURT+16.38)/2, bay(4+i), top-.8, 16.38-COURT, .5, .7, stone)
    m.light(FRONT+1.6, c, 3.4, 8, "ffc987")


def showroom(m):
    """Paired columns, point-fixed glazing and the stair that joins the floors."""
    g, h = bay(3), bay(8)
    w = m.wall((RECESS, g), (RECESS, h))
    top = m.wall((GLASS, g), (GLASS, h))
    m.box(MIDDLE-.7, (g+h)/2, level(10)-.95, 1.6, h-g, .93, stone)
    terrace(m, [(MIDDLE, g), (MIDDLE, h)], level(10), False)
    w.panel(w.length/2, level(9)-.22, w.length, .42, white, .06)
    for j, i in ((8, 1), (9, 2)):
        # A broad pale stringer crosses one bay per storey.
        a, b = BAY*(i+.08), BAY*(i+1.05)
        z = level(j)
        m.quad(w.pt(a, z+.05, .13), w.pt(b, z+2.85, .13),
               w.pt(b, z+3.3, .13), w.pt(a, z+.5, .13), "a9ced0")
    for wall, z, tall, n in ((w, level(8), 5.8, 20), (top, level(10), 2.6, 20)):
        for i in range(5):
            if i in (0, 2, 3):
                wall.panel(BAY*(i+.5), z+.12, BAY*.55, 2.3, warm("849392"), .05)
        if m.detail:
            for i in range(1, n):
                wall.panel(wall.length*i/n, z, .07, tall, "57666b", .1)
    for i in range(4, 8):
        y = bay(i)
        m.box(MIDDLE-.25, y, level(8), 1.1, 1.75, 1.05, stone)
        for k in (-.43, .43):
            m.column(MIDDLE-.25, y+k, level(8)+1.05, .27, 4.8, white,
                     10 if m.detail else 5, cap=False)
        pedestal(m, MIDDLE+.02, y, level(10))


def roof(m):
    # Extents follow the bay grid: the penthouse is three E Street bays wide and
    # starts with the glass room, one bay short of the north roof edge.
    top = 40.3
    g, h = bay(3), bay(8)
    west, north = HOUSE-18.7, 33.7-BAY
    cx, cy = (west+HOUSE)/2, (g+north)/2
    house = [(cx, g), (HOUSE, g), (HOUSE, north), (west, north), (west, g+HALF), (cx, g+HALF)]
    m.prism(house, ROOF, top, louvre, membrane)
    for w in m.walls(house):
        w.box(w.length/2, top-.08, w.length, .3, .3, "a9aaa5", -.15)
        if m.detail:
            for j in range(1, 8):
                w.panel(w.length/2, ROOF+j*.58, w.length, .09, "2f3538", .05)
    # The open cooling plant sits within a lower screen, south of the penthouse.
    left, right = west-HALF/2, HOUSE
    pit = [(left, S3), (right, S3), (right, g), (left, g)]
    for w in m.walls(pit)[:2]+m.walls(pit)[3:]:
        w.box(w.length/2, ROOF, w.length, .24, 3.5, louvre, -.12)
    px, py, span = (left+right)/2, (S3+g)/2, right-left
    m.box(px, py, ROOF, span-.5, g-S3-.5, .12, "5c6263", bottom=False)
    for x in (px-span/5, px+span/5):
        m.box(x, py, ROOF+.1, 5.6, 5.6, 2.7, "8fa0a3", top=steel)
        for y in (py-1.4, py+1.4):
            m.column(x, y, ROOF+2.8, 1.2, .35, steel, 14 if m.detail else 7, cap="353d40")
            if m.detail:
                m.box(x, y, ROOF+3.17, 2.1, .2, .06, steel, .7)
                m.box(x, y, ROOF+3.17, .2, 2.1, .06, steel, .7)
    # A small enclosure faces the alley.
    m.box(west-HALF*.9, g+BAY, ROOF, HALF*1.8, BAY*1.5, 2.3, "b9aa95", top=gravel)
    if m.detail:
        for a, b in (((left+.2, S3+2), (left+5, S3+.2)), ((right-.2, py), (right-3, S3+.2)),
                     ((right-.2, py), (right-3, g-.2))):
            m.beam((*a, ROOF+3.35), (*b, ROOF+3.35), .13, white, 4)
        m.box(west-HALF, g+BAY, ROOF+2.3, 1.1, 5.5, .85, steel)
        m.box(west-HALF+1.4, g+BAY+2.25, ROOF+2.3, 1.7, 1, .85, steel)
        # Loose rooftop units are spaced on quarters of the penthouse.
        run = north-g
        for x, t in ((cx+1, .82), (cx-4.5, .58), (cx-1.5, .25)):
            m.box(x, g+run*t, top, 1.1, 1.1, .65, steel)
        m.column(cx+4, g+run*.31, top, .48, .7, white, 9)
        m.box(cx+1, cy, top, 3.2, 1.2, .45, white)
        m.box(HOUSE-1.5, north+1.5, ROOF, 2.7, 2.6, 1.5, "a99b88", top="4a5052")
        m.box(HOUSE-HALF, S2+1.6, ROOF, 1.1, 2.8, 1, steel)
    m.box(cx+4, g+(north-g)*.38, top, 2.2, 2.2, .9, white)
    # Roof terrace above the glass room.
    lip = GLASS-.4
    m.box((HOUSE+GLASS)/2, (g+h)/2, ROOF+.02, GLASS-HOUSE-.15, h-g-.3, .2, "ddd8ca", bottom=False)
    rail = clear_glass("a9cdd0")
    for a, b in (((HOUSE+.3, g+.3), (lip, g+.3)), ((lip, g+.3), (lip, h-.3)),
                 ((lip, h-.3), (HOUSE+.3, h-.3))):
        w = m.wall(a, b)
        w.panel(w.length/2, ROOF+.22, w.length, 1.1, rail, 0)
        if m.detail:
            m.beam((*a, ROOF+1.36), (*b, ROOF+1.36), .035, steel, 4)
    door = m.wall((HOUSE, g), (HOUSE, h))
    door.panel(9.5, ROOF+.22, 2.1, 2.5, warm("8a7b5f"), .12)
    flag(m, HOUSE+.75, bay(5)+HALF, ROOF+.2, 9.2, .8)
    if m.detail:
        for i in range(7):
            y = g+2.6+4.5*i
            if abs(y-(g+9.5)) > 1.4:
                m.box(HOUSE+.7, y, ROOF+.2, .7, .7, .9, "50565a")
                shrub(m, HOUSE+.7, y, ROOF+1.1, .43, "50764c", 7)
        for y in (-9, -1.5, 5.5, 12.5):
            cafe(m, BACK+.2, y, ROOF+.22, None)
        for x, y, f in ((16, -29, 8), (16, 28, 8), (16, 33, 8), (-13, -32, 8), (-3, -32.2, 8),
                        (7, -32.6, 8), (16, -14, 6), (16, 17, 6), (12.8, 30, 10),
                        (12.8, 23, 10), (5, -29, 10), (-8, -29, 10)):
            cafe(m, x, y, level(f)+.02, None, chair="75543f")


def build(m):
    body(m)
    entrance(m)
    showroom(m)
    roof(m)
