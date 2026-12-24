"""Huntington Bank Stadium, University of Minnesota Twin Cities.

The origin is the centre of the pitch. +X runs along the field, away from the
open plaza end. The bowl is a set of concentric rings. Each is a radius from the
centre for every five degrees, measured on lidar and mirrored to four quadrants.
"""
from bisect import bisect
from math import atan2, cos, degrees, hypot, pi, radians, sin
from art import (along, ashlar, brick, curtain, display, edges, glass, lit, metal,
                 rectangle, seats, turf, window)
from details import flag

PLACE = {'name': 'Huntington Bank Stadium',
 'at': [-93.22456191, 44.97652314],
 'angle': 0,
 'group': 'attraction',
 'view': [2, -4, 12, 16.75, 52, 68],
 'detail': 150,
 'replace': [],
 'area': [(-124, 66), (-95, 93), (-50, 111), (0, 113), (50, 108), (94, 94), (130, 61), (149, 0),
          (129, -74), (94, -94), (50, -108), (0, -112.5), (-50, -108), (-93, -94), (-104, -20)],
 'anchor': [-20, -90, 43]}

# Radii at 0, 5 ... 90 degrees from the long axis.
FRONT = (62,62.3,62.8,64,65.4,66.4,66,63.8,59.2,53.3,49.2,46.4,44,42,40.4,39.2,38.2,37.7,37.4)
BREAK = (86.5,87,88,90,91.2,92.2,91.8,90.4,88.4,85.9,82,78,73.3,69.7,66.8,64.7,63.4,62.6,62.3)
BACK = (113.6,114.8,116,118,119.1,119.8,119.6,118.4,116.6,114.5,112,108.5,104.7,100.6,97,94.1,92.3,91.2,90.6)
RIM = (149,149,148,146.2,145,143.3,141,138.4,135,132.4,130,126.5,123,120.4,117.5,115.4,113.8,112.9,112.4)
ROOF = (113,113,113,113,113,111,109,106,104,101,98.5,94.5,90.2,86.6,83.5,81,79.8,78.9,78.4)

PITCH = 1.4      # raised to clear the 32 m terrain grid at the west end zone
LOWER = (1.9, 8.3)
UPPER = (13.1, 25.5)
UNDER = .65       # share of the south upper deck that is seating below the suites
DECK = 26.
NORTH_END = ((-80, 39.1), (-124.5, 66.2))
SOUTH_END = ((-61.5, -46.4), (-93.2, -93.4))
ROOF_END = ((90, -58.4), (107.5, -80.4))

MAROON, SILVER, CONCRETE = "7c2b3b", "bfc1bf", "c9c4b9"
BRICK, STONE, STEEL = brick("9b5341"), ashlar("e6d9bd"), metal("a9b1b8")


def ring(table, a, grow=0):
    """Point on a ring at polar angle a, in degrees."""
    t = abs((a+180) % 360-180)
    t = min(t, 180-t)/5
    i = min(int(t), 17)
    r = table[i]+(table[i+1]-table[i])*(t-i)+grow
    return r*cos(radians(a)), r*sin(radians(a))


def mix(a, b, t):
    return [p+(q-p)*t for p, q in zip(a, b)]


SEATED = mix(BREAK, BACK, UNDER)


def solve(table, f, a, b):
    for _ in range(40):
        c = (a+b)/2
        if (f(*ring(table, a)) > 0) == (f(*ring(table, c)) > 0):
            a = c
        else:
            b = c
    return (a+b)/2


def cut(where, table):
    """Angle at which a ring meets a section line."""
    if where == 0:
        return 360
    side, value = where
    if side in "SN":
        return solve(table, lambda x, y: x-value, *((181, 359) if side == "S" else (361, 539)))
    (x, y), (u, v) = value
    span = {"a": (188, 238), "b": (312, 349), "c": (482, 532)}[side]
    return solve(table, lambda p, q: (p-x)*(v-y)-(q-y)*(u-x), *span)


