"""900 Biscayne Bay, the condominium tower facing Museum Park, Miami.

Three blocks step along the bay: a tall curved north end, a recessed middle
with an opening clear through it at the pool deck, and a curved south end.
White piers divide stacks of teal glass balconies. Outline, floor beat and
roof levels follow the 2019 USGS survey. Metres east and north of its centre.
"""
from math import cos, hypot, sin, tau
from art import along, glass, metal, pavers, warm, water, window

DECK, WEST, ROOF, CROWN = 41.7, 43.3, 190.0, 197.15
VOID = (43.3, 50.3)

# Balcony edge and the glass wall behind it. Outward is to the right.
SOUTH_BAY = ([(13.3, -42.4), (15.7, -35.6), (17.6, -28.8), (19, -22), (19.8, -16), (19.9, -12.4)],
             [(11.6, -41), (13.9, -35.2), (15.8, -28.5), (17.2, -21.8), (18, -15.9), (18.1, -12.4)])
SOUTH_END = ([(-8.2, -32.4), (-10.9, -44.9), (0, -45.1), (7.5, -48.2), (8.6, -42.5)],
             [(-6.7, -32.6), (-9.3, -43.3), (0, -43.5), (6.2, -45.9), (7, -41.6)])
MID_BAY = ([(16.8, -11), (17.5, -4), (18.9, 3), (19.6, 5.6)],
           [(15, -11), (15.8, -4), (17, 3), (17.6, 5.6)])
NORTH_BAY = ([(23.2, 5.2), (24.4, 11.4), (25.1, 17.8), (24.5, 24.2), (22.4, 30.2), (18.7, 35.4)],
             [(21.3, 5.6), (22.5, 11.6), (23.2, 17.8), (22.6, 23.7), (20.6, 29.2), (17.3, 33.2)])
NORTH_FRONT = ([(17, 33.8), (15, 35.7), (12.7, 33.2), (2.7, 38), (-1.7, 38.6), (-4.7, 35.4), (-8, 37.3), (-9.7, 35.3)],
               [(16.3, 33), (15, 32.4), (12.6, 31.4), (2.5, 35.9), (-1.3, 36.2), (-4.5, 33.6), (-7.5, 33.6), (-9.5, 33.6)])
WING = ([(-9.7, 35.3), (-19.3, 39.7), (-20, 30.2), (-26.4, 25.4), (-20.2, 22.3), (-21, 17.3), (-13, 15.2)],
        [(-9.5, 33.6), (-17.5, 37), (-18, 30.5), (-22.5, 25.6), (-18.3, 22.5), (-19, 16.8), (-13, 15.05)])
MID_POOL = ([(-.5, 10.3), (-2.6, 2), (-3.7, -10)],
            [(1, 10.6), (-1, 2), (-2.1, -10)])

SOUTH = [(-5.1, -11), (-5.9, -20.5), (-5, -20.6), (-5.2, -21.8), (-6.2, -22), (-8.5, -30.6), (-6.6, -31),
         *SOUTH_END[1], *SOUTH_BAY[1], (18.1, -11)]
MID = [(-2.1, -11), *MID_BAY[1], (17.6, 6.6), (1, 11.2), (-1, 2)]
NORTH = [(0, 11.5), *NORTH_BAY[1], *NORTH_FRONT[1], *WING[1][1:]]
NORTH_BASE = [(0, 11.5), *NORTH_BAY[1], *NORTH_FRONT[1], (-9.5, 14.1)]

PODIUM = [(-35.4, -46.2), (-8, -45.4), (-4, -30), (0, 12), (-8, 30), (-10, 35.2), (-18, 35.9), (-38, 35.9),
          (-41.2, 33), (-40.2, 0), (-38.9, -36), (-38.7, -44.4), (-35.4, -44.4)]
WEST_DECK = [(-35.4, -46.2), (-22.5, -45.8), (-24.3, -30), (-25, -5), (-26.8, 15), (-27.6, 35.9), (-38, 35.9),
             (-41.2, 33), (-40.2, 0), (-38.9, -36), (-38.7, -44.4), (-35.4, -44.4)]

