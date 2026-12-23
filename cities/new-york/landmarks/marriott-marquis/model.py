"""Marriott Marquis, looking into the atrium slot from Broadway."""
from art import curtain, display, glass, lit, metal, warm, window

PLACE = dict(name="New York Marriott Marquis", at=[-73.9862, 40.7586], angle=-29,
             group="tower", detail=88, view=[0, 4, 81, 17.21, 53, -93],
             anchor=[-14, 4.5, 176], replace=[[-2.4, 2.9, 10, 10]])

STONE = "c2b3a8"
EDGE = metal("e1d7c9")
ROOF = "887f79"
DARK = metal("43404b")
BLUE = glass("4c6374")


def wing(m, west, east, south, north, side):
    # Narrow vertical slot on the two shear walls, deep horizontal reveals
    # on the street face. Raised fins cast shadows across the room grid.
    mid = (south + north)/2
    m.box((west+east)/2, mid, 33, east-west, north-south, 117.5, STONE,
          top=ROOF, bottom=False)
    for x, sign in ((east, 1), (west, -1)):
        w = m.wall((x, mid-6*sign), (x, mid+6*sign))
        w.panel(6, 33, 1.65, 117.5, curtain("4a6170"), .12)
        if m.detail:
            for i in (1, 3, 5, 7, 9, 11):
                w.panel(i, 33, .14, 117.5, "96867e", .18)
            for i in range(1, 16):
                w.panel(6, 33+i*7.3, 12, .11, "a69690", .21)
    w = m.wall((west, south), (east, south)) if side < 0 else m.wall((east, north), (west, north))
    span = w.length-7
    bays = round(span/3.8)
    w.panel(w.length/2, 35, span, 113.3, DARK, .08)
    for i in range(36):
        z = 35 + i*3.14
        # Keep the same occupied rooms at both scales. Merge only dark panes.
        if not m.detail:
            w.panel(w.length/2, z+.2, span, 2.24, glass("526273"), .12)
        for j in range(bays):
            occupied = (j*17+i*37+j*i*3+side*7) % 23 < 4
            if occupied or m.detail:
                w.panel(3.5+(j+.5)*span/bays, z+.27, span/bays-.41, 2.22,
                        warm("70645c") if occupied else BLUE, .16)
        if m.detail:
            w.box(w.length/2, z+2.64, span+.35, .76, .48, STONE, .28)
    if m.detail:
        for j in range(bays+1):
            w.panel(3.5+j*span/bays, 35, .23, 113, "a69588", .26)
        for y in (south+.26, north-.26):
            m.box((west+east)/2, y, 150.5, east-west, .52, .8, EDGE)
        for j in range(5):
            x = east-9-8*j
            m.box(x, mid, 150.5, 5.2, 4, 1.35, metal("a9a29b"))
            m.box(x, mid, 151.85, 4.5, 2.9, .16, DARK)


def screens(m):
    # Continuous, abstract ribbon folded around the two street corners.
    path = [(36, -25.7), (56, -25.7), (59, -22.7), (48.6, 31.7),
            (45.5, 34.8), (25, 34.8)]
    palette = [display(c) for c in ("51389c", "8954da", "eb5089", "ff8650", "ffcc88")]
    offset = 0
    for a, b in zip(path, path[1:]):
        w = m.wall(a, b)
        w.box(w.length/2, 8, w.length+.1, 1.15, 24.8, DARK, -.58)
        # Parallel diagonal bands in unwrapped screen coordinates.
        n = max(1, round(w.length/3))
        for i in range(n):
            x, y = i*w.length/n, (i+1)*w.length/n
            def splits(s):
                t = abs((offset+s)%43-21.5)*.57
                return [8.6, 10+t, 12+t, 17+t, 19+t, 32.2]
            u, v = splits(x), splits(y)
            for k, color in enumerate(palette):
                m.quad(w.pt(x, u[k], .13), w.pt(y, v[k], .13),
                       w.pt(y, v[k+1], .13), w.pt(x, u[k+1], .13), color)
        offset += w.length
        if m.detail:
            w.panel(w.length/2, 8.2, w.length, .23, lit("ffc796"), .15)
            if w.length > 25:
                for i in (8, 26, 45):
                    m.light(*w.xy(i, 1), 8, 13, "ff728a")


