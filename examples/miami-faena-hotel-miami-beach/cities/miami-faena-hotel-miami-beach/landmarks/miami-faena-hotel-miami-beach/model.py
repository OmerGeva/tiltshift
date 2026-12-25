"""Faena Hotel Miami Beach, the former Saxony, on Collins Avenue.

Local +X runs along the north slab toward the ocean. Collins Avenue is on -X.
"""
from math import cos, hypot, pi, sin, tau
from zlib import crc32
from art import edges, glass, metal, warm

PLACE = dict(
    name="Faena Hotel Miami Beach", at=[-80.12335, 25.80735], angle=-17.58,
    group="attraction", view=[-8, -1, 23, 18.85, 62, 92], detail=60,
    replace=[
        [[-23, 26.4], [-23, 9], [-25.5, 2], [-29.6, -8.4], [-39.6, -20], [-24.3, -33], [-17.2, -26.2],
         [-7.6, -15.6], [-1, 2.8], [13.8, 2.4], [12.6, -9.4], [23, -11.8], [27.3, -3], [29.2, 14], [29.2, 24.5]],
        [[-18, -28], [-12, -33.2], [20, -34.2], [20, -26], [4, -25.8], [-2, -18], [-9, -16.6]],
    ],
    lot=dict(surface="plaza", ground=[
        [-24, 27.4], [-24.4, 12.8], [-42.8, 12.6], [-44.6, 4.4], [-37.5, -3], [-34, -11.2], [-41.4, -20.2],
        [-24.4, -35], [21, -35.4], [21, -14], [30, -12], [34.6, -8], [35, 22.8], [30.4, 25.8]]),
)

WHITE = "f5f3ec"
SHADE = "dedcd5"
ROOF = "c9cac7"
DECK = "e4ded2"
MOSAIC = "62c0a5"
TILE = "4fae97"
GLASS = glass("3d5866")
DARK = glass("2c414d")
FRAME = metal("aab4b4")
RED = "cf3f43"

FLOOR = 3.2
TOP = 41.7          # Floor of the glazed crown
EAVE = 45.0
ROOFTOP = 46.4
PARAPET = 46.9

# Counterclockwise from the northwest corner. The street front bends inward.
BODY = [(-21.4, 24.2), (-21.7, 8.9), (-22.4, 8.7), (-23.9, 2), (-26.2, -4), (-28.3, -8.3), (-32, -13),
        (-37.7, -19.2), (-24, -30.6), (-18.5, -25.5), (-12, -16.5), (-7.5, -5), (-4.6, 3), (-4, 6),
        (0, 4.6), (15.4, 4), (14.8, -2), (13.2, -8.8), (22.5, -11.3), (24.4, -9.4), (25.8, -2),
        (26.6, 8), (27.2, 15), (27.3, 22.3)]

# Wall line, balcony edge. Both follow the outline in order.
BANDS = [
    ([(-37.7, -19.2), (-24, -30.6), (-18.5, -25.5), (-12, -16.5)],
     [(-39, -20.6), (-24.2, -32.7), (-17.2, -26.4), (-10.6, -16.9)]),
    ([(-11.2, -14.4), (-7.5, -5), (-4.6, 3)], [(-7.8, -15.6), (-4.4, -6.2), (-1.2, 1.5)]),
    ([(0, 4.6), (15.4, 4)], [(0, 2.9), (15.4, 2.4)]),
    ([(22.5, -11.3), (24.4, -9.4), (25.8, -2), (26.6, 8), (27.2, 15), (27.3, 22.3), (20, 22.6)],
     [(23, -11.8), (25.9, -10), (27.4, -3), (28.4, 6), (28.9, 14.5), (29.1, 24.4), (20, 24.8)]),
]


def north(x):
    return 22.3+(27.3-x)*.039


for a, b in ((17.7, 12.3), (9.8, 0), (-2.8, -8.4), (-11.7, -17.5)):
    BANDS.append(([(a, north(a)), (b, north(b))], [(a, north(a)+2.2), (b, north(b)+2.2)]))


def inset(ring, d):
    """Move every edge of a counterclockwise ring inward by d."""
    out = []
    for p, q, r in zip(ring[-1:]+ring[:-1], ring, ring[1:]+ring[:1]):
        a, b = hypot(q[0]-p[0], q[1]-p[1]), hypot(r[0]-q[0], r[1]-q[1])
        n1 = (-(q[1]-p[1])/a, (q[0]-p[0])/a)
        n2 = (-(r[1]-q[1])/b, (r[0]-q[0])/b)
        k = d/(1+n1[0]*n2[0]+n1[1]*n2[1])
        out.append((q[0]+k*(n1[0]+n2[0]), q[1]+k*(n1[1]+n2[1])))
    return out


