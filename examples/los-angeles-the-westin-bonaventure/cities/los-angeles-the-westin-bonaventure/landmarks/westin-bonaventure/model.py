"""The Westin Bonaventure, 404 South Figueroa Street, Los Angeles.

Five mirrored cylinders on a blank concrete podium. Lidar gives the plan and
heights. +X faces Flower Street, -X Figueroa, +Y 4th and -Y 5th.
"""
from math import cos, pi, sin, sqrt, tau
from zlib import crc32
from art import circle, glass, lit, metal, silvered, warm, water, window

S = 45.3            # half the podium square
DECK_Y = -100.4     # edge of the pool deck on 5th Street
DECK_X = 42.5
PLACE = dict(name="The Westin Bonaventure", at=[-118.25583289, 34.05276128], angle=-37.75,
             group="tower", view=[0, -14, 46, 17.4, 60, 10], detail=60, anchor=[0, 0, 116],
             replace=[[(-DECK_X, DECK_Y), (DECK_X, DECK_Y), (DECK_X, -S), (S, -S),
                       (S, S), (-S, S), (-S, -S), (-DECK_X, -S)]],
             lot=dict(ground=[(-43.6, -101.6), (43.6, -101.6), (43.6, -46.4), (46.4, -46.4),
                              (46.4, 48.3), (-46.4, 48.3), (-46.4, -46.4), (-43.6, -46.4)],
                      surface="plaza"))

ROOF = 20.7
FLOOR = 2.92
FACETS = 40
CONCRETE = "cdc4b5"
PALE = "ddd5c7"
SHADE = "a69d90"
DARK = glass("2c2a2b")
BRONZE = metal("55422f")
RUST = "80492d"
# The city breaks into tall blue, bronze and dark reflections around each drum.
BLUE, SKY, AMBER, UMBER = (silvered(c) for c in ("647681", "92a1a8", "7d5532", "40322a"))
# Lit rooms take the tint of the glass around them by day.
ROOM = {BLUE: window("6e7f8b"), SKY: window("8797a1"), AMBER: window("80593a"), UMBER: window("4c4240")}
SKIN = [BLUE, SKY, SKY, BLUE, UMBER, UMBER, AMBER, BLUE, SKY, BLUE,
        BLUE, AMBER, AMBER, UMBER, BLUE, SKY, SKY, SKY, BLUE, UMBER]
TOWERS = [(0, 0, 16.25, 111.2)]+[(sx*25.6, sy*25.6, 12.97, 91.1)
                                 for sx, sy in ((1, 1), (-1, 1), (-1, -1), (1, -1))]


def drum(m, t, x, y, r, top):
    ring = circle(x, y, r, FACETS, pi/FACETS)
    rim = top+(1 if t else .15)
    floors = round((top-ROOF)/FLOOR)
    step = (top-ROOF)/floors
    towards = (1, 1, -1, -1)[t-1] if t else 0
    for i, w in enumerate(m.walls(ring)):
        a = tau*(i+1)/FACETS+pi/FACETS
        # Bays behind an elevator shaft are out of sight.
        d = (cos(a)*x+sin(a)*y)/36.2
        hidden = t and d < -.93 or not t and abs(abs(sin(2*a))-1) < .025
        skin = SKIN[(i+7*t) % 20]
        m.quad((*w.a, ROOF), (*w.b, ROOF), (*w.b, rim), (*w.a, rim), skin)
        if hidden:
            continue
        c = w.length/2
        if m.detail:
            w.panel(.02, ROOF, .15, rim-ROOF, BRONZE, .07)
        elif i % 2 == 0:
            w.panel(.05, ROOF, .2, rim-ROOF, BRONZE, .07)
        for k in range(floors):
            z = ROOF+k*step
            if k and (m.detail or k % 12 == 0):
                w.panel(c, z-.12, w.length, .3 if m.detail else .4, BRONZE, .055)
            # The same scattered rooms are occupied at both scales.
            if crc32(b"%d/%d/%d" % (t, k, i)) % 100 < 7 and k < floors-(1 if t else 3):
                w.panel(c, z+.35, w.length-.4, step-.9, ROOM[skin], .045)
        if not t:
            # The dark band of the revolving lounge under the crown.
            w.panel(c, 103.7, w.length, 2.5, glass("33251d"), .085)
            if i % 5 in (0, 1):
                w.panel(c, 104.2, w.length-.5, 1.2, warm("5b3e29"), .1)
    if not m.detail:
        m.cap(ring, rim if t else top+.15, "c9bfb3")
    # A thin rim around a sunken roof.
    inner = circle(x, y, r-.4, FACETS, pi/FACETS)
    if m.detail:
        m.cap(ring, rim, PALE, [inner[::-1]])
        m.cap(inner, top, "c9bfb3")
        m.sides(inner[::-1], top, inner[::-1], rim, SHADE)
    if t:
        m.column(x, y, top, 5.9, 3, PALE, 24 if m.detail else 12, cap="bdb4a9")
        # Raised gangway from the shaft across the drum.
        q = sqrt(.5)
        ux, uy = x/25.6*q, y/25.6*q
        ang = {1: pi/4, 2: 3*pi/4, 3: 5*pi/4, 4: 7*pi/4}[t]
        m.box(ux*30.2, uy*30.2, top-.02, 13.6, 4, 5.7, PALE, ang, bottom=False)
        if m.detail:
            m.column(x+ux*2.6, y+uy*2.6, top+3, 1.1, 1.1, SHADE, 10)
            # Window-washing davits.
            for a in (.7, 2.2, 3.7):
                b = ang+a-2.2
                p, e = (x+10.8*cos(b), y+10.8*sin(b)), (x+13.8*cos(b), y+13.8*sin(b))
                m.beam((*p, top), (*p, top+2), .09, SHADE, 4)
                m.beam((*p, top+2), (*e, top+2.5), .09, SHADE, 4)
    else:
        m.column(0, 0, top, 8.7, 2.25, PALE, 32 if m.detail else 16, cap="d8d0c6")
        if m.detail:
            for r1, r2, tint in ((7.7, 7.2, "a94a40"), (4.4, 4.1, "a94a40")):
                m.cap(circle(0, 0, r1, 32), top+2.29, tint, [circle(0, 0, r2, 32)[::-1]])