def runs(sides, corner):
    """Section lines and the bays between them. Maroon blocks sit within 47 m of midfield."""
    xs = [-47+94*i/sides for i in range(sides+1)]
    n = lambda k: round(k*corner)
    return (
        ("sw", ("a", SOUTH_END), ("S", -47), n(5)),
        *(("south", ("S", a), ("S", b), 1) for a, b in zip(xs, xs[1:])),
        ("se", ("S", 47), ("b", ROOF_END), n(5)),
        ("east", ("b", ROOF_END), 0, n(5)),
        ("east", 0, ("N", 47), n(11)),
        *(("north", ("N", -a), ("N", -b), 1) for a, b in zip(xs, xs[1:])),
        ("nw", ("N", -47), ("c", NORTH_END), n(7)),
    )


# build() picks the coarser bays for the distant version. They stay within .6 m.
FINE, COARSE = runs(8, 1), runs(4, .6)
RUNS = FINE


def stations(table, names=None):
    """Bays of a ring, counterclockwise from the southwest entry to the northwest."""
    result = []
    for name, start, end, n in RUNS:
        if names and name not in names:
            continue
        a, b = cut(start, table), cut(end, table)
        result += [(name, a+(b-a)*i/n, a+(b-a)*(i+1)/n) for i in range(n)]
    return result


def bays(table, names=None, grow=0):
    return [(name, ring(table, a, grow), ring(table, b, grow)) for name, a, b in stations(table, names)]


def rows(m, near, far, z, top, count, colour):
    """Stepped seating between two rings of matching bays, with radial aisles."""
    count = count if m.detail else 1
    for i, ((name, a, b), (_, c, d)) in enumerate(zip(near, far)):
        tint = seats(colour(name))
        for j in range(count):
            s, t = j/count, (j+1)/count
            p, q, u, v = along(a, c, s), along(b, d, s), along(a, c, t), along(b, d, t)
            low, high = z+(top-z)*s, z+(top-z)*t
            if m.detail:
                m.quad((*p, low), (*q, low), (*q, high), (*p, high), tint)
                low = high
            m.quad((*p, low), (*q, low), (*v, high), (*u, high), tint)
        if m.detail:
            step = (top-z)/count+.07
            for e, f, sign in ((a, c, 1), (b, d, -1)):
                k, l = hypot(b[0]-a[0], b[1]-a[1]), hypot(d[0]-c[0], d[1]-c[1])
                e2, f2 = (along(a, b, .42/k), along(c, d, .42/l)) if sign > 0 else \
                         (along(b, a, .42/k), along(d, c, .42/l))
                quad = [(*e, z+step), (*e2, z+step), (*f2, top+step), (*f, top+step)]
                m.quad(*(quad if sign > 0 else [quad[1], quad[0], quad[3], quad[2]]), "ccc9c0")


def band(m, line, z, top, tint, inward=True, outline=None):
    """A vertical or raked strip. By default it faces the pitch."""
    for (_, a, b), (_, c, d) in zip(line, outline or line):
        if inward:
            m.quad((*b, z), (*a, z), (*c, top), (*d, top), tint)
        else:
            m.quad((*a, z), (*b, z), (*d, top), (*c, top), tint)


def shelf(m, near, far, z, tint, top=None):
    for (_, a, b), (_, c, d) in zip(near, far):
        m.quad((*a, z), (*c, z if top is None else top), (*d, z if top is None else top), (*b, z), tint)


def spaced(line, step):
    """Resample a polyline to equal chords for a regular facade."""
    path = [line[0][1]]+[b for _, _, b in line]
    reach = [0]
    for a, b in zip(path, path[1:]):
        reach.append(reach[-1]+hypot(b[0]-a[0], b[1]-a[1]))
    n = round(reach[-1]/step)
    points = []
    for i in range(n+1):
        s = reach[-1]*i/n
        j = min(max(bisect(reach, s)-1, 0), len(path)-2)
        points.append(along(path[j], path[j+1], (s-reach[j])/(reach[j+1]-reach[j])))
    return list(zip(points, points[1:]))


