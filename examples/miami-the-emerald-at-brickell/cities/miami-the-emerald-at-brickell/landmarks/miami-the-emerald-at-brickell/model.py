"""The Emerald at Brickell. White balconies over a garage with a curved metal screen."""
from math import cos, sin, radians
from art import curtain, glass, metal, warm, washed


# Local +X runs southwest along the tower. Local -Y faces the curved entrance.
PLACE = dict(name="The Emerald at Brickell", at=[-80.19023044, 25.75960416],
             group="attraction", angle=220.7, view=[-3, -3, 41, 18.3, 55, 202], detail=84,
             replace=[[[-32.6, 14.4], [-32.6, 8.7], [-26.7, -.5], [-24.5, -3.4], [-17.3, -13.4],
                       [-13.6, -18.0], [-9.7, -22.4], [-5, -25.1], [2, -25.1], [3.7, -28.4],
                       [24.5, -19.3], [24.2, -16.7], [21.7, 14.4]]],
             lot=dict(surface="plaza",
                      ground=[[-33.5, 15.4], [-33.6, 8.4], [-27.6, -.9], [-25.3, -4], [-18.1, -14],
                              [-14.6, -18.4], [-10.5, -23.1], [-5.2, -26.2], [1.2, -26.3],
                              [3.2, -29.7], [25.6, -19.9], [25.3, -16.6], [22.8, 15.4]]))

WHITE = "e7ebe4"
SHADE = "cfd6cf"
CONCRETE = "c3c8c2"
DECK = "bfc1b8"
GREEN = glass("7fb0a0")
SLIT = glass("5b8a8c")
DARK = glass("26363a")
RAIL = glass("c6dcd5")
FRAME = metal("dfe5df")
TEAL = "139a78"
SILVER = metal("c5cacc")
TAUPE = metal("a59b8d")
LAMP = warm("ffd9a0")

FLOORS = [23.6] + [26.4+2.99*i for i in range(15)] + [71.5, 74.7, 78]
LOWER = [5.4, 8.4, 11.4, 14.4, 17.4, 20.5]
DECK_Z, ROOF = 23.6, 83.3
BODY = [(-16.1, -13.4), (17.3, -13.4), (17.3, 9.65), (-31.4, 9.65), (-25.4, .3), (-23.3, -2.6)]
CROWN = [(-17.3, -13.4), (17.3, -13.4), (17.3, 9.65), (-16.7, 9.65), (-16.7, 11.3), (-29.5, 11.3),
         (-32.7, 8.7), (-26.7, -.5), (-24.5, -.5), (-24.5, -3.4)]
GARAGE = [(-32.5, 14.4), (-32.5, 9.2), (-28.5, 9), (-16.5, -8), (-16.5, -13.3), (2, -13.3), (2, -25),
          (3.7, -28.4), (24.5, -19.3), (24.2, -16.7), (21.7, 14.4)]


def drum(r, n, first=182, last=288):
    return [(-1.9+r*cos(radians(first+(last-first)*i/n)), -12.9+r*sin(radians(first+(last-first)*i/n)))
            for i in range(n+1)]


def balcony(m, path, z, rail=RAIL):
    """A folded slab. The path starts and ends at the wall, so only its outer edge is drawn."""
    pairs = list(zip(path, path[1:]))
    for i, (a, b) in enumerate(pairs):
        m.quad((*a, z-.22), (*b, z-.22), (*b, z+.1), (*a, z+.1), WHITE)
        if not m.detail and i in (0, len(pairs)-1):
            continue
        m.quad((*a, z+.1), (*b, z+.1), (*b, z+1.06), (*a, z+1.06), rail)
        if m.detail:
            m.quad((*a, z+1.06), (*b, z+1.06), (*b, z+1.15), (*a, z+1.15), FRAME)
    m.cap(path, z+.1, CONCRETE)
    if not m.detail:
        return
    m.cap(path, z-.22, SHADE)
    for i in range(len(m.faces)-(len(path)-2), len(m.faces)):
        a, b, c, tint = m.faces[i]
        m.faces[i] = a, c, b, tint


