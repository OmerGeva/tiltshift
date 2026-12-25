"""246 Second Street. Local metres, +Y faces Second Street. See source.json."""
from art import edges, glass, metal, rectangle, scale, warm, window

PLACE = dict(name='246 Second Street', at=[-122.39738812, 37.78576057], angle=-45,
             group='building', order=60, view=[0, 0, 29, 18.3, 52, -65], detail=54,
             replace=[[[-17.3, -12.1], [16.9, -12.1], [16.9, 10], [14, 13.4], [-14, 13.4], [-17.3, 10]]])

BASE = 13.3          # podium cornice and rear terrace
FLOOR = 3.03         # thirteen residential floors above it
WING = 43.7          # low side wings stop after ten floors
BAY = 50.1           # front, rear and corner bays stop after twelve
RIM = 54.1           # main parapet
EAVE, PEAK = 56.75, 60.2

STUCCO, SHADE, TRIM = 'dcbc86', 'bc9c6b', 'e2cfa8'
STONE, LEDGE = 'cdb890', 'dfd0ae'
PANE, DOOR, FRAME = glass('71867f'), glass('4f5f60'), 'b3b8ac'
RAIL = metal('b9b6a8')
DECK, HIP = 'aaa498', '928c86'


def pane(n, k):
    """The same few rooms are occupied at both levels of detail."""
    h = (n*7919 + k*104729 + n*k*613) % 97
    return warm('9c9a80') if h < 9 else window('8c9a8c') if h < 17 else PANE