def pod(m, at, u, v, z, h, r):
    """A round-ended elevator housing standing clear of the shaft face."""
    n = 7 if m.detail else 5
    side = 1 if v > 0 else -1
    path = [(u+r*cos(pi*i/n), v+side*r*sin(pi*i/n)) for i in range(n+1)]
    path += [(u-r, side*2.8), (u+r, side*2.8)]
    if side < 0:
        path = path[::-1]
    ring = [at(*p) for p in path]
    m.prism(ring, z, z+h, PALE, bottom=True)


def shaft(m, q):
    ang = pi/4+q*pi/2
    ca, sa = cos(ang), sin(ang)

    def at(u, v):
        return (u*ca-v*sa, u*sa+v*ca)

    # Two cars run on one side and one on the other, mirrored between corners.
    pair = 1 if q % 2 == 0 else -1
    x, y = at(19.4, 0)
    m.box(x, y, ROOF, 7.6, 5.6, 114.5-ROOF, PALE, ang, bottom=False)
    for u, side in ((17.9, pair), (21.2, pair), (19.5, -pair)):
        pod(m, at, u, side*4.55, 106.6, 7.9, 1.62)
        a, b = at(u+side*1.05, side*2.8), at(u-side*1.05, side*2.8)
        w = m.wall(a, b)
        w.panel(1.05, ROOF, 2.1, 86, RUST, .06)
        if m.detail:
            w.panel(1.05, ROOF, .62, 86, glass("2b2422"), .1)
            for k in range(1, 15):
                w.panel(1.05, ROOF+k*5.84, 2.1, .4, "4a2c20", .12)
        # Glass gondolas, parked at different floors.
        z = 34+(q*23+u*side*7) % 58
        cx, cy = at(u, side*3.95)
        if not m.detail:
            m.box(cx, cy, z, 1.7, 1.7, 2.1, warm("a9b5a6"), ang, top="d9d5cb", bottom=False)
        else:
            n = 8
            m.column(cx, cy, z, .95, 2.1, warm("a9b5a6"), n, cap=False)
            m.column(cx, cy, z+2.1, 1, .5, "d9d5cb", n)
            m.column(cx, cy, z-.5, .98, .5, "d9d5cb", n)
            m.column(cx, cy, z+2.6, .9, .9, BRONZE, n, upper=.15)
            m.column(cx, cy, z-1.4, .15, .9, BRONZE, n, upper=.9)
    # Rounded machine-room nose facing the lower drum.
    n = 8 if m.detail else 4
    nose = [at(23, -2)]+[at(24.4+2*sin(pi*i/n), -2*cos(pi*i/n)) for i in range(n+1)]+[at(23, 2)]
    m.prism(nose, 99.6, 105.45, PALE, bottom=True)