def tray(m, ring, z, rim, deck, wall, floor, t=.3):
    """A roof with a standing edge. Far away the edge is a solid cap."""
    m.sides(ring, z, ring, rim, wall)
    if not m.detail:
        m.cap(ring, rim, floor)
        return
    inner = inset(ring, t)
    for (a, b), (c, d) in zip(edges(ring), edges(inner)):
        m.quad((*a, rim), (*b, rim), (*d, rim), (*c, rim), wall)
        m.quad((*d, deck), (*c, deck), (*c, rim), (*d, rim), wall)
    m.cap(inner, deck, floor)


def balcony(m, inner, outer, z):
    h = 1.12
    n = len(inner)
    ends = ((inner[0], outer[0]), (outer[-1], inner[-1]))
    for i in range(n-1):
        a, b, c, d = inner[i], inner[i+1], outer[i], outer[i+1]
        m.quad((*c, z), (*d, z), (*d, z+h), (*c, z+h), WHITE)
        if m.detail:
            m.quad((*d, z+.2), (*c, z+.2), (*c, z+h), (*d, z+h), SHADE)
            m.quad((*c, z+.2), (*d, z+.2), (*b, z+.2), (*a, z+.2), DECK)
            m.quad((*a, z), (*b, z), (*d, z), (*c, z), SHADE)
        else:
            m.quad((*c, z+h), (*d, z+h), (*b, z+h), (*a, z+h), WHITE)
    for a, b in ends:
        m.quad((*a, z), (*b, z), (*b, z+h), (*a, z+h), WHITE)
        if m.detail:
            m.quad((*b, z+.2), (*a, z+.2), (*a, z+h), (*b, z+h), SHADE)


def occupied(face, floor, bay):
    return crc32(f"{face}/{floor}/{bay}".encode()) % 100 < 17


def lamp(face, floor, bay):
    return warm(("7d776d", "757778", "857c6e")[(face+floor*2+bay) % 3])


def glazed(m, a, b, key, levels, sill=.3, height=2.35, edge=.35, bay=2.6):
    """Dark strips behind the balconies, white piers, a few occupied rooms."""
    w = m.wall(a, b)
    n = max(1, round((w.length-2*edge)/bay))
    span = (w.length-2*edge)/n
    for f in levels:
        z = .1+f*FLOOR
        w.panel(w.length/2, z+sill, w.length-2*edge, height, GLASS, .05)
        for i in range(n):
            if occupied(key, f, i):
                w.panel(edge+span*(i+.5), z+sill+.04, span-.3, height-.08, lamp(key, f, i), .09)
    if m.detail:
        z0, z1 = .1+levels[0]*FLOOR+sill, .1+levels[-1]*FLOOR+sill+height
        for i in range(1, n):
            w.panel(edge+span*i, z0, .2, z1-z0, WHITE, .13)


def punched(m, w, s, width, height, sill, levels, key, bay, divide=3):
    for f in levels:
        z = .1+f*FLOOR+sill
        w.panel(s, z, width, height, lamp(key, f, bay) if occupied(key, f, bay) else GLASS, .06)
        if m.detail:
            w.panel(s, z-.12, width+.24, .12, SHADE, .1)
            for i in range(1, divide):
                w.panel(s+width*(i/divide-.5), z, .07, height, FRAME, .1)