def pitch(m):
    """Regulation gridiron along X, with plain end zones and no artwork."""
    z, white = PITCH, "f6f3e4"
    step = 5 if m.detail else 12
    loop = [ring(FRONT, a) for a in range(0, 360, step)]
    inner = [ring(FRONT, a, -4) for a in range(0, 360, step)]
    green = turf("4c8047")
    m.cap(inner, z, green)
    for (a, b), (c, d) in zip(edges(inner), edges(loop)):
        m.quad((*a, z), (*c, 1.62), (*d, 1.62), (*b, z), green)   # soft edge over coarse terrain
        m.quad((*d, 1.55), (*c, 1.55), (*c, LOWER[0]), (*d, LOWER[0]), BRICK)
    for i in range(10):
        m.cap(rectangle((i-4.5)*9.144, 0, 9.144, 48.77), z+.04, turf("5b9150" if i % 2 else "508648"))
    for s in (-1, 1):
        m.cap(rectangle(s*50.29, 0, 9.144, 48.77), z+.04, turf("85293a"))
        m.cap(rectangle(s*54.95, 0, .5, 49.8), z+.1, white)
        m.cap(rectangle(s*45.72, 0, .45, 48.77), z+.1, white)
        m.cap(rectangle(0, s*24.95, 110.4, 1.1), z+.1, white)
        m.cap(rectangle(0, s*26.6, 46, 1.8), z+.1, "dfae3f")
        gold = "f0c541"
        m.column(s*56.5, 0, z, .2, 1.8, gold, 6)
        m.wire((s*56.5, 0, 2.7), (s*54.9, 0, 2.95), .15, gold)
        m.wire((s*54.9, -2.82, 2.95), (s*54.9, 2.82, 2.95), .13, gold)
        for t in (-1, 1):
            m.wire((s*54.9, t*2.82, 2.95), (s*54.9, t*2.82, 12.1), .12, gold)
    for i in range(-9, 10):
        m.cap(rectangle(i*4.572, 0, .26, 48.77), z+.1, white)
    if m.detail:
        for i in range(-49, 50):
            if i % 5:
                for y in (-23.6, -6.1, 6.1, 23.6):
                    m.cap(rectangle(i*.9144, y, .14, .7), z+.1, white)
    # Low bleachers wrap the plaza end in front of the open concourse.
    start, end = cut(("c", NORTH_END), FRONT), cut(("a", SOUTH_END), FRONT)+360
    line = [(start+(end-start)*i/8, start+(end-start)*(i+1)/8) for i in range(8)]
    near = [("w", ring(FRONT, a), ring(FRONT, b)) for a, b in line]
    far = [("w", ring(FRONT, a, 8.7), ring(FRONT, b, 8.7)) for a, b in line]
    rows(m, near, far, LOWER[0], 3.55, 4, lambda _: SILVER)
    plaza(m, far)


def plaza(m, arc):
    """The gated west concourse, its brick piers and rail, and two flagstaffs."""
    fence = [(-94.5, 35), (-91.6, 40.5)]
    south = [(-101.3, -1), (-101.6, -9), (-101, -17), (-98.7, -26), (-95.4, -35), (-91.3, -44),
             (-85.8, -52.5), (-79.7, -59.2)]
    edge = [arc[0][1]]+[b for _, _, b in arc]
    north, entry = (ring(FRONT, cut(key, FRONT)) for key in (("c", NORTH_END), ("a", SOUTH_END)))
    m.cap(edge[::-1]+[north, (-91.6, 46.2)]+fence[::-1]+south+[(-70.2, -59.3), entry], 2.9, "cfc8bb")
    for path in (fence, south):
        for a, b in zip(path, path[1:]):
            m.quad((*a, 1.6), (*b, 1.6), (*b, 2.9), (*a, 2.9), CONCRETE)
            w = m.wall(a, b)
            for s in ((w.length*.25, w.length*.75) if m.detail else (w.length*.5,)):
                m.box(*w.xy(s), 2, .95, .95, 5.65, BRICK, w.angle, bottom=False, top=False)
                m.box(*w.xy(s), 7.65, 1.2, 1.2, .3, STONE, w.angle)
            for z in (4, 7.1):
                m.wire(w.pt(0, z), w.pt(w.length, z), .07, "2f3337")
            if m.detail:
                for i in range(int(w.length/1.3)):
                    m.wire(w.pt(i*1.3, 2.9), w.pt(i*1.3, 7.1), .03, "2f3337")
    flag(m, -89.3, -42.2, 2.9, 24.7, 1.35)
    flag(m, -81.2, -54, 2.9, 20.9, 1.2, False)