FOOT = [(-39.7, -45.4), (-36.4, -47.2), (-11.6, -46.4), (0, -46.4), (8, -49.6), (9.9, -43.9), (14.4, -43.5),
        (17.2, -36.2), (19.1, -29.2), (20.5, -22.3), (21.2, -16), (21.1, -11), (19.9, -4), (21, 3.8), (24.5, 4.3),
        (25.8, 11.2), (26.5, 17.8), (25.8, 24.7), (23.6, 30.9), (19.2, 36.8), (15, 37.2), (3.2, 39.4),
        (-2.3, 40), (-5, 37.4), (-8.4, 38.7), (-11, 36.4), (-38.5, 36.4), (-42.5, 33.6), (-41.5, 0), (-40.2, -36)]
OUTLINE = [(-38.7, -44.4), (-35.4, -46.2), (-10.9, -45.3), (0, -45.1), (7.5, -48.2), (8.6, -42.5), (13.3, -42.4),
           (17.6, -28.8), (19.9, -14), (19.6, 5.2), (23.2, 5.2), (25.1, 17.8), (22.4, 30.2), (18.7, 35.4), (12.7, 33.4),
           (2.7, 38), (-9.7, 35.6), (-38, 35.9), (-41.2, 33), (-40.2, 0)]

PLACE = dict(name="900 Biscayne Bay", at=[-80.19005, 25.78345], group="building", angle=0,
             view=[-4, -4, 94, 17.5, 58, -58], anchor=[3, 0, 198], detail=62,
             replace=[OUTLINE])

WHITE = "eef2f2"
SHADE = "d4dcde"
EDGE = "f7f8f6"
ROOFING = "c9cfd1"
WELL = "a9a79c"
STONE = pavers("ddd0ba")
TEAL = glass("63a8af")
DEEP = glass("4a8993")
RAIL = glass("8bcbd0")
SLOT = glass("3b4c54")
STEEL = metal("9aa3a6")
GREEN = metal("5f8a7c")
HEDGE = "5f8f4c"
POOL = water("45b9c6")
ROOMS = (warm("8a9c90"), window("7fa3a5"), warm("93977f"))

LOW = [8.3+3*i for i in range(12)]
HIGH = [44.7+3.15*i for i in range(47)]


def face(m, a, b, z, top, tint):
    m.quad((*a, z), (*b, z), (*b, top), (*a, top), tint)


def balconies(m, strip, levels, seed, wall=None):
    """Slabs and glass rails up close. Broad white bands at a distance."""
    outer, inner = strip
    pairs = list(zip(zip(outer, outer[1:]), zip(inner, inner[1:])))
    for i, ((a, b), (c, d)) in enumerate(pairs):
        if not m.detail:
            face(m, a, b, wall[0], wall[1], TEAL)
        for k, z in enumerate(levels):
            if m.detail:
                m.quad((*a, z+.12), (*b, z+.12), (*d, z+.12), (*c, z+.12), SHADE)
                m.quad((*c, z-.2), (*d, z-.2), (*b, z-.2), (*a, z-.2), SHADE)
                face(m, a, b, z-.2, z+.2, EDGE)
                face(m, a, b, z+.2, z+1.14, RAIL)
            elif k % 2 == 0:
                w = m.wall(a, b)
                w.panel(w.length/2, z-.35, w.length, .95, EDGE, .14)
            room = (k*37+i*23+seed*41+(k*i) % 11) % 29
            if room < 3 and z < 188:
                p, q = (c, d) if m.detail else (a, b)
                w = m.wall(p, q)
                if w.length > 1.8:
                    t = .3 if room % 2 else .68
                    w.panel(w.length*t, z+.62, min(1.9, w.length*.42), 1.75, ROOMS[(k+i) % 3], .09 if m.detail else .2)


def mullions(m, strip, z, top):
    """White party walls between rooms, one narrow face for every bay."""
    for a, b in zip(strip[1], strip[1][1:]):
        w = m.wall(a, b)
        if w.length > 3:
            for t in (.02, .5):
                w.panel(w.length*t+.2, z, .42, top-z, WHITE, .05)


def pier(m, x, y, w, d, z, top, angle=0):
    m.box(x, y, z, w, d, top-z, WHITE, angle, EDGE, bottom=False)


def ring(m, points, z, top, thick, tint):
    """A low parapet around a roof well."""
    for a, b in zip(points, points[1:]+points[:1]):
        w = m.wall(a, b)
        w.box(w.length/2, z, w.length, thick, top-z, tint, -thick/2)