def street_front(m):
    """Collins Avenue. Mosaic on both sides of eleven bowed ribbon windows."""
    floors = range(1, 14)
    end = m.wall((-21.4, 24.2), (-21.7, 8.9))
    punched(m, end, 2.1, 2.5, 1.55, .85, floors, 1, 0)
    punched(m, end, 13.4, 2.5, 1.55, .85, floors, 2, 1)
    for f in range(1, 14):
        z = .1+f*FLOOR
        end.panel(9.2, z, 4.7, 2.95, DARK, .05)
        x, y = end.xy(9.2, .6)
        m.box(x, y, z-.25, 1.2, 4.9, 2, MOSAIC, end.angle+pi/2, top=SHADE, bottom=m.detail)
        if m.detail:
            for dz in (.42, 1.08):
                end.panel(9.2, z-.25+dz, 4.9, .05, TILE, 1.24)
            end.panel(5.7, z+1.05, .5, .8, DARK, .06)

    # The bowed bay follows three points already on the outline.
    path = [(-22.75, 7.6), (-23.9, 2), (-25.9, -3.2)]
    turns = [m.wall(*p) for p in zip(path, path[1:])]
    for f in range(2, 13):
        z = .1+f*FLOOR+.95
        for j, w in enumerate(turns):
            w.panel(w.length/2, z, w.length, 1.5, GLASS, .1)
            for i in range(3):
                if occupied(4+j, f, i):
                    w.panel(w.length*(i+.5)/3, z+.03, w.length/3-.15, 1.44, lamp(j, f, i), .15)
        arc = []
        for i in range(7):
            t = i/6
            w = turns[0] if t < .5 else turns[1]
            q = (t*2 if t < .5 else t*2-1)*w.length
            arc.append(w.xy(q, .4+.85*sin(pi*t)))
        steps = arc if m.detail else arc[::3]
        back = [path[0], path[1], path[2]]
        ring = steps+back[::-1]
        m.sides(ring, z-.42, ring, z-.06, WHITE)
        m.cap(ring, z-.06, WHITE)
        if m.detail:
            for w in turns:
                w.box(w.length/2, z+1.5, w.length+.1, .5, .2, WHITE, .25)
                for i in range(6):
                    w.panel(w.length*(i+.5)/6, z, .08, 1.5, FRAME, .19)
            turns[0].box(0, z-.4, .2, .5, 2.1, WHITE, .25)
            turns[1].box(turns[1].length, z-.4, .2, .5, 2.1, WHITE, .25)

    third = m.wall((-26.2, -4), (-28.3, -8.3))
    punched(m, third, 2.3, 2.6, 1.55, .85, range(1, 13), 6, 2)
    fourth = m.wall((-28.3, -8.3), (-32, -13))
    fourth.box(1.95, 3.2, 3.5, .35, TOP-3.3, MOSAIC, .1)
    if m.detail:
        for i in range(1, 27):
            fourth.panel(1.95, 3.2+i*1.42, 3.5, .05, TILE, .3)
    for f in range(2, 13):
        z = .1+f*FLOOR
        if m.detail or f % 2:
            fourth.panel(1.95, z+.95, .7, 1.05, DARK, .32)
        if m.detail:
            fourth.panel(4.7, z+1, .6, .9, DARK, .06)
    fifth = m.wall((-32, -13), (-37.7, -19.2))
    punched(m, fifth, 3.5, 3, 1.55, .85, range(1, 13), 8, 4)


def crown(m):
    """The former top-floor lounge, glazed below a thin projecting roof."""
    points = BODY[2:8]
    for j, (a, b) in enumerate(zip(points, points[1:])):
        w = m.wall(a, b)
        n = max(2, round(w.length/1.9))
        w.panel(w.length/2, TOP+.35, w.length-.15, 2.85, DARK, .09)
        for i in range(n):
            if (j*5+i*3) % 8 == 1 or (j, i) == (3, 0):
                w.panel(w.length*(i+.5)/n, TOP+.4, w.length/n-.2, 2.75, lamp(j, 2, i), .13)
            if m.detail and i:
                w.panel(w.length*i/n, TOP+.35, .1, 2.85, FRAME, .16)
        w.box(.12, TOP+.2, .4, .4, 3.05, WHITE, .1)
    eave = [(-23.2, 8.8), (-25.2, 1.8), (-27.5, -4.6), (-29.6, -8.9), (-33.1, -13.4), (-39.5, -19.4),
            (-24, -32.3), (-17.6, -26.1), (-11, -16.7), (-12, -16.5), (-18.5, -25.5), (-24, -30.6)]
    eave += points[::-1]
    m.sides(eave, EAVE, eave, EAVE+.5, WHITE)
    m.cap(eave, EAVE+.5, WHITE)
    if m.detail:
        # Reversed winding faces the soffit down.
        front = eave[:6]
        for i in range(5):
            a, b, c, d = front[i], front[i+1], points[i], points[i+1]
            m.quad((*c, EAVE), (*d, EAVE), (*b, EAVE), (*a, EAVE), SHADE)
    # Blank sign rail. No lettering.
    m.wall((-25.2, 1.8), (-27.5, -4.6)).box(1.2, EAVE+.5, 7, .2, .8, WHITE, -.3)