def facade(m):
    """Brick piers and limestone bands all around the outside of the horseshoe."""
    line = spaced(bays(RIM, grow=-1.3), 7.2)
    gates = {}
    for a in (-45, 1, 50):
        p = ring(RIM, a)
        gates[min(range(len(line)), key=lambda i: hypot(*(q-r for q, r in zip(along(*line[i], .5), p))))] = a
    for i, (a, b) in enumerate(line):
        w = m.wall(a, b)
        middle = w.length/2
        w.panel(middle, .5, w.length, 22.6, BRICK, 0)
        w.panel(middle, 23.1, w.length, 4.1, STONE, .55)
        if m.detail:
            w.panel(middle, 14.6, w.length, .75, STONE, .3)
        # Few rooms are occupied. The same ones are lit in both versions.
        lamp = (i*7+i*i*3) % 11
        opening = w.length-1.9
        upper = window("5f6358") if lamp in (2, 9) else glass("37454f")
        w.panel(middle, 16, opening, 6, upper, .12)
        if i in gates:
            w.arch(middle, 1.8, w.length-.5, 12.3, STONE, .5)
            w.arch(middle, 1.8, w.length-2.7, 10.7, glass("24272a"), .62)
            m.light(*w.pt(middle, 7, 3), 11, "ffc98a")
        else:
            w.panel(middle, 3.6, opening, 9.1, window("675c4b") if lamp == 5 else glass("303a42"), .12)
            if m.detail:
                w.panel(middle, 9.4, opening, 1.3, STONE, .2)
                w.panel(middle, 12.7, opening, .5, STONE, .3)
        if m.detail:
            w.panel(middle, 18.9, opening, .16, "7d8488", .16)
            w.panel(middle, 16, .16, 6, "7d8488", .16)
        # The pier shares the joint between neighbouring bays.
        for p, q in (((-.78, 0), (-.78, 1.3)), ((-.78, 1.3), (.78, 1.3)), ((.78, 1.3), (.78, 0))):
            m.quad(w.pt(p[0], .5, p[1]), w.pt(q[0], .5, q[1]), w.pt(q[0], 23.1, q[1]), w.pt(p[0], 23.1, p[1]), BRICK)
        if m.detail:
            w.panel(0, 1, 1.75, 3.3, STONE, 1.36)
            w.panel(0, 22.9, 1.6, .5, STONE, 1.34)
    outer, back = bays(RIM, grow=-.75), bays(RIM, grow=-1.5)
    shelf(m, back, outer, 27.2, STONE)
    band(m, back, DECK, 27.2, STONE)