def occupied(face, bay, floor):
    n = (face*7919+bay*104729+floor*1299709+1) & 0xffffffff
    n = ((n ^ n >> 15)*0x2c1b3c6d) & 0xffffffff
    n = ((n ^ n >> 12)*0x297a2d39) & 0xffffffff
    return (n ^ n >> 15) % 100 < 17


def glazing(m, wall, key, s0, s1, floors, out=.05, bays=2):
    """Dark full-height glass, crossed by slabs, with a few lit rooms."""
    top = 82.5 if floors[-1] > 70 else 23.5
    wall.panel((s0+s1)/2, floors[0]+.1, s1-s0, top-floors[0], GREEN, out)
    width = (s1-s0)/bays
    for i in range(bays):
        s = s0+(i+.5)*width
        for f, z in enumerate(floors):
            if occupied(key, i, f):
                wall.panel(s, z+.2, width*.8, 2.25, LAMP, out+.03)
        if m.detail:
            wall.panel(s0+i*width, floors[0], .13, top-floors[0], FRAME, out+.06)
            wall.panel(s, floors[0], .08, top-floors[0], FRAME, out+.06)


def bands(m, wall, s0, s1, floors, out):
    """Spandrels for glass bays with no balcony."""
    if not m.detail:
        return
    for z in floors:
        wall.panel((s0+s1)/2, z-.28, s1-s0, .42, WHITE, out)


def garage(m):
    m.prism(GARAGE, 0, DECK_Z, WHITE, cap=DECK)
    rim = [((-32.5, 14.4), (-32.5, 9.2)), ((2, -25), (3.7, -28.4)), ((3.7, -28.4), (24.5, -19.3)),
           ((24.5, -19.3), (24.2, -16.7)), ((24.2, -16.7), (21.7, 14.4)), ((21.7, 14.4), (-32.5, 14.4))]
    walls = [m.wall(a, b) for a, b in rim]
    for wall in walls:
        wall.box(wall.length/2, DECK_Z, wall.length, .28, .86, WHITE, -.14)
    for k in range(6):
        z = 6.35+3*k
        for i in range(6):
            walls[5].panel(5.1+i*8.8, z, 7.8, 1.25, DARK)
        for s, w in ((6.2, 7.6), (12.6, 3), (19.4, 8.2), (27, 4.6)):
            walls[4].panel(s, z, w, 1.25, DARK)
    # The screen returns on the bay side, in line with the garage end.
    walls[0].panel(2.6, 8.7, 4.7, 14.6, SILVER, .06)
    for k in range(5):
        walls[0].panel(2.6, 9+3*k, 4.7, 1.1, TEAL, .1)
    # Raised planter house beside the west corner.
    m.prism([(16.5, -22.7), (24.4, -19.2), (24.1, -16.3), (15.4, -19.3)], DECK_Z, 26.3, WHITE, cap=DECK)