def rooftop(m):
    z = ROOFTOP
    # West stair and lift head with its row of upright fins.
    head = [(-21.3, 12.4), (-23, 5.4), (-23.4, 2.2), (-15.4, -.7), (-14.8, 2.7), (-8.9, 2.8), (-8.9, 8.6),
            (-5.6, 8.6), (-5.6, 12.4)]
    tray(m, head, z, 53.9, 53.2, WHITE, ROOF)
    face = m.wall(head[0], head[1])
    for i in range(5 if m.detail else 3):
        s = .5+i*(1.2 if m.detail else 2.4)
        face.box(s, z, .22, .75, 7.9, WHITE, .3)
    side = m.wall(head[1], head[2])
    for dz in (2.6, 5):
        side.panel(1.6, z+dz, 1.1, 1.1, DARK, .06)
        if m.detail:
            side.panel(1.6, z+dz-.14, 1.4, .14, SHADE, .12)
    # Screened service yard, then a taller pair of cooling towers.
    tray(m, [(-18, 18.8), (-18, 12.4), (-10, 12.4), (-10, 18.8)], z, 53.7, 49.6, WHITE, ROOF, .8)
    tray(m, [(-10, 20.4), (-10, 12.4), (.6, 12.4), (.6, 20)], z, 55, 53.2, WHITE, ROOF, .45)
    for x in (-7.3, -2):
        m.column(x, 16.7, 53.2, 2, 1.3, SHADE, 16 if m.detail else 8, cap=metal("6e7678"))
        if m.detail:
            m.column(x, 16.7, 54.5, .45, .16, FRAME, 8)
            for i in range(3):
                m.box(x, 16.7, 54.52, 3.5, .14, .06, FRAME, i*pi/3)
    tray(m, [(.6, 18.2), (.6, 9.3), (12.4, 8.2), (12.4, 17.6)], z, 53.6, 51.3, WHITE, ROOF, .4)
    m.box(5.6, 13.6, 51.3, 8, 2.8, 2.3, SHADE)
    # Penthouse room over the ocean wing.
    m.prism([(11.6, 4.3), (21.3, 4.3), (21.8, 19.6), (12.4, 19.8)], z, 51.3, WHITE, ROOF)
    ocean = m.wall((21.3, 4.3), (21.8, 19.6))
    ocean.panel(7.65, z+.4, 13.4, 3.2, DARK, .06)
    ocean.panel(4, z+.45, 2.5, 3.1, lamp(1, 1, 0), .1)
    m.box(22.3, 12, 50.4, 1.7, 15.2, .3, WHITE)
    if m.detail:
        for i in range(1, 7):
            ocean.panel(.95+13.4*i/7, z+.4, .12, 3.2, FRAME, .12)
    # Low equipment screen and two roof rooms on the street wing.
    m.prism([(-27.4, -9.3), (-31.7, -14.6), (-26.8, -18.8), (-23.3, -14)], z, 49.7, WHITE, ROOF)
    m.prism([(-20.3, -9.7), (-22.2, -16.6), (-19.6, -17.4), (-17.2, -10.3)], z, 50.1, SHADE, ROOF)
    for a, b in (((-22.4, -.5), (-26.8, -8.7)), ((-26, -19.8), (-22.4, -21.8)), ((-22.4, -21.8), (-16, -13.5)),
                 ((-16, -13.5), (-11, -.6))):
        w = m.wall(a, b)
        w.box(w.length/2, z, w.length, .3, 1.7, WHITE)
    # Plunge pool terrace at the south end of the ocean wing.
    m.prism([(14.2, -5.4), (13.4, -8.4), (19, -9.9), (19.6, -6.2)], z, 48.4, DECK)
    if m.detail:
        m.box(16.3, -7.4, 48.4, 3, 1.7, .06, glass("55b5c4"))
        for i, (x, y) in enumerate(((23.8, 17), (24, 12.6), (24, 8), (23.4, 2.2), (22.8, -2.6), (18.2, 1.2))):
            m.box(x, y, z+.02, 1.7, .7, .35, RED if i % 3 else WHITE)
            m.box(x+.4, y+1.4, z+.02, 1.7, .7, .35, RED)