def tower(m):
    m.prism(SOUTH, 0, ROOF, TEAL, ROOFING)
    m.prism(MID, 0, VOID[0], DEEP, STONE)
    m.prism(MID, VOID[1], ROOF, DEEP, ROOFING, bottom=True)
    m.prism(NORTH_BASE, 0, DECK, TEAL, STONE)
    m.prism(NORTH, DECK, ROOF, TEAL, ROOFING, bottom=True)
    # Cheeks of the opening are plaster, with two columns on each side.
    face(m, (18.1, -10.94), (-5.1, -10.94), *VOID, WHITE)
    face(m, (0, 11.4), (21.3, 5.5), *VOID, WHITE)
    for x, y in ((16, -2.6), (.4, -5.4), (1.3, 3.6)):
        m.column(x, y, VOID[0], .62, VOID[1]-VOID[0], WHITE, 8, cap=False)

    top = ROOF+.2
    balconies(m, SOUTH_BAY, LOW+HIGH, 1, (4.4, top))
    balconies(m, SOUTH_END, LOW+HIGH, 2, (4.4, top))
    balconies(m, NORTH_BAY, LOW+HIGH, 3, (4.4, top))
    balconies(m, NORTH_FRONT, LOW+HIGH, 4, (4.4, top))
    balconies(m, WING, HIGH, 5, (DECK, top))
    balconies(m, MID_BAY, LOW, 6, (4.4, VOID[0]))
    balconies(m, MID_BAY, [z for z in HIGH if z > 50], 7, (VOID[1], top))
    balconies(m, MID_POOL, [z for z in HIGH if z > 50], 8, (VOID[1], top))
    if m.detail:
        for strip in (SOUTH_BAY, SOUTH_END, NORTH_BAY, NORTH_FRONT):
            mullions(m, strip, 4.4, ROOF)
        mullions(m, WING, DECK, ROOF)
        for z, h in ((8.1, VOID[0]), (VOID[1], ROOF)):
            mullions(m, MID_BAY, z, h)
        mullions(m, MID_POOL, VOID[1], ROOF)
    else:
        for strip, z in ((SOUTH_BAY, 0), (SOUTH_END, 0), (NORTH_BAY, 0), (NORTH_FRONT, 0), (WING, 0), (MID_BAY, 0), (MID_POOL, 0)):
            outer, inner = strip
            m.cap(outer+inner[::-1], ROOF+.15, ROOFING)

    # The white piers on the bay, flanking the recessed middle and splitting each curve.
    for x, y, w, d, h, a in ((14.7, -37.6, 1.5, 1.3, 191.2, .35), (17.9, -26.6, 2.3, 1.4, 191.2, .22),
                             (18.7, -11.7, 2.9, 1.7, 194.3, 0), (21.3, 5.4, 4.3, 1.7, 194.3, 0),
                             (24.4, 12.6, 1.5, 1.4, 191.2, .1), (23.5, 25.6, 1.5, 1.4, 191.2, -.3)):
        pier(m, x, y, w, d, 0, h, a)
    pier(m, -2.6, 37.1, 1.5, 1.7, 0, 190.8, .5)
    pier(m, 7.7, 34.3, 1.2, 1.5, 0, 190.8, -.45)

    # Blank panels on the pool side, scored at intervals, beside glazed slots.
    blanks = [((-5.1, -11), (-5.9, -20.5)), ((-6.2, -22), (-8.5, -30.6)),
              ((-13, 15.05), (-8.9, 13.93)), ((-6.6, 13.3), (0, 11.5))]
    for a, b in blanks:
        w = m.wall(a, b)
        w.panel(w.length/2, DECK, w.length, ROOF-DECK, WHITE, .06)
        if m.detail:
            for k in range(1, 47, 3):
                w.panel(w.length/2, DECK+k*3.15, w.length, .1, SHADE, .09)
            for k in range(3, 46, 7):
                w.panel(w.length*.75, DECK+k*3.15, .7, 1.8, SLOT, .11)
    for a, b in (((-8.9, 13.93), (-6.6, 13.3)), ((-5, -20.6), (-5.2, -21.8))):
        w = m.wall(a, b)
        w.panel(w.length/2, DECK, w.length, ROOF-DECK, SLOT, .04)
        if m.detail:
            for z in HIGH:
                w.panel(w.length/2, z-.3, w.length, .6, WHITE, .08)

    w = m.wall((7, -41.6), (11.6, -41))
    w.panel(w.length/2, 0, w.length, ROOF, WHITE, .06)

    # Glazed lobby and shops under the first balcony.
    base = [(-8, -44), (0, -44.1), (6.6, -46.6), (7.8, -42), (12.2, -41.5), (16.2, -28.6), (18.4, -15.9), (18.4, -11)]
    north = [(21.6, 5.4), (22.8, 11.5), (23.5, 17.8), (22.9, 23.8), (20.9, 29.4), (17.5, 33.5)]
    lobby = [(15, -10.8), (15.8, -4), (17, 3), (17.5, 5)]
    for path in (base, north, lobby):
        for i, (a, b) in enumerate(zip(path, path[1:])):
            w = m.wall(a, b)
            w.panel(w.length/2, .1, w.length, 4.3, SLOT, .03)
            if i % 2:
                w.panel(w.length*.5, .5, min(3.2, w.length*.6), 2.9, warm("a58f6b"), .1)
            if m.detail:
                w.box(w.length/2, 4.4, w.length+.4, 2, .4, EDGE, .7)
    m.light(20.5, -6, 3.2, 9, "ffd6a0")
    m.light(25.4, 14, 3.2, 7, "ffd6a0")
    m.light(8, -46, 3.2, 7, "ffd6a0")


