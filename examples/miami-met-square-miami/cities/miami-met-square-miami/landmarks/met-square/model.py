"""Met Square, 340 SE 3rd Street, Miami. A slab of staggered balconies over a cinema podium."""
from math import pi
from art import clear_glass, curtain, glass, metal, pavers, rectangle, turf, warm, water


PLACE = dict(name="Met Square", at=[-80.18854, 25.77137], group="building", angle=1.8,
             view=[3, -5, 70, 17.72, 56, 33], detail=72,
             replace=[[(-26, -35.6), (32.6, -35.6), (33.9, 25.4), (-26, 25.4)]],
             lot=dict(ground=[-27.1, -37.4, 34.9, 28.2], surface="plaza"))

WHITE = "eeece6"
SHADE = "d9d8d2"
GREY = "a19e98"
SLAB = "dfdfda"
RAIL = metal("b4bbbe")
STEEL = metal("46515a")
MESH = metal("66727a")
PANE = glass("36616b")
BLUE = glass("41607e")
DARK = glass("33434c")
LAMP = warm("747a70")
FRAME = metal("a9b1b5")

DECK, ROOF, PARAPET = 36., 144.2, 145.45
# Slab tops found in the 2018 and 2024 balcony returns. The top homes are taller.
LEVEL = [39.75+2.947*k for k in range(34)]+[140.4]

# west to east. from, to, depth, cages as (first floor, last floor, from, to)
SOUTH = [
    (-21.4, -13.1, 2.9, [(1, 5, 0, .62), (13, 18, 0, 1), (23, 26, .42, 1), (29, 34, 0, 1)]),
    (-11.6, -3.7, 2.5, [(3, 5, .3, 1), (12, 16, 0, 1), (17, 20, 0, .6)]),
    (-2.9, 5.4, 2.6, [(6, 10, 0, 1), (17, 23, 0, .62), (24, 33, 0, 1)]),
    (6.4, 15.6, 2.6, [(1, 4, 0, .55), (11, 17, 0, 1), (21, 24, .4, 1), (28, 32, 0, 1)]),
    (17., 28., 3., [(6, 9, .35, 1), (18, 23, 0, 1), (27, 30, 0, .7)]),
]
NORTH = [
    (-33.6, -20.4, 1.8, [(4, 9, 0, .55), (14, 18, .4, 1), (24, 32, 0, .5)]),
    (-6.4, -.6, 1.7, [(8, 13, 0, 1), (25, 29, 0, 1)]),
    (3.9, 12.6, 2.1, [(2, 6, 0, 1), (16, 21, .35, 1), (30, 34, 0, 1)]),
    (13.2, 21.6, 1.6, [(9, 14, 0, 1), (22, 27, 0, .65)]),
]
EAST = [
    (10., 18.7, 1.7, [(1, 2, 0, 1), (6, 8, 0, 1), (9, 12, .08, .92), (17, 20, 0, 1), (24, 26, 0, .85), (27, 29, .1, 1)]),
    (19.6, 25.4, .8, [(2, 5, 0, 1), (10, 14, 0, .8), (17, 22, 0, 1), (28, 34, 0, 1)]),
]


def block(m, w, s, e, n, z, top, tint, cap=None, base=False):
    m.box((w+e)/2, (s+n)/2, z, e-w, n-s, top-z, tint, top=cap, bottom=base)


def flat(m, w, s, e, n, z, tint):
    m.quad((w, s, z), (e, s, z), (e, n, z), (w, n, z), tint)