def podium(m):
    # The blank upper wall overhangs a dark clerestory.
    m.box(0, 0, 11.4, 2*S, 2*S, ROOF-11.4, CONCRETE, top="d6cfc3")
    m.box(0, 0, 9.7, 2*S-3, 2*S-3, 1.7, DARK, top=False, bottom=False)
    # Figueroa side is hollowed out for the covered motor court.
    m.box(2.1, 0, 0, 81, 2*S-1, 9.8, SHADE, top=False, bottom=False)
    court = m.wall((-38.5, S-.5), (-38.5, -S+.5))
    court.panel(court.length/2, .2, court.length-1, 3.3, glass("5b4b3b"), .06)
    for k in range(6):
        y = -34.6+k*14
        m.box(-41.85, y, 3.7, 6.5, 12.9, 6.1, CONCRETE)
        m.column(-43.6, y-6.95, 0, .5, 9.9, SHADE, 8, cap=False)
        court.panel(court.length/2-y, .3, 3.2, 2.6, warm("a98d66"), .1)
        if m.detail:
            m.light(-42, y, 3.4, 7, "ffc98a")
            for s in (-3.6, 3.6):
                m.box(-42, y+s, 3.6, .8, .8, .1, lit("ffe1b0"))
    # Flower side: stacked parking decks and shop fronts.
    for z, h in ((3.2, 1.3), (6.5, 1.4)):
        m.box(S-1.3, 6, z, 2.4, 77, h, CONCRETE)
    flower = m.wall((43.6, -S+.5), (43.6, S-.5))
    m.box(41.9, 6, .1, 3.3, 77, 9.6, DARK, top=False, bottom=False)
    for k in range(8):
        m.box(S-1.2, -31+k*10.6, 0, 1.2, .9, 9.68, CONCRETE, top=False, bottom=False)
        if k in (1, 2, 4, 6):
            flower.panel(20+k*10.6, .5, 5.8, 2.1, warm("84705a"), .12)
    # The pale entrance canopy at the 5th Street end.
    m.box(50, -36.7, 5.3, 10.8, 11.6, .8, "e6e0d5")
    for y in (-41, -32.4):
        m.column(53.6, y, 0, .4, 5.3, SHADE, 8, cap=False)
    m.box(45.6, -36.7, .1, .5, 9, 4.4, warm("9a8566"), top=False, bottom=False)
    # Plain wall to 4th Street with a few service doors.
    north = m.wall((S-3, S-.5), (-S+3, S-.5))
    for s in (12, 31, 62):
        north.panel(s, 0, 6, 3.5, DARK, .07)
    # A sloping glass skirt lights the atrium around the central drum.
    n = 24
    m.column(0, 0, ROOF, 23.4, 3.6, glass("414c52"), n, upper=16.4, cap=False)
    if m.detail:
        for i in range(n):
            a = tau*i/n
            m.beam((23.4*cos(a), 23.4*sin(a), ROOF+.1), (16.4*cos(a), 16.4*sin(a), ROOF+3.7),
                   .1, PALE, 4)
        # Board joints in the long concrete walls.
        for i, w in enumerate(m.walls([(-S, -S), (S, -S), (S, S), (-S, S)])):
            for k in range(1, 9):
                w.panel(k*w.length/9, 11.5, .09, 9.1, SHADE, .03)
            w.panel(w.length/2, 16, w.length, .08, SHADE, .03)
    if not m.detail:
        return
    # Concrete buttresses radiate from each outer drum.
    for x, y, r, _ in TOWERS[1:]:
        out = pi/4 if x > 0 and y > 0 else 3*pi/4 if y > 0 else 5*pi/4 if x < 0 else -pi/4
        for k in range(-4, 5):
            a = out+k*.36
            c, s = cos(a), sin(a)
            e = min(3.4, *((S-.3-abs(v))/abs(w)-r if w*v > 0 else 9
                           for v, w in ((x, c), (y, s))))
            if e < .8:
                continue
            m.box(x+c*(r+e/2), y+s*(r+e/2), ROOF, e, .5, 1.7, PALE, a, bottom=False)