def crown(m):
    # North canopy, a thin white roof pierced by an oval opening.
    plan = [(0, 11), (20, 5.4), (20.8, 10), (21.4, 16), (21.2, 22), (20, 27.5), (17.5, 31.5), (13.3, 34.4),
            (9.3, 26), (4, 27.7), (2.7, 21.7), (-6.7, 22.3), (-7.5, 15.5)]
    n = 16 if m.detail else 8
    oval = [(15+1.65*cos(tau*i/n)*.97+2.4*sin(tau*i/n)*.25, 24.3+2.4*sin(tau*i/n)*.97-1.65*cos(tau*i/n)*.25) for i in range(n)]
    m.sides(plan, ROOF, plan, CROWN, WHITE)
    m.cap(plan, CROWN, EDGE, holes=(oval,))
    m.sides(oval[::-1], ROOF, oval[::-1], CROWN, SHADE)
    ledge = [(20.8, 5.4), (22, 10.6), (22.7, 17.8), (22.1, 23.6), (20.2, 29), (17, 33.2), (15, 33.2), (18, 14)]
    m.prism(ledge, ROOF, 194.3, SHADE, EDGE)
    # Framed well over the northwest wing, and its lower neighbours.
    ring(m, [(-9.3, 34.6), (-13.3, 27), (.4, 21.7), (4, 27.6)], ROOF, 196.4, .9, WHITE)
    m.prism([(-3.5, 35.6), (3.8, 28), (9.2, 26.2), (11.6, 31.6), (2.7, 35.8), (-1.6, 36)], ROOF, 193.7, WHITE, EDGE)
    m.prism([(-14, 16.2), (-7.6, 15), (-6.8, 22.4), (-12.6, 25.6)], ROOF, 193.7, WHITE, EDGE)
    # Open plant yard over the middle block.
    ring(m, [(-2.2, -10.6), (15.6, -10.6), (17.4, 5), (.8, 10.4)], ROOF, 192.8, 1.3, EDGE)
    m.box(7.6, -.4, ROOF, 16, 1.1, 2.8, EDGE, .06, bottom=False)
    # Two flat blocks beside a sunken cooling yard on the south.
    m.prism([(-5.8, -20.4), (4.2, -20.4), (4.6, -11.2), (-5, -11.2)], ROOF, 196.4, WHITE, EDGE)
    m.prism([(-8.3, -30.4), (.8, -30.4), (1.8, -22), (-6.1, -22)], ROOF, 196.4, WHITE, EDGE)
    m.prism([(4.6, -16.9), (17.4, -16.9), (17.4, -9.2), (4.6, -9.2)], ROOF, 194.3, WHITE, EDGE)
    ring(m, [(2.2, -37.6), (13.6, -37.6), (16.4, -17), (4.4, -17)], ROOF, 194.4, .8, WHITE)
    for y, x in ((-20.4, 9.9), (-27.8, 9)):
        m.box(x, y, ROOF, 9.6, 4.6, 5.2, GREEN, -.12, STEEL, bottom=False)
        if m.detail:
            for i in range(4):
                for j in (-1, 1):
                    cx, cy = x+(i-1.5)*2.3+j*.13, y+j*1.1-(i-1.5)*.28
                    m.column(cx, cy, 195.2, .95, .45, STEEL, 8, cap=SLOT)
    ring(m, [(-9.2, -43.2), (0, -43.4), (4.4, -45), (5, -38.6), (-7.8, -37)], ROOF, 191.1, .5, WHITE)
    if m.detail:
        for x, y, w, d, h in ((3, 5.4, 4, 2.2, 2.4), (9.6, 3.2, 3, 2, 2.1), (3, -5.6, 3.6, 2.2, 2.4), (9.6, -6, 3, 2, 2.1)):
            m.box(x, y, ROOF, w, d, h, STEEL, -.1, bottom=False)
        for y in (5.2, 2.4, -3.8, -7):
            m.column(13.4, y, ROOF, 1, 1.9, STEEL, 8, cap=SLOT)
        m.rail([(3.4, 9, 193.4), (2.6, -11, 193.4), (.6, -36, 193.4)], .5, STEEL, 4)