def occupied(side, i, k, j):
    return (side*7+i*13+k*11+j*5+(k*i)%5+(k//3)*(j+2)) % 19 < 4


def apron(wall, a, b, depth, z0, z1, tint, ends=True):
    """The street side and two returns of a balcony front."""
    m = wall.model
    path = [(a, 0), (a, depth), (b, depth), (b, 0)] if ends else [(a, depth), (b, depth)]
    for p, q in zip(path, path[1:]):
        x, y = wall.xy(*p), wall.xy(*q)
        m.quad((*x, z0), (*y, z0), (*y, z1), (*x, z1), tint)


def cage(wall, a, b, depth, z0, z1):
    """Open steel portal hung in front of several balconies."""
    m = wall.model
    out = depth+.28
    if not m.detail:
        for s in (a, b):
            wall.panel(s, z0, .42, z1-z0, STEEL, out)
        wall.panel((a+b)/2, z1-.4, b-a, .4, STEEL, out)
        return
    for s in (a, b, a+(b-a)*.7):
        wall.box(s, z0, .26, .26, z1-z0, STEEL, out)
    for s in (a, b):
        wall.box(s, z0, .22, .22, z1-z0, STEEL, .42)
        for z in (z0, z1-.3):
            wall.box(s, z, .2, out, .3, STEEL, out/2)
    for z in (z0, z1-.3):
        wall.box((a+b)/2, z, b-a, .24, .3, STEEL, out)


def stack(wall, side, i, a, b, depth, cages):
    m = wall.model
    width = b-a
    rooms = [(a+width*.31, width*.47), (a+width*.79, width*.27)]
    # The recessed glass is one strip from afar, separated by slabs up close.
    for j, (s, w) in enumerate(rooms):
        if not m.detail:
            wall.panel(s, LEVEL[1], w, ROOF-LEVEL[1]-.9, PANE, .06)
        for k in range(1, 35):
            lit = occupied(side, i, k, j)
            if m.detail or lit:
                h = 2.95 if k == 34 else 2.36
                wall.panel(s, LEVEL[k]+.03, w, h, LAMP if lit else PANE, .09)
            if m.detail and j == 0:
                wall.panel(s+w*.08, LEVEL[k]+.03, .09, 2.36, FRAME, .13)
    for k in range(1, 35):
        z = LEVEL[k]
        held = next((c for c in cages if c[0] <= k <= c[1]), None)
        if m.detail:
            p = [wall.xy(*q) for q in ((a, 0), (a, depth), (b, depth), (b, 0))]
            m.quad(*[(*q, z) for q in p], SLAB)
            u, v = (a+width*held[2], a+width*held[3]) if held else (a, a)
            if v-u < width*.9:
                apron(wall, a, b, depth, z-.24, z+.05, SLAB)
                apron(wall, a, b, depth, z+.17, z+1.12, RAIL)
            if held:
                apron(wall, u, v, depth+.2, z-.24, z+1.14, MESH)
        else:
            u, v = (a+width*held[2], a+width*held[3]) if held else (a, a)
            if v-u < width*.9:
                wall.panel((a+b)/2, z-.24, width, 1.3, RAIL, depth)
            if held:
                wall.panel((u+v)/2, z-.24, v-u, 1.36, MESH, depth+.2)
            if k % 2:
                p = [wall.xy(*q) for q in ((a, 0), (a, depth), (b, depth), (b, 0))]
                m.quad(*[(*q, z) for q in p], SLAB)
    wall.box((a+b)/2, 143.62, width+.16, depth, .36, SLAB, depth/2)
    for first, last, u, v in cages:
        cage(wall, a+width*u, a+width*v, depth, LEVEL[first]-.3,
             LEVEL[last]+1.32 if last < 34 else 143.6)


def strip(wall, side, i, s, w, first=0, last=35):
    """Punched windows in the solid bays."""
    m = wall.model
    if not m.detail:
        wall.panel(s, LEVEL[first], w, LEVEL[last-1]+2.3-LEVEL[first], PANE, .06)
    for k in range(first, last):
        lit = occupied(side, i, k, 3)
        if m.detail or lit:
            wall.panel(s, LEVEL[k]+.32, w, 2.05, LAMP if lit else PANE, .09)


def tower(m):
    plan = [(-26, 3.3), (-21.6, 3.3), (-21.6, 4.5), (28.2, 4.5), (28.2, 4), (34, 4),
            (34, 23.6), (-22, 23.6), (-22, 23.1), (-26, 23.1)]
    inner = [(-25.55, 3.75), (-21.15, 3.75), (-21.15, 4.95), (28.65, 4.95), (28.65, 4.45), (33.55, 4.45),
             (33.55, 23.15), (-21.55, 23.15), (-21.55, 22.65), (-25.55, 22.65)]
    m.prism(plan, DECK, PARAPET, WHITE, cap=False)
    m.cap(plan, PARAPET, WHITE, [inner[::-1]])
    for (a, b), (c, d) in zip(inner, inner[1:]+inner[:1]):
        m.quad((c, d, ROOF), (a, b, ROOF), (a, b, PARAPET), (c, d, PARAPET), SHADE)
    m.cap(inner, ROOF, "cfcdc4")
    south = m.wall((0, 4.5), (1, 4.5))
    north = m.wall((0, 23.6), (-1, 23.6))
    east = m.wall((34, 0), (34, 1))
    for side, (wall, rows) in enumerate(((south, SOUTH), (north, NORTH), (east, EAST))):
        for i, row in enumerate(rows):
            stack(wall, side, i, *row)
    west_bay = m.wall((-26, 3.3), (-21.6, 3.3))
    strip(west_bay, 3, 1, 2.75, 2.5)
    strip(m.wall((28.2, 4), (34, 4)), 3, 2, 2.5, 3.1)
    strip(north, 3, 3, -18.8, 1.9)
    strip(north, 3, 4, 1.8, 2.2)
    strip(m.wall((-22, 23.1), (-26, 23.1)), 3, 5, 1.7, 2.3)
    for i, s in enumerate((-12.35, -3.3, 5.9, 16.3)):
        if i != 2:
            strip(south, 3, 6+i, s, .85)
    # Double height glass opens the amenity floor to the pool.
    m.wall((-21, 4.5), (28, 4.5)).panel(24.5, DECK+.1, 48, 3.1, curtain("4a727b"), .1)
    if m.detail:
        for i in range(17):
            south.panel(-21+i*3.05, DECK+.1, .15, 3.1, FRAME, .16)


def shaft(m):
    """Elevator and stair core, forward of the north face and above the roof."""
    ring = [(10.1, 8.8), (17.4, 8.8), (17.4, 27.2), (10.1, 27.2)]
    m.prism(ring, -.5, 152.4, WHITE, cap=False)
    m.cap(ring, 152.4, WHITE, [[(10.5, 26.8), (17, 26.8), (17, 9.2), (10.5, 9.2)]])
    for a, b in zip([(10.5, 9.2), (17, 9.2), (17, 26.8), (10.5, 26.8)], [(17, 9.2), (17, 26.8), (10.5, 26.8), (10.5, 9.2)]):
        m.quad((*b, 151.05), (*a, 151.05), (*a, 152.4), (*b, 152.4), SHADE)
    flat(m, 10.5, 9.2, 17, 26.8, 151.05, "cbc9c1")
    block(m, 12.1, 15.2, 14, 24.3, 151.05, 152.5, metal("bfc4c4"))
    n = 12 if m.detail else 7
    m.column(15.3, 23.8, 151.05, .95, 3.2, metal("aeb5b6"), n)
    m.column(12.5, 23.6, 152.5, .8, 1.05, metal("aeb5b6"), n)
    if m.detail:
        m.box(15.3, 23.8, 153.2, 2.3, .5, .6, metal("858f92"))
        for s in (9.6, 10.1):
            m.box(s, 9.25, ROOF, .07, .07, 8.9, STEEL)
        for i in range(9):
            m.box(9.85, 9.25, 145+i*.9, .5, .05, .05, STEEL)


def screen(m, w, s, e, n, open_west):
    """Light metal screen. Walls have an inner face since the top is open."""
    ring = [(w, s), (e, s), (e, n), (w, n)]
    skin = metal("c2c6c4")
    for i, (a, b) in enumerate(zip(ring, ring[1:]+ring[:1])):
        if i == (1 if open_west else 3):
            continue
        m.quad((*a, 145.1), (*b, 145.1), (*b, 148.3), (*a, 148.3), skin)
        m.quad((*b, 145.1), (*a, 145.1), (*a, 148.3), (*b, 148.3), metal("a5abab"))
        if m.detail:
            wall = m.wall(a, b)
            count = round(wall.length/2.4)
            for j in range(count+1):
                wall.box(wall.length*j/count, ROOF, .11, .11, 4.12, FRAME, .07)


def rooftop(m):
    screen(m, -16.8, 9, 10.1, 18.6, True)
    screen(m, 17.4, 9.7, 31.7, 17.6, False)
    unit = metal("d3d6d2")
    for w, s, e, n, top in ((-8.7, 12.8, 1.2, 15.4, 148.8), (19.7, 12.8, 29.7, 15.4, 148.8),
                            (3.2, 15.1, 9.7, 17.9, 148.4), (-11.2, 9.7, -4.2, 11.2, 148.2),
                            (5.4, 10.2, 9.6, 12.8, 147.6), (-24.7, 10.8, -17.6, 12.4, 146.9),
                            (17.9, 20, 23.5, 23, 146.7)):
        block(m, w, s, e, n, ROOF, top, unit)
        if m.detail and e-w > 6.6:
            count = int((e-w)//2.3)
            for i in range(count):
                m.column(w+(e-w)*(i+.5)/count, (s+n)/2, top, min(.75, (n-s)*.35), .14, metal("596468"), 8)


def curtain_wall(m, a, b, z, top, tint, nx, nz):
    """Blue vision glass with a pale grid. Room lights come from the material."""
    wall = m.wall(a, b)
    wall.panel(wall.length/2, z, wall.length, top-z, tint, .05)
    if m.detail:
        for i in range(nx+1):
            wall.panel(wall.length*i/nx, z, .13, top-z, FRAME, .1)
        for j in range(1, nz):
            wall.panel(wall.length/2, z+(top-z)*j/nz-.05, wall.length, .1, FRAME, .085)


def podium(m):
    plan = [(-25.2, -33.8), (31.9, -33.8), (31.9, 4), (33.9, 4), (33.9, 25.4), (-26, 25.4), (-26, 3), (-25.2, 3)]
    inner = [(-24.8, -33.4), (31.5, -33.4), (31.5, 3.9), (-24.8, 3.9)]
    m.prism(plan, -.5, DECK, WHITE, cap=False)
    m.cap(plan, DECK, pavers("d6d0c4"))
    for a, b in zip(inner, inner[1:3]):
        x, y = (a[0]+b[0])/2, (a[1]+b[1])/2
        m.box(x, y, DECK, abs(b[0]-a[0])+.3, abs(b[1]-a[1])+.3, .95, WHITE, bottom=False)
    m.box(-25., -17, DECK, .35, 7.6, .95, WHITE, bottom=False)
    room = curtain("48698a")
    # Cinema lobby at the northwest corner and its return on the avenue.
    curtain_wall(m, (-4.3, 25.4), (-26, 25.4), .1, 34.7, room, 13, 15)
    curtain_wall(m, (-26, 25.4), (-26, 23.8), .1, 34.7, room, 1, 15)
    curtain_wall(m, (-26, 22.5), (-26, 18.6), .1, 34.7, room, 2, 15)
    curtain_wall(m, (33.9, 25.4), (17.4, 25.4), 5.4, 34.7, room, 10, 13)
    curtain_wall(m, (-11.8, -33.8), (-1.2, -33.8), 5.2, 35.6, room, 6, 13)
    curtain_wall(m, (4.4, -33.8), (11, -33.8), 5.2, 35.6, room, 4, 13)
    curtain_wall(m, (27.6, -33.8), (31.9, -33.8), 5.2, 35.6, room, 3, 13)
    curtain_wall(m, (31.9, -33.8), (31.9, -31), 5.2, 35.6, room, 2, 13)
    curtain_wall(m, (31.9, -17), (31.9, -14.9), 5.2, 35.6, room, 1, 13)
    curtain_wall(m, (31.9, -.1), (31.9, 3.7), 5.2, 35.6, room, 2, 13)
    # Textured grey theater walls, slightly proud of the glass.
    block(m, 11, -34.6, 27.6, -33.7, 5.2, 36.9, GREY)
    block(m, 31.8, -31, 32.6, -17, 5.2, 36.9, GREY)
    if m.detail:
        for i in range(1, 7):
            m.box(11+i*2.37, -34.62, 5.3, .12, .06, 31.5, "8f8d88", top=False, bottom=False)
        for i in range(1, 6):
            m.box(32.62, -31+i*2.33, 5.3, .06, .12, 31.5, "8f8d88", top=False, bottom=False)
    # Restaurants along the river side, entries and loading doors.
    shop = curtain("6a6458")
    for a, b, n in (((-11.6, -33.8), (-1.2, -33.8), 5), ((4.6, -33.8), (31.4, -33.8), 11),
                    ((31.9, -33.4), (31.9, -15.2), 7), ((33.9, 5), (33.9, 23), 6), ((33, 25.4), (18, 25.4), 6)):
        wall = m.wall(a, b)
        wall.panel(wall.length/2, .15, wall.length, 4.1, shop, .06)
        if m.detail:
            for i in range(n+1):
                wall.panel(wall.length*i/n, .1, .38, 4.2, WHITE, .14)
    m.box(17.9, -34.75, 4.35, 27, 1.9, .32, STEEL)
    m.box(-15., 26.0, 4.7, 21, 1.1, .3, STEEL)
    west = m.wall((-26, 18), (-26, 3))
    grille = metal("6d7678")
    for s, z, w, h in ((2.8, .1, 2.6, 3.1), (6.4, .1, 2.4, 3.3), (11.3, .1, 5, 4.4), (4, 27.5, 2.2, 1.2)):
        west.panel(s, z, w, h, grille, .08)
    avenue = m.wall((-25.2, 1), (-25.2, -20))
    avenue.panel(5.8, .1, 8.6, 4.2, grille, .7)
    avenue.panel(17, .1, 5.4, 4.2, shop, .08)
    curtain_wall(m, (-25.2, -14), (-25.2, -20.6), 5.2, 35.4, room, 4, 13)
    m.box(-27.6, -8.3, 4.7, 3.2, 7.4, .35, SLAB)
    # Blank vertical sign frame on the corner fin.
    m.box(-26.25, 23.15, 0, .5, 1.25, 35, WHITE, bottom=False)
    m.box(-26.65, 23.15, 11, .3, .95, 13, metal("858b8e"))
    # The porte cochere has its own flat roof.
    block(m, 19.4, 25.5, 36, 32.6, 4.45, 5., SLAB, base=True)
    for x in (20.4, 27.6, 34.9):
        m.box(x, 31.6, -.1, .55, .55, 4.55, WHITE, top=False, bottom=False)
    for x in (23, 31):
        m.light(x, 29, 3.9, 6, "ffd49a")
    m.light(-15, 27.4, 4.2, 9, "ffd9a6")
    m.light(18, -35.7, 4.1, 7.5, "ffcf94")


def plant(m):
    """Open chiller court on the southwest corner."""
    w, s, e, n = -26.1, -35.6, -12, -20.8
    top, floor = 39.35, 34.4
    ring = [(w, s), (e, s), (e, n), (w, n)]
    wall = [(w+.7, s+.7), (e-.7, s+.7), (e-.7, n-.7), (w+.7, n-.7)]
    m.prism(ring, 5.1, top, GREY, cap=False)
    m.cap(ring[::-1], 5.1, SHADE)
    m.cap(ring, top, "b5b2ab", [wall[::-1]])
    for a, b in zip(wall, wall[1:]+wall[:1]):
        m.quad((*b, floor), (*a, floor), (*a, top), (*b, top), GREY)
    # The podium deck stays beneath the court.
    flat(m, w+.7, s+.7, e-.7, n-.7, DECK+.06, "85827c")
    block(m, w+1.2, s+1.6, e-.4, n, -.5, 5.1, SHADE)
    for a, b in (((w, s), (e, s)), ((w, n), (w, s))):
        face = m.wall(a, b)
        face.panel(face.length/2, 31.2, face.length*.68, 3.3, STEEL, .05)
        face.panel(face.length/2, .1, face.length*.8, 4.3, curtain("6a6458"), -1.13 if a[1] == s else -1.1)
        if m.detail:
            for i in range(1, 8):
                face.panel(face.length*(.16+.085*i), 31.2, .11, 3.3, GREY, .08)
    case = metal("d1d2cc")
    fan = metal("5a6466")
    for x in (-21.6, -16.1):
        block(m, x-2.15, -33.1, x+2.15, -27.4, DECK+.06, 39.3, case)
        for i in range(1 if not m.detail else 2):
            m.column(x, -30.2, 39.3, 1.85 if i == 0 else .4, .16+.1*i, fan if i == 0 else case, 14 if m.detail else 8)
        if m.detail:
            for a in range(3):
                m.box(x, -30.2, 39.47, 3.4, .3, .05, case, angle=a*pi/3, bottom=False)
    block(m, -24.2, -25.7, -14, -22.6, DECK+.06, 37.6, case)
    for x in (-22.4, -19.1, -15.8):
        m.column(x, -24.15, 37.6, 1.15, .14, fan, 10 if m.detail else 6)


def pool(m):
    z = DECK+.18
    coping = pavers("e6dfd1")
    blue = water("45c1d3")
    # Two offset basins meet below a dark portal.
    m.prism([(-11.9, -18.9), (-4.2, -18.9), (-4.2, -21.3), (7.4, -21.3), (7.4, -18.9), (15.4, -18.9),
             (15.4, -11.4), (4.6, -11.4), (4.6, -13.2), (1.5, -13.2), (1.5, -11.4), (-11.9, -11.4)],
            DECK, z, coping)
    flat(m, -11.2, -18.2, -3.5, -12.1, z+.05, blue)
    flat(m, -3.5, -20.6, 6.7, -13.9, z+.05, blue)
    flat(m, 6.7, -18.2, 14.7, -12.1, z+.05, blue)
    frame = "5d5a56"
    block(m, 2.6, -21.3, 3.7, -12.2, 38.8, 39.6, frame, base=True)
    for y in (-21, -12.5):
        m.box(3.15, y, DECK, 1.1, .6, 2.8, frame, top=False, bottom=False)
    if m.detail:
        for i in range(9):
            m.box(-10.2+i*1.32, -7.4, DECK+.3, .66, 1.8, .2, "f7f5ee")
            m.box(-10.2+i*1.32, -3.4, DECK+.3, .66, 1.8, .2, "f7f5ee")
        for i in range(5):
            for x in (-13.7, 17.):
                m.box(x, -17.6+i*1.35, DECK+.3, 1.8, .66, .2, "f7f5ee")
        for i in range(9):
            if abs(i-4) > 1:
                m.box(-9+i*2.1, -24, DECK+.3, .66, 1.8, .2, "f7f5ee")


def terrace(m):
    lawn, hedge = turf("7ba052"), turf("4f7b3d")
    for w, s, e, n in ((-20.2, -8.8, -13.2, -.8), (-11, -8.8, 2.8, -1.2), (23.1, -17.4, 26.3, .4)):
        flat(m, w, s, e, n, DECK+.08, lawn)
    beds = [(-12.7, -8.8, -11.2, -1.2), (3.2, -8.8, 5, -1.2), (7, -8.9, 10.1, -1), (13.7, -8.9, 16.9, -1),
            (-22, -19.6, -19.2, -8.4), (-19.2, -20.4, -13.6, -18.6), (-11.6, -30.6, -2.4, -27.8),
            (4.8, -30.2, 17.2, -27.4), (20.3, -17.6, 22.9, 1.6), (29.2, -30, 31.4, -15.6)]
    for w, s, e, n in beds:
        block(m, w, s, e, n, DECK, DECK+.85, SHADE, hedge)
    palms = [(-1.9, -12.5, 5.2), (19, -12.2, 5.8), (-20.7, -17.5, 5.2), (-20.4, -14, 5.7), (-20.8, -10.4, 5.3),
             (-17.6, -19.5, 5.9), (-14.6, -19.5, 5.6), (-10.6, -28.4, 5.2), (-7.4, -29.4, 5.5), (-4.1, -28.7, 4.8),
             (5.8, -28.6, 5.6), (9.2, -29, 5.9), (12.4, -28.2, 5.2), (16, -28.4, 5.3), (21.6, -16, 5.8),
             (21.4, -12, 5.2), (21.7, -8.4, 5.4), (21.5, -4.6, 6), (21.6, -.6, 5.1), (30.2, -17, 5.6),
             (30.6, -20.5, 5.2), (30.3, -24.2, 5.7), (30.7, -28.5, 5.5), (22.4, -32, 3.6), (28, -32, 3.4)]
    for i, (x, y, h) in enumerate(palms):
        if m.detail or i % 2 == 0:
            m.tree(x, y, DECK+.3, h, "palm")
    # Plant and stair blocks rise through the terrace.
    block(m, -25.8, -13.2, -22.1, 1.5, 4, 40.1, WHITE, "d9d2c3")
    block(m, -1, -36.5, 4.2, -27.6, -.5, 40.05, SHADE, "d9d2c3")
    block(m, 26.9, -14.7, 33, -.2, -.5, 41.1, WHITE, "d9d2c3")
    # Shaded summer kitchen.
    block(m, 18.8, -29.7, 26.5, -18.7, 39.45, 40.05, "f3f0e8", base=True)
    for x in (19.8, 25.5):
        for y in (-28.4, -20):
            m.box(x, y, DECK, .7, .7, 3.5, SHADE, top=False, bottom=False)
    block(m, 21.2, -26.5, 24.2, -22, DECK, 37.1, GREY)
    m.box(-5.2, 1.0, 38.4, 15, 3.4, .12, glass("6b9da0"))
    if m.detail:
        for i in range(6):
            m.box(-12.4+i*2.88, -.5, DECK, .12, .12, 2.4, STEEL, top=False, bottom=False)
            m.box(-12.4+i*2.88, 1.0, 38.2, .12, 3.4, .2, STEEL)
        for i, (x, y) in enumerate(((19.6, -32.2), (24.6, -31.8), (28.5, -26.4), (28.4, -21.4))):
            m.box(x, y, DECK+.6, 1.5, .9, .12, "c88443")
    for x, y in ((-9.8, -9.7), (3.4, -9.7), (16.8, -9.7), (-16.5, -8)):
        m.light(x, y, DECK+2.6, 5, "ffdca6")


def build(m):
    podium(m)
    tower(m)
    shaft(m)
    rooftop(m)
    plant(m)
    pool(m)
    terrace(m)
