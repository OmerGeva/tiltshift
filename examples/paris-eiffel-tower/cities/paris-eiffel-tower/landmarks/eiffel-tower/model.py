"""Tour Eiffel, Champ de Mars. One quadrant repeated around the vertical axis."""
from math import cos, sin, pi
from art import ashlar, glass, lit, metal, pavers, washed, warm

PLACE = dict(name="Eiffel Tower", at=[2.294479, 48.858296], angle=43,
             group="attraction", view=[0, 0, 157, 16.22, 61, -29], detail=130,
             replace=[[(-62.5, -62.5), (62.5, -62.5), (62.5, 62.5), (-62.5, 62.5)]],
             lot=dict(ground=[-63.5, -63.5, 63.5, 63.5], surface="plaza"))

RIB = lit("ad6b32")
WEB = washed("ac6935")
LIGHT = lit("efab57")
IRON = metal("604338")
GLASS = glass("43515a")
ROOF = metal("939283")

# Height, half span to the outer chord, half span to the inside of each leg.
STATIONS = [(5, 60.8, 46), (17, 54.1, 40), (29, 47.9, 34.5),
            (41, 42.2, 29.5), (53, 37.1, 25), (65, 32.5, 21.2),
            (77, 28.5, 17.9), (89, 25, 15), (101, 22, 12.5),
            (113, 19.4, 10.4), (125, 17, 8.4), (137, 15, 6.6),
            (149, 13.1, 5), (161, 11.6, 3.7), (173, 10.4, 2.7),
            (185, 9.4, 1.9), (197, 8.6, 1.3), (209, 7.9, .9),
            (221, 7.3, .7), (233, 6.8, .55), (245, 6.4, .45),
            (257, 6.1, .4), (269, 5.9, .4)]


def turn(i, x, y, z):
    return (*((x, y), (-y, x), (-x, -y), (y, -x))[i], z)


def pier(m, i):
    def point(x, y, z):
        return turn(i, x, y, z)

    for z, w, h, paint in [(0, 18, .8, ashlar("ad9880")), (.8, 17, 3.8, ashlar("dccab2")),
                           (4.6, 17.6, .6, ashlar("efdfc5")), (5.2, 15, .5, IRON)]:
        m.box(*point(53.5, 53.5, z), w, w, h, paint)
    if m.detail:
        for x in (46.5, 60.5):
            for y in (46.5, 60.5):
                m.box(*point(x, y, 5.7), 2.7, 2.7, 1.5, IRON)
        for axis in range(2):
            for t in (50, 53.5, 57):
                x, y = (t, 44.95) if axis else (44.95, t)
                m.box(*point(x, y, .8), 2.7 if axis else .2, .2 if axis else 2.7, 3.2, GLASS)

    def frame(section):
        z, a, b = section
        return [point(x, y, z) for x, y in ((a, a), (b, a), (b, b), (a, b))]

    for low, high in zip(STATIONS, STATIONS[1:]):
        z, a, b = low
        foot, head = frame(low), frame(high)
        r = .075 * (a-b)
        for j in range(4):
            k = (j+1) % 4
            outside = j in (0, 3)
            if m.detail or j == 0:
                m.beam(foot[j], head[j], r, RIB if j != 2 else WEB, 4)
            else:
                m.wire(foot[j], head[j], r*.78, WEB)
            if outside or m.detail or z < 113:
                if outside and m.detail:
                    m.beam(foot[j], foot[k], .58*r, WEB, 3)
                else:
                    m.wire(foot[j], foot[k], .47*r, WEB)
                for u, v in ((j, k), (k, j)):
                    if outside and m.detail:
                        m.beam(foot[u], head[v], r*.66, RIB, 3)
                    elif outside:
                        # At distance keep the silhouette of each diagonal as a strip.
                        dx, dy, _ = turn(i, r if j == 0 else 0, r if j == 3 else 0, 0)
                        x, y, z0 = foot[u]
                        X, Y, z1 = head[v]
                        m.quad((x-dx, y-dy, z0), (x+dx, y+dy, z0),
                               (X+dx, Y+dy, z1), (X-dx, Y-dy, z1), RIB)
                    else:
                        m.wire(foot[u], head[v], r*.47, WEB)
                    if outside and m.detail:
                        mid = tuple((x+y)/2 for x, y in zip(foot[u], head[u]))
                        edge = tuple((x+y)/2 for x, y in zip(foot[u], head[v]))
                        m.wire(mid, edge, .19*r, IRON)
                        m.wire(mid, foot[v], .18*r, WEB)
                        m.wire(mid, head[v], .18*r, WEB)
            if j == 0 and m.detail:
                m.box(*point(a, a, z-.33), 1.65*r, 1.65*r, .66, RIB)
        # Inclined lift ways converge beneath the second platform.
        if z < 113:
            h, c, d = high
            for t in (-1, 1):
                u, v = (a+b)/2, (c+d)/2
                if m.detail:
                    m.beam(point(u+t, u-t, z), point(v+t, v-t, h), .52, IRON, 4)
                else:
                    m.wire(point(u+t, u-t, z), point(v+t, v-t, h), .45, IRON)
            if z in (29, 77) and i % 2 == (z == 29):
                m.box(*point(u, u, z), 3.7, 3.7, 3.3, washed("a63826"))
                m.box(*point(u, u, z+3.3), 3.5, 3.5, 1.5, GLASS)