def build(m):
    serial = 0

    def skin(path, lo, hi, paint=STUCCO):
        for (ax, ay), (bx, by) in zip(path, path[1:]):
            m.quad((ax, ay, lo), (bx, by, lo), (bx, by, hi), (ax, ay, hi), paint)

    def column(wall, s, width, floors, sill=.95, height=1.65, lights=2):
        """One stack of windows, with a light painted frame."""
        nonlocal serial
        serial += 1
        for k in floors:
            z = BASE + k*FLOOR + sill
            if m.detail:
                wall.panel(s, z-.09, width+.18, height+.18, FRAME, .04)
            wall.panel(s, z, width, height, pane(serial, k), .085)
            if m.detail:
                for j in range(1, lights):
                    wall.panel(s-width/2+width*j/lights, z, .08, height, FRAME, .125)

    def balconies(wall, s, width, depth, floors, back=0.):
        """A door wall, then a slab and guard. The slab starts at 'back'."""
        nonlocal serial
        serial += 1
        for k in floors:
            z = BASE + k*FLOOR
            wall.panel(s, z+.12, width*.72, 2.25, pane(serial, k) if k % 3 == 1 else DOOR, back+.06)
            wall.box(s, z-.12, width, depth, .24, TRIM, back+depth/2)
            wall.panel(s, z+1.02, width, .1, RAIL, back+depth+.02)
            if m.detail:
                wall.panel(s, z+.14, width, .07, RAIL, back+depth+.02)
                count = round(width/.36)
                for j in range(count+1):
                    wall.panel(s-width/2+.04+(width-.08)*j/count, z+.2, .065, .84, RAIL, back+depth+.02)
                for e in (-1, 1):
                    wall.box(s+e*(width/2-.04), z+1.02, .07, depth, .1, RAIL, back+depth/2)

    # Podium. It follows the wings and bays, and runs on behind as a terrace.
    corner = [(17.85, 8.9), (17.3, 11.3), (15.3, 13), (12.8, 13.6), (9.2, 13.6), (9.2, 14.55)]
    left = [(-x, y) for x, y in corner[::-1]]
    plan = [(-15.9, -16.3), (15.9, -16.3), (17.85, -14.7)] + corner + left + [(-17.85, -14.7)]
    m.prism(plan, -3, 12.7, STONE, cap=False)
    for lo, hi, k in ((10.75, 11.15, 1.016), (11.15, 11.45, 1.027), (12.55, 12.9, 1.02), (12.9, BASE, 1.036)):
        m.prism(scale(plan, k, 0, -.8), lo, hi, LEDGE, cap=False if hi == 11.15 or hi == 12.9 else LEDGE)
    rear = [(-17.75, -6.6), (-17.75, -14.7), (-15.85, -16.2), (15.85, -16.2), (17.75, -14.7), (17.75, -6.6)]
    skin(rear, BASE, BASE+.75, STONE)
    skin([(x*.985, y*.985) for x, y in rear[::-1]], BASE, BASE+.75, STONE)
    for a, b in zip(rear, rear[1:]):
        c, d = (tuple(q*.985 for q in p) for p in (a, b))
        m.quad((*a, BASE+.75), (*b, BASE+.75), (*d, BASE+.75), (*c, BASE+.75), LEDGE)

    # Tall slots in groups under the cornice, over a glazed street floor.
    front = [m.wall((9.2, 14.55), (-9.2, 14.55)), m.wall((12.8, 13.6), (9.2, 13.6)),
             m.wall((-9.2, 13.6), (-12.8, 13.6))]
    for wall, spots in ((front[0], (1.5, 2.85, 4.2, 6.35, 7.8, 9.2, 10.6, 12.05, 14.2, 15.55, 16.9)),
                        (front[1], (1.1, 2.5)), (front[2], (1.1, 2.5))):
        for i, s in enumerate(spots):
            wall.panel(s, 4.9, .82, 5.2, warm('a39878') if i in (4, 9) else DOOR, .05)
            if m.detail:
                wall.panel(s, 7.35, .82, .3, SHADE, .09)
        wall.panel(wall.length/2, 4.05, wall.length, .32, LEDGE, .09)
    for s, w in ((2.85, 3.5), (15.55, 3.5)):
        front[0].panel(s, .45, w, 3.1, DOOR, .05)
        if m.detail:
            for j in (1, 2):
                front[0].panel(s-w/2+w*j/3, .45, .12, 3.1, FRAME, .09)
    front[0].panel(9.2, .1, 4.4, 3.4, warm('b7a27a'), .05)
    front[0].box(9.2, 3.5, 5.2, 1.3, .28, metal('756b5b'), .65)
    if m.detail:
        for s in (7.75, 9.2, 10.65):
            front[0].panel(s, .1, .12, 3.4, FRAME, .09)
    for a, b in ((corner[0], corner[1]), (corner[1], corner[2]), (corner[2], corner[3]),
                 (left[2], left[3]), (left[3], left[4]), (left[4], left[5])):
        wall = m.wall(a, b)
        wall.panel(wall.length/2, 4.9, .95, 5.2, DOOR, .05)
        wall.panel(wall.length/2, .6, 1.5, 2.9, DOOR, .05)
    back = m.wall((-15.9, -16.3), (15.9, -16.3))
    back.row(8, 5.2, 1.7, 1.5, DOOR, 1.2, .05)
    back.row(8, 8.6, 1.7, 1.5, DOOR, 1.2, .05)

    # The square main shaft, its shallow roof well and parapet.
    shaft = [(-13.2, -13.2), (13.2, -13.2), (13.2, 13.2), (-13.2, 13.2)]
    inner = scale(shaft, .962)
    m.prism(shaft, BASE, RIM, STUCCO, cap=False)
    m.cap(shaft, RIM, LEDGE, [inner[::-1]])
    m.prism(inner[::-1], 53.1, RIM, TRIM, cap=False)
    m.cap(inner, 53.1, DECK)
    for w in m.walls(shaft):
        w.panel(w.length/2, 53.42, w.length, .3, TRIM, .1)
        if m.detail:
            w.panel(w.length/2, BAY-.35, w.length, .16, SHADE, .05)

    # Front and rear bays. The balcony stacks sit in full-height recesses.
    whole = range(12)
    for sign, y0, y1 in ((1, 13.2, 14.55), (-1, -13.2, -14.6)):
        def turn(points):
            return [(sign*x, y) for x, y in points]
        for p, q in ((9.2, 4.9), (1.7, -1.7), (-4.9, -9.2)):
            path = turn([(p, y0), (p, y1), (q, y1), (q, y0)])
            skin(path, BASE, BAY)
            m.cap(path if sign > 0 else path, BAY, LEDGE)
            wall = m.wall(path[1], path[2])
            column(wall, wall.length/2, 2.0 if p != 1.7 else 1.7, whole)
            if m.detail:
                for k in range(1, 12):
                    wall.panel(wall.length/2, BASE+k*FLOOR-.04, wall.length, .07, SHADE, .03)
        for p, q in ((4.9, 1.7), (-1.7, -4.9)):
            path = turn([(p, y0), (q, y0)])
            wall = m.wall(*path)
            balconies(wall, wall.length/2, wall.length-.04, abs(y1-y0)+.05, whole)
            wall.box(wall.length/2, BAY-.55, wall.length, abs(y1-y0), .55, STUCCO, abs(y1-y0)/2, LEDGE)
        top = m.wall(*turn([(13.2, y0), (-13.2, y0)]))
        for s in (3, 7.2, 11.2, 15.2, 19.2, 23.4):
            column(top, s, 1.7, (12,), sill=.8)

    # Two lower wings, each with a faceted front corner and wrapping glass.
    ring = [(13.2, -6.5), (16.6, -6.5), (17.85, -5.2), (17.85, -3.85), (16.7, -3.85), (16.7, -.25),
            (17.85, -.25), (17.85, 3.65), (16.7, 3.65), (16.7, 7.25), (17.85, 7.25)] + corner[:5] + [(9.2, 13.2)]
    for sign in (1, -1):
        def turn(points):
            path = [(sign*x, y) for x, y in points]
            return path if sign > 0 else path[::-1]
        path = turn(ring)
        skin(path, BASE, WING)
        roof = path + turn([(9.2, 13.2), (13.2, 13.2), (13.2, -6.5)])[1:-1]
        m.cap(roof, WING-.45, DECK)
        low = range(10)
        # Parapet and its inner face, along the outer line without the recesses.
        rim = [(13.2, -6.5), (16.6, -6.5), (17.85, -5.2)] + corner[:5]
        inset = [(13.2, -6.15), (16.45, -6.15), (17.5, -5.05), (17.5, 8.85), (16.98, 11.1), (15.15, 12.66),
                 (12.75, 13.25), (9.2, 13.25)]
        for a, b, c, d in zip(rim, rim[1:], inset, inset[1:]):
            f = [(*a, WING), (*b, WING), (*d, WING), (*c, WING)]
            g = [(*d, WING-.45), (*c, WING-.45), (*c, WING), (*d, WING)]
            for face in (f, g):
                points = [(sign*x, y, z) for x, y, z in face]
                m.quad(*(points if sign > 0 else points[::-1]), LEDGE)
        side = m.wall(*turn([(16.7, -5.2), (16.7, 8.9)]))
        def at(y):
            return y+5.2 if sign > 0 else 8.9-y
        for y in (-2.05, 5.45):
            balconies(side, at(y), 3.56, 1.85, low)
            side.box(at(y), WING-.55, 3.6, 1.15, .55, STUCCO, .575, LEDGE)
        side = m.wall(*turn([(17.85, -5.2), (17.85, 8.9)]))
        column(side, at(1.7), 1.6, low)
        for i in range(3):
            facet = m.wall(*turn(corner[i:i+2]))
            broad = i < 2
            column(facet, facet.length/2, facet.length-.12 if broad else 1.15, low, .85, 1.8, 2)
        column(m.wall(*turn(corner[3:5])), 1.8, 1.45, low)
        if m.detail:
            for a, b in zip(corner, corner[1:4]):
                facet = m.wall(*turn([a, b]))
                for k in range(1, 10):
                    facet.panel(facet.length/2, BASE+k*FLOOR-.04, facet.length, .07, SHADE, .03)

        # Rear corner bay, then the two balcony stacks that carry on above.
        path = turn([(13.2, -13.5), (14.53, -13.5), (14.53, -7.6), (13.2, -7.6)])
        skin(path, BASE, BAY)
        m.cap(path, BAY, LEDGE)
        wall = m.wall(path[1], path[2])
        for s in (1.6, 4.3):
            column(wall, s, 1.5, whole)
        upper = m.wall(*turn([(13.2, -13.2), (13.2, 13.2)]))
        def up(y):
            return y+13.2 if sign > 0 else 13.2-y
        for y in (-2.05, 3.9):
            balconies(upper, up(y), 3.6, 1.2, (11, 12))
            upper.panel(up(y), WING, 2.6, 2.2, DOOR, .06)
        for y in (1, 7.2, 10.8):
            column(upper, up(y), 1.5, (10, 11, 12), sill=.8)
        for y in (-11.8, -9.1):
            column(upper, up(y), 1.5, (12,), sill=.8)
    for x in (-11.2, 11.2):
        a, b = (x-2, -13.2), (x+2, -13.2)
        column(m.wall(a, b), 2, 1.5, whole)
        a, b = (x+2, 13.2), (x-2, 13.2)
        column(m.wall(a, b), 2, 1.5, (10, 11), sill=.8)

    # The recessed penthouse and its broad pyramid roof.
    house = rectangle(0, 0, 17.8, 17.8)
    eave = rectangle(0, 0, 18.8, 18.8)
    m.prism(house, 53.1, EAVE-.3, TRIM, cap=False)
    m.prism(eave, EAVE-.3, EAVE, LEDGE, cap=False)
    for a, b in edges(eave):
        m.tri((*a, EAVE), (*b, EAVE), (0, 0, PEAK), HIP)
    for w in m.walls(house):
        for s in (3.4, 14.4):
            w.panel(s, 53.75, 2.6, 1.9, metal('77746b'), .06)
            if m.detail:
                for j in range(5):
                    w.panel(s, 53.9+j*.36, 2.5, .1, metal('a19c8f'), .11)
    m.column(-2, -3.4, 58.4, .5, 1.75, metal('9d9b95'), 8)
    m.column(-2, -3.4, 60.15, .68, .35, metal('77736c'), 8)
    m.column(-1, 5, 57.9, .22, 1.1, metal('9d9b95'), 6)
    # Slim davits stand along the roof edge.
    for x, y in ((-5, 11.8), (-.8, 11.8), (1, 11.8), (5.2, 11.8), (-11.2, -4.5), (11.2, -5)):
        m.box(x, y, 53.1, .16, .16, 4.05, metal('c8c5bc'))
