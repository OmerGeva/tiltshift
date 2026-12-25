"""North Tower, Park Towne Place. Local X runs along the slab, toward the southeast."""
from art import ashlar, brick, clear_glass, glass, metal, warm


PLACE = dict(name="Park Towne Place · North Tower", at=[-75.1766995, 39.9610758],
             angle=-36.7, group="attraction", view=[2, 0, 25, 17.95, 62, 246], detail=60,
             replace=[[-30.75, -10.25, 30.75, 10.25]],
             lot=dict(ground=[-32, -12.6, 38.8, 12.6], surface="plaza"))

BRICK = brick("dccba9")
BUFF = brick("cdbb9a")
CONCRETE = "d9d5ca"
SOFFIT = "aaa59a"
TRIM = metal("e9ebe8")
SILL = metal("99a1a3")
PANE = glass("3f5d69")
DOOR = glass("2f444e")
ROOM = warm("8c9a92")
ROOM_COOL = warm("9a9384")
RAIL = clear_glass("a9ced4")
MEMBRANE = "e9e8e3"
EQUIPMENT = metal("a6acab")
DARK = "4c4f4e"
PAVING = "c3b9a7"

L, W, ROOF = 61.5, 20.5, 49.05       # roof edge, from lidar
FIRST, STOREY = 3.05, 2.65           # slab levels, fitted to the balcony returns
SILL_UP, HEAD = .78, 2.36
BAYS, END = 12, .55
BALCONIES = (-20.25, 22.2)           # centers on the X axis, both long sides
STACKS = (48.1, 37.5, 26.9, 16.3)    # canopy above each pair of balconies
BALCONY, REACH = 6.7, 1.82
SPAN = (L-2*END)/BAYS


def level(floor):
    return 0 if floor == 0 else FIRST+(floor-1)*STOREY


def rooms(side, floor):
    """Occupied rooms: (bay, first light, lights, paint). Same at both scales."""
    for bay in range(BAYS):
        n = (bay*37+floor*61+side*89+bay*floor*13+floor*floor*7) % 97
        if n < 17:
            yield bay, n % 3, 1+(n % 2), ROOM if n % 5 else ROOM_COOL


def long_side(m, face, side):
    # The ribbons sit in the wall plane. Each brick spandrel stands proud of them.
    middle = L/2
    bottom = 0
    for floor in range(18):
        z = level(floor)
        sill, head = z+SILL_UP, z+HEAD
        face.panel(middle, sill, L-2*END, head-sill, PANE, 0)
        face.box(middle, bottom, L, .24, sill-bottom, BRICK, .0, SILL)
        face.panel(middle, head-.03, L-2*END, .13, TRIM, .135)
        for bay, light, count, paint in rooms(side, floor):
            left = END+SPAN*(bay+(light+.05)/4)
            face.panel(left+SPAN*(count-.1)/8, sill+.05, SPAN*(count-.1)/4, head-sill-.1, paint, .035)
        if m.detail:
            face.panel(middle, sill-.11, L-2*END, .11, SILL, .135)
            for i in range(BAYS*4+1):
                post = i % 4 == 0
                face.panel(END+i*SPAN/4, sill, .2 if post else .085, head-sill, TRIM, .07)
        elif floor % 2 == 0:
            for i in range(BAYS+1):
                face.panel(END+i*SPAN, sill, .24, head-sill, TRIM, .07)
        bottom = head
    face.box(middle, bottom, L, .24, ROOF-.2-bottom, BRICK, 0)
    face.box(middle, ROOF-.2, L+.3, .5, .2, TRIM, 0)
    for s in (END/2, L-END/2):       # brick returns close both ends of every ribbon
        face.box(s, 0, END, .2, ROOF-.02, BRICK, 0)


def balconies(m, face, sign):
    for x in BALCONIES:
        s = L/2+x*sign
        for top in STACKS:
            face.box(s, top-.2, BALCONY, REACH, .2, CONCRETE, REACH/2+.1, SOFFIT)
            for z in (top-STOREY, top-2*STOREY):
                face.box(s, z-.24, BALCONY, REACH, .24, CONCRETE, REACH/2+.1, SOFFIT)
                for e in (-1, 1):
                    face.box(s+e*(BALCONY/2-.08), z, .16, REACH, .98, CONCRETE, REACH/2+.1)
                front = REACH+.05
                face.panel(s, z+.1, BALCONY-.32, .84, RAIL, front)
                face.box(s, z+1, BALCONY, .08, .07, TRIM, front)
                if m.detail:
                    face.panel(s, z+.04, BALCONY-.7, 2.14, DOOR, .15)
                    for i in range(5):
                        face.panel(s+(i-2)*1.5, z+.04, .1, 2.14, TRIM, .18)
                    for i in range(1, 5):
                        face.panel(s-BALCONY/2+BALCONY*i/5, z, .06, 1, TRIM, front+.03)