def bowl(m):
    colour = lambda name: MAROON if name in ("north", "south") else SILVER
    under, open_air = ("sw", "south", "se"), ("east", "north", "nw")
    rows(m, bays(FRONT), bays(BREAK), *LOWER, 6, colour)
    rows(m, bays(BREAK, under), bays(SEATED, under), UPPER[0], 21.2, 6, colour)
    rows(m, bays(BREAK, open_air), bays(BACK, open_air), *UPPER, 8, colour)
    lip = bays(BREAK, grow=-.2)
    band(m, bays(BREAK, grow=.6), 8, 10.8, "42413f")
    band(m, lip, 10.6, 13.9, "71283a")
    if m.detail:
        band(m, bays(BREAK, ("north", "south"), -.28), 11.7, 12.7, lit("ead9ab"))
        # Dark vomitories at the foot of each upper section.
        for near, far, top in ((bays(BREAK, under), bays(SEATED, under), 21.2),
                               (bays(BREAK, open_air), bays(BACK, open_air), UPPER[1])):
            for (_, a, b), (_, c, d) in zip(near, far):
                s, t = .07, .2
                k = 1.1/hypot(b[0]-a[0], b[1]-a[1])
                p, q = along(a, b, .5-k), along(a, b, .5+k)
                u, v = along(c, d, .5-k), along(c, d, .5+k)
                h = lambda f: UPPER[0]+f*(top-UPPER[0])+1.1
                m.quad((*along(p, u, s), h(s)), (*along(q, v, s), h(s)),
                       (*along(q, v, t), h(t)), (*along(p, u, t), h(t)), "4a4946")
    # Upper concourse, its pale roof edge and the wind screen behind the seats.
    back, screen, rim = bays(BACK, open_air), bays(BACK, open_air, 6.4), bays(RIM, open_air, -1.5)
    shelf(m, back, screen, UPPER[1], "9ba3aa")
    shelf(m, screen, rim, DECK, "e2e1dc")
    band(m, screen, UPPER[1], 29, "77313f")
    band(m, bays(BACK, open_air, 6.9), DECK, 29, STEEL, False)
    shelf(m, screen, bays(BACK, open_air, 6.9), 29, STEEL)
    # Marching band entry and the east tunnel in the lower stand.
    for y, w in ((3, 15), (-15.5, 4)):
        m.box(66, y, 1, 7.6, w, 2.7, "8d8a83", top="77313f" if w > 5 else "3c3d3d", bottom=False)


def ends(m):
    """Three cross walls close the horseshoe. The two west ones hold the great arches."""
    def crossing(table, key, grow=0):
        return ring(table, cut(key, table), grow)
    for key, south in ((("a", SOUTH_END), True), (("c", NORTH_END), False)):
        back = crossing(SEATED if south else BACK, key)
        top = 21.2 if south else UPPER[1]
        profile = [(crossing(FRONT, key), LOWER[0]+.5), (crossing(BREAK, key), 9.4),
                   (crossing(BREAK, key), UPPER[0]+.9), (back, top+.9), (crossing(RIM, key, -.8), 27.2)]
        if south:
            profile.insert(4, (crossing(BACK, key), 27.2))
        path = profile if south else profile[::-1]
        for (a, h), (b, k) in zip(path, path[1:]):
            if hypot(a[0]-b[0], a[1]-b[1]) < .1:
                continue
            m.quad((*a, .5), (*b, .5), (*b, k), (*a, h), BRICK)
            w = m.wall(a, b)
            m.quad(w.pt(0, h-.8, .22), w.pt(w.length, k-.8, .22), w.pt(w.length, k, .22), w.pt(0, h, .22), STONE)
            m.quad(w.pt(0, h, .22), w.pt(w.length, k, .22), w.pt(w.length, k, -.7), w.pt(0, h, -.7), STONE)
        w = m.wall(path[0][0], path[-1][0])
        centre = (-77, -69.2) if south else (-98.7, 50.2)
        s = (centre[0]-w.a[0])*w.cs+(centre[1]-w.a[1])*w.sn
        w.arch(s, 2, 15.4, 13.6, STONE, .3, 16)
        w.arch(s, 2, 12.2, 11.9, glass("292a2d"), .42, 16)
        w.box(s, 8.9, 12.6, 5.6, 2.3, "e8e9e6", 2.7)
        for j in (-1, 1):
            w.box(s+j*5.4, 2, .6, .6, 6.9, STEEL, 4.6, top=False)
        m.light(*w.pt(s, 7, 4), 15, "ffcf94")
        # Glazed lobby toward the outer corner, with a tall window above it.
        far = w.length-4.4 if south else 4.4
        w.panel(far, 16, 5.6, 6, glass("37454f"), .12)
        w.panel(far, 23.1, 8.8, 4.1, STONE, .3)
        if south:
            lobby = w.length-9.4
            w.panel(lobby, 2.2, 15, 10.6, curtain("475763"), .5)
            if m.detail:
                for j in range(7):
                    w.panel(lobby-7.5+j*2.5, 2.2, .16, 10.6, STEEL, .56)
                for z in (5.6, 9.1, 12.7):
                    w.panel(lobby, z, 15, .16, STEEL, .56)
        else:
            w.panel(8.2, 2.2, 9, 3, glass("596b78"), .12)
            m.box(*w.xy(9, .1), 2.2, 1, 1, 3.4, STONE, w.angle)
        for j in ((w.length-.6, w.length-8) if south else (.6, 8)):
            w.box(j, .5, 1.5, 1.3, 22.6, BRICK, .4, top=STONE)