def podium(m):
    # Porte-cochere on Collins with its sweeping front edge.
    curve = [(-41.6, 11.4), (-41.3, 9.3), (-41.7, 7.2), (-43.2, 4.8), (-39.6, 2.2), (-37, -1.4), (-35.4, -5.6),
             (-31.2, -9.6)]
    ring = curve+[(-28.5, -8.4), (-26.3, -3.9), (-24, 2), (-22.5, 8.7), (-21.8, 11.4)]
    m.prism(ring, 5.6, 6.2, WHITE, "a9cfc8")
    if m.detail:
        m.cap([(-31, -9.2), (-28.5, -8.4), (-26.3, -3.9), (-24, 2), (-22.5, 8.7), (-21.8, 11.4), (-31, 11.4)], .12, DECK)
        for a, b in zip(curve, curve[1:]):
            m.tri((-26, 3, 5.59), (*b, 5.59), (*a, 5.59), WHITE)
    for x, y in ((-39.8, 5.4), (-36.4, 1.1), (-34.6, -4), (-39.8, 10), (-33, 10), (-31.4, 1.6)):
        m.column(x, y, 0, .24, 5.6, WHITE, 10 if m.detail else 5, cap=False)
    for j, (a, b) in enumerate((((-22.4, 8.7), (-23.9, 2)), ((-23.9, 2), (-26.2, -4)))):
        w = m.wall(a, b)
        w.panel(w.length/2, .1, w.length-.4, 5, DARK, .07)
        for i in range(3):
            if (i+j) % 2 == 0:
                w.panel(w.length*(i+.5)/3, .2, 1.4, 4.6, warm("b98f55"), .12)
            if m.detail:
                w.box(w.length*i/3+.2, .1, .22, .3, 5.2, metal("b28b4f"), .15)
    for x, y in ((-35, 6), (-32, -1.4)):
        m.light(x, y, 5.2, 6.5, "ffd194")

    # The theater. A shallow oval roof beside a plain rectangular hall.
    n = 28 if m.detail else 16
    oval = [(-7.6+10.4*cos(tau*i/n), -25.4+7.7*sin(tau*i/n)) for i in range(n)]
    m.prism(oval, 0, 9.4, WHITE, cap=False)
    for k0, z0, k1, z1 in ((1, 9.4, .72, 10.7), (.72, 10.7, .36, 11.2)):
        lower = [(-7.6+(x+7.6)*k0, -25.4+(y+25.4)*k0) for x, y in oval]
        upper = [(-7.6+(x+7.6)*k1, -25.4+(y+25.4)*k1) for x, y in oval]
        m.sides(lower, z0, upper, z1, WHITE)
    m.cap(upper, 11.2, WHITE)
    m.prism([(1.6, -26.2), (2, -33.6), (20, -34), (19.8, -26)], 0, 9.8, WHITE, "ebeae5")
    hall = m.wall((2, -33.6), (20, -34))
    hall.panel(9, .4, 15.4, 3.2, DARK, .06)
    for i in (1, 4):
        hall.panel(1.3+i*3.08+1.54, .5, 2.2, 3, lamp(2, 0, i), .1)
    if m.detail:
        for i in range(6):
            hall.box(1.3+i*3.08, 0, .3, .3, 9.4, SHADE, .1)
    # Planted garden terrace against the theater.
    m.prism([(-9.5, -16.6), (-2, -18), (3.2, -22.6), (4.4, -20.6), (.6, -15.8), (-7.6, -14)], 0, 6.2, WHITE, "6d8f58")

    # Restaurant awnings facing the pool.
    shade = [(28.8, -8.2), (33, -8), (33.6, 21.4), (29.4, 22)]
    m.prism(shade, 4.7, 5, WHITE, RED)
    count = 7
    for i in range(count+1):
        y = -8+i*29.4/count
        x = 33+.6*i/count
        if i < count and i:
            m.box(x-2, y, 5, 4.1, .32, .06, WHITE)
        m.box(x-.25, min(max(y, -7.6), 21), 0, .16, .16, 4.7, WHITE, top=False, bottom=False)
    for y in (0, 14):
        m.light(31, y, 4, 4.5, "ffc98a")


def build(m):
    tray(m, BODY, 0, PARAPET, ROOFTOP, WHITE, ROOF)
    street_front(m)
    crown(m)
    for f in range(2, 14):
        for inner, outer in BANDS:
            balcony(m, inner, outer, .1+f*FLOOR)
    # Glazing behind the balconies runs the full height of each wall.
    key = 10
    for inner, _ in BANDS[:4]:
        for a, b in zip(inner, inner[1:]):
            if hypot(b[0]-a[0], b[1]-a[1]) > 4:
                glazed(m, a, b, key, range(14))
            key += 1
    for inner, _ in BANDS[4:]:
        glazed(m, *inner, key, range(14))
        key += 1
    court = [((15.4, 4), (14.8, -2)), ((14.8, -2), (13.2, -8.8)), ((13.2, -8.8), (22.5, -11.3))]
    for a, b in court:
        w = m.wall(a, b)
        for i, s in enumerate((w.length*.27, w.length*.73)):
            punched(m, w, s, 1.9, 1.55, .85, range(1, 14), key, i, 2)
        key += 1
    rooftop(m)
    podium(m)
    for x, y, h in ((5.2, -2.2, 8.5), (9.4, -4.6, 7), (2.6, -9, 7.5)):
        m.tree(x, y, 0, h, "palm")
    if m.detail:
        for x, y, h in ((-34.4, -14.4, 8), (-29.6, -31, 8.5), (31.2, -10.2, 7)):
            m.tree(x, y, 0, h, "palm")