def podium(m):
    m.prism(PODIUM, 0, DECK, WHITE, STONE)
    m.prism(WEST_DECK, DECK-1, WEST, WHITE, STONE)
    streets = [m.wall((-41.2, 33), (-40.2, 0)), m.wall((-40.2, 0), (-38.9, -36)),
               m.wall((-35.4, -46.2), (-8, -45.4)), m.wall((-18, 35.9), (-38, 35.9))]
    for i, w in enumerate(streets):
        s, wide = w.length/2, w.length-1.6
        # Garage decks behind white rails, with shops at the pavement.
        for z in range(11):
            if m.detail or z % 2 == 0:
                w.panel(s, 6.2+z*3.1, wide, 1.25 if m.detail else 1.9, "7f8b90", .05)
        w.panel(s, .2, wide, 4, SLOT, .05)
        for k in range(int(w.length//6.6)):
            at = 3.3+6.6*k
            if (k+i) % 2:
                w.panel(at, .6, 2.8, 2.7, warm("a58f6b"), .1)
        if m.detail:
            for k in range(int(w.length//3.3)+1):
                w.box(.8+k*(w.length-1.6)/int(w.length//3.3), 5, .38, .7, 37.4, EDGE, .2)
            w.box(s, WEST, w.length, .3, 1, EDGE, -.15)
        m.light(*w.xy(s, 1.5), 3, 8, "ffdcae")


def garden(m):
    """The pool deck behind the tower. Lap pool surveyed, the rest approximate."""
    z = DECK
    lap = [(-17.6, -33), (-11.4, -33.6), (-10.2, -14), (-16.2, -13.6)]
    m.prism(lap, z, z+.12, EDGE, POOL)
    lagoon = [(-20.6, 13), (-20.2, 6), (-17.6, -.6), (-14.4, -3.2), (-11.6, -1.8), (-10.4, 3), (-10.2, 9.6), (-14.6, 11.6)]
    m.prism(lagoon, z, z+.12, EDGE, POOL)
    m.light(-14.5, 5, z+1, 9, "7fe0ea")
    m.light(-14, -23, z+1, 9, "7fe0ea")
    m.column(-34.6, -40.6, WEST, 1.8, .3, EDGE, 10, cap=POOL)
    m.box(-37, -36.6, WEST, 3, 9.4, 2.8, WHITE, .03, EDGE, bottom=False)
    # Stretched shade over the terrace, held by inclined masts.
    a, b, c, d = (-37.4, 12, 45.4), (-37, .4, 45), (-28.6, -1, 46.6), (-28.4, 12.6, 46.7)
    mid = (-33, 6, 44.6)
    for p, q in ((a, b), (b, c), (c, d), (d, a)):
        m.tri(p, q, mid, "f5f2ea")
        m.tri(q, p, mid, "e4e2da")
    if m.detail:
        for p in (a, b, c, d):
            m.beam((p[0]*1.012, p[1], WEST-.1), (p[0], p[1], p[2]+.5), .16, STEEL, 5)
        for path in ([(-23.4, -36), (-20.6, -26), (-20.2, -16), (-21.8, -6)], [(-10.8, -40), (-19, -39.4)]):
            for p, q in zip(path, path[1:]):
                w = m.wall(p, q)
                w.box(w.length/2, z, w.length, 1.5, 1.1, HEDGE)
    for i, (x, y) in enumerate([(-30, -9), (-34, -12), (-28.6, -15), (-32.6, -18), (-29, -22), (-34.4, -24), (-30.8, -28),
                                (-27.4, -31), (-32, -33), (-31, 20), (-35, 24), (-29.4, 28)]):
        m.tree(x, y, WEST, 6.2+(i*7) % 4*.5, "palm")


def build(m):
    tower(m)
    crown(m)
    podium(m)
    garden(m)