def south_side(m):
    """Suites and club floors below the long, thin roof."""
    under = ("sw", "south", "se")
    base = bays(SEATED, under)
    steps = ((21.2, 24.3, .2, "4b4a49"), (24.9, 28.9, 1.6, curtain("52687a")), (29.5, 32.6, 2.4, "4b4d50"),
             (33.2, 37.4, 3.1, curtain("5b7486")))
    previous = base
    for z, top, out, tint in steps:
        face = bays(SEATED, under, out)
        nose = bays(SEATED, under, out-1.2)
        shelf(m, previous, face, z, "aaa79f")
        band(m, face, z, top, tint)
        band(m, nose, top, top+.6, STEEL)
        shelf(m, nose, bays(SEATED, under, out+1.5), top+.6, "b9b6ae")
        previous = nose
    # Roof: a shallow dish that falls from both edges to a gutter.
    inner, outer = bays(ROOF, under), bays(RIM, under)
    gutter = [(n, along(a, c, .72), along(b, d, .72)) for (n, a, b), (_, c, d) in zip(inner, outer)]
    white = "eeeeea"
    shelf(m, inner, gutter, 41, white, 40.6)
    shelf(m, gutter, outer, 40.6, white, 40.8)
    band(m, inner, 39.9, 41, STEEL)
    soffit = bays(SEATED, under, 3.1)
    for (_, a, b), (_, c, d) in zip(inner, soffit):
        m.quad((*b, 39.9), (*d, 37.4), (*c, 37.4), (*a, 39.9), "c3c8ca")
    # Outside: glass corners, two brick fields and a flared metal eave.
    wall = bays(RIM, under, -4.2)
    band(m, outer, 40.1, 40.8, "d6d9da", False)
    band(m, wall, 36.4, 40.1, metal("8d969d"), False, outer)
    shelf(m, wall, bays(RIM, under, -.75), 27.2, STONE)
    line = spaced(wall, 7.4)
    n = len(line)
    for i, (a, b) in enumerate(line):
        w = m.wall(a, b)
        c = w.length/2
        solid = .14 < i/n < .36 or .67 < i/n < .84
        w.panel(c, 27.2, w.length, 1.7, curtain("4b5e6c"), 0)
        w.panel(c, 28.9, w.length, 7.5, BRICK if solid else curtain("4b5e6c"), .1 if solid else 0)
        if m.detail and not solid:
            for j in range(3):
                w.panel(w.length*j/3+.08, 27.2, .15, 9.2, STEEL, .08)
            for z in (29.4, 31.7, 34):
                w.panel(c, z, w.length, .13, STEEL, .08)
    # Ends of the suite building and roof.
    for key, flip in ((("a", SOUTH_END), False), (("b", ROOF_END), True)):
        def at(table, grow=0):
            return ring(table, cut(key, table), grow)
        def face(p, q, tint, *z):
            a, b, c, d = (*p, z[0]), (*q, z[1]), (*q, z[2]), (*p, z[3])
            m.quad(*((b, a, d, c) if flip else (a, b, c, d)), tint)
        s, w, r, e = at(SEATED, 3.1), at(RIM, -4.2), at(ROOF), at(RIM)
        if flip:
            face(at(SEATED), w, BRICK, 21, DECK, 29, 29)
        else:
            face(s, w, BRICK, 25, 26.5, 27.2, 27.2)
        face(s, w, curtain("4b5e6c"), 27.2 if not flip else 29, 27.2 if not flip else 29, 37.4, 37.4)
        face(r, s, STEEL, 39.9, 37.4, 40.9, 41)
        face(s, w, STEEL, 37.4, 36.4, 40.7, 40.9)
        face(w, e, STEEL, 36.4, 40.1, 40.8, 40.7)
        if m.detail:
            wall_ = m.wall(w, s) if flip else m.wall(s, w)
            for j in range(1, 12):
                wall_.panel(wall_.length*j/12, 29, .16, 8, STEEL, .08)
            for z in (29.5, 32.5, 35):
                wall_.panel(wall_.length/2, z, wall_.length, .16, STEEL, .08)
    # The long floodlight rail stays in the distant version too.
    for name, a, b in inner:
        m.beam((*a, 42.4), (*b, 42.4), .24, STEEL, 4 if m.detail else 3)
        w = m.wall(b, a)
        count = max(2, round(w.length/3)) if m.detail else 1
        for j in range(count):
            s = w.length*(j+.5)/count
            if m.detail:
                m.beam(w.pt(s, 40.9, -.4), w.pt(s, 42.4), .12, STEEL, 3)
                w.box(s, 41.75, 1.2, .5, .7, lit("fff4d6"), .3)
            else:
                w.panel(s, 41.8, w.length*.4, .55, lit("fff4d6"), .3)
    for a in (238, 262, 285, 306):
        m.light(*ring(ROOF, a, -10), 34, 48, "fff0cf")
    # Rooftop units at their surveyed positions.
    for x, y, w, d, h in ((-32.5, -93, 5, 4, 1.7), (19, -93.5, 4, 5, 1.8), (31.5, -98.5, 3, 6, 1.9),
                          (58, -99.5, 13, 5, 2), (-64.5, -95.5, 5, 3, 2), (62, -91, 2, 3.6, 1.9)):
        m.box(x, y, 40.6, w, d, h, STEEL, bottom=False, top="d3d6d6")


