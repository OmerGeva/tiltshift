"""1750 K Street, a 1970 office block with a deep concrete window grid."""
from art import brick, metal, glass, clear_glass, warm, lit, ashlar
from details import flag

PLACE = dict(
    name="1750 K Street",
    at=[-77.0407696, 38.9021444],
    angle=.33,
    group="building",
    order=92,
    detail=62,
    replace=[[-.8, -.5, 4, 4]],
    view=[0, 5, 19, 18.75, 55, 205],
)

ROOF = 39.64                      # survey median
FIRST, FLOOR, ROWS = 7.05, 3.05, 10
GRID = FIRST+FLOOR*ROWS           # underside of the recess below the roof slab
SLAB = 38.3

concrete = "b3ada2"
shade = "8f8a82"
fascia = "9d978d"
granite = ashlar("5c5b5c")
dark = brick("5b473e")
gravel = "a99b84"
coping = "c9c5bb"
screen = "d9d3c6"
white = metal("e9e9e2")
steel = metal("a9b0b1")
panes = [glass("3b4a55"), glass("45545e"), glass("34424d")]
rooms = [warm("5a5650"), warm("625b50")]

# Outer edge of the overhanging roof slab, then the walls beneath it.
EAVE = [(-8.05, -14.94), (-8.05, -20.79), (14.07, -20.79), (14.07, 19.6),
        (-14.78, 19.6), (-14.98, -14.94)]
WALL = [(-7.5, -14.35), (-7.5, -20.2), (13.35, -20.2), (13.35, 17.3),
        (-14.84, 17.3), (-14.98, -14.35)]


def occupied(floor, bay, side):
    """The same scattered rooms stay lit at both levels of detail."""
    return (floor*7+bay*5+side*3+floor*bay) % 11 in (0, 4)


def office(w, s, z, width, height, floor, bay, side, out=.05):
    on = occupied(floor, bay, side)
    paint = rooms[(floor+bay) % 2] if on else panes[(floor*2+bay) % 3]
    w.panel(s, z, width, height, paint, out)


def punched(w, side, count, lo, hi):
    """Single dark windows in the brick, aligned with the street floors."""
    m = w.model
    step = (hi-lo)/count
    for j in range(ROWS):
        z = FIRST+FLOOR*j+.72
        for k in range(count):
            s = lo+step*(k+.5)
            office(w, s, z, 1.5, 1.9, j, k, side, .06)
            if m.detail:
                w.box(s, z-.13, 1.72, .22, .13, shade, .06)
                w.box(s, z+1.9, 1.72, .14, .12, "46382f", .04)


def street_grid(m):
    """Nine bays by ten floors. Panes sit behind the piers and spandrels."""
    front = m.wall((12.85, 17.45), (-14.8, 17.45))
    n = 9
    pier = .74
    step = (front.length-pier)/n
    m.prism([(-14.8, 16.8), (12.85, 16.8), (12.85, 17.45), (-14.8, 17.45)],
            FIRST-.4, SLAB, shade, cap=False)
    for j in range(ROWS):
        z = FIRST+FLOOR*j
        for k in range(n):
            office(front, pier/2+step*(k+.5), z+.6, step-pier, FLOOR-.95,
                   j, k, 0, .05)
    for k in range(n+1):
        front.box(pier/2+step*k, FIRST-.1, pier, 1.0, GRID-FIRST+.1, concrete, .5)
    for j in range(ROWS+1):
        z = FIRST+FLOOR*j
        low, high = (z-.35, z+.6) if j < ROWS else (z-.35, z+.25)
        front.box(front.length/2, low, front.length, 1.14, high-low, concrete, .57)
    if m.detail:
        # Pale rails cross the lowest row, above the granite base.
        for k in range(n):
            for r in range(3):
                front.box(pier/2+step*(k+.5), FIRST+.72+r*.2, step-pier, .07, .07, white, .84)
    return front, step, pier