def end_wall(m, face, columns, seed):
    face.panel(W/2, 0, W, ROOF, BRICK, .01)
    face.box(W/2, ROOF-.2, W-.5, .3, .2, TRIM, 0)
    for floor in range(1, 18):
        z = level(floor)+.86
        for i, s in enumerate(columns):
            occupied = (floor*23+i*41+seed*17+floor*floor*3+floor*i*7) % 37 < 6
            if m.detail:
                face.panel(s, z-.08, 1.92, 1.56, TRIM, .03)
            face.panel(s, z, 1.76, 1.4, ROOM if occupied else PANE, .06)
            if m.detail:
                face.panel(s, z, .07, 1.4, TRIM, .09)
                face.box(s, z-.16, 2.02, .2, .1, SILL, .05)


def entrance(m, face):
    # The canopy faces the lane at the southeast end.
    m.box(34.7, .4, .02, 7.7, 9.4, .06, PAVING, bottom=False)
    face.panel(W/2+.4, .1, 6.8, 2.62, TRIM, .04)
    face.panel(W/2+.4, .18, 6.5, 2.45, warm("a29d8d"), .08)
    if m.detail:
        for i in range(5):
            face.panel(W/2+.4+(i-2)*1.6, .18, .09, 2.45, TRIM, .12)
        for e in (-1, 1):
            face.panel(W/2+.4+e*4.15, .05, 1.3, 2.75, "ebe8df", .05)
    m.box(33.95, .4, 3.02, 6.2, 6.1, .34, TRIM, top="8d8e89")
    for y in (-2.2, 3):
        m.box(36.55, y, .08, .24, .24, 2.94, TRIM, top=False, bottom=False)
    m.light(34, .4, 2.8, 7, "ffd7a0")


def rooftop(m):
    # Screened mechanical floor with an open well. Lidar gives the levels.
    top, base = 54.8, ROOF
    x0, x1, y0, y1 = -14, 18, -3.85, 3.95
    a0, a1, b0, b1 = -7, 2, -1.9, 3
    outer = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    well = [(a0, b0), (a0, b1), (a1, b1), (a1, b0)]
    m.prism(outer, base, top, BUFF, cap=False)
    m.cap(outer, top, MEMBRANE, holes=[well])
    m.sides(well, base+1, well, top, BUFF)
    m.cap(well[::-1], base+1, DARK)
    m.box(-1.6, .4, base+1, 4.4, 3.9, 4.3, EQUIPMENT, bottom=False)
    m.column(-1.6, .4, base+5.3, 1.45, .22, DARK, 16 if m.detail else 8, cap="70777a")
    m.box(-10, -2.05, top, 1.7, 1.3, 1.25, BUFF, bottom=False)
    m.box(-7.6, -1.05, top, 1.0, 2.6, 1.05, EQUIPMENT, bottom=False)
    for x, y in ((6, 0), (11.2, -.9), (12.2, 1.4)):
        m.box(x, y, top, .85, 1.2, .95, EQUIPMENT, bottom=False)
    front, back = m.walls(outer)[0], m.walls(outer)[2]
    for face, places in ((front, (12.5, 24)), (back, (18.5,))):
        for s in places:
            face.panel(s, base+.35, 1.5, top-base-.8, DARK, .04)
            if m.detail:
                for i in range(6):
                    face.panel(s, base+.7+i*.72, 1.5, .1, EQUIPMENT, .07)
    if m.detail:
        for face in m.walls(outer):
            face.panel(face.length/2, top-.2, face.length, .2, TRIM, .05)
            for i in range(1, int(face.length/3.6)):
                face.panel(i*3.6, base, .06, top-base-.2, "a89778", .03)
        for x in (-27, 26):
            for y in (-6, 0, 6):
                m.box(x, y, base, .7, .7, .35, DARK, bottom=False)
        for x in range(-24, 26, 7):
            m.column(x, -7.2, base, .14, .75, EQUIPMENT, 6)
            m.column(x+2, 7.2, base, .14, .6, EQUIPMENT, 6)


def build(m):
    outline = [(-L/2, -W/2), (L/2, -W/2), (L/2, W/2), (-L/2, W/2)]
    m.cap(outline, ROOF-.08, MEMBRANE)
    south, east, north, west = m.walls(outline)
    long_side(m, south, 0)
    long_side(m, north, 1)
    balconies(m, south, 1)
    balconies(m, north, -1)
    end_wall(m, east, (8.9, 12.4), 1)
    end_wall(m, west, (6.2, 10.0, 13.4), 2)
    entrance(m, east)
    rooftop(m)