def scoreboards(m):
    """West video board on brick piers, and the small one beside the south roof."""
    angle = radians(79.7)
    x0, y0 = -96.3, 17.
    def at(u, v):
        return x0+u*cos(angle)-v*sin(angle), y0+u*sin(angle)+v*cos(angle)
    body = metal("b4bec6")
    m.box(x0, y0, 12.3, 35.1, 5, 21.8, body, angle, top="dfe2e2")
    # East is the video face. Its content is deliberately blank.
    east, west = m.wall(at(-17.55, -2.5), at(17.55, -2.5)), m.wall(at(17.55, 2.5), at(-17.55, 2.5))
    east.panel(17.55, 12.6, 34.5, 21.2, "2b2c31", .1)
    east.panel(17.55, 16.4, 31.6, 13.4, display("6d2836"), .2)
    east.panel(17.55, 13.2, 31.6, 1.9, display("c89b45"), .2)
    # The blank crest is part of the measured outline.
    for w, v in ((east, -2.65), (west, 2.65)):
        s = 17.55
        for r, tint, out in ((6.6, "d3a446", .28), (5.9, "79283a", .4)):
            n = 14 if m.detail else 6
            c = w.pt(s, 32.2, out)
            for i in range(n):
                p, q = (w.pt(s+r*cos(pi*k/n), 32.2+(r-.8)*sin(pi*k/n), out) for k in (i, i+1))
                m.tri(c, p, q, tint)
                if r > 6:
                    back = [w.pt(s+r*cos(pi*k/n), 32.2+(r-.8)*sin(pi*k/n), -2.5) for k in (i, i+1)]
                    m.quad(p, back[0], back[1], q, "9f8a5c")
    for s in (5.5, 29.6):
        west.panel(s, 31.3, 6.6, 1.1, "59616a", .08)
    if m.detail:
        for i in range(1, 24):
            west.panel(35.1*i/24, 12.3, .1, 18.8, "9aa5ae", .06)
    for i in range(7):
        u = -16.2+i*5.4
        m.box(*at(u, 3.15), 2, 1.25, 1.3, 20.3, BRICK, angle, bottom=False, top=STONE)
        m.box(*at(u, -1.7), 2, 1.25, 1.3, 10.4, BRICK, angle, bottom=False, top=False)
    m.box(*at(0, 2.2), 8, 32.4, .7, 1.5, body, angle)
    for z in (3.4, 6.2):
        m.wire((*at(-17, 3.1), z), (*at(17, 3.1), z), .07, "2f3337")
    m.light(*at(0, -9), 18, 28, "ffc7a0")
    # Southeast auxiliary board. The outer returns fix its base line and top.
    a = atan2(15, 8.5)
    x, y = 109.3, -52.8
    m.box(x, y, 30.2, 17.2, 2.6, 10.9, STEEL, a, top="d9dcdc")
    ux, uy = cos(a), sin(a)
    w = m.wall((x+8.6*ux-1.3*uy, y+8.6*uy+1.3*ux), (x-8.6*ux-1.3*uy, y-8.6*uy+1.3*ux))
    w = w if (w.xy(0, 1)[0] < w.a[0]) else m.wall(w.b, w.a)
    w.panel(8.6, 31.4, 15.4, 8.6, display("5a2632"), .12)
    for s in (-6, 0, 6):
        m.box(x+s*ux, y+s*uy, 25.4, .7, .7, 4.8, STEEL, a, bottom=False, top=False)