def build(m):
    site = [(-70,-11.2), (-57.5,-11.2), (-57.5,-24), (-53,-24), (-53,-25.2),
            (49.6,-25.2), (49.6,-23.2), (56,-23.2), (45,34.3), (-40.7,34.3),
            (-40.7,21), (-47.7,21), (-47.7,5), (-70,5)]
    m.prism(site, 0, 8, glass("395264"), cap=False)
    m.prism(site, 8, 33, "98867e", cap=ROOF)
    for w in m.walls(site):
        if w.length > 15:
            w.box(w.length/2, 7.4, w.length, 1.5, .56, DARK)
            if m.detail:
                for i in range(round(w.length/4)):
                    w.box(i*4+1, .1, .43, .57, 7.3, EDGE)
                if w.length > 60:
                    w.row(9, 12, 12, 7, window("524852"), 7)
                    w.box(w.length/2, 5.4, 22, 4.5, 1.1, DARK, 1)
                    w.panel(w.length/2, 5.52, 21, .44, lit("ffbe65"), 3.35)
    screens(m)
    wing(m, -57, 54, -25.2, -11.2, -1)
    wing(m, -40.7, 46, 21, 34.3, 1)
    m.box(-61, -3.2, 33, 18, 16, 5.4, STONE, top=ROOF)
    m.box(-40, 4.9, 33, 9, 32.2, 9.6, STONE, top=ROOF)
    m.box(-31, 4.9, 33, 9, 32.2, 122.2, STONE, top=ROOF)
    m.box(-39.5, 4.5, 42.6, 8, 12.8, 119.9, curtain("536373"), top=ROOF)
    m.box(-9.5, 4.9, 33, 34, 32.2, 135.3, curtain("5f6e7c"), top=ROOF)
    m.box(12, 4.9, 33, 9, 32.2, 115.1, BLUE, top=ROOF)
    if m.detail:
        for z in range(65, 148, 3):
            m.box(16.65, 4.9, z, .45, 32, .32, metal("797c7e"))
    # Alternating recessed bridges between the guest wings.
    for x, z, top, count in ((42, 33, 51.4, 4), (36, 51.4, 64, 4),
                              (32, 95, 115, 6), (23, 115, 134, 6)):
        m.box((x+16.5)/2, 4.9, z, x-16.5, 32.2, top-z, curtain("475869"), top=ROOF)
        for i in range(count):
            m.box(x, 4.9, z+i*(top-z)/count, 1.3, 32.2, .77, DARK)
        if m.detail:
            for i in range(10):
                m.box(x, -10+i*3.25, z, .25, .16, top-z, EDGE)
    segments = 32 if m.detail else 16
    m.column(44.6, 5, 33, 11, 9.6, curtain("507485"), segments, cap=ROOF)
    m.column(44.6, 5, 42.6, 11.2, .55, EDGE, segments, cap="867a71")
    if m.detail:
        for z in (34.2, 38.2, 41.8):
            m.column(44.6, 5, z, 11.1, .22, EDGE, 32, cap=False)
        for y in (-5, 4, 13):
            m.box(39, y, 51.4, 3.6, 7, .55, DARK)
            m.box(39, y, 51.95, 3.1, 6.5, .25, BLUE)
    # Glazed dining levels and the circular rooftop enclosure.
    if m.detail:
        for x in (-26.8, 7.8):
            for i in range(13):
                m.box(x, -10.8+i*2.6, 151, .28, .24, 17.3, EDGE)
        for y in (-11.5, 21.3):
            for i in range(13):
                m.box(-25+i*2.6, y, 151, .24, .28, 17.3, EDGE)
    for z in (151, 156.8, 162.6):
        m.box(-9.5, 4.9, z, 34.7, 33.1, .9, EDGE)
        m.box(-9.5, 4.9, z+.9, 34.25, 32.6, 4.6, curtain("71696a"))
    m.column(-14, 4.5, 168.3, 10.6, 7.6, metal("aaa5a0"), segments, cap=ROOF)
    if m.detail:
        for i in range(4):
            m.column(-14, 4.5, 169+i*1.8, 10.75, .32, DARK, 32, cap=False)
        for j in range(3):
            m.box(-14, 1+j*3.5, 175.9, 11, 2.4, .25, DARK)