def ground_floor(m, front, step, pier):
    """Granite piers, two shopfronts and a warm entrance under the canopy."""
    m.prism([(-14.8, 16.8), (12.85, 16.8), (12.85, 17.42), (-14.8, 17.42)],
            -3, FIRST-.35, "3b3a3b", cap=False)
    base = m.wall((12.85, 17.42), (-14.8, 17.42))
    base.box(base.length/2, 4.75, base.length, 1.1, FIRST-.35-4.75, granite, .55)
    for k in (0, 2, 3, 6, 7, 9):
        base.box(pier/2+step*k, -3, 1.05 if 0 < k < 9 else pier+.1, 1.06, 7.75, granite, .53)
    for a, b in ((0, 2), (2, 3), (3, 6), (6, 7), (7, 9)):
        s, width = pier/2+step*(a+b)/2, step*(b-a)-1.0
        middle = (a, b) == (3, 6)
        base.box(s, -3, width, .5, 3.35, granite, .25)
        if middle:
            base.panel(s, .35, width, 4.4, warm("8a6a4a"), .06)
        else:
            shop = warm("5d5a54") if a in (0, 7) else panes[0]
            base.panel(s, .35, width, 4.4, shop, .06)
        if not m.detail:
            continue
        # White lattice across every transom, with disks over the doors.
        for z in (3.72, 4.02, 4.32, 4.66):
            base.box(s, z, width, .08, .07, white, .72)
        parts = max(1, round(width/1.45))
        for i in range(parts+1):
            x = s+width*(i/parts-.5)
            base.box(x, .35, .09, .1, 3.37, steel, .16)
            base.box(x, 3.72, .08, .09, 1.0, white, .73)
        if middle:
            for x in (-2.6, 0, 2.6):
                p, q = base.xy(s+x, .5)
                m.column(p, q, .35, .08, 2.5, steel, 6)
            base.box(s, 2.85, width, .3, .16, steel, .2)
            for x in (-.95, .95):
                base.box(s+x, .35, .12, 1.0, 2.5, steel, .5)
        else:
            base.box(s, .35, width, .16, .28, steel, .15)


def canopy(m):
    """White steel frame with a glazed slope down to the curb."""
    west, east, back, edge = -6.29, 4.74, 18.55, 23.2
    high, low = 6.35, 4.45
    m.quad((west, edge, low), (east, edge, low), (east, back, high),
           (west, back, high), clear_glass("b9d4da"))
    mid = (west+east)/2
    m.box(mid, edge, low-.32, east-west+.2, .2, .36, white)
    for x in (west, east):
        m.beam((x, back, high), (x, edge, low), .1, white, 4)
        m.beam((x, back, low-.14), (x, edge, low-.14), .1, white, 4)
    if m.detail:
        for i in range(1, 8):
            x = west+(east-west)*i/8
            m.beam((x, back, high+.03), (x, edge, low+.03), .05, white, 4)
        for t in (.33, .67):
            y, z = back+(edge-back)*t, high+(low-high)*t+.03
            m.beam((west, y, z), (east, y, z), .05, white, 4)
        for x in (west, east):
            for t in (.33, .67):
                y = back+(edge-back)*t
                m.beam((x, y, low-.14), (x, y, high+(low-high)*t), .045, white, 4)
        for x in (-4, -.8, 2.4):
            m.column(x, 20.6, 4.2, .2, .1, lit("ffe0ab"), 8)
    m.light(mid, 20.6, 4.0, 5.5, "ffc987")
    for x in (west-.9, east+.9):
        flag(m, x, 19.2, 5.2, 4.2, .62)