def arch(m, i):
    # The bow leans with the battered face. Hangers meet the platform girder.
    count = 28 if m.detail else 14

    def node(j, offset=0):
        t = (j/count-.5)*2.44
        z = 4 + (35+offset)*cos(t)
        return turn(i, (39+offset)*sin(t), 60.5-.465*z, z)

    for j in range(count):
        a, b = node(j), node(j+1)
        c, d = node(j, 2.6), node(j+1, 2.6)
        m.beam(a, b, .94, RIB, 4 if m.detail else 3)
        m.wire(c, d, .53, WEB)
        m.wire(a, d, .21, RIB)
        if m.detail:
            m.wire(b, c, .19, WEB)
            m.wire(node(j, -.85), node(j+1, -.85), .14, LIGHT)
        if abs(c[0 if i%2 == 0 else 1]) < 31:
            top = turn(i, 27*(2*j/count-1)*1.6, 36, 53)
            m.wire(c, top, .34, RIB)
            m.wire(d, top, .24, WEB)
            if m.detail:
                m.wire(a, top, .15, IRON)
        if j % (2 if m.detail else 1) == 0:
            m.wire(a, c, .28, RIB)


def gallery(m, i, z, r, hole, height):
    def bar(x, y, bottom, w, d, h, paint):
        m.box(*turn(i, x, y, z+bottom), w, d, h, paint, i*pi/2)

    # Four interlocking strips leave an open well.
    w = r-hole
    bar(w/2, r-w/2, -1, r+hole, w, 1, ROOF)
    bar(0, r, -height, 2*r, 1.1, .65, RIB)
    bar(0, r+.34, -.95, 2*r, .7, .32, LIGHT)
    bays = round(r/2)
    for j in range(bays):
        x = r*(2*j/bays-1)
        for sign in (-1, 1):
            m.wire(turn(i, x+r/bays, r, z-height+.32),
                   turn(i, x+(1+sign)*r/bays, r, z-.85), .25, RIB)
        if m.detail:
            bar(x, r, -height+.65, .34, .65, height-.65, IRON)
            bar(x, r, 0, .12, .15, 1.25, WEB)
    bar(0, r, 1.15, 2*r, .19, .17, RIB)
    length = 1.03*r
    if z == 57 and i == 3:
        return
    h = 5.2 if z == 57 else 3.7
    bar(0, r-6, 0, length, 8, h, GLASS)
    bar(0, r-6, h, length+1, 9, .54, metal("99554b") if i == 1 else ROOF)
    for j in range(bays):
        x = length*((j+.5)/bays-.5)
        if (j*7+i+z) % 5 < 2:
            bar(x, r-1.94, 1, length/bays*.72, .14, h-1.6, warm("ffcf88"))
        if m.detail:
            bar(x-length/bays/2, r-1.88, 0, .2, .28, h, RIB)


def build(m):
    m.box(0, 0, 0, 126, 126, .09, pavers("d5c8b4"), bottom=False)
    for i in range(4):
        pier(m, i)
        arch(m, i)
        gallery(m, i, 57, 36.8, 16, 5)
        gallery(m, i, 115, 20, 6, 4)
        for z, half in [(125, 17), (149, 13.1), (173, 10.4), (197, 8.6), (221, 7.3), (245, 6.4)]:
            m.beam(turn(i, -half, half, z), turn(i, half, half, z), .48, RIB, 4)
        # Lace the paired uprights together above the second gallery.
        for (z, a, b), (h, c, d) in zip(STATIONS[10:], STATIONS[11:]):
            for sign in (-1, 1):
                m.wire(turn(i, sign*b, a, z), turn(i, -sign*d, c, h), .34, WEB)
    m.box(0, 0, 115, 3.4, 3.4, 154, IRON)
    for z, w, h, paint in [(119.2, 38, .9, RIB), (268.5, 13, 3.5, WEB),
                            (272, 16, 3, GLASS), (275, 18, 1, LIGHT),
                            (276, 15, 3.8, GLASS), (279.8, 17, .8, RIB)]:
        m.box(0, 0, z, w, w, h, paint)
    for i in range(4):
        if m.detail:
            for x in range(-7, 8, 2):
                m.box(*turn(i, x, 7.6, 276), .38, .38, 3.8, RIB)
        m.beam(turn(i, 6, 6, 280.6), turn(i, 2, 2, 289), .47, RIB, 4)
    for z, r, top, h, paint in [(280.6, 5, 3, 6, ROOF), (286.6, 4, 4, 1, LIGHT),
                                (287.6, 2, 1.5, 13, RIB), (300.6, 1.1, .65, 16, ROOF),
                                (316.6, .61, .39, 13.4, RIB)]:
        m.column(0, 0, z, r, h, paint, 8, top)
    for z, r in [(290, 4), (294, 3.6), (298, 3.1), (302, 2.6), (311, 1.5)]:
        m.column(0, 0, z, r, .68, IRON, 10)
    m.light(0, 0, 330, 3, "ff6850", True)