def deck(m):
    """The planted pool terrace over the parking levels beside 5th Street."""
    mid = (DECK_Y-S)/2
    long = -S-DECK_Y
    m.box(0, mid, 3.6, 2*DECK_X, long, 5.2, CONCRETE, top="b9ad9c")
    m.box(1.2, mid+1, 0, 2*DECK_X-8, long-6, 3.6, glass("3d3833"), top=False, bottom=False)
    # An unbroken parapet.
    for x, y, w, d in ((0, DECK_Y+.25, 2*DECK_X, .5), (-DECK_X+.25, mid+.2, .5, long-.6),
                       (DECK_X-.25, mid+.2, .5, long-.6)):
        m.box(x, y, 8.8, w, d, .85, CONCRETE, bottom=False)
    for k in range(9 if m.detail else 0):
        m.box(-DECK_X+1+k*(2*DECK_X-2)/8, DECK_Y+1.1, 0, 1.3, 1.6, 3.6, SHADE, top=False, bottom=False)
    for k in range(1, 6 if m.detail else 1):
        for x in (-DECK_X+1, DECK_X-1):
            m.box(x, DECK_Y+k*9, 0, 1.4, 1.2, 3.6, SHADE, top=False, bottom=False)
    front = m.wall((-37.3, DECK_Y+4), (37.8, DECK_Y+4))
    for s in (14, 33, 52):
        front.panel(s, .5, 5, 2.4, warm("8d755a"), .2)
    # Patterned court, lawn and circular grove.
    m.box(-25.5, -65.7, 8.8, 17, 33.5, .6, SHADE, top="c9bba6", bottom=False)
    m.box(17.6, -66, 8.8, 33.4, 34, .2, "8c9870", top="86a367", bottom=False)
    m.column(16.9, -61.6, 9, 11.4, .5, "a79a86", 28 if m.detail else 14, cap="6b8b55")
    m.column(16.9, -61.6, 9.5, 8.2, .08, "c4b6a3", 24 if m.detail else 12)
    m.column(16.9, -61.6, 9.58, 2.6, .6, "a79a86", 10, cap="6b8b55")
    if m.detail:
        for i, (r1, r2) in enumerate(((3.2, 2.5), (5.6, 4.9), (8, 7.3))):
            for y in (-57.5, -73.8):
                m.cap(circle(-25.5, y, r1, 20), 9.44, "a08f79", [circle(-25.5, y, r2, 20)[::-1]])
    # Pool, raised above the lawn.
    m.box(-13.3, -92.2, 8.8, 31.4, 15.8, 1.65, CONCRETE, top="c7b9a5", bottom=False)
    m.box(-17, -92.9, 10.45, 15, 7.8, .12, "eee9de", bottom=False)
    m.box(-17, -92.9, 10.57, 14, 6.8, .05, water("49bccb"), bottom=False)
    if m.detail:
        for k in range(9):
            m.box(-23.6+k*1.65, -87.2, 10.45, .75, 1.9, .4, "f3eee2", bottom=False)
            if k < 6:
                m.box(-6.6+(k % 2)*3.4, -97.5+(k//2)*3.6, 10.45, 1.9, .75, .4, "f3eee2", bottom=False)
        for x, y in ((-5, -88), (-2, -94.5), (-26.8, -92)):
            m.column(x, y, 10.45, .06, 2.4, SHADE, 5, cap=False)
            m.column(x, y, 12.5, 1.6, .6, "e8dcc4", 8, upper=.1)
        for x, y in ((-10, -70), (3, -52), (30, -75), (-33, -86)):
            m.light(x, y, 9.8, 7, "ffcf94")
    # Lidar puts a ring of small trees at the grove and a row on the Flower side.
    for i in range(11):
        a = tau*i/11
        m.tree(16.9+10*cos(a), -61.6+10*sin(a), 9.4, 2.7+.3*(i % 3), "olive")
    for i in range(3):
        a = tau*i/3
        m.tree(16.9+1.5*cos(a), -61.6+1.5*sin(a), 10.1, 6+i*.9, "palm")
    for i in range(12):
        m.tree(37.3+.9*(i % 2), -51.5-i*3.9, 8.8, 4.2+.35*(i % 3), "oak")
    for i in range(9):
        m.tree(-29+i*8, -47.4, 8.8, 4.8+.5*(i % 3), "olive")


def bridges(m):
    """Short, capped lengths of the skyways. The spans belong to the street."""
    # Center, width, deck top, outward direction and reach.
    for x, y, z, along_x, reach, width in ((-S, -47.9, 8, -1, 5, 5.6), (S, 26.4, 17.8, 1, 4.4, 4.6)):
        cx = x+along_x*reach/2
        m.box(cx, y, z-1.7, reach, width, 1.9, CONCRETE)
        m.box(cx, y-width/2+.2, z+.2, reach, .4, .9, CONCRETE, bottom=False)
        m.box(cx, y+width/2-.2, z+.2, reach, .4, .9, CONCRETE, bottom=False)
    m.box(-3.3, S+3.3, 14.2, 5.6, 6.6, 1.9, CONCRETE)
    for x in (-5.9, -.7):
        m.box(x, S+3.3, 16.1, .4, 6.6, .9, CONCRETE, bottom=False)


def grounds(m):
    for i in range(10):
        x = -41+i*9
        if abs(x+3.3) > 4:
            m.tree(x, 47.2, 0, 9+(i*5) % 4, "oak")
    # Five plain flags line the Figueroa front.
    for k, tint in enumerate(("b3473f", "e9e4d8", "3e6aa0", "4f8b62", "d3a546")):
        x, y = -45.75, -27.6+k*14
        m.beam((x, y, 0), (x, y, 16.2), .12, "c9c9c4", 5)
        m.box(x, y-1.15, 13.6, .08, 2.1, 1.7, tint)


def build(m):
    podium(m)
    deck(m)
    for t, tower in enumerate(TOWERS):
        drum(m, t, *tower)
    for q in range(4):
        shaft(m, q)
    bridges(m)
    grounds(m)