def rooftop(m):
    """Paved rim, gravel field, and a pale penthouse with an open plant well."""
    m.prism(EAVE, SLAB, ROOF, fascia, cap=False)
    m.cap(EAVE[::-1], SLAB, shade)
    inner = [(-7.25, -14.1), (-7.25, -19.95), (13.2, -19.95), (13.2, 18.8),
             (-13.95, 18.8), (-14.15, -14.1)]
    m.cap(EAVE, ROOF, coping, [inner[::-1]])
    m.cap(inner, ROOF, gravel)

    west, east, south, north, top = -11, 8.9, -10.1, 10.7, 45.1
    house = [(west, south), (east, south), (east, north), (west, north)]
    well = [(-.6, -2.2), (7.6, -2.2), (7.6, 9.4), (-.6, 9.4)]
    lip = [(west+1.1, south+.8), (east-.9, south+.8), (east-.9, north-.8), (west+1.1, north-.8)]
    m.prism(house, ROOF, top, screen, cap=False)
    m.cap(house, top, "ebe6da", [lip[::-1]])
    m.cap(lip, top, gravel, [well[::-1]])
    m.sides(well[::-1], 41.1, well[::-1], top, "77736c")
    m.cap(well, 41.1, "4c4c4a")
    # Twin fan cooling tower. The remaining plant stays below the rim.
    m.box(3.7, 6.2, 41.1, 5.8, 3.7, 3.5, steel, top="c2c8c8", bottom=False)
    for x in (2.25, 5.15):
        m.column(x, 6.2, 44.6, 1.28, .28, steel, 14 if m.detail else 8, cap="38444a")
    m.box(1, 1.1, 41.1, 2.2, 1.9, 2.4, "d4d5cf", bottom=False)
    m.box(5.1, 1.2, 41.1, 3.9, 1.1, 1.7, "6d9c8d", bottom=False)
    m.beam((-4.4, 9.1, top), (-4.4, 9.1, 48.36), .06, steel, 5)
    m.beam((-8, -7.9, top), (-8, -7.9, 47.6), .06, steel, 5)
    if not m.detail:
        return
    for x in (2.25, 5.15):
        for a in range(3):
            m.box(x, 6.2, 44.9, 2.3, .2, .05, "aab4b6", a*1.047, bottom=False)
    m.beam((.7, 3.4, 42.8), (6.5, 3.4, 42.8), .16, white, 6)
    for x, y in ((-9.1, 3.9), (-9.1, -1.1)):
        m.box(x, y, top, 1.2, 1.0, .8, steel, bottom=False)
    for x, y in ((-4.4, 9.1), (-8, -7.9), (6.1, -5.4)):
        for a in (0, 1.571):
            m.box(x, y, top, 1.7, .14, .16, "716d66", a, bottom=False)
    m.beam((6.1, -5.4, top), (6.1, -5.4, top+1.6), .05, steel, 5)
    m.box(6.2, 14.6, ROOF, 2.7, 2.3, .12, "cbc8bf", bottom=False)
    m.column(-12.3, -11.4, ROOF, .45, .5, "4d4b48", 10)
    for x, y in ((5.8, -12.3), (4, -12.5), (-10.8, -12)):
        m.box(x, y, ROOF, .9, .7, .6, steel, bottom=False)


def build(m):
    m.prism(WALL, -3, GRID-.45, dark, cap=False)
    # A pale concrete band separates the brick from the shadow of the roof.
    band = [(-7.62, -14.47), (-7.62, -20.08), (13.23, -20.08), (13.23, 17.3),
            (-14.84, 17.3), (-14.96, -14.47)]
    m.prism(band, GRID-.45, SLAB, shade, cap=False)
    walls = m.walls(WALL)
    punched(walls[0], 1, 1, 1, walls[0].length-1)
    punched(walls[1], 2, 7, .5, walls[1].length-.5)
    punched(walls[2], 3, 13, .5, walls[2].length-.7)
    punched(walls[4], 4, 2, walls[4].length-9.4, walls[4].length-.8)
    punched(walls[5], 5, 2, .8, walls[5].length-.8)
    if m.detail:
        for w, s in ((walls[1], 5), (walls[1], 15.5)):
            w.panel(s, .1, 3.4, 3.7, metal("77766f"), .06)
            w.box(s, 3.8, 3.7, .25, .2, shade, .1)
    ground_floor(m, *street_grid(m))
    canopy(m)
    rooftop(m)