def entrance(m):
    n = 24 if m.detail else 12
    outer = drum(12.7, n)
    # Open drop-off, glazed lounge, then the solid screen.
    for r, z, top, tint in ((8, 0, 5.1, DARK), (10.6, 5.7, 8.7, curtain("5d7f78"))):
        ring = drum(r, n//2)
        for a, b in zip(ring, ring[1:]):
            m.quad((*a, z), (*b, z), (*b, top), (*a, top), tint)
            if m.detail and z:
                m.wall(a, b).box(.06, z, .12, .12, 3, FRAME, .04)
    slab = outer+[(2, -13.3)]
    m.prism(slab, 5.1, 5.7, WHITE, cap=CONCRETE, bottom=True)
    m.prism(slab, 8.7, DECK_Z, SILVER, cap=DECK, bottom=True)
    for i in range(n):
        wall = m.wall(outer[i], outer[i+1])
        s, w, t = wall.length/2, wall.length+.02, (i+.5)/n
        if m.detail:
            wall.box(s, 23.2, w, .4, 1.26, WHITE, -.05)
        else:
            wall.panel(s, 23.2, w, 1.26, WHITE, .1)
            m.quad(wall.pt(w, 23.2, .1), wall.pt(0, 23.2, .1), wall.pt(0, 24.46, .1), wall.pt(w, 24.46, .1), WHITE)
        wall.panel(s, 5.75, w, 1.05, RAIL, -.05)
        if t > .88:
            wall.panel(s, 8.8, w, 14.4, TEAL, .06)
        else:
            for k, stop in enumerate((1, .78, .5, .26, .12)):
                if t < stop:
                    wall.panel(s, 8.9+2.5*k, w, 1.1, TEAL, .06)
            for k, start in enumerate((.7, .42, .2)):
                if t > start:
                    wall.panel(s, 15.1+2.5*k, w, 1.05, TAUPE, .06)
        if m.detail:
            wall.panel(0, 8.75, .06, 14.4, SHADE, .08)
    for a in (192, 219, 246, 273):
        x, y = -1.9+11.9*cos(radians(a)), -12.9+11.9*sin(radians(a))
        m.column(x, y, 0, .48, 8.75, WHITE, 10 if m.detail else 6, cap=False)
    m.light(-9, -19, 4.4, 9, "ffd49a")
    m.light(-1, -21.5, 4.4, 9, "ffd49a")
    m.light(-21, -8.5, 4.2, 7, "ffd49a")


def tower(m):
    m.prism(BODY, 0, 82.8, WHITE, cap=False)
    nw, sw, se, east, _, north = m.walls(BODY)
    every = LOWER+FLOORS

    # Entrance side. Each stack folds away from its neighbor.
    for key, (a, b, da, db) in enumerate(((-15, -9.2, 1.0, 1.75), (-8.8, -3.1, .95, 1.75),
                                          (2.2, 8.5, .95, 1.7), (9.1, 15.6, 1, 1.75))):
        glazing(m, nw, key, a+16.3, b+15.9, FLOORS)
        for f, z in enumerate(FLOORS[1:], 1):
            if key == 3 and f > 15:
                continue
            mid = a+(b-a)*.42
            balcony(m, [(a, -13.4), (a, -13.4-da), (mid, -13.4-da-.05), (b, -13.4-db), (b, -13.4)]
                    if m.detail else [(a, -13.4), (a, -13.4-da), (b, -13.4-db), (b, -13.4)], z)
    for x in (-9, 8.8):
        m.box(x, -13.6, DECK_Z, .42, 1.1, ROOF-DECK_Z, WHITE, bottom=False)

    # Corner glass beside the street, down to the drop-off.
    corner = [(-17.3, -13.6), (-15.1, -13.6), (-15.1, -12), (-17.95, -12.49)]
    m.prism(corner, 0, 82.8, WHITE, cap=False)
    edge = m.wall(corner[0], corner[1])
    glazing(m, edge, 4, .35, 2.0, every[1:], bays=1)
    bands(m, edge, .3, 2.1, every[2:], .14)

    # Stair glass and the tall fin.
    m.box(-1.95, -13.5, DECK_Z, 2.1, 1.5, 90-DECK_Z, SLIT, top=WHITE, bottom=False)
    m.box(.55, -14, DECK_Z, 2.9, 2, 93.1-DECK_Z, WHITE, bottom=False)
    if m.detail:
        for z in range(25, 90, 3):
            m.box(-1.95, -13.52, z, 2.16, 1.56, .12, FRAME, top=False, bottom=False)

    # Two solid piers frame the balconies on the angled street side.
    def rim(s, inward=0):
        return -24.5+.5845*s+.811*inward, -3.4-.8114*s+.584*inward
    m.prism([rim(4.8), rim(7.5), rim(7.5, 1.9), rim(4.8, 1.9)], 0, 82.8, WHITE, cap=False)
    m.prism([(-29.6, 3.95), (-26.7, -.5), (-24.5, -.5), (-24.5, -3.4), (-22.8, -2.4), (-25, 1),
             (-28.1, 4.6)], 0, 82.8, WHITE, cap=False)
    glazing(m, north, 5, .3, 5.2, every)
    glazing(m, north, 6, 7.5, 11.8, every)
    glazing(m, east, 7, .3, 5.6, every)
    # Shaded openings of the drop-off beneath the tower.
    for wall, s0, s1 in ((north, .3, 5.2), (north, 7.5, 11.8), (east, .3, 5.6)):
        wall.panel((s0+s1)/2, .05, s1-s0, 4.9, DARK, .05)
    pier = m.wall(rim(4.8), rim(7.5))
    for f, z in enumerate(every):
        pier.panel(1.35, z+.5, .55, 1.7, LAMP if f % 7 == 3 else DARK)
        balcony(m, [rim(.1, 1.7), rim(.1), rim(4.8), rim(4.8, 1.5)], z)
        balcony(m, [rim(7.5, 1.5), rim(7.5), rim(11.2), rim(11.2, 1.2)], z)
        path = [(-22.4, 9.65), (-22.4, 11.3), (-29.5, 11.3), (-32.7, 8.7), (-29.6, 3.95), (-28.1, 4.6)]
        balcony(m, path if z > DECK_Z else path[3:]+[(-30.5, 9)], z)

    # Garden side, with glass bays between the balcony stacks.
    for key, (a, b) in enumerate(((16.2, 9.2), (8.7, 1.2), (-5, -17.2), (-22.6, -30.6)), 8):
        glazing(m, se, key, 17.3-a, 17.3-b, FLOORS, bays=3 if key == 10 else 2)
        if key == 11:
            continue
        for f, z in enumerate(FLOORS[1:], 1):
            if key == 8 and f > 15:
                continue
            balcony(m, [(a, 9.65), (a, 11.3), (b, 11.3), (b, 9.65)], z)
    for key, (a, b) in enumerate(((.7, -4.6), (-17.7, -21.9)), 12):
        glazing(m, se, key, 17.3-a, 17.3-b, FLOORS)
        bands(m, se, 17.3-a, 17.3-b, FLOORS[1:], .14)
    for x in (8.95, .95, -4.8, -17.45, -22.15, -11.1):
        m.box(x, 9.9, DECK_Z, .36, 1, ROOF-DECK_Z, WHITE, bottom=False)

    # Quiet southwest end. The top three terraces wrap both corners.
    m.box(17.4, -1.7, DECK_Z, .9, 3.4, 86.8-DECK_Z, WHITE, bottom=False)
    glazing(m, sw, 14, .8, 2.9, FLOORS, bays=1)
    glazing(m, sw, 15, 17.7, 18.8, FLOORS, bays=1)
    glazing(m, sw, 16, 3.4, 5.6, FLOORS[-3:], bays=1)
    glazing(m, sw, 17, 19.3, 22.6, FLOORS[-3:], bays=2)
    bands(m, sw, .7, 3, FLOORS[1:], .14)
    bands(m, sw, 17.6, 18.9, FLOORS[1:], .14)
    for f, z in enumerate(FLOORS):
        for s in (7.2, 15.2):
            sw.panel(s, z+1.1, .75, .85, LAMP if (f*5+int(s)) % 17 == 2 else DARK)
    for z in FLOORS[-3:]:
        balcony(m, [(9.1, -13.4), (9.1, -14.8), (18.8, -15.1), (18.8, -7.3), (17.3, -7.3)], z)
        balcony(m, [(17.3, 3.7), (18.8, 3.7), (18.8, 11.3), (9.3, 11.3), (9.3, 9.65)], z)


def roof(m):
    m.prism(CROWN, 82.5, ROOF, WHITE, cap=DECK, bottom=True)
    for a, b in list(zip(CROWN, CROWN[1:]+CROWN[:1]))[1:]:
        for p, q in ((a, b), (b, a)):
            m.quad((*p, ROOF), (*q, ROOF), (*q, ROOF+.95), (*p, ROOF+.95), RAIL)
    # Clubroom, long canopy and the two bars that cross the roof.
    m.box(-8.4, -8, ROOF, 11.2, 10.8, 3.4, WHITE, top=DECK, bottom=False)
    for wall, n in ((m.wall((-14, -13.4), (-2.8, -13.4)), 6), (m.wall((-2.8, -2.6), (-14, -2.6)), 6),
                    (m.wall((-14, -2.6), (-14, -13.4)), 5)):
        wall.row(n, ROOF+.75, 2.05, wall.length/n-.2, lambda i: LAMP if i == 2 else GREEN, .4)
    m.box(-6.2, -1.7, 86.2, 15.5, 1.9, .5, WHITE)
    m.box(-20.4, -1.9, ROOF, 8.2, 3.1, 3.5, WHITE, bottom=False)
    m.box(13.8, -2.6, ROOF, 8, 5, 3.5, WHITE, top=DECK, bottom=False)
    m.box(-8.4, -4.9, 86.7, 5.2, 2.3, 2.5, CONCRETE, bottom=False)
    m.box(-6.8, -10.2, 86.7, 5, 3.2, 2.4, CONCRETE, bottom=False)
    m.box(-1.95, -10, ROOF, 2.1, 6.6, 6.7, WHITE, bottom=False)
    # Lift house and the open equipment court.
    m.box(2.45, -9.1, ROOF, 6.7, 6.2, 8.6, WHITE, top=DECK, bottom=False)
    for x, y, w, d in ((2.45, -12.05, 6.7, .3), (2.45, -6.15, 6.7, .3), (-.75, -9.1, .3, 5.6),
                       (5.65, -9.1, .3, 5.6)):
        m.box(x, y, 91.9, w, d, 1.2, WHITE, bottom=False)
    for x, y, w, d in ((8.6, -13.25, 5.8, .3), (11.55, -8.9, .3, 8.4), (10.3, -4.6, 2.8, .3),
                       (9, -3.5, .3, 2.4), (5.3, -2.5, 7.4, .3), (1.6, -4.3, .3, 3.4)):
        m.box(x, y, ROOF, w, d, 8.4, WHITE, bottom=False)
    for y in (-11.2, -7.5):
        m.box(8.2, y, 85, 3.4, 3, 5.8, metal("a9afac"), bottom=False)
        m.column(8.2, y, 90.8, 1.1, .35, metal("6d7674"), 12 if m.detail else 6)
    # Pool terrace and the small west lawn.
    m.box(.55, 2.8, ROOF, 11.9, 6.1, .16, WHITE, bottom=False)
    m.box(.55, 2.8, ROOF+.16, 11, 5.2, .05, "48bfc4", bottom=False)
    m.column(-11.7, 2.7, ROOF, 1.35, .3, WHITE, 12 if m.detail else 8)
    m.column(-11.7, 2.7, ROOF+.3, 1.05, .05, "48bfc4", 12 if m.detail else 8)
    m.box(14.4, -9.2, ROOF, 4.4, 6.4, .12, "6f9a55", bottom=False)
    for x, y in ((-19.5, 7.7), (-19.3, 2.7), (10.4, 8), (10.4, 2.7)):
        m.column(x, y, 85.7, 1.75, .7, "187f68", 8 if m.detail else 4, upper=.05, cap=False)
        if m.detail:
            m.box(x, y, ROOF, .1, .1, 2.4, FRAME, top=False, bottom=False)
    m.light(-3, 5, 84.3, 7, "9fe0d8")


def planting(m):
    for x, y, h in ((-11.8, -18.6, 7), (-9.4, -17.3, 8.6), (1, -17.5, 7.5), (4.4, -18.6, 9.4),
                    (7.6, -17.2, 7.2), (18.5, 12.8, 4.5)):
        m.tree(x, y, DECK_Z, h, "palm")
    # A low hedge and the unlettered address stone beside the drop-off.
    wall = m.wall((-24.3, -3.7), (-21.8, -7.2))
    wall.box(wall.length/2, 0, wall.length, .7, .75, "5f8350", .45)
    wall.box(wall.length/2, 0, wall.length+.3, .95, .18, TEAL, .45)
    m.box(-19.4, -13.6, 0, 1.2, .5, 1.75, SILVER, .95)


def build(m):
    garage(m)
    entrance(m)
    tower(m)
    roof(m)
    planting(m)