def rooftop(m):
    """Two frame lights on the north rim, camera platforms and plant rooms."""
    for x, y, a in ((-68.6, 95, radians(19)), (70.2, 94.4, radians(-19))):
        def at(u, v=0):
            return x+u*cos(a)-v*sin(a), y+u*sin(a)+v*cos(a)
        for u in (-18.2, -6.1, 6.1, 18.2):
            m.beam((*at(u), DECK), (*at(u), 43), .42, "e3e6e6", 6 if m.detail else 4)
        for z in (42.7, 45.2):
            for v in ((-1.1, 1.1) if m.detail else (0,)):
                m.beam((*at(-18.9, v), z), (*at(18.9, v), z), .22, "e3e6e6", 4)
        if m.detail:
            for i in range(12):
                u = -18.9+i*3.15
                m.beam((*at(u, 1.1), 42.7 if i % 2 else 45.2), (*at(u+3.15, 1.1), 45.2 if i % 2 else 42.7),
                       .1, "e3e6e6", 3)
        for i in range(12 if m.detail else 5):
            n = 12 if m.detail else 5
            m.box(*at(-17.3+34.6*i/(n-1), -1.4), 43.2, 20/n, .7, 1.5, lit("fff6dd"), a)
        for u in (-12, 0, 12):
            m.light(*at(u, -2), 44, 17, "fff3d6", True)
        m.light(*at(0, -36), 22, 46, "fff0cf")
    # Northwest penthouse, then the camera and mechanical boxes.
    m.box(-103, 71.8, DECK, 28, 7.4, 5.4, "d3d7d8", radians(48), bottom=False, top="e6e8e6")
    w = m.wall((-103-14*cos(radians(48))-3.7*sin(radians(48)), 71.8-14*sin(radians(48))+3.7*cos(radians(48))),
               (-103-14*cos(radians(48))+3.7*sin(radians(48)), 71.8-14*sin(radians(48))-3.7*cos(radians(48))))
    w.panel(3.7, 27.3, 6.2, 2.9, glass("394750"), .1)
    for x, y, w, d, top in ((136.5, -8.7, 8, 6.6, 31.4), (115.8, -3, 5, 7, 29.7), (-3.2, 91.8, 7, 5, 29.2),
                            (48, 97, 7.2, 8.6, 31.3)):
        m.box(x, y, 25.4, w, d, top-25.4, "d5d8d7", bottom=False, top="e8e9e6")
    m.box(126.4, -10.7, DECK, 12.4, 1.6, 3.9, STEEL, bottom=False)


def build(m):
    global RUNS
    RUNS = FINE if m.detail else COARSE
    pitch(m)
    bowl(m)
    facade(m)
    ends(m)
    south_side(m)
    scoreboards(m)
    rooftop(m)
